"""Merge the parallel round-2 sample folders into one samples directory.

Each `par/<tag>` folder holds one tag so a hang can only cost that tag. This
script copies the answer, the exact prompt and the event stream, merges the
metadata rows, and reports attempts above one, missing rows and runs that loaded
no reference file.

Usage:
    python merge.py --par out/blind-test-r2/par --out out/blind-test-r2/samples
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

CASES = ("B01", "B02", "B03", "B04", "B05")


def provenance_problems(row: dict, tag: str) -> list[str]:
    """Metadata must prove the run it claims: arm, skill use, model, slot."""
    problems = []
    case, arm, run_text = tag[:3], tag[4], tag[5:]
    if type(row.get("run")) is not int:
        problems.append(f"{tag}: run must be an integer, got {row.get('run')!r}")
    if row.get("case") != case or row.get("arm") != arm or str(row.get("run")) != run_text:
        problems.append(f"{tag}: metadata slot does not match the folder tag")
    expected_loaded = arm == "A"
    if bool(row.get("skill_loaded")) != expected_loaded:
        problems.append(
            f"{tag}: skill_loaded={row.get('skill_loaded')!r} for arm {arm} "
            f"(expected {expected_loaded})"
        )
    if not row.get("model"):
        problems.append(f"{tag}: no model recorded")
    attempts = row.get("attempts")
    if attempts is not None and (type(attempts) is not int or attempts < 1):
        problems.append(f"{tag}: attempts must be a positive integer, got {attempts!r}")
    return problems


def collect(par: Path, out: Path) -> tuple[list[dict], list[str]]:
    rows, problems = [], []
    models: set[str] = set()
    for case in CASES:
        for arm in ("A", "B"):
            for n in (1, 2, 3):
                tag = f"{case}-{arm}{n}"
                folder = par / tag
                meta = folder / "run-meta.json"
                if not meta.exists():
                    problems.append(f"{tag}: no run-meta.json")
                    continue
                try:
                    entries = json.loads(meta.read_text(encoding="utf-8"))
                except (OSError, ValueError) as exc:
                    problems.append(f"{tag}: unreadable run-meta.json ({exc})")
                    continue
                if not isinstance(entries, list):
                    problems.append(f"{tag}: run-meta.json is not a list")
                    continue
                row = next(
                    (r for r in entries if isinstance(r, dict) and r.get("tag") == tag), None
                )
                if row is None:
                    problems.append(f"{tag}: tag missing from metadata")
                    continue
                if row.get("exit") != 0:
                    problems.append(f"{tag}: exit {row.get('exit')}")
                    continue
                problems.extend(provenance_problems(row, tag))
                if row.get("model"):
                    models.add(str(row["model"]))
                answer = folder / f"{tag}.md"
                if not answer.exists() or not answer.read_text(encoding="utf-8").strip():
                    problems.append(f"{tag}: empty answer")
                    continue
                for suffix in (".prompt.txt", ".jsonl"):
                    if not (folder / f"{tag}{suffix}").exists():
                        problems.append(f"{tag}: missing {tag}{suffix}")
                for suffix in (".md", ".prompt.txt", ".jsonl"):
                    source = folder / f"{tag}{suffix}"
                    if source.exists():
                        shutil.copyfile(source, out / source.name)
                rows.append(row)
    if len(models) > 1:
        problems.append(f"mixed models across samples: {', '.join(sorted(models))}")
    rows.sort(
        key=lambda r: (
            str(r.get("case") or ""),
            str(r.get("arm") or ""),
            r["run"] if type(r.get("run")) is int else 0,
        )
    )
    return rows, problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--par", default="out/blind-test-r2/par")
    ap.add_argument("--out", default="out/blind-test-r2/samples")
    ap.add_argument("--self-test", action="store_true")
    opts = ap.parse_args(argv)
    if opts.self_test:
        return self_test()
    par, out = Path(opts.par), Path(opts.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, problems = collect(par, out)
    (out / "run-meta.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )

    for row in rows:
        attempts = row.get("attempts")
        if type(attempts) is int and attempts > 1:
            print(f"retry  {row.get('tag')} attempts={attempts}")
        if row.get("arm") == "A" and not row.get("reads"):
            print(f"no read {row.get('tag')}  tools={row.get('tools')}")
    print(f"{len(rows)}/30 samples in {out}")
    if problems:
        print("\n".join(problems))
        return 1
    return 0


def self_test() -> int:
    good = {
        "tag": "B01-A1",
        "case": "B01",
        "arm": "A",
        "run": 1,
        "model": "m",
        "skill_loaded": True,
        "exit": 0,
    }
    assert provenance_problems(good, "B01-A1") == []
    contaminated = {**good, "skill_loaded": False}
    assert any("skill_loaded" in p for p in provenance_problems(contaminated, "B01-A1"))
    wrong_slot = {**good, "run": 2}
    assert any("does not match" in p for p in provenance_problems(wrong_slot, "B01-A1"))
    baseline = {**good, "tag": "B01-B1", "arm": "B", "run": 1, "skill_loaded": True}
    assert any("skill_loaded" in p for p in provenance_problems(baseline, "B01-B1"))
    bad_attempts = {**good, "attempts": "2"}
    assert any("attempts" in p for p in provenance_problems(bad_attempts, "B01-A1"))
    assert provenance_problems({**good, "attempts": 2}, "B01-A1") == []
    # A malformed meta row (no case/arm/run) yields named problems, not a
    # KeyError from the final sort.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        par = Path(tmp) / "par"
        out = Path(tmp) / "out"
        folder = par / "B01-A1"
        folder.mkdir(parents=True)
        out.mkdir()
        (folder / "run-meta.json").write_text(
            json.dumps([{"tag": "B01-A1", "exit": 0}]), encoding="utf-8"
        )
        (folder / "B01-A1.md").write_text("# an answer\n", encoding="utf-8")
        rows, problems = collect(par, out)
        assert len(rows) == 1, rows
        assert any("B01-A1" in p for p in problems), problems
        # A non-integer attempts value must not crash main()'s retry report.
        import contextlib
        import io

        good_row = {**good, "attempts": "2"}
        (folder / "run-meta.json").write_text(json.dumps([good_row]), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            rc = main(["--par", str(par), "--out", str(out)])
        assert rc == 1, rc  # problems for the 29 missing tags, but no crash
    print("self-test ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
