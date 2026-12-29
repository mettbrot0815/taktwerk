#!/usr/bin/env python3
"""Check whether this copy of Taktwerk matches the upstream skill on main.

Usage:
  python check_update.py
  python check_update.py --json
  python check_update.py --timeout 5
  python check_update.py --ref v5.25.11
  python check_update.py --url https://.../SKILL.md
  python check_update.py --manifest
  python check_update.py --self-test

Reads metadata.version, metadata.manifest_sha256 and the text of this skill's
SKILL.md, then the same file from the public main branch. A higher upstream
version is an update; at an equal version, differing SKILL.md text or a
differing manifest hash of the shipped files (everything else in the skill
folder; local caches/venvs and generated INSTALL.txt are ignored) is also
reported as an update so post-tag or main-only edits are not hidden by a held
version number. One read-only GET; it never downloads, installs or writes
anything, and it sends no local data beyond the request itself. `--url` is an
explicit user-supplied HTTPS override for mirrors or testing; the default is
the official upstream. `--ref NAME` checks an upstream tag or branch (for
example a release tag) instead of main; it cannot be combined with `--url`.
Because this compares skill text, it is an advisory check only: the update
itself must still be installed from a pinned release tag and verified with the
published SHA-256/attestation (see README). `--manifest` prints the current shipped-files hash
(no network) for updating the SKILL.md field after changing shipped files.

Exit 0 = current (or this copy is ahead of upstream), 1 = update available,
2 = could not check (offline, timeout, bad response, unreadable version).
Stdlib only; Python 3.12+.
"""

from __future__ import annotations

import hashlib
import http.client
import json
import os
import re
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_TEMPLATE = (
    "https://raw.githubusercontent.com/mettbrot0815/taktwerk/{ref}/skills/taktwerk/SKILL.md"
)
UPSTREAM = UPSTREAM_TEMPLATE.format(ref="main")
RELEASES_URL = "https://github.com/mettbrot0815/taktwerk/releases"
MAX_BYTES = 128_000
DEFAULT_TIMEOUT = 5.0
EXIT = {"current": 0, "ahead": 0, "update": 1, "error": 2}
FETCH_ERRORS = (OSError, ValueError, UnicodeError, http.client.HTTPException)
MANIFEST_FIELD = "manifest_sha256"
EXCLUDED_DIRS = frozenset(
    {
        "__pycache__",
        ".git",
        ".venv",
        ".venv-separate",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
    }
)
EXCLUDED_SUFFIXES = (".pyc", ".pyo")
SKIPPED_FILES = frozenset({"SKILL.md", "INSTALL.txt", ".DS_Store", "Thumbs.db"})
README_SOURCE = "PACKAGE-README.md"
README_TARGET = "README.md"
# Closed shipped-file allowlist: unknown user files (notes, scratch files,
# editor extras) must not change the manifest and trigger a false update.
SHIPPED_ROOT_FILES = frozenset(
    {"TESTING.md", "PACKAGE-README.md", "README.md", "THIRD-PARTY.md", "LICENSE"}
)
SHIPPED_TOOL_FILES = frozenset(
    {
        "tools/README.md",
        "tools/g2p/README.md",
        "tools/audio/README.md",
        "tools/audio/take_check.py",
    }
)


def _is_shipped(rel: str) -> bool:
    """Whether a relative path belongs to the shipped-file manifest.

    Paths are canonical source/package paths (README.md, not
    PACKAGE-README.md, is accepted here after the rename guard). Unknown files
    anywhere else in an installed folder are treated as user-owned and ignored.
    """
    parts = rel.split("/")
    if len(parts) == 1:
        return rel in SHIPPED_ROOT_FILES
    if parts[0] == "references" and len(parts) == 2 and rel.endswith(".md"):
        return True
    if parts[0] == "scripts" and len(parts) == 2 and rel.endswith(".py"):
        return True
    if rel in SHIPPED_TOOL_FILES:
        return True
    if parts[0] == "tools" and len(parts) == 2:
        return rel.startswith("tools/requirements") and rel.endswith(".txt")
    if parts[0] == "tools" and len(parts) == 3:
        if parts[1] == "locks" and rel.endswith(".lock"):
            return True
        if parts[1] == "audio" and rel.startswith("tools/audio/requirements"):
            return rel.endswith(".txt")
    return False


