#!/usr/bin/env python3
"""Static self-review for the Suno v6.1 documentation set.

Checks:
- required docs exist and contain a "Last researched:" line;
- relative Markdown links resolve to existing files and heading anchors;
- inline [S#] citations all exist in docs/sources.md;
- source IDs are unique and have URLs.

Optional --urls performs live HTTP checks of source URLs (slow; some sites block bots).

Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

REQUIRED_DOCS = [
    ROOT / "README.md",
    DOCS / "00-overview.md",
    DOCS / "01-models-and-access.md",
    DOCS / "02-prompting-and-inputs.md",
    DOCS / "03-generation-pipeline.md",
    DOCS / "04-stems-studio-export.md",
    DOCS / "05-third-party-apis.md",
    DOCS / "06-comparisons-and-feedback.md",
    DOCS / "07-best-practices.md",
    DOCS / "08-feature-matrix.md",
    DOCS / "09-prompt-examples.md",
    DOCS / "changelog.md",
    DOCS / "glossary.md",
    DOCS / "sources.md",
]

SOURCE_ROW_RE = re.compile(r"^\|\s*(S\d+)\s*\|(.*)$", re.MULTILINE)
URL_RE = re.compile(r"https?://\S+")
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CITATION_RE = re.compile(r"\[(S\d+)\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCED_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)


def github_slug(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text


def strip_code(md: str) -> str:
    return FENCED_BLOCK_RE.sub("", md)


def collect_headings(md_path: Path) -> set[str]:
    text = md_path.read_text(encoding="utf-8")
    slugs: set[str] = set()
    for line in strip_code(text).splitlines():
        m = HEADING_RE.match(line)
        if m:
            slugs.add(github_slug(m.group(2)))
    return slugs


def load_sources():
    sources_path = DOCS / "sources.md"
    text = sources_path.read_text(encoding="utf-8")
    rows = {}
    duplicates = []
    missing_url = []
    for m in SOURCE_ROW_RE.finditer(text):
        sid, rest = m.group(1), m.group(2)
        if sid in rows:
            duplicates.append(sid)
        rows[sid] = rest
        if not URL_RE.search(rest):
            missing_url.append(sid)
    return rows, duplicates, missing_url


def check_required(errors):
    for path in REQUIRED_DOCS:
        if not path.exists():
            errors.append(f"Missing required file: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        if "Last researched:" not in text:
            errors.append(f"Missing 'Last researched:' line: {path.relative_to(ROOT)}")


def check_links(errors):
    heading_cache: dict[Path, set[str]] = {}
    link_count = 0
    for path in sorted(ROOT.glob("docs/*.md")) + [ROOT / "README.md"]:
        text = strip_code(path.read_text(encoding="utf-8"))
        for label, target in INLINE_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            target_path, _, anchor = target.partition("#")
            link_count += 1
            if not target_path:
                dest = path
            else:
                dest = (path.parent / target_path).resolve()
            if not dest.exists():
                errors.append(f"Broken local link in {path.relative_to(ROOT)}: [{label}]({target})")
                continue
            if anchor and dest.suffix == ".md":
                if dest not in heading_cache:
                    heading_cache[dest] = collect_headings(dest)
                if anchor not in heading_cache[dest]:
                    errors.append(f"Broken anchor in {path.relative_to(ROOT)}: [{label}]({target})")
    return link_count


def check_citations(errors, defined: set[str]):
    cited: set[str] = set()
    for path in [ROOT / "README.md"] + sorted(DOCS.glob("*.md")):
        if path.name == "sources.md":
            continue
        for sid in CITATION_RE.findall(path.read_text(encoding="utf-8")):
            cited.add(sid)
            if sid not in defined:
                errors.append(f"Undefined citation {sid} in {path.relative_to(ROOT)}")
    return cited


def check_urls(urls: dict[str, str], timeout: float):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }

    def probe(item):
        sid, url = item
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return sid, url, resp.status, ""
        except urllib.error.HTTPError as exc:
            return sid, url, exc.code, f"HTTP {exc.code}"
        except Exception as exc:  # noqa: BLE001 - report all network failures
            return sid, url, None, type(exc).__name__ + ": " + str(exc)[:120]

    blocked_codes = {401, 403, 429, 451, 503}
    failures = []
    blocked = []
    ok = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        for sid, url, status, info in pool.map(probe, urls.items()):
            if status is not None and 200 <= status < 400:
                ok += 1
            elif status in blocked_codes:
                blocked.append((sid, url, status))
            else:
                failures.append((sid, url, info or status))
    return ok, blocked, failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the Suno v6.1 docs set")
    parser.add_argument(
        "--urls",
        action="store_true",
        help="live-check source URLs (slow; bot-blocked sites are reported as warnings)",
    )
    parser.add_argument("--timeout", type=float, default=10.0, help="per-URL timeout seconds")
    args = parser.parse_args()

    errors: list[str] = []

    check_required(errors)

    sources, duplicates, missing_url = load_sources()
    for sid in duplicates:
        errors.append(f"Duplicate source ID in sources.md: {sid}")
    for sid in missing_url:
        errors.append(f"Source row missing URL: {sid}")

    link_count = check_links(errors)
    cited = check_citations(errors, set(sources))

    print(f"Required files: {len(REQUIRED_DOCS)} checked")
    print(f"Sources: {len(sources)} defined, {len(cited)} distinct citations referenced")
    print(f"Internal links checked: {link_count}")
    unused = sorted(set(sources) - cited, key=lambda s: int(s[1:]))
    if unused:
        print(f"Note: {len(unused)} defined sources not cited inline: {', '.join(unused)}")

    if args.urls:
        urls = {}
        for sid, rest in sources.items():
            m = URL_RE.search(rest)
            if m:
                urls[sid] = m.group(0).rstrip("|) ,;")
        ok, blocked, failures = check_urls(urls, args.timeout)
        print(f"Live URL check: {ok} OK, {len(blocked)} bot-blocked, {len(failures)} failed")
        for sid, url, status in blocked:
            print(f"  WARN bot-blocked {sid} ({status}): {url}")
        for sid, url, info in failures:
            print(f"  FAIL {sid} ({info}): {url}")
        if failures:
            errors.extend(f"URL failed: {sid} {info}" for sid, _, info in failures)

    if errors:
        print("\nERRORS:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("\nAll static checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
