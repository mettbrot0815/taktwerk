#!/usr/bin/env python3
"""Locate or build the one-time tester ranking form.

Usage:
  python ranking_form.py
  python ranking_form.py --json
  python ranking_form.py --out dist/ranking --open
  python ranking_form.py --self-test

The beta zip ships a ready `ranking.html`; a git/CLI install builds one from the
current examples. This script finds the first available form, prints its path
and file URL, and (with --open) opens it in the default browser. It never
uploads, scores or edits anything.

Stdlib only; Python 3.12+. Exit 0 = found/built, 1 = not available, 2 = usage.
"""

from __future__ import annotations

import json
import sys
import tempfile
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREBUILT = ROOT / "ranking.html"
LOCAL = ROOT / "dist" / "ranking" / "rank.html"
BUILDER = ROOT / ".github" / "eval" / "ranking" / "make_pack.py"


def build(out_dir: Path | None) -> Path:
    if not BUILDER.is_file():
        raise FileNotFoundError(f"no ranking builder at {BUILDER}")
    builder_dir = str(BUILDER.parent)
    if builder_dir not in sys.path:
        sys.path.insert(0, builder_dir)
    import make_pack

    target = out_dir or Path(tempfile.mkdtemp(prefix="taktwerk-ranking-"))
    html_path, _ = make_pack.build(make_pack.examples_pack(with_kaliber=False), target)
    return html_path


def locate(out_dir: Path | None) -> tuple[Path, str]:
    if PREBUILT.is_file():
        return PREBUILT, "prebuilt"
    if BUILDER.is_file():
        return build(out_dir), "built"
    if LOCAL.is_file():
        return LOCAL, "dist"
    raise FileNotFoundError(
        "no ranking form found; install the beta package or run .github/eval/ranking/make_pack.py"
    )


def self_test() -> int:
    assert PREBUILT.is_file() or BUILDER.is_file() or LOCAL.is_file(), "no form source"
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
    open_browser = "--open" in argv
    out_dir = None
    args = list(argv)
    while args:
        arg = args.pop(0)
        if arg in ("--json", "--open"):
            continue
        if arg == "--out":
            if not args:
                print("--out needs a path", file=sys.stderr)
                return 2
            out_dir = Path(args.pop(0))
        elif arg.startswith("--out="):
            out_dir = Path(arg.split("=", 1)[1])
        else:
            print(f"unknown option {arg!r}; see --help", file=sys.stderr)
            return 2

    try:
        path, source = locate(out_dir)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    url = path.resolve().as_uri()
    if as_json:
        print(json.dumps({"path": str(path), "url": url, "source": source}, ensure_ascii=False))
    else:
        print(f"form: {path}")
        print(f"url:  {url}")
    if open_browser:
        try:
            webbrowser.open(url)
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
