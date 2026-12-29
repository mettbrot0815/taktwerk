#!/usr/bin/env python3
"""Guard against turning anti-slop guidance into a vocabulary ban.

Checks that literal, concrete uses of words from the anti-slop examples do not
trigger slop/abstract warnings, while phrase-level cliches and an abstraction
stack still do. Also checks the documentation keeps the examples-not-a-ban
contract. Stdlib only; Python 3.12+.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
CHECK_SONG = REPO / "skills" / "taktwerk" / "scripts" / "check_song.py"
REFERENCES = REPO / "skills" / "taktwerk" / "references"
OFFENDING = ("possible stock phrase", "possible cliché", "possible cliche", "abstract nouns")
LITERAL_TOPIC_WORDS = ("feuer", "herz", "nacht", "regen", "tränen")


def offending(warnings: list[str]) -> list[str]:
    return [w for w in warnings if any(key in w.lower() for key in OFFENDING)]


def check_literal_result(result: dict) -> list[str]:
    errors: list[str] = []
    if result.get("errors"):
        errors.append(f"checker errors: {result['errors']}")
    bad = offending(result.get("warnings", []))
    if bad:
        errors.append(f"literal use triggered anti-slop/abstract warning: {bad}")
    return errors


def check_positive_result(result: dict, expect: str) -> list[str]:
    warnings = result.get("warnings", [])
    if not any(expect.lower() in w.lower() for w in warnings):
        return [f"expected warning {expect!r}, got {warnings}"]
    return []


def check_docs() -> list[str]:
    errors: list[str] = []
    anti_slop = (REFERENCES / "anti-slop.md").read_text(encoding="utf-8")
    rap = (REFERENCES / "rap.md").read_text(encoding="utf-8")
    if "examples, not a ban" not in anti_slop:
        errors.append("anti-slop.md no longer says examples, not a ban")
    if "None of them is forbidden" not in anti_slop:
        errors.append("anti-slop.md no longer says none of the examples is forbidden")
    if "The subject is not forbidden; the predictable language is." not in rap:
        errors.append("rap.md no longer says the subject is not forbidden")
    return errors


def check_static_guard() -> list[str]:
    sys.path.insert(0, str(CHECK_SONG.parent))
    import check_song  # noqa: PLC0415

    listed = {
        word.casefold() for word in (*check_song.SLOP, *check_song.CLICHE, *check_song.ABSTRACT)
    }
    errors = []
    for word in LITERAL_TOPIC_WORDS:
        if word.casefold() in listed:
            errors.append(f"literal topic word {word!r} was added to checker slop/abstract lists")
    return errors


def run_fixture(path: Path) -> dict:
    proc = subprocess.run(
        [sys.executable, "-B", str(CHECK_SONG), "--lyrics-only", "--json", str(path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode not in (0, 1) or not proc.stdout.strip():
        raise RuntimeError(
            f"check_song failed for {path.name}: rc={proc.returncode} {proc.stderr[:200]}"
        )
    return json.loads(proc.stdout.strip().splitlines()[-1])


def self_test() -> int:
    warnings = ["possible stock phrase: 'x'", "filler: 'ganz'"]
    assert offending(warnings) == ["possible stock phrase: 'x'"]
    assert offending(["only one [Hook]"]) == []
    assert check_literal_result({"errors": [], "warnings": ["only one [Hook]"]}) == []
    assert check_literal_result({"errors": ["bad"], "warnings": []}), "error missed"
    assert check_literal_result({"errors": [], "warnings": ["possible cliché: 'y'"]}), "slop missed"
    assert check_literal_result({"errors": [], "warnings": ["abstract nouns: a, b, c"]}), (
        "abstract missed"
    )
    assert (
        check_positive_result({"warnings": ["possible stock phrase: 'x'"]}, "possible stock phrase")
        == []
    )
    assert check_positive_result({"warnings": ["filler: 'ganz'"]}, "possible stock phrase"), (
        "positive missed"
    )
    assert check_docs() == [], check_docs()
    assert check_static_guard() == [], check_static_guard()
    print("self-test ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    cases = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))
    failures: list[str] = []
    for item in cases["literal"]:
        result = run_fixture(ROOT / item["file"])
        failures.extend(f"{item['file']}: {e}" for e in check_literal_result(result))
    for item in cases["positive"]:
        result = run_fixture(ROOT / item["file"])
        failures.extend(
            f"{item['file']}: {e}" for e in check_positive_result(result, item["expect"])
        )
    failures.extend(check_docs())
    failures.extend(check_static_guard())
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    literals = len(cases["literal"])
    positives = len(cases["positive"])
    print(f"anti-slop guard ok: {literals} literal + {positives} positive controls")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
