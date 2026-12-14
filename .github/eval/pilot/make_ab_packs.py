#!/usr/bin/env python3
"""Build the native-listener A/B packs for the pre-registered blind test.

Each listener gets five briefs. For each brief, two sets of three takes are shown
as Set A and Set B. The listener makes one choice per brief. The arm assignment
is randomised per listener and brief, balanced across the 15 judgments, and kept
only in `key.json`.

Usage:
  python make_ab_packs.py --samples ../../../out/blind-test/samples \\
      --out ../../../out/blind-test/packs
  python make_ab_packs.py --self-test

This is maintainer tooling, not part of the skill. It never writes the arm label
into a listener sheet.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from make_blind import strip_narration  # noqa: E402
from run_pilot import CASES  # noqa: E402

LISTENERS = ("T01", "T02", "T03")
RUNS = (1, 2, 3)
CASE_LABELS = {
    "W01": "Storytelling, 16 Bars",
    "W02": "Technischer Boom-Bap, 8 Bars",
    "W03": "Battle, 8 Bars",
    "W04": "Trap-Hook, 4 Zeilen",
    "W05": "Porträt nach der Spätschicht, 8 Bars",
}


def read_take(samples: Path, tag: str) -> str | None:
    path = samples / f"{tag}.md"
    if not path.exists() or path.stat().st_size < 100:
        return None
    text, _ = strip_narration(path.read_text(encoding="utf-8"))
    return text


def build(samples: Path, out: Path, seed: int = 20261214, strict: bool = True) -> dict:
    rng = random.Random(seed)
    key: dict[str, dict] = {}
    sheets: dict[str, list[str]] = {listener: [] for listener in LISTENERS}
    missing: list[str] = []

    for listener_index, listener in enumerate(LISTENERS):
        key[listener] = {}
        sheets[listener].extend(
            [
                f"# {listener} — Blind A/B",
                "",
                "Read only this file. Five briefs follow. For each brief, two",
                "writers answered with three takes each, shown as Set A and Set B.",
                "Choose the set you would rather have written: A or B.",
                "Do not guess who wrote what. Page-only reading is allowed; note it",
                "in the comment if it matters.",
                "",
            ]
        )
        for case_index, case in enumerate(CASES):
            # Balanced schedule: 8 skill-first and 7 baseline-first across 15.
            skill_first = (listener_index + case_index) % 2 == 0
            set_a_arm = "A" if skill_first else "B"
            set_b_arm = "B" if skill_first else "A"
            set_tags = {}
            set_texts = {}
            for set_name, arm in (("A", set_a_arm), ("B", set_b_arm)):
                tags = [f"{case}-{arm}{n}" for n in RUNS]
                texts = []
                for tag in tags:
                    text = read_take(samples, tag)
                    if text is None:
                        missing.append(tag)
                    texts.append((tag, text or "[missing sample]"))
                rng.shuffle(texts)
                set_tags[set_name] = [tag for tag, _ in texts]
                set_texts[set_name] = [text for _, text in texts]
            key[listener][case] = {
                "set_a_arm": set_a_arm,
                "set_b_arm": set_b_arm,
                "set_a_tags": set_tags["A"],
                "set_b_tags": set_tags["B"],
            }
            sheets[listener].extend(
                [
                    f"## {case} — {CASE_LABELS[case]}",
                    "",
                    f"**Brief:** {CASES[case]}",
                    "",
                ]
            )
            for set_name in ("A", "B"):
                sheets[listener].append(f"### Set {set_name}")
                sheets[listener].append("")
                for take_number, text in enumerate(set_texts[set_name], 1):
                    sheets[listener].extend(
                        [
                            f"#### Take {take_number}",
                            "",
                            "```text",
                            text,
                            "```",
                            "",
                        ]
                    )
            sheets[listener].extend(
                [
                    f"**{case} choice (A or B):** ____",
                    "",
                    "Comment on the weakest line, optional:",
                    "",
                    "---",
                    "",
                ]
            )

    if missing and strict:
        raise ValueError(f"missing or too-short samples: {', '.join(missing)}")

    out.mkdir(parents=True, exist_ok=True)
    for listener, lines in sheets.items():
        (out / f"{listener}.md").write_text("\n".join(lines), encoding="utf-8")
    (out / "key.json").write_text(
        json.dumps({"seed": seed, "listeners": key}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    return {"listeners": len(LISTENERS), "briefs": len(CASES), "missing": missing}


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        samples = root / "samples"
        out = root / "packs"
        samples.mkdir()
        for case in CASES:
            for arm in ("A", "B"):
                for n in RUNS:
                    (samples / f"{case}-{arm}{n}.md").write_text(
                        f"{case} {arm}{n}\nline two\nline three\n" * 4,
                        encoding="utf-8",
                    )
        result = build(samples, out)
        assert result["listeners"] == 3
        assert result["briefs"] == 5
        assert not result["missing"]
        key = json.loads((out / "key.json").read_text(encoding="utf-8"))
        assert set(key["listeners"]) == set(LISTENERS)
        for listener in LISTENERS:
            assert len(key["listeners"][listener]) == 5
            sheet = (out / f"{listener}.md").read_text(encoding="utf-8")
            assert "Taktwerk" not in sheet
            assert "baseline" not in sheet.lower()
            assert sheet.count("### Set A") == 5
            assert sheet.count("### Set B") == 5
            for case in CASES:
                entry = key["listeners"][listener][case]
                assert len(entry["set_a_tags"]) == 3
                assert len(entry["set_b_tags"]) == 3
                assert entry["set_a_tags"] != entry["set_b_tags"]
        first_skill = sum(
            1
            for listener in LISTENERS
            for case in CASES
            if key["listeners"][listener][case]["set_a_arm"] == "A"
        )
        assert first_skill in (7, 8)
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=Path, default=HERE / "../../../out/blind-test/samples")
    parser.add_argument("--out", type=Path, default=HERE / "../../../out/blind-test/packs")
    parser.add_argument("--seed", type=int, default=20261214)
    parser.add_argument("--allow-missing", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        result = build(args.samples, args.out, args.seed, not args.allow_missing)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