def frontmatter(text: str) -> str:
    """Return the YAML frontmatter, or an empty string when it is missing."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    return text[3:end] if end >= 0 else ""


def metadata_field(text: str, key: str) -> str | None:
    """Direct child `key` at the metadata block's own indent, or None.

    A nested mapping's key or a sibling block's key is not it.
    """
    block = frontmatter(text)
    if not block:
        return None
    in_metadata = False
    child_indent: str | None = None
    prefix = f"{key}:"
    for line in block.splitlines():
        stripped = line.lstrip(" \t")
        if not stripped:
            continue
        if stripped.startswith("#"):
            continue  # YAML comments may sit at any indentation
        indent = line[: len(line) - len(stripped)]
        if not in_metadata:
            if not indent and stripped.startswith("metadata:"):
                in_metadata = True
            continue
        if not indent:
            break
        if child_indent is None:
            child_indent = indent
        if len(indent) < len(child_indent):
            break
        if indent == child_indent and stripped.startswith(prefix):
            value = stripped[len(prefix) :].strip()
            if not value or value.startswith("#"):
                return None
            if value[:1] in ('"', "'"):
                end = value.find(value[0], 1)
                token = value[1:end] if end > 0 else value[1:]
            else:
                # A plain scalar keeps its # (YAML comments need a space
                # before #): `1.2.3#x` is an invalid version token, not 1.2.3.
                token = value.split()[0]
            return token.strip("\"'") or None
    return None


def metadata_version(text: str) -> str | None:
    """Direct metadata.version from YAML frontmatter, or None."""
    return metadata_field(text, "version")


def metadata_manifest(text: str) -> str | None:
    """Direct metadata.manifest_sha256 (lower-case) from frontmatter, or None."""
    value = metadata_field(text, MANIFEST_FIELD)
    return value.lower() if value else None


def parse_version(text: str) -> tuple[int, int, int] | None:
    raw = metadata_version(text)
    if raw is None:
        return None
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", raw)
    return tuple(int(part) for part in match.groups()) if match else None


def format_version(version: tuple[int, int, int] | None) -> str:
    return ".".join(str(part) for part in version) if version else "?"


def local_text() -> str | None:
    try:
        return (ROOT / "SKILL.md").read_text(encoding="utf-8")
    except OSError:
        return None


def local_version() -> tuple[int, int, int] | None:
    text = local_text()
    return parse_version(text) if text is not None else None


def _shipped_files(root: Path) -> list[tuple[str, Path]]:
    """Canonical relative path (and source path) for each shipped file under root."""
    files: list[tuple[str, Path]] = []
    has_package_readme = (root / README_SOURCE).is_file()
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        parts = () if rel_dir == "." else Path(rel_dir).parts
        kept: list[str] = []
        for name in dirnames:
            if name in EXCLUDED_DIRS or name.startswith(".venv"):
                continue
            if parts == ("tools",) and name == "espeak":
                continue
            kept.append(name)
        dirnames[:] = sorted(kept)
        for filename in sorted(filenames):
            if filename in SKIPPED_FILES or filename.endswith(EXCLUDED_SUFFIXES):
                continue
            rel = Path(*parts, filename).as_posix()
            if has_package_readme and rel == README_TARGET:
                continue
            canonical = README_TARGET if rel == README_SOURCE else rel
            if not _is_shipped(canonical):
                continue
            files.append((canonical, Path(dirpath) / filename))
    files.sort(key=lambda item: item[0])
    return files


def manifest_sha256(root: Path) -> str:
    """SHA-256 over all shipped files except SKILL.md (compared as text).

    Covers relative paths and LF-normalised bytes so Windows CRLF checkouts
    and the package-zip rename PACKAGE-README.md -> README.md match. Local-only
    caches/venvs, tools/espeak, generated INSTALL.txt and unknown user files
    outside the shipped allowlist are ignored.
    """
    digest = hashlib.sha256()
    for rel, path in _shipped_files(root):
        data = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        name = rel.encode("utf-8")
        digest.update(str(len(name)).encode("ascii") + b":" + name + b"\0")
        digest.update(str(len(data)).encode("ascii") + b":" + data + b"\0")
    return digest.hexdigest()


def same_text(left: str, right: str) -> bool:
    """Compare skill text with line endings normalised."""
    return left.replace("\r\n", "\n").replace("\r", "\n") == right.replace("\r\n", "\n").replace(
        "\r", "\n"
    )


def valid_url(url: str) -> bool:
    """HTTPS only: the one opt-in network call must never become a local-file
    or plaintext fetch (file://, http:// to LAN hosts) by accident."""
    parsed = urllib.parse.urlparse(url)
    return parsed.scheme.lower() == "https" and bool(parsed.netloc)


def valid_ref(ref: str) -> bool:
    """Allow a tag or branch name, not a URL/path injection."""
    return bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]{0,99}", ref)) and ".." not in ref


