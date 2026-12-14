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
import tempfile
from collections import Counter
from pathlib import Path

LABELS = ("perfect", "near", "assonance", "stem", "suffix", "not")
HERE = Path(__file__).resolve().parent


def read_csv(path: Path, required: tuple[str, ...] = ()) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"{path}: empty CSV (no header row)")
        missing = [name for name in required if name not in reader.fieldnames]
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        return list(reader)


def _text(row: dict, field: str) -> str:
    value = row.get(field)
    return value.strip() if isinstance(value, str) else ""


_INVISIBLE = (
    "\ufeff\u200b\u200c\u200d\u200e\u200f\u2060\u2061\u2062\u2063\u2064"
    "\u2066\u2067\u2068\u2069\u206a\u206b\u206c\u206d\u206e\u206f\u061c"
)


def _strip_invisible(value: str) -> str:
    """Single-pass end scan: whitespace and invisible format chars are
    interchangeable at both ends, so interleavings count as empty."""
    start, end = 0, len(value)
    while start < end and (value[start].isspace() or value[start] in _INVISIBLE):
        start += 1
    while end > start and (value[end - 1].isspace() or value[end - 1] in _INVISIBLE):
        end -= 1
    return value[start:end]


def _has_visible(text: str) -> bool:
    return bool(_strip_invisible(text))


def load_labels(path: Path) -> dict[str, dict]:
    rows = read_csv(path, required=("id", "label"))
    out: dict[str, dict] = {}
    seen: set[str] = set()
    for row in rows:
        pair_id = _text(row, "id")
        if not pair_id:
            if any(_text(row, field) for field in row):
                raise ValueError(f"{path}: row without an id: {row!r}")
            continue
        if pair_id in seen:
            raise ValueError(f"{path}: duplicate id {pair_id!r}")
        seen.add(pair_id)
        label = _text(row, "label").lower()
        if not label:
            continue  # blank session template row: recorded id, no judgement yet
        if label not in LABELS:
            raise ValueError(f"{path}: {pair_id} has unknown label {label!r}")
        confidence = _text(row, "confidence")
        if confidence not in ("", "1", "2", "3"):
            raise ValueError(f"{path}: {pair_id} has invalid confidence {confidence!r}")
        line_end = _text(row, "line_end_ok").lower()
        if line_end not in ("", "yes", "no"):
            raise ValueError(f"{path}: {pair_id} has invalid line_end_ok {line_end!r}")
        out[pair_id] = {
            "label": label,
            "confidence": confidence,
            "line_end_ok": line_end,
            "comment": _text(row, "comment"),
        }
    return out


