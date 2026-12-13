#!/usr/bin/env python3
"""Check that the rhyme gold set is balanced across the six labels.

Usage:
  python check_rhyme_set.py
  python check_rhyme_set.py --target 33
  python check_rhyme_set.py --json
  python check_rhyme_set.py --self-test

Reads pairs.csv and counts the `stratum` column. It does not use the native
labels; it only checks that the sample has enough pairs in each category before
the labelled session. A short set is a warning, not a failed validation.

Exit 0 = every stratum reaches the target, 1 = one or more are short, 2 = bad
input.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

LABELS = ("perfect", "near", "assonance", "stem", "suffix", "not")
HERE = Path(__file__).resolve().parent


def counts(path: Path) -> Counter:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError(f"{path} has no rows")
    if "stratum" not in rows[0]:
        raise ValueError(f"{path} has no stratum column")
    known = set(LABELS) | {"anchor"}
    counter = Counter()
    for row in rows:
        stratum = (row.get("stratum") or "").strip().lower()
        if stratum not in known:
            raise ValueError(f"{row.get('id')!r} has unknown stratum {stratum!r}")
        counter[stratum] += 1
    return counter


def report(counter: Counter, target: int) -> dict:
    rows = []
    for label in LABELS:
        count = counter.get(label, 0)
        rows.append(
            {"label": label, "count": count, "target": target, "short": max(0, target - count)}
        )
    return {"rows": rows, "anchors": counter.get("anchor", 0), "total": sum(counter.values())}


def self_test() -> int:
    counter = Counter({"perfect": 2, "near": 1, "not": 3, "anchor": 1})
    data = report(counter, target=2)
    assert data["total"] == 7
    assert data["rows"][0]["count"] == 2 and data["rows"][0]["short"] == 0
    assert data["rows"][1]["short"] == 1
    assert data["anchors"] == 1
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, default=HERE / "pairs.csv")
    parser.add_argument("--target", type=int, default=33)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        data = report(counts(args.pairs), args.target)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(data, ensure_ascii=False))
    else:
        suffix = f", plus {data['anchors']} anchors" if data["anchors"] else ""
        print(f"pairs: {data['total']} (target {args.target} per stratum{suffix})")
        for row in data["rows"]:
            state = "ok" if row["short"] == 0 else f"short {row['short']}"
            print(f"  {row['label']:<10} {row['count']:>3}  {state}")
        if data["anchors"]:
            print(f"  anchors    {data['anchors']:>3}")
    return 0 if all(row["short"] == 0 for row in data["rows"]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
