#!/usr/bin/env python3
"""Check whether this copy of Taktwerk matches the upstream version.

Usage:
  python check_update.py
  python check_update.py --json
  python check_update.py --timeout 5
  python check_update.py --url https://.../SKILL.md
  python check_update.py --self-test

Reads metadata.version from this skill's SKILL.md, then from the same field in
the public SKILL.md on main. One read-only GET; it never downloads, installs or
writes anything, and it sends no local data beyond the request itself.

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
UPSTREAM = "https://raw.githubusercontent.com/mettbrot0815/taktwerk/main/SKILL.md"
MAX_BYTES = 128_000
DEFAULT_TIMEOUT = 5.0
VERSION_RE = re.compile(r'^[ \t]*version:[ \t]*"?(\d+)\.(\d+)\.(\d+)"?[ \t]*$', re.M)
EXIT = {"current": 0, "ahead": 0, "update": 1, "error": 2}
FETCH_ERRORS = (OSError, ValueError, UnicodeError, http.client.HTTPException)


def frontmatter(text: str) -> str:
    """Return the YAML frontmatter, or an empty string when it is missing."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    return text[3:end] if end >= 0 else ""


def parse_version(text: str) -> tuple[int, int, int] | None:
    match = VERSION_RE.search(frontmatter(text))
    return tuple(int(part) for part in match.groups()) if match else None


def format_version(version: tuple[int, int, int] | None) -> str:
    return ".".join(str(part) for part in version) if version else "?"


def local_version() -> tuple[int, int, int] | None:
    try:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    except OSError:
        return None
    return parse_version(text)


def valid_url(url: str) -> bool:
    """HTTPS only: the one opt-in network call must never become a local-file
    or plaintext fetch (file://, http:// to LAN hosts) by accident."""
    parsed = urllib.parse.urlparse(url)
    return parsed.scheme.lower() == "https" and bool(parsed.netloc)


class _HttpsOnlyRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse redirects away from HTTPS (to http/ftp/file targets)."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001 - stdlib signature
        if urllib.parse.urlparse(newurl).scheme.lower() != "https":
            return None
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url: str, timeout: float) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "taktwerk-update-check"})
    opener = urllib.request.build_opener(_HttpsOnlyRedirect())
    with opener.open(request, timeout=timeout) as response:
        raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError(f"response larger than {MAX_BYTES} bytes")
    return raw.decode("utf-8")


def check(local: tuple[int, int, int], fetcher) -> dict:
    """Compare the local version with the text returned by fetcher()."""
    result = {
        "local": format_version(local),
        "remote": None,
        "status": "error",
        "message": "",
    }
    try:
        remote = parse_version(fetcher())
    except FETCH_ERRORS as exc:
        result["message"] = f"{type(exc).__name__}: {exc}"
        return result
    if remote is None:
        result["message"] = "upstream has no readable metadata.version"
        return result
    result["remote"] = format_version(remote)
    if remote > local:
        result["status"] = "update"
        result["message"] = "update available"
    elif remote < local:
        result["status"] = "ahead"
        result["message"] = "local copy is ahead of upstream"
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
    assert check((5, 12, 0), lambda: '---\nmetadata:\n  version: "5.12.0"\n---\n')["status"] == (
        "current"
    )
    assert check((5, 12, 0), lambda: '---\nmetadata:\n  version: "5.13.0"\n---\n')["status"] == (
        "update"
    )
    assert check((5, 13, 0), lambda: '---\nmetadata:\n  version: "5.12.0"\n---\n')["status"] == (
        "ahead"
    )
    bad = check((5, 12, 0), lambda: "---\nname: x\n---\n")
    assert bad["status"] == "error" and "metadata.version" in bad["message"]

    def offline():
        raise OSError("network down")

    down = check((5, 12, 0), offline)
    assert down["status"] == "error" and "network down" in down["message"]
    assert local_version() is not None
    assert valid_url(UPSTREAM)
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
    assert json.dumps(bad)
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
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
    local = local_version()
    if local is None:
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
