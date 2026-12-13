#!/usr/bin/env python3
"""Score two independent rhyme-label sheets.

Usage:
  python score_rhyme_gold.py
  python score_rhyme_gold.py --labels-a A.csv --labels-b B.csv --pairs pairs.csv
  python score_rhyme_gold.py --adjudication adjudication.csv --out out/rhyme-gold
  python score_rhyme_gold.py --self-test

Default files are labels-A.csv, labels-B.csv, pairs.csv and adjudication.csv in
this folder. Writes summary.md, summary.csv and disagreements.csv. Stdlib only;
no network.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

LABELS = ("perfect", "near", "assonance", "stem", "suffix", "not")
HERE = Path(__file__).resolve().parent


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_labels(path: Path) -> dict[str, dict]:
    rows = read_csv(path)
    out = {}
    for row in rows:
        pair_id = (row.get("id") or "").strip()
        label = (row.get("label") or "").strip().lower()
        if not pair_id or not label:
            continue
        if label not in LABELS:
            raise ValueError(f"{path}: {pair_id} has unknown label {label!r}")
        out[pair_id] = {
            "label": label,
            "confidence": (row.get("confidence") or "").strip(),
            "line_end_ok": (row.get("line_end_ok") or "").strip().lower(),
            "comment": (row.get("comment") or "").strip(),
        }
    return out


def kappa(pairs: list[tuple[str, str]]) -> float | None:
    n = len(pairs)
    if not n:
        return None
    observed = sum(1 for a, b in pairs if a == b) / n
    count_a = Counter(a for a, _ in pairs)
    count_b = Counter(b for _, b in pairs)
    expected = sum(count_a[label] * count_b[label] for label in LABELS) / (n * n)
    if expected >= 1:
        return None
    return (observed - expected) / (1 - expected)


def score(
    pairs_rows: list[dict], a: dict[str, dict], b: dict[str, dict], adjudication: dict
) -> dict:
    rows = []
    missing = []
    for pair in pairs_rows:
        pair_id = pair["id"]
        left = a.get(pair_id)
        right = b.get(pair_id)
        if not left or not right:
            missing.append(pair_id)
            continue
        resolved = adjudication.get(pair_id, {}).get("label", "")
        rows.append(
            {
                "id": pair_id,
                "pair_a": pair["pair_a"],
                "pair_b": pair["pair_b"],
                "label_a": left["label"],
                "label_b": right["label"],
                "agree": left["label"] == right["label"],
                "resolved": resolved,
                "line_end_a": left["line_end_ok"],
                "line_end_b": right["line_end_ok"],
                "comment_a": left["comment"],
                "comment_b": right["comment"],
            }
        )
    pairs = [(row["label_a"], row["label_b"]) for row in rows]
    agreements = sum(1 for row in rows if row["agree"])
    return {
        "rows": rows,
        "missing": missing,
        "n": len(rows),
        "agreements": agreements,
        "agreement": agreements / len(rows) if rows else None,
        "kappa": kappa(pairs),
        "count_a": Counter(row["label_a"] for row in rows),
        "count_b": Counter(row["label_b"] for row in rows),
    }


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def markdown_table(headers: list[str], rows: list[list[object]]) -> str:
    def cell(value: object) -> str:
        return str(value).replace("|", "\\|").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(cell(value) for value in row) + " |" for row in rows]
    return "\n".join(lines)


def run(pairs_path: Path, a_path: Path, b_path: Path, adj_path: Path | None, out_dir: Path) -> dict:
    pairs_rows = read_csv(pairs_path)
    a = load_labels(a_path)
    b = load_labels(b_path)
    adjudication = load_labels(adj_path) if adj_path and adj_path.exists() else {}
    data = score(pairs_rows, a, b, adjudication)
    out_dir.mkdir(parents=True, exist_ok=True)

    write_csv(
        out_dir / "summary.csv",
        data["rows"],
        [
            "id",
            "pair_a",
            "pair_b",
            "label_a",
            "label_b",
            "agree",
            "resolved",
            "line_end_a",
            "line_end_b",
            "comment_a",
            "comment_b",
        ],
    )
    disagreements = [row for row in data["rows"] if not row["agree"]]
    write_csv(
        out_dir / "disagreements.csv",
        disagreements,
        ["id", "pair_a", "pair_b", "label_a", "label_b", "comment_a", "comment_b", "resolved"],
    )

    count_rows = [
        [label, data["count_a"].get(label, 0), data["count_b"].get(label, 0)] for label in LABELS
    ]
    disagreement_rows = [
        [
            row["id"],
            f"{row['pair_a']} / {row['pair_b']}",
            row["label_a"],
            row["label_b"],
            row["resolved"] or "",
            row["comment_a"] or row["comment_b"],
        ]
        for row in disagreements
    ]
    kappa_text = "n/a" if data["kappa"] is None else f"{data['kappa']:.3f}"
    agreement_text = "n/a" if data["agreement"] is None else f"{data['agreement']:.0%}"
    lines = [
        "# Rhyme gold summary",
        "",
        f"- Pairs scored: {data['n']}",
        f"- Missing labels: {len(data['missing'])}"
        + (f" ({', '.join(data['missing'])})" if data["missing"] else ""),
        f"- Agreement: {data['agreements']}/{data['n']} ({agreement_text})",
        f"- Cohen's kappa: {kappa_text}",
        "",
        "Six labels: perfect, near, assonance, stem, suffix, not.",
        "",
        "## Label counts",
        "",
        markdown_table(["Label", "Labeller A", "Labeller B"], count_rows),
        "",
        "## Disagreements",
        "",
        markdown_table(
            ["ID", "Pair", "A", "B", "Adjudicated", "Comment"],
            disagreement_rows,
        )
        if disagreement_rows
        else "_No disagreements._",
        "",
    ]
    (out_dir / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    return data


def self_test() -> int:
    pairs_rows = [
        {"id": "p1", "pair_a": "a", "pair_b": "b"},
        {"id": "p2", "pair_a": "c", "pair_b": "d"},
        {"id": "p3", "pair_a": "e", "pair_b": "f"},
        {"id": "p4", "pair_a": "g", "pair_b": "h"},
    ]
    a = {
        "p1": {"label": "perfect", "comment": "", "line_end_ok": "yes"},
        "p2": {"label": "near", "comment": "", "line_end_ok": "yes"},
        "p3": {"label": "not", "comment": "", "line_end_ok": "no"},
        "p4": {"label": "stem", "comment": "", "line_end_ok": "no"},
    }
    b = {
        "p1": {"label": "perfect", "comment": "", "line_end_ok": "yes"},
        "p2": {"label": "near", "comment": "", "line_end_ok": "yes"},
        "p3": {"label": "not", "comment": "", "line_end_ok": "no"},
        "p4": {"label": "suffix", "comment": "", "line_end_ok": "no"},
    }
    data = score(pairs_rows, a, b, {})
    assert data["n"] == 4
    assert data["agreements"] == 3
    assert abs(data["agreement"] - 0.75) < 1e-9
    assert abs(data["kappa"] - 9 / 13) < 1e-9
    assert data["count_a"]["perfect"] == 1
    assert data["count_b"]["suffix"] == 1
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, default=HERE / "pairs.csv")
    parser.add_argument("--labels-a", type=Path, default=HERE / "labels-A.csv")
    parser.add_argument("--labels-b", type=Path, default=HERE / "labels-B.csv")
    parser.add_argument("--adjudication", type=Path, default=HERE / "adjudication.csv")
    parser.add_argument("--out", type=Path, default=Path("out") / "rhyme-gold")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        data = run(args.pairs, args.labels_a, args.labels_b, args.adjudication, args.out)
    except (OSError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"pairs:     {data['n']}")
    print(f"agreement: {data['agreements']}/{data['n']}")
    agreement = "n/a" if data["kappa"] is None else f"{data['kappa']:.3f}"
    print(f"kappa:     {agreement}")
    print(f"out:       {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
