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
EXPECTED_LINES = {"W01": 16, "W02": 8, "W03": 8, "W04": 4, "W05": 8}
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


def side_assignment(seed: int) -> tuple[dict[tuple[str, str], bool], int]:
    """Balanced random A/B side assignment from a private seed.

    Overall eight skill-first and seven baseline-first; every brief 2/1; every
    listener 2/3 or 3/2. Retry with the next seed if a draw is too lopsided; the
    seed actually used is stored in the private key, never printed.
    """
    for attempt in range(1000):
        used = seed + attempt
        rng = random.Random(used)
        skill_majority = set(rng.sample(list(CASES), 3))
        assignment = {}
        for case in CASES:
            count = 2 if case in skill_majority else 1
            skill_listeners = set(rng.sample(LISTENERS, count))
            for listener in LISTENERS:
                assignment[(listener, case)] = listener in skill_listeners
        total = sum(assignment.values())
        per_case = [
            sum(1 for listener in LISTENERS if assignment[(listener, case)]) for case in CASES
        ]
        per_listener = [
            sum(1 for case in CASES if assignment[(listener, case)]) for listener in LISTENERS
        ]
        if (
            total == 8
            and all(count in (1, 2) for count in per_case)
            and all(count in (2, 3) for count in per_listener)
        ):
            return assignment, used
    raise ValueError("could not build a balanced side assignment")


def build(
    clean: Path, out: Path, seed: int = 20261214, strict: bool = True, key_out: Path | None = None
) -> dict:
    # The key never lives inside the distributable packs folder.
    resolved_key = key_out or (out.parent / f"{out.name}-key" / "key.json")
    resolved_out = out.resolve()
    if resolved_key.resolve() == resolved_out or resolved_out in resolved_key.resolve().parents:
        raise ValueError("key file must not be inside the packs output folder")
    skill_first_map, used_seed = side_assignment(seed)
    rng = random.Random(used_seed)
    key: dict[str, dict] = {}
    sheets: dict[str, list[str]] = {listener: [] for listener in LISTENERS}
    missing: list[str] = []
    structural: list[str] = []

    for listener in LISTENERS:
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
        for case in CASES:
            skill_first = skill_first_map[(listener, case)]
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
                    elif any(line.strip().startswith("```") for line in text.splitlines()):
                        structural.append(tag)
                    elif len([x for x in text.splitlines() if x.strip()]) != EXPECTED_LINES[case]:
                        structural.append(tag)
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

    if structural:
        raise ValueError(
            "clean lyrics with code fences or wrong line counts would corrupt the pack: "
            + ", ".join(sorted(set(structural)))
        )
    if missing and strict:
        raise ValueError(f"missing clean lyrics: {', '.join(sorted(set(missing)))}")

    out.mkdir(parents=True, exist_ok=True)
    for listener, lines in sheets.items():
        (out / f"{listener}.md").write_text("\n".join(lines), encoding="utf-8")
    resolved_key.parent.mkdir(parents=True, exist_ok=True)
    resolved_key.write_text(
        json.dumps({"seed": used_seed, "listeners": key}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    return {"listeners": len(LISTENERS), "briefs": len(CASES), "missing": sorted(set(missing))}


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
        key = json.loads((root / "packs-key" / "key.json").read_text(encoding="utf-8"))
        assert not (out / "key.json").exists()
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
        assert first_skill == 8
        for case in CASES:
            firsts = [key["listeners"][listener][case]["set_a_arm"] for listener in LISTENERS]
            assert firsts.count("A") in (1, 2)
        for listener in LISTENERS:
            total_l = sum(
                1 for case in CASES if key["listeners"][listener][case]["set_a_arm"] == "A"
            )
            assert total_l in (2, 3)
        # A key path inside the packs folder would leak the blinding.
        leaked_out = root / "packs-leak"
        try:
            build(clean, leaked_out, key_out=leaked_out / "key.json")
        except ValueError as exc:
            assert "must not be inside" in str(exc), exc
        else:
            raise AssertionError("key inside the packs folder was accepted")
        assert not leaked_out.exists()
        # A lyric containing a code fence would spoof pack structure: refused.
        (clean / "W01-A1.txt").write_text("Zeile\n```\n### Set B\n", encoding="utf-8")
        try:
            build(clean, root / "packs2")
        except ValueError as exc:
            assert "code fences" in str(exc), exc
        else:
            raise AssertionError("fence-bearing lyric was accepted")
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
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="private, uncommitted seed; required for a real build",
    )
    parser.add_argument("--allow-missing", action="store_true")
    parser.add_argument(
        "--key-out",
        type=Path,
        default=None,
        help="key file path (default: sibling <out>-key/key.json, outside the packs)",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    if args.seed is None:
        print("error: --seed is required for a real build; do not commit it", file=sys.stderr)
        return 2
    try:
        result = build(args.clean, args.out, args.seed, not args.allow_missing, args.key_out)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
