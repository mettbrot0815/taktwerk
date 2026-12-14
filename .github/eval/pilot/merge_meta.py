#!/usr/bin/env python3
"""Merge per-worker pilot metadata into one run-meta.json.

Each worker writes its own `--out` directory, so the metadata is scattered.
This script collects every `run-meta.json` under `--root`, adds any existing
rows from `--existing`, deduplicates by tag, sorts, and writes one file.

Usage:
  python merge_meta.py --root ../../../out/blind-test/par \
      --existing ../../../out/blind-test/samples/run-meta.json \
      --out ../../../out/blind-test/samples/run-meta.json
  python merge_meta.py --self-test
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else [data]


def merge(root: Path, existing: Path | None, out: Path) -> list[dict]:
    rows: dict[str, dict] = {}
    for row in read_rows(existing) if existing else []:
        tag = row.get("tag")
        if tag:
            rows[tag] = row
    for meta_path in sorted(root.glob("*/run-meta.json")):
        for row in read_rows(meta_path):
            tag = row.get("tag")
            if tag:
                rows[tag] = row
    merged = sorted(
        rows.values(),
        key=lambda r: (r.get("case", ""), r.get("arm", ""), r.get("run", 0)),
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(merged, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return merged


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        par = root / "par"
        (par / "W01-A1").mkdir(parents=True)
        (par / "W01-A1" / "run-meta.json").write_text(
            json.dumps([{"tag": "W01-A1", "case": "W01", "arm": "A", "run": 1}]),
            encoding="utf-8",
        )
        (par / "W02-B1").mkdir(parents=True)
        (par / "W02-B1" / "run-meta.json").write_text(
            json.dumps([{"tag": "W02-B1", "case": "W02", "arm": "B", "run": 1}]),
            encoding="utf-8",
        )
        out = root / "samples" / "run-meta.json"
        merged = merge(par, None, out)
        assert [r["tag"] for r in merged] == ["W01-A1", "W02-B1"]
        assert json.loads(out.read_text(encoding="utf-8"))[1]["tag"] == "W02-B1"
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE / "../../../out/blind-test/par")
    parser.add_argument("--existing", type=Path, default=None)
    parser.add_argument(
        "--out",
        type=Path,
        default=HERE / "../../../out/blind-test/samples/run-meta.json",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        merged = merge(args.root, args.existing, args.out)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"merged {len(merged)} rows into {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