class _HttpsOnlyRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse redirects away from HTTPS (to http/ftp/file targets)."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001 - stdlib signature
        # Resolve first: relative Locations (/newpath, next, //host/x) inherit
        # the request URL; only the joined target must stay HTTPS.
        joined = urllib.parse.urljoin(req.full_url, newurl)
        if urllib.parse.urlparse(joined).scheme.lower() != "https":
            return None
        return super().redirect_request(req, fp, code, msg, headers, joined)


def fetch(url: str, timeout: float) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "taktwerk-update-check"})
    opener = urllib.request.build_opener(_HttpsOnlyRedirect())
    with opener.open(request, timeout=timeout) as response:
        raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError(f"response larger than {MAX_BYTES} bytes")
    return raw.decode("utf-8")


def check(local: str, fetcher, local_manifest: str | None = None) -> dict:
    """Compare this SKILL.md and local file manifest with fetcher()'s upstream text."""
    result = {
        "local": None,
        "remote": None,
        "manifest": "unavailable",
        "status": "error",
        "message": "",
    }
    local_version = parse_version(local)
    if local_version is None:
        result["message"] = "local SKILL.md has no readable metadata.version"
        return result
    result["local"] = format_version(local_version)
    try:
        remote_text = fetcher()
    except FETCH_ERRORS as exc:
        result["message"] = f"{type(exc).__name__}: {exc}"
        return result
    remote = parse_version(remote_text)
    if remote is None:
        result["message"] = "upstream has no readable metadata.version"
        return result
    result["remote"] = format_version(remote)
    remote_manifest = metadata_manifest(remote_text)
    if local_manifest is not None and remote_manifest is not None:
        result["manifest"] = "match" if local_manifest == remote_manifest else "differs"
    if remote > local_version:
        result["status"] = "update"
        result["message"] = "update available"
    elif remote < local_version:
        result["status"] = "ahead"
        result["message"] = "local copy is ahead of upstream"
    else:
        text_differs = not same_text(local, remote_text)
        manifest_differs = result["manifest"] == "differs"
        if not text_differs and not manifest_differs:
            result["status"] = "current"
            result["message"] = "up to date"
        else:
            # The release policy bumps metadata.version for every skill-content
            # change. If upstream still differs at the same version, main has
            # post-tag or unpushed-version edits: say update, never current.
            result["status"] = "update"
            if text_differs and manifest_differs:
                result["message"] = (
                    "update available (same version; upstream SKILL.md and shipped files differ)"
                )
            elif manifest_differs:
                result["message"] = (
                    "update available (same version; shipped files differ from upstream manifest)"
                )
            else:
                result["message"] = "update available (same version; upstream SKILL.md differs)"
    return result


