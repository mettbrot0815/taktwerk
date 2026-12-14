#!/usr/bin/env python3
"""Score `rhyme_lab` against the rhyme gold set.

Usage:
  python score_rhyme_tool.py
  python score_rhyme_tool.py --g2p gruut
  python score_rhyme_tool.py --pairs pairs.csv --adjudication adjudication.csv
  python score_rhyme_tool.py --self-test

Ground truth is the adjudicated label when `adjudication.csv` has one; otherwise
it falls back to the `stratum` column in `pairs.csv`. The stratum is the pair
author's expected category, not a native label. A run without adjudication is
reported as agreement with the expected category, not accuracy.

The tool is a candidate finder, not a verdict. It does not detect assonance, so
that label usually appears as `near`. Report raw counts, not per-category
precision and recall: some categories have only two pairs.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

import rhyme_lab  # noqa: E402

LABELS = ("perfect", "near", "assonance", "stem", "suffix", "not")


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_labels(path: Path | None) -> dict[str, str]:
    if path is None or not path.exists():
        return {}
    out = {}
    for row in read_csv(path):
        pair_id = (row.get("id") or "").strip()
        label = (row.get("label") or "").strip().lower()
        if pair_id and label in LABELS:
            out[pair_id] = label
    return out


def predict(pair_a: str, pair_b: str, backend=None) -> str:
    """Map the current tool output to one of the six human labels.

    `echo` is a spelling heuristic and is used before the phonetic comparison.
    Stem and suffix are therefore supported only while that heuristic remains
    in the scorer; the IPA path alone cannot predict them.
    """
    kind = rhyme_lab.echo(pair_a, pair_b)
    if kind in ("stem", "suffix"):
        return kind
    if kind == "element":
        return "near"
    if backend is None:
        left = rhyme_lab.orthographic(pair_a)
        right = rhyme_lab.orthographic(pair_b)
    else:
        left = rhyme_lab.ipa_signature(pair_a, backend)
        right = rhyme_lab.ipa_signature(pair_b, backend)
    if not left or not right:
        return "unknown"
    result = rhyme_lab.compare(left, right)
    return {
        "exact": "perfect",
        "near": "near",
        "quantity": "not",
        None: "not",
        "uncertain": "unknown",
    }.get(result, "unknown")


def score(rows: list[dict], truth: dict[str, str], backend=None) -> dict:
    predictions = []
    errors = []
    for row in rows:
        pair_id = row["id"]
        want = truth.get(pair_id) or (row.get("stratum") or "").strip().lower()
        if want not in LABELS:
            continue
        got = predict(row["pair_a"], row["pair_b"], backend)
        predictions.append((want, got))
        if want != got:
            errors.append(
                {
                    "id": pair_id,
                    "pair_a": row["pair_a"],
                    "pair_b": row["pair_b"],
                    "truth": want,
                    "predicted": got,
                }
            )
    total = len(predictions)
    correct = sum(1 for want, got in predictions if want == got)
    return {
        "total": total,
        "correct": correct,
        "agreement": correct / total if total else None,
        "confusion": Counter(predictions),
        "errors": errors,
    }


def fmt(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.0%}"


def report(data: dict, source: str, predictor: str, truth_kind: str) -> None:
    metric = "Agreement with expected category" if truth_kind == "expected" else "Accuracy"
    row_name = "expected" if truth_kind == "expected" else "truth"
    print(f"Ground truth: {source}")
    print(f"Predictor: {predictor}")
    print(f"Pairs scored: {data['total']}")
    print(f"{metric}: {data['correct']}/{data['total']} ({fmt(data['agreement'])})")
    print()
    print("Raw counts (rows expected, columns predicted):")
    columns = LABELS + ("unknown",)
    header = f"{row_name} \\ pred".ljust(12) + "".join(label.rjust(11) for label in columns)
    print(header)
    for want in LABELS:
        cells = "".join(str(data["confusion"][(want, got)]).rjust(11) for got in columns)
        print(want.ljust(12) + cells)
    print()
    print("Per-category precision/recall is not reported: some categories have")
    print("only two pairs, so those numbers would be noise.")
    print()
    if data["errors"]:
        print("Errors:")
        for row in data["errors"]:
            print(
                f"  {row['id']}  {row['pair_a']} / {row['pair_b']}  "
                f"{row_name}={row['truth']}  predicted={row['predicted']}"
            )
    else:
        print("No errors.")
    print()
    print("This is a tool check, not native review. The ear decides.")


def self_test() -> int:
    assert predict("Berechnung", "Verrechnung") == "stem"
    assert predict("argumentieren", "dokumentieren") == "suffix"
    assert predict("Minusstunden", "Überstunden") == "near"
    assert predict("Haus", "Maus") == "perfect"
    assert predict("Tag", "Takt") == "unknown"
    assert predict("Kopf", "Gott") == "near"

    def fake(word: str) -> str:
        return {
            "Haus": "haʊs",
            "Maus": "maʊs",
            "Tag": "taːk",
            "Takt": "takt",
        }[word]

    assert predict("Haus", "Maus", fake) == "perfect"
    assert predict("Tag", "Takt", fake) == "not"

    data = score(
        [
            {"id": "p1", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"},
            {"id": "p2", "pair_a": "Tag", "pair_b": "Takt", "stratum": "not"},
        ],
        {},
    )
    assert data["total"] == 2
    assert data["correct"] == 1
    assert data["agreement"] == 0.5
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, default=HERE / "pairs.csv")
    parser.add_argument("--adjudication", type=Path, default=HERE / "adjudication.csv")
    parser.add_argument(
        "--g2p",
        choices=("gruut", "phonemizer", "epitran"),
        help="IPA backend; default is the orthographic fallback",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    backend = None
    predictor = "orthographic fallback (no G2P)"
    if args.g2p:
        try:
            backend = rhyme_lab.backend(args.g2p)
        except SystemExit as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        predictor = f"{args.g2p} IPA"

    try:
        rows = read_csv(args.pairs)
        adjudicated = load_labels(args.adjudication)
        data = score(rows, adjudicated, backend)
    except (OSError, KeyError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if adjudicated:
        report(data, "adjudication.csv (native labels)", predictor, "adjudicated")
    else:
        report(
            data,
            "stratum column (pair author's expected category, NOT native labels)",
            predictor,
            "expected",
        )
        print()
        print("Add native labels to adjudication.csv before citing this as validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
