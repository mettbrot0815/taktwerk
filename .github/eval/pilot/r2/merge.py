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


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--par", default="out/blind-test-r2/par")
    ap.add_argument("--out", default="out/blind-test-r2/samples")
    opts = ap.parse_args()
    par, out = Path(opts.par), Path(opts.out)
    out.mkdir(parents=True, exist_ok=True)

    rows, problems = [], []
    for case in CASES:
        for arm in ("A", "B"):
            for n in (1, 2, 3):
                tag = f"{case}-{arm}{n}"
                folder = par / tag
                meta = folder / "run-meta.json"
                if not meta.exists():
                    problems.append(f"{tag}: no run-meta.json")
                    continue
                entries = json.loads(meta.read_text(encoding="utf-8"))
                row = next((r for r in entries if r.get("tag") == tag), None)
                if row is None:
                    problems.append(f"{tag}: tag missing from metadata")
                    continue
                if row.get("exit") != 0:
                    problems.append(f"{tag}: exit {row.get('exit')}")
                    continue
                answer = folder / f"{tag}.md"
                if not answer.exists() or not answer.read_text(encoding="utf-8").strip():
                    problems.append(f"{tag}: empty answer")
                    continue
                for suffix in (".md", ".prompt.txt", ".jsonl"):
                    source = folder / f"{tag}{suffix}"
                    if source.exists():
                        shutil.copyfile(source, out / source.name)
                rows.append(row)

    rows.sort(key=lambda r: (r["case"], r["arm"], r["run"]))
    (out / "run-meta.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )

    for row in rows:
        if (row.get("attempts") or 1) > 1:
            print(f"retry  {row['tag']} attempts={row['attempts']}")
        if row["arm"] == "A" and not row.get("reads"):
            print(f"no read {row['tag']}  tools={row.get('tools')}")
    print(f"{len(rows)}/30 samples in {out}")
    if problems:
        print("\n".join(problems))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
