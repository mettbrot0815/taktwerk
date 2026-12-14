#!/usr/bin/env python3
"""Build blind scoring packs from pilot samples.

Maintainer tooling for `run_pilot.py`, not part of the skill. Each sample gets a
random four-letter ID; the arm is not recoverable from the pack. The key file
maps IDs back to tags and must not be given to a judge.

A note on blinding. Some runs prepend an agent narration line ("I'll load the
skill first.") or a heading. Those lines are not lyric and one of them names the
method, which would unblind that sample. The filter below therefore drops lines
that match the narration patterns *for every sample alike*; it never edits lyric
text, never drops a line that could be lyric, and the untouched raw answer stays
in `<tag>.md` and `<tag>.jsonl`. State it in the ledger when a sample was hit.

Usage: python make_blind.py --samples ../../../out/pilot
"""

from __future__ import annotations

import argparse
import json
import random
import re
from pathlib import Path

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
# Deliberately narrow. A broad "starts with I'll" rule could eat a lyric line;
# these patterns only match an agent announcing that it is about to load a skill.
NARRATION = re.compile(
    r"^(i'?ll (load|read|open|check) the skill|"
    r"i (will|am going to) (load|read|open|check) the skill|"
    r"loaded the skill|"
    r"(lade|ich lade|als nächstes lade ich) (zuerst |jetzt )?(die |den )?skill)",
    re.IGNORECASE,
)


def strip_narration(text: str) -> tuple[str, int]:
    keep, dropped = [], 0
    for line in text.splitlines():
        if line.strip() and NARRATION.match(line.strip()):
            dropped += 1
            continue
        keep.append(line.rstrip())
    return "\n".join(keep).strip(), dropped


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--samples", default=".", help="directory holding <tag>.md files")
    ap.add_argument("--out", default=None, help="output directory (default: samples)")
    ap.add_argument(
        "--seed",
        type=int,
        required=True,
        help="private seed for the blind assignment; never commit it",
    )
    args = ap.parse_args()
    root = Path(args.samples)
    out = Path(args.out or args.samples)
    out.mkdir(parents=True, exist_ok=True)

    rng = random.Random(args.seed)  # fixed seed: the assignment is reproducible
    packs, key, dropped = {}, {}, {}
    for case in ("W01", "W02", "W03", "W04", "W05"):
        items = []
        for arm in ("A", "B"):
            for n in (1, 2, 3):
                tag = f"{case}-{arm}{n}"
                path = root / f"{tag}.md"
                if not path.exists() or path.stat().st_size < 40:
                    continue
                text, d = strip_narration(path.read_text(encoding="utf-8"))
                if d:
                    dropped[tag] = d
                sid = "".join(rng.choice(ALPHABET) for _ in range(4))
                while sid in key:
                    sid = "".join(rng.choice(ALPHABET) for _ in range(4))
                key[sid] = tag
                items.append((sid, arm, text))
        rng.shuffle(items)
        packs[case] = items

    (out / "key.json").write_text(
        json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )

    for case, items in packs.items():
        for order in ("forward", "reverse"):
            seq = items if order == "forward" else list(reversed(items))
            doc = [
                f"# Blind pack {case} ({order} order, {len(seq)} texts)",
                "",
                "The IDs are anonymous. Do not guess which system wrote what;",
                "score the text in front of you.",
                "",
            ]
            for sid, _arm, text in seq:
                doc += [f"## Text {sid}", "", "```text", text, "```", ""]
            (out / f"blind-{case}-{order}.md").write_text("\n".join(doc), encoding="utf-8")

    print(
        json.dumps(
            {
                "texts": {k: len(v) for k, v in packs.items()},
                "key": len(key),
                "narration_lines_dropped": dropped,
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
