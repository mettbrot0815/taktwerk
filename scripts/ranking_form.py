#!/usr/bin/env python3
"""Locate or build the tester ranking form (git-checkout tooling).

Usage:
  python ranking_form.py
  python ranking_form.py --json
  python ranking_form.py --out dist/ranking --open
  python ranking_form.py --self-test

This script is not shipped in the release package, and the zip ships no prebuilt
form. In a git checkout it builds the form from the current examples (or
into --out when given). A previously built dist/ranking/rank.html is only a
fallback when building fails. It never uploads, scores or edits anything.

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

    # Without --out the form lands in a fresh temp directory that the caller
    # owns (open it, then it can be deleted); with --out it lands there.
    target = out_dir or Path(tempfile.mkdtemp(prefix="taktwerk-ranking-"))
    html_path, _ = make_pack.build(make_pack.examples_pack(with_kaliber=False), target)
    return html_path


def locate(out_dir: Path | None) -> tuple[Path, str]:
    if out_dir is not None:
        return build(out_dir), "built"
    if PREBUILT.is_file():
        return PREBUILT, "prebuilt"
    build_error: Exception | None = None
    if BUILDER.is_file():
        try:
            return build(None), "built"
        except (OSError, ValueError) as exc:
            build_error = exc
    if LOCAL.is_file():
        return LOCAL, "dist"
    detail = f" (build failed: {build_error})" if build_error else ""
    raise FileNotFoundError(
        f"no ranking form found; run .github/eval/ranking/make_pack.py in a git checkout{detail}"
    )


def self_test() -> int:
    # Precedence: --out always builds; prebuilt beats building; a failing
    # build falls back to a previously built dist form.
    import tempfile as _tempfile

    original = (PREBUILT, BUILDER, LOCAL)
    original_build = globals()["build"]
    try:
        with _tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            prebuilt = root / "ranking.html"
            builder = root / "make_pack.py"
            local = root / "dist-rank.html"
            for path in (prebuilt, builder, local):
                path.write_text("x", encoding="utf-8")
            globals()["PREBUILT"], globals()["BUILDER"], globals()["LOCAL"] = (
                prebuilt,
                builder,
                local,
            )
            built_into: list[Path | None] = []

            def fake_build(out_dir):
                built_into.append(out_dir)
                return root / "built.html"

            globals()["build"] = fake_build
            path, source = locate(root / "chosen")
            assert source == "built" and built_into == [root / "chosen"], (path, source)
            path, source = locate(None)
            assert source == "prebuilt" and path == prebuilt, (path, source)

            def failing_build(out_dir):
                raise ValueError("boom")

            globals()["build"] = failing_build
            globals()["PREBUILT"] = root / "missing.html"
            path, source = locate(None)
            assert source == "dist" and path == local, (path, source)
    finally:
        globals()["PREBUILT"], globals()["BUILDER"], globals()["LOCAL"] = original
        globals()["build"] = original_build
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
