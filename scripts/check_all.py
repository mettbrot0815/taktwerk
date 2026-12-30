#!/usr/bin/env python3
"""Run the checks-job commands and pre-commit locally (maintainer helper).

Usage:
  python scripts/check_all.py
  python scripts/check_all.py --list
  python scripts/check_all.py --self-test

Runs the canonical checks-job commands from .github/workflows/validate.yml plus
`pre-commit run --all-files`, streaming output. Stops at the first failure and
names the failing check and command. Stdlib only; Python 3.12+. Exit 0 = all
passed, 1 = a check failed, 2 = usage/input error.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable
Check = tuple[str, tuple[str, ...]]

CHECKS: tuple[Check, ...] = (
    ("pre-commit", ("pre-commit", "run", "--all-files")),
    (
        "validate skill folder",
        (
            PY,
            "skills/taktwerk/scripts/validate_skill.py",
            "skills/taktwerk",
            "--project",
            "--tokens",
        ),
    ),
    ("validate_skill self-test", (PY, "skills/taktwerk/scripts/validate_skill.py", "--self-test")),
    ("doctor self-test", (PY, "skills/taktwerk/scripts/doctor.py", "--self-test")),
    ("doctor report", (PY, "skills/taktwerk/scripts/doctor.py")),
    ("check_song self-test", (PY, "skills/taktwerk/scripts/check_song.py", "--self-test")),
    ("check_jobs self-test", (PY, "skills/taktwerk/scripts/check_jobs.py", "--self-test")),
    ("check_update self-test", (PY, "skills/taktwerk/scripts/check_update.py", "--self-test")),
    ("ranking_form self-test", (PY, "scripts/ranking_form.py", "--self-test")),
    ("rhyme_lab self-test", (PY, "skills/taktwerk/scripts/rhyme_lab.py", "--self-test")),
    ("flow_check self-test", (PY, "skills/taktwerk/scripts/flow_check.py", "--self-test")),
    (
        "pronunciation_sheet self-test",
        (PY, "skills/taktwerk/scripts/pronunciation_sheet.py", "--self-test"),
    ),
    ("setup_tools self-test", (PY, "skills/taktwerk/scripts/setup_tools.py", "--self-test")),
    (
        "strict jobs example",
        (PY, "skills/taktwerk/scripts/check_jobs.py", "--strict", "examples/jobs-example.json"),
    ),
    (
        "example lyrics",
        (
            PY,
            "skills/taktwerk/scripts/check_song.py",
            "examples/example-de.txt",
            "examples/example-en.txt",
            "examples/example-de-pop.txt",
        ),
    ),
    (
        "rap example",
        (
            PY,
            "skills/taktwerk/scripts/check_song.py",
            "--verse-only",
            "examples/example-de-rap-16.txt",
        ),
    ),
    ("rap examples self-test", (PY, "scripts/check_rap_examples.py", "--self-test")),
    ("rap examples", (PY, "scripts/check_rap_examples.py")),
    ("package self-test", (PY, "scripts/package.py", "--self-test")),
    ("release_notes self-test", (PY, "scripts/release_notes.py", "--self-test")),
    ("release_prep self-test", (PY, "scripts/release_prep.py", "--self-test")),
    ("release_prep check", (PY, "scripts/release_prep.py", "--check")),
    ("release_evidence self-test", (PY, "scripts/release_evidence.py", "--self-test")),
    (
        "brief-compliance self-test",
        (PY, ".github/eval/brief-compliance/check_samples.py", "--self-test"),
    ),
    ("brief-compliance", (PY, ".github/eval/brief-compliance/check_samples.py")),
    (
        "anti-slop guard self-test",
        (PY, ".github/eval/anti-slop-guard/check_anti_slop_guard.py", "--self-test"),
    ),
    ("anti-slop guard", (PY, ".github/eval/anti-slop-guard/check_anti_slop_guard.py")),
    ("eval ranking self-tests", (PY, ".github/eval/ranking/make_pack.py", "--self-test")),
    ("eval ranking self-tests 2", (PY, ".github/eval/ranking/make_pairs_pack.py", "--self-test")),
    ("eval ranking self-tests 3", (PY, ".github/eval/ranking/score_rankings.py", "--self-test")),
    (
        "rhyme-gold self-test",
        (PY, ".github/eval/human/rhyme-gold/check_rhyme_set.py", "--self-test"),
    ),
    (
        "rhyme-gold score self-test",
        (PY, ".github/eval/human/rhyme-gold/score_rhyme_gold.py", "--self-test"),
    ),
    (
        "rhyme-gold tool self-test",
        (PY, ".github/eval/human/rhyme-gold/score_rhyme_tool.py", "--self-test"),
    ),
    ("session page self-test", (PY, ".github/eval/human/make_session_page.py", "--self-test")),
    ("session page check", (PY, ".github/eval/human/make_session_page.py", "--check")),
    ("session page smoke", ("node", ".github/eval/human/smoke_session_page.mjs")),
    ("native review self-test", (PY, ".github/eval/human/make_native_review.py", "--self-test")),
    ("native review check", (PY, ".github/eval/human/make_native_review.py", "--check")),
    ("research docs check", (PY, "archive/suno-v6-1-research/scripts/check_docs.py")),
    (
        "take-check alignment",
        (PY, "skills/taktwerk/tools/audio/take_check.py", "--self-test-align"),
    ),
)


def run_checks(checks=CHECKS, runner=subprocess.run) -> int:
    """Run checks in order; stop and name the first failing command."""
    total = len(checks)
    for index, (name, command) in enumerate(checks, 1):
        print(f"[{index}/{total}] {name}", flush=True)
        result = runner(list(command), cwd=ROOT)
        if result.returncode != 0:
            joined = " ".join(command)
            print(f"FAILED: {name} (exit {result.returncode})\n  command: {joined}", flush=True)
            return 1
    print(f"all {total} checks passed", flush=True)
    return 0


def self_test() -> int:
    assert CHECKS and CHECKS[0] == ("pre-commit", ("pre-commit", "run", "--all-files"))
    assert all(
        isinstance(n, str)
        and n
        and isinstance(c, tuple)
        and c
        and all(isinstance(x, str) for x in c)
        for n, c in CHECKS
    )
    assert all(c[0] == "node" or c[0] == "pre-commit" or c[0] == PY for _, c in CHECKS)
    calls = []

    class Result:
        def __init__(self, returncode):
            self.returncode = returncode

    def fake_runner(command, cwd=None):
        calls.append((command, cwd))
        return Result(1 if len(calls) == 2 else 0)

    checks = (("one", ("a",)), ("two", ("b",)), ("three", ("c",)))
    assert run_checks(checks, runner=fake_runner) == 1
    assert [c[0] for c in calls] == [["a"], ["b"]]
    assert all(c[1] == ROOT for c in calls)
    calls.clear()
    assert run_checks(checks, runner=lambda command, cwd=None: Result(0)) == 0
    assert len(calls) == 0
    assert (
        run_checks(checks, runner=lambda command, cwd=None: (calls.append(command), Result(0))[1])
        == 0
    )
    assert len(calls) == 3
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    if any(a in ("--help", "-h") for a in argv):
        print(__doc__.strip())
        return 0
    if argv == ["--self-test"]:
        return self_test()
    if argv == ["--list"]:
        for index, (name, command) in enumerate(CHECKS, 1):
            joined = " ".join(command)
            print(f"{index:>2}. {name}: {joined}")
        return 0
    if argv:
        print("usage: check_all.py [--list | --self-test | --help]", file=sys.stderr)
        return 2
    return run_checks()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
