#!/usr/bin/env python3
"""Score `rhyme_lab` against the rhyme gold set.

Usage:
  python score_rhyme_tool.py
  python score_rhyme_tool.py --pairs pairs.csv --adjudication adjudication.csv
  python score_rhyme_tool.py --self-test

Ground truth is the adjudicated label when `adjudication.csv` has one; otherwise
it falls back to the `stratum` column in `pairs.csv`. The stratum is the sampling
key, not a native label. A run without adjudication is a calibration check, not
validation.

The tool is a candidate finder, not a verdict. It does not detect assonance, so
that label usually appears as `near`. Report the confusion matrix, not a single
accuracy number.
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


def predict(pair_a: str, pair_b: str) -> str:
    """Map the current tool output to one of the six human labels."""
    kind = rhyme_lab.echo(pair_a, pair_b)
    if kind in ("stem", "suffix"):
        return kind
    if kind == "element":
        return "near"
    left = rhyme_lab.orthographic(pair_a)
    right = rhyme_lab.orthographic(pair_b)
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


def score(rows: list[dict], truth: dict[str, str]) -> dict:
    predictions = []
    errors = []
    for row in rows:
        pair_id = row["id"]
        want = truth.get(pair_id) or (row.get("stratum") or "").strip().lower()
        if want not in LABELS:
            continue
        got = predict(row["pair_a"], row["pair_b"])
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
    confusion = Counter(predictions)
    per_label = {}
    columns = LABELS + ("unknown",)
    for label in LABELS:
        tp = confusion[(label, label)]
        true_total = sum(confusion[(label, other)] for other in columns)
        pred_total = sum(confusion[(other, label)] for other in LABELS)
        fp = pred_total - tp
        fn = true_total - tp
        precision = tp / pred_total if pred_total else None
        recall = tp / true_total if true_total else None
        per_label[label] = {
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "precision": precision,
            "recall": recall,
        }
    return {
        "total": total,
        "correct": correct,
        "accuracy": correct / total if total else None,
        "confusion": confusion,
        "per_label": per_label,
        "errors": errors,
    }


def fmt(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.0%}"


def report(data: dict, source: str) -> None:
    print(f"Ground truth: {source}")
    print("Predictor: orthographic fallback (no G2P)")
    print(f"Pairs scored: {data['total']}")
    print(f"Accuracy: {data['correct']}/{data['total']} ({fmt(data['accuracy'])})")
    print()
    print("Confusion matrix (rows truth, columns prediction):")
    columns = LABELS + ("unknown",)
    header = "truth \\ pred".ljust(12) + "".join(label.rjust(11) for label in columns)
    print(header)
    for want in LABELS:
        cells = "".join(str(data["confusion"][(want, got)]).rjust(11) for got in columns)
        print(want.ljust(12) + cells)
    print()
    print("Per label:")
    for label, row in data["per_label"].items():
        print(
            f"  {label:<10} precision {fmt(row['precision']):>4}  "
            f"recall {fmt(row['recall']):>4}  "
            f"tp {row['tp']:>2}  fp {row['fp']:>2}  fn {row['fn']:>2}"
        )
    print()
    if data["errors"]:
        print("Errors:")
        for row in data["errors"]:
            print(
                f"  {row['id']}  {row['pair_a']} / {row['pair_b']}  "
                f"truth={row['truth']}  predicted={row['predicted']}"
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
    data = score(
        [
            {"id": "p1", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"},
            {"id": "p2", "pair_a": "Tag", "pair_b": "Takt", "stratum": "not"},
        ],
        {},
    )
    assert data["total"] == 2
    assert data["correct"] == 1
    assert data["accuracy"] == 0.5
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, default=HERE / "pairs.csv")
    parser.add_argument("--adjudication", type=Path, default=HERE / "adjudication.csv")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        rows = read_csv(args.pairs)
        adjudicated = load_labels(args.adjudication)
        data = score(rows, adjudicated)
    except (OSError, KeyError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if adjudicated:
        report(data, "adjudication.csv (native labels)")
    else:
        report(data, "stratum column (sampling key, NOT native labels)")
        print()
        print("Add native labels to adjudication.csv before citing this as validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