def render(result: dict, url: str) -> None:
    print(f"taktwerk {result['local']}")
    if result["remote"]:
        print(f"  upstream: {result['remote']}")
    print(f"  status: {result['message']}")
    if result["status"] == "update":
        print(
            f"  update: {RELEASES_URL} (install a pinned tag and verify its checksum/attestation)"
        )
    elif result["status"] == "error":
        print(f"  url: {url}")


def usage(message: str) -> int:
    print(f"{message}; see --help", file=sys.stderr)
    return 2


def parse_timeout(value: str) -> float:
    try:
        timeout = float(value)
    except ValueError as exc:
        raise ValueError(f"timeout must be a number, got {value!r}") from exc
    if not 1 <= timeout <= 60:
        raise ValueError("timeout must be between 1 and 60 seconds")
    return timeout


def self_test() -> int:
    assert parse_version('---\nmetadata:\n  version: "5.12.0"\n---\n') == (5, 12, 0)
    assert parse_version('---\r\nmetadata:\r\n  version: "5.12.0"\r\n---\r\n') == (5, 12, 0)
    assert parse_version("---\nname: x\n---\n") is None
    assert parse_version("no frontmatter") is None
    # Sibling-block and nested versions are not metadata.version.
    assert parse_version(
        '---\nother:\n  version: "9.9.9"\nmetadata:\n  version: "1.2.3"\n---\n'
    ) == (1, 2, 3)
    assert parse_version('---\nmetadata:\n  nested:\n    version: "9.9.9"\n---\n') is None
    assert parse_version('---\nmetadata:\n    # comment\n  version: "1.2.3"\n---\n') == (1, 2, 3)
    assert parse_version("---\nmetadata:\n  version: # pinned\n---\n") is None
    assert parse_version("---\nmetadata:\n  version: 1.2.3#x\n---\n") is None
    hex1, hex2 = "a" * 64, "b" * 64
    assert metadata_manifest(f'---\nmetadata:\n  manifest_sha256: "{hex1}"\n---\n') == hex1
    assert metadata_manifest(f"---\nmetadata:\n  manifest_sha256: {hex1.upper()}\n---\n") == hex1
    assert metadata_manifest(f'---\nother:\n  manifest_sha256: "{hex1}"\n---\n') is None
    assert metadata_manifest("---\nmetadata:\n  nested:\n    manifest_sha256: x\n---\n") is None
    v12 = '---\nmetadata:\n  version: "5.12.0"\n---\nbody\n'
    v13 = '---\nmetadata:\n  version: "5.13.0"\n---\nbody\n'
    v12_edited = '---\nmetadata:\n  version: "5.12.0"\n---\nbody changed\n'
    assert check(v12, lambda: v12)["status"] == "current"
    assert check(v12.replace("\n", "\r\n"), lambda: v12)["status"] == "current"
    same_version_update = check(v12, lambda: v12_edited)
    assert same_version_update["status"] == "update"
    assert "same version" in same_version_update["message"]
    assert same_version_update["local"] == same_version_update["remote"] == "5.12.0"
    m12 = f'---\nmetadata:\n  version: "5.12.0"\n  manifest_sha256: "{hex1}"\n---\nbody\n'
    m12_other_manifest = m12.replace(hex1, hex2)
    m12_other_body = m12.replace("body", "body changed")
    assert check(m12, lambda: m12, hex1)["status"] == "current"
    assert check(m12, lambda: m12, hex1)["manifest"] == "match"
    manifest_only = check(m12, lambda: m12, hex2)
    assert manifest_only["status"] == "update"
    assert "shipped files differ from upstream manifest" in manifest_only["message"]
    both_differ = check(m12, lambda: m12_other_manifest, hex1)
    assert both_differ["status"] == "update"
    assert "SKILL.md and shipped files differ" in both_differ["message"]
    text_only = check(m12, lambda: m12_other_body, hex1)
    assert text_only["status"] == "update"
    assert "upstream SKILL.md differs" in text_only["message"]
    # A legacy upstream SKILL.md without a manifest field still compares text.
    legacy = check(v12, lambda: v12, hex1)
    assert legacy["status"] == "current" and legacy["manifest"] == "unavailable"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "SKILL.md").write_text("---\nname: x\n---\n", encoding="utf-8")
        (root / "PACKAGE-README.md").write_text("# Readme\nline\n", encoding="utf-8")
        (root / "references").mkdir()
        (root / "references" / "a.md").write_text("alpha\n", encoding="utf-8")
        (root / "scripts").mkdir()
        (root / "scripts" / "x.py").write_text("print(1)\n", encoding="utf-8")
        for ignored in (
            root / "__pycache__",
            root / ".venv",
            root / "tools" / ".venv",
            root / "tools" / ".venv-separate",
            root / "tools" / "espeak",
        ):
            ignored.mkdir(parents=True)
            (ignored / "junk.txt").write_text("ignored\n", encoding="utf-8")
        (root / "INSTALL.txt").write_text("generated\n", encoding="utf-8")
        (root / ".DS_Store").write_text("x", encoding="utf-8")
        base = manifest_sha256(root)
        assert len(base) == 64 and base == manifest_sha256(root)
        # User-owned files outside the shipped allowlist do not change it.
        (root / "my-notes.txt").write_text("my notes\n", encoding="utf-8")
        (root / "references" / "my-notes.txt").write_text("my notes\n", encoding="utf-8")
        (root / "tools" / "notes.txt").write_text("my notes\n", encoding="utf-8")
        assert manifest_sha256(root) == base
        # SKILL.md is compared as text; local-only files and INSTALL.txt are ignored.
        (root / "SKILL.md").write_text("changed\n", encoding="utf-8")
        (root / "INSTALL.txt").write_text("other\n", encoding="utf-8")
        (root / "tools" / ".venv" / "junk2.txt").write_text("more\n", encoding="utf-8")
        assert manifest_sha256(root) == base
        # CRLF endings and the package-zip README rename do not change the hash.
        (root / "references" / "a.md").write_bytes(b"alpha\r\n")
        assert manifest_sha256(root) == base
        (root / "PACKAGE-README.md").rename(root / "README.md")
        assert manifest_sha256(root) == base
        # A real shipped-file change does.
        (root / "references" / "a.md").write_text("changed\n", encoding="utf-8")
        assert manifest_sha256(root) != base
    # Version is read from the local text, not only from the remote fetch.
    assert check(v12, lambda: v13)["status"] == "update"
    assert check(v13, lambda: v12)["status"] == "ahead"
    # A higher upstream version stays an update even if the text is identical.
    v14 = '---\nmetadata:\n  version: "5.14.0"\n---\nbody\n'
    assert check(v12, lambda: v14)["status"] == "update"
    bad = check("---\nname: x\n---\n", lambda: v12)
    assert bad["status"] == "error" and "metadata.version" in bad["message"]
    bad_remote = check(v12, lambda: "---\nname: x\n---\n")
    assert bad_remote["status"] == "error" and "metadata.version" in bad_remote["message"]

    def offline():
        raise OSError("network down")

    down = check(v12, offline)
    assert down["status"] == "error" and "network down" in down["message"]
    assert local_version() is not None
    real_local = local_text()
    assert real_local is not None
    assert metadata_manifest(real_local) == manifest_sha256(ROOT)
    assert valid_url(UPSTREAM)
    assert UPSTREAM.endswith("/main/skills/taktwerk/SKILL.md")
    assert valid_ref("v5.25.11") and valid_ref("release/5.25.12") and valid_ref("main")
    assert not valid_ref("../main") and not valid_ref("https://evil.example")
    assert UPSTREAM_TEMPLATE.format(ref="v5.25.11").endswith("/v5.25.11/skills/taktwerk/SKILL.md")
    assert not valid_url("file:///C:/Users/x/SKILL.md")
    assert not valid_url("http://127.0.0.1:9/SKILL.md")
    assert not valid_url("https://")
    handler = _HttpsOnlyRedirect()
    req = urllib.request.Request("https://example.com/a")
    assert handler.redirect_request(req, None, 302, "Found", {}, "http://127.0.0.1/x") is None
    assert handler.redirect_request(req, None, 302, "Found", {}, "ftp://x/y") is None
    assert (
        handler.redirect_request(req, None, 302, "Found", {}, "https://example.com/b") is not None
    )
    # Relative Locations resolve against the request URL and stay HTTPS.
    relative = handler.redirect_request(req, None, 302, "Found", {}, "/newpath")
    assert relative is not None and relative.full_url == "https://example.com/newpath"
    bare = handler.redirect_request(req, None, 302, "Found", {}, "next")
    assert bare is not None and bare.full_url == "https://example.com/next"
    assert json.dumps(bad)
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    if sys.version_info < (3, 12):
        print(
            "Python 3.12+ required (found "
            f"{sys.version.split()[0]}); run scripts/doctor.py for the full report",
            file=sys.stderr,
        )
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if any(arg in ("--help", "-h") for arg in argv):
        print(__doc__.strip())
        return 0
    if "--self-test" in argv:
        return self_test()
    if "--manifest" in argv:
        if [arg for arg in argv if arg != "--manifest"]:
            return usage("--manifest takes no other options")
        try:
            print(manifest_sha256(ROOT))
        except OSError as exc:
            print(f"could not read shipped files: {exc}", file=sys.stderr)
            return 2
        return 0

    as_json = "--json" in argv
    url = None
    ref = None
    timeout = DEFAULT_TIMEOUT
    args = list(argv)
    while args:
        arg = args.pop(0)
        if arg == "--json":
            continue
        if arg == "--url":
            if not args:
                return usage("--url needs a value")
            url = args.pop(0)
        elif arg.startswith("--url="):
            url = arg.split("=", 1)[1]
        elif arg == "--ref":
            if not args:
                return usage("--ref needs a tag or branch name")
            ref = args.pop(0)
        elif arg.startswith("--ref="):
            ref = arg.split("=", 1)[1]
        elif arg == "--timeout":
            if not args:
                return usage("--timeout needs a value")
            value = args.pop(0)
            try:
                timeout = parse_timeout(value)
            except ValueError as exc:
                return usage(str(exc))
        elif arg.startswith("--timeout="):
            try:
                timeout = parse_timeout(arg.split("=", 1)[1])
            except ValueError as exc:
                return usage(str(exc))
        else:
            return usage(f"unknown option {arg!r}")

    if url is not None and ref is not None:
        return usage("--url and --ref cannot be combined")
    if ref is not None:
        if not valid_ref(ref):
            return usage("--ref must be a simple tag or branch name")
        url = UPSTREAM_TEMPLATE.format(ref=ref)
    elif url is None:
        url = UPSTREAM
    if not valid_url(url):
        return usage("--url must be an https URL")
    local = local_text()
    if local is None or parse_version(local) is None:
        print("could not read metadata.version from SKILL.md", file=sys.stderr)
        return 2
    try:
        local_manifest = manifest_sha256(ROOT)
    except OSError as exc:
        print(f"could not read shipped files: {exc}", file=sys.stderr)
        return 2
    result = check(local, lambda: fetch(url, timeout), local_manifest)
    result["url"] = url
    if ref is not None:
        result["ref"] = ref
    if as_json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        render(result, url)
    return EXIT[result["status"]]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
