#!/usr/bin/env python3
"""Check whether this copy of Taktwerk matches the upstream skill on main.

Usage:
  python check_update.py
  python check_update.py --json
  python check_update.py --timeout 5
  python check_update.py --url https://.../SKILL.md
  python check_update.py --self-test

Reads metadata.version and the text of this skill's SKILL.md, then the same
file from the public main branch. A higher upstream version is an update; at
an equal version, differing SKILL.md text is also reported as an update so
post-tag or main-only edits are not hidden by a held version number. One
read-only GET; it never downloads, installs or writes anything, and it sends
no local data beyond the request itself. `--url` is an explicit user-supplied
HTTPS override for mirrors or testing; the default is the official upstream.

Exit 0 = current (or this copy is ahead of upstream), 1 = update available,
2 = could not check (offline, timeout, bad response, unreadable version).
Stdlib only; Python 3.12+.
"""

from __future__ import annotations

import http.client
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = "https://raw.githubusercontent.com/mettbrot0815/taktwerk/main/skills/taktwerk/SKILL.md"
MAX_BYTES = 128_000
DEFAULT_TIMEOUT = 5.0
EXIT = {"current": 0, "ahead": 0, "update": 1, "error": 2}
FETCH_ERRORS = (OSError, ValueError, UnicodeError, http.client.HTTPException)


def frontmatter(text: str) -> str:
    """Return the YAML frontmatter, or an empty string when it is missing."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    return text[3:end] if end >= 0 else ""


def metadata_version(text: str) -> str | None:
    """Direct metadata.version from YAML frontmatter, or None.

    Only a version at the metadata block's own child indent counts; a
    nested mapping's version or a sibling block's version is not it.
    """
    block = frontmatter(text)
    if not block:
        return None
    in_metadata = False
    child_indent: str | None = None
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
        if indent == child_indent and stripped.startswith("version:"):
            value = stripped[len("version:") :].strip()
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


def check(local: str, fetcher) -> dict:
    """Compare this SKILL.md text with the text returned by fetcher()."""
    result = {
        "local": None,
        "remote": None,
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
    if remote > local_version:
        result["status"] = "update"
        result["message"] = "update available"
    elif remote < local_version:
        result["status"] = "ahead"
        result["message"] = "local copy is ahead of upstream"
    elif not same_text(local, remote_text):
        # The release policy bumps metadata.version for every skill-content
        # change. If upstream still differs at the same version, main has
        # post-tag or unpushed-version edits: say update, never current.
        result["status"] = "update"
        result["message"] = "update available (same version; upstream SKILL.md differs)"
    else:
        result["status"] = "current"
        result["message"] = "up to date"
    return result


def render(result: dict, url: str) -> None:
    print(f"taktwerk {result['local']}")
    if result["remote"]:
        print(f"  upstream: {result['remote']}")
    print(f"  status: {result['message']}")
    if result["status"] == "update":
        print("  update: https://github.com/mettbrot0815/taktwerk")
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
    v12 = '---\nmetadata:\n  version: "5.12.0"\n---\nbody\n'
    v13 = '---\nmetadata:\n  version: "5.13.0"\n---\nbody\n'
    v12_edited = '---\nmetadata:\n  version: "5.12.0"\n---\nbody changed\n'
    assert check(v12, lambda: v12)["status"] == "current"
    assert check(v12.replace("\n", "\r\n"), lambda: v12)["status"] == "current"
    same_version_update = check(v12, lambda: v12_edited)
    assert same_version_update["status"] == "update"
    assert "same version" in same_version_update["message"]
    assert same_version_update["local"] == same_version_update["remote"] == "5.12.0"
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
    assert valid_url(UPSTREAM)
    assert UPSTREAM.endswith("/main/skills/taktwerk/SKILL.md")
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

    as_json = "--json" in argv
    url = UPSTREAM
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

    if not valid_url(url):
        return usage("--url must be an https URL")
    local = local_text()
    if local is None or parse_version(local) is None:
        print("could not read metadata.version from SKILL.md", file=sys.stderr)
        return 2
    result = check(local, lambda: fetch(url, timeout))
    result["url"] = url
    if as_json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        render(result, url)
    return EXIT[result["status"]]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
