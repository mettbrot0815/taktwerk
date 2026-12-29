#!/usr/bin/env python3
"""Print a CHANGELOG section for GitHub release notes.

Usage:
  python scripts/release_notes.py <version> [--changelog PATH]
  python scripts/release_notes.py --self-test

Stdlib only; Python 3.12+. Exit 0 = notes printed or self-test passed,
2 = usage/input error. This is a maintainer script (not shipped).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def extract_release_notes(changelog: str, version: str) -> str:
    """Return the trimmed body of the `## <version>` section, or raise ValueError."""
    pattern = re.compile(
        r"^## " + re.escape(version) + r"(?: - [^\n]*)?\n(.*?)(?=^## |\Z)",
        re.M | re.S,
    )
    match = pattern.search(changelog)
    if not match:
        raise ValueError(f"CHANGELOG has no section for {version}")
    body = match.group(1).strip()
    if not body:
        raise ValueError(f"CHANGELOG section for {version} is empty")
    return body


def self_test() -> int:
    sample = (
        "# Changelog\n\n"
        "## Unreleased\n\n- pending\n\n"
        "## 2.0.0 - 2026-01-02\n\n### Added\n\n- thing\n\n"
        "## 1.9.0 - 2026-01-01\n\n- old\n"
    )
    assert extract_release_notes(sample, "2.0.0") == "### Added\n\n- thing"
    assert extract_release_notes(sample, "1.9.0") == "- old"
    for missing in ("3.0.0", "2.0", "2.0.0-rc1"):
        try:
            extract_release_notes(sample, missing)
        except ValueError:
            pass
        else:
            raise AssertionError(f"missing section {missing!r} did not fail")
    try:
        extract_release_notes("## 1.0.0\n\n\n## 0.9.0\n\n- x\n", "1.0.0")
    except ValueError:
        pass
    else:
        raise AssertionError("empty section did not fail")
    print("self-test ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", nargs="?", help="version heading without leading v")
    parser.add_argument("--changelog", type=Path, default=ROOT / "CHANGELOG.md")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.version:
        parser.print_help(sys.stderr)
        return 2
    try:
        notes = extract_release_notes(
            args.changelog.read_text(encoding="utf-8"), args.version.lstrip("v")
        )
    except (OSError, ValueError) as exc:
        print(f"release_notes: {exc}", file=sys.stderr)
        return 2
    print(notes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