def load_pairs(path: Path) -> list[dict]:
    rows = read_csv(path, required=("id", "pair_a", "pair_b"))
    seen: set[str] = set()
    out: list[dict] = []
    for row in rows:
        pair_id = _text(row, "id")
        pair_a, pair_b = _text(row, "pair_a"), _text(row, "pair_b")
        if not pair_id or not pair_a or not pair_b:
            raise ValueError(f"{path}: every pair needs id, pair_a and pair_b: {row!r}")
        if pair_id in seen:
            raise ValueError(f"{path}: duplicate pair id {pair_id!r}")
        seen.add(pair_id)
        # Normalise whitespace at the loader boundary so a stray space in
        # the CSV can never split an id from its labels.
        out.append({**row, "id": pair_id, "pair_a": pair_a, "pair_b": pair_b})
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
    seen: set[str] = set()
    normalized: list[tuple[str, str, str]] = []
    for pair in pairs_rows:
        pair_id = _text(pair, "id") if isinstance(pair, dict) else ""
        if not pair_id:
            raise ValueError(f"pair row without an id: {pair!r}")
        if pair_id in seen:
            raise ValueError(f"duplicate pair id {pair_id!r}")
        seen.add(pair_id)
        pair_a, pair_b = _text(pair, "pair_a"), _text(pair, "pair_b")
        if not _has_visible(pair_a) or not _has_visible(pair_b):
            raise ValueError(f"pair {pair_id!r} needs non-empty pair_a and pair_b")
        normalized.append((pair_id, pair_a, pair_b))
    rows = []
    missing = []
    for pair_id, pair_a, pair_b in normalized:
        left = a.get(pair_id)
        right = b.get(pair_id)
        if not left or not right:
            missing.append(pair_id)
            continue
        resolved = adjudication.get(pair_id, {}).get("label", "")
        rows.append(
            {
                "id": pair_id,
                "pair_a": pair_a,
                "pair_b": pair_b,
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


def _csv_safe(value: object) -> object:
    if isinstance(value, str):
        stripped = value
        while True:
            new = stripped.lstrip().lstrip(_INVISIBLE)
            if new == stripped:
                break
            stripped = new
        if stripped[:1] in ("=", "+", "-", "@"):
            return "'" + value
    return value


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows({field: _csv_safe(row.get(field, "")) for field in fields} for row in rows)


def markdown_table(headers: list[str], rows: list[list[object]]) -> str:
    def cell(value: object) -> str:
        return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(cell(value) for value in row) + " |" for row in rows]
    return "\n".join(lines)


def run(pairs_path: Path, a_path: Path, b_path: Path, adj_path: Path | None, out_dir: Path) -> dict:
    pairs_rows = load_pairs(pairs_path)
    a = load_labels(a_path)
    b = load_labels(b_path)
    if adj_path is None:
        default_adj = HERE / "adjudication.csv"
        adjudication = load_labels(default_adj) if default_adj.exists() else {}
    elif adj_path.exists():
        adjudication = load_labels(adj_path)
    else:
        raise ValueError(f"adjudication file not found: {adj_path}")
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

    # Loader boundary: BOM, duplicates, invalid confidence/line-end values,
    # and an explicitly named missing adjudication file must all fail loudly.
    header = "id,pair_a,pair_b,label,confidence,line_end_ok,comment\n"

    def _labels_error(body: str, encoding: str = "utf-8") -> str:
        folder = Path(tempfile.mkdtemp())
        target = folder / "labels.csv"
        target.write_text(header + body, encoding=encoding)
        try:
            load_labels(target)
        except ValueError as exc:
            return str(exc)
        raise AssertionError("invalid label sheet was accepted")

    _load_error = _labels_error
    assert "duplicate" in _load_error("p1,x,y,perfect,1,yes,\np1,x,y,near,1,yes,\n")
    assert "confidence" in _load_error("p1,x,y,perfect,banana,yes,\n")
    assert "line_end_ok" in _load_error("p1,x,y,perfect,1,maybe,\n")
    assert "without an id" in _load_error(",x,y,perfect,1,yes,\n")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        bom = root / "bom.csv"
        bom.write_text(header + "p1,x,y,perfect,1,yes,\n", encoding="utf-8-sig")
        assert load_labels(bom)["p1"]["label"] == "perfect"
        no_label_col = root / "nolabel.csv"
        no_label_col.write_text("id,comment\np1,x\n", encoding="utf-8")
        try:
            load_labels(no_label_col)
        except ValueError as exc:
            assert "missing columns" in str(exc), exc
        else:
            raise AssertionError("label sheet without label column was accepted")
        pairs_file = root / "pairs.csv"
        pairs_file.write_text(
            "id,pair_a,pair_b,context,source,stratum\np1,x,y,, ,perfect\np1,x,y,, ,perfect\n",
            encoding="utf-8",
        )
        try:
            load_pairs(pairs_file)
        except ValueError as exc:
            assert "duplicate" in str(exc), exc
        else:
            raise AssertionError("duplicate pair ids were accepted")
        valid_pairs = root / "valid-pairs.csv"
        valid_pairs.write_text(
            "id,pair_a,pair_b,context,source,stratum\np1,x,y,, ,perfect\n",
            encoding="utf-8",
        )
        try:
            run(valid_pairs, bom, bom, root / "missing-adjudication.csv", root / "out")
        except ValueError as exc:
            assert "not found" in str(exc), exc
        else:
            raise AssertionError("missing explicit adjudication was treated as none")
        csv_path = root / "out.csv"
        write_csv(csv_path, [{"id": "=cmd"}], ["id"])
        assert csv_path.read_text(encoding="utf-8").splitlines()[1].startswith("'=cmd")
        assert _csv_safe("\x0b=cmd") == "'\x0b=cmd"
        assert _csv_safe("\ufeff=cmd") == "'\ufeff=cmd"
        assert _csv_safe("\u00a0=cmd") == "'\u00a0=cmd"
        assert _csv_safe("\u2003=cmd") == "'\u2003=cmd"
        assert _csv_safe("\u2061=cmd") == "'\u2061=cmd"
        try:
            score([{"id": "p9"}], a, b, {})
        except ValueError as exc:
            assert "pair_a" in str(exc), exc
        else:
            raise AssertionError("a pair without pair_a/pair_b was scored")
        try:
            score([{"id": "p9", "pair_a": "\u200b", "pair_b": "y"}], a, b, {})
        except ValueError as exc:
            assert "pair_a" in str(exc), exc
        else:
            raise AssertionError("a zero-width pair_a was scored")
        try:
            score([{"id": "p9", "pair_a": "\u200b \u200b", "pair_b": "y"}], a, b, {})
        except ValueError as exc:
            assert "pair_a" in str(exc), exc
        else:
            raise AssertionError("an interleaved-invisible pair_a was scored")
        # Whitespace around an id must not split the pair from its labels.
        spaced = root / "spaced.csv"
        spaced.write_text("id,pair_a,pair_b\np1 , x ,y\n", encoding="utf-8")
        loaded = load_pairs(spaced)
        assert loaded == [{**loaded[0], "id": "p1", "pair_a": "x", "pair_b": "y"}], loaded
        spaced_data = score([{"id": " p1", "pair_a": "x", "pair_b": "y"}], a, b, {})
        assert spaced_data["n"] == 1 and spaced_data["missing"] == [], spaced_data
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, default=HERE / "pairs.csv")
    parser.add_argument("--labels-a", type=Path, default=HERE / "labels-A.csv")
    parser.add_argument("--labels-b", type=Path, default=HERE / "labels-B.csv")
    parser.add_argument("--adjudication", type=Path, default=None)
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
