#!/usr/bin/env python3
"""Build the native-listener A/B packs from hand-extracted lyrics.

The listener sees lyrics only. The clean text is produced by hand under the
rules in `../BLIND-TEST-PREREG-2026-12.md`: deletions only, stress capitals
normalised, identical rules for both arms. This builder never runs the withdrawn
automatic stripper.

Usage:
  python make_ab_packs.py --clean ../../../out/blind-test/clean \\
      --out ../../../out/blind-test/packs
  python make_ab_packs.py --self-test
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


def read_take(clean: Path, tag: str) -> str | None:
    path = clean / f"{tag}.txt"
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8").strip()
    return text or None


def build(clean: Path, out: Path, seed: int = 20261214, strict: bool = True) -> dict:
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
                "The rhymes and stress marks were removed before you got this file;",
                "judge the lyrics, not the annotation volume.",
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
                    text = read_take(clean, tag)
                    if text is None:
                        missing.append(tag)
                    texts.append((tag, text or "[missing clean lyric]"))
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
        raise ValueError(f"missing clean lyrics: {', '.join(missing)}")

    out.mkdir(parents=True, exist_ok=True)
    for listener, lines in sheets.items():
        (out / f"{listener}.md").write_text("\n".join(lines), encoding="utf-8")
    (out / "key.json").write_text(
        json.dumps({"seed": seed, "listeners": key}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    return {"listeners": len(LISTENERS), "briefs": len(CASES), "missing": missing}


def self_test() -> int:
    expected_lines = {"W01": 16, "W02": 8, "W03": 8, "W04": 4, "W05": 8}
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        clean = root / "clean"
        out = root / "packs"
        clean.mkdir()
        for case, lines in expected_lines.items():
            for arm in ("A", "B"):
                for n in RUNS:
                    text = "\n".join(f"Zeile {i} in {case} {arm}{n}" for i in range(lines))
                    (clean / f"{case}-{arm}{n}.txt").write_text(text, encoding="utf-8")
        result = build(clean, out)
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
    parser.add_argument(
        "--clean",
        type=Path,
        default=HERE / "../../../out/blind-test/clean",
        help="directory of hand-extracted <tag>.txt lyrics",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=HERE / "../../../out/blind-test/packs",
    )
    parser.add_argument("--seed", type=int, default=20261214)
    parser.add_argument("--allow-missing", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        result = build(args.clean, args.out, args.seed, not args.allow_missing)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
