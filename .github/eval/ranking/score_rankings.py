#!/usr/bin/env python3
"""Score Taktwerk ranking results exported by rank.html.

Usage:
  python score_rankings.py results/
  python score_rankings.py results/T01.json results/T02.json --pack pack.json
  python score_rankings.py --self-test

Reads one JSON per tester, validates that they share a pack and an item set,
then writes mean ranks, Borda counts, Kendall's W, line-cut counts and pairwise
results. Stdlib only; no network.
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

TOOL = "taktwerk-rank"
VERSION = 1


def expand(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(sorted(path.glob("*.json")))
        else:
            files.append(path)
    return files


def load_results(paths: list[Path]) -> list[dict]:
    files = expand(paths)
    if not files:
        raise ValueError("no result files found")
    results = []
    seen = set()
    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if data.get("tool") != TOOL or data.get("version") != VERSION:
            raise ValueError(f"{path}: not a {TOOL} v{VERSION} result")
        tester = str(data.get("tester", "")).strip()
        if not tester:
            raise ValueError(f"{path}: missing tester")
        if tester in seen:
            raise ValueError(f"duplicate tester {tester!r}")
        seen.add(tester)
        order = data.get("order")
        if not isinstance(order, list) or len(set(order)) != len(order):
            raise ValueError(f"{path}: order must be a list of unique item ids")
        if len(order) < 2 and not data.get("pairs"):
            raise ValueError(f"{path}: order is too short and there are no pairs")
        data["_path"] = str(path)
        results.append(data)
    packs = {result.get("pack") for result in results}
    if len(packs) != 1:
        raise ValueError(f"results come from different packs: {sorted(packs)}")
    item_sets = {frozenset(result["order"]) for result in results}
    if len(item_sets) != 1:
        raise ValueError("results do not rank the same items")
    return results


def rank_table(results: list[dict]) -> list[dict]:
    items = list(results[0]["order"])
    n = len(items)
    m = len(results)
    rows = []
    for item in items:
        ranks = [result["order"].index(item) + 1 for result in results]
        topics = [(result.get("topics") or {}).get(item) for result in results]
        topics = [topic for topic in topics if isinstance(topic, (int, float))]
        row = {
            "item": item,
            "n": m,
            "mean": sum(ranks) / m,
            "median": statistics.median(ranks),
            "top1": sum(1 for rank in ranks if rank == 1),
            "borda": sum(n - rank for rank in ranks),
            "sum_rank": sum(ranks),
            "topic_mean": sum(topics) / len(topics) if topics else None,
        }
        for key in ("natural", "craft", "voice", "memory"):
            values = [(result.get("ratings") or {}).get(item, {}).get(key) for result in results]
            values = [value for value in values if isinstance(value, (int, float))]
            row[f"{key}_mean"] = sum(values) / len(values) if values else None
        rows.append(row)
    rows.sort(key=lambda row: (row["mean"], row["item"]))
    return rows


def kendall_w(results: list[dict]) -> float | None:
    m = len(results)
    n = len(results[0]["order"]) if results else 0
    if m < 2 or n < 2:
        return None
    sums = {item: 0 for item in results[0]["order"]}
    for result in results:
        for rank, item in enumerate(result["order"], 1):
            sums[item] += rank
    mean = m * (n + 1) / 2
    s = sum((total - mean) ** 2 for total in sums.values())
    return 12 * s / (m * m * (n**3 - n))


def cut_table(results: list[dict]) -> list[dict]:
    counts: dict[str, Counter] = defaultdict(Counter)
    for result in results:
        for item, cut in (result.get("cuts") or {}).items():
            if not isinstance(cut, dict):
                continue
            index = cut.get("index")
            if not isinstance(index, int) or index < 0:
                continue
            counts[item][(index, str(cut.get("text", "")))] += 1
    rows = []
    for item, counter in counts.items():
        for (index, text), count in counter.most_common():
            rows.append(
                {"item": item, "index": index, "line": index + 1, "count": count, "text": text}
            )
    rows.sort(key=lambda row: (-row["count"], row["item"], row["line"]))
    return rows


def pair_table(results: list[dict], key: dict | None = None) -> list[dict]:
    pair_ids = sorted(
        {
            pair.get("id")
            for result in results
            for pair in (result.get("pairs") or [])
            if pair.get("id")
        }
    )
    keys = (key or {}).get("pairs", {})
    arms = (key or {}).get("arms", {})
    rows = []
    for pair_id in pair_ids:
        choices = [
            pair.get("choice")
            for result in results
            for pair in (result.get("pairs") or [])
            if pair.get("id") == pair_id
        ]
        counts = Counter(choice for choice in choices if choice in ("a", "b", "tie"))
        total = sum(counts.values())
        if not total:
            continue
        majority, count = counts.most_common(1)[0]
        side = keys.get(pair_id) or {}
        a_side, b_side = side.get("a"), side.get("b")
        row = {
            "pair": pair_id,
            "a": counts.get("a", 0),
            "b": counts.get("b", 0),
            "tie": counts.get("tie", 0),
            "total": total,
            "majority": majority,
            "share": count / total,
            "left_label": "",
            "right_label": "",
            "left_wins": "",
            "right_wins": "",
        }
        if a_side and b_side:
            row["left_label"] = arms.get("left", "left")
            row["right_label"] = arms.get("right", "right")
            row["left_wins"] = counts.get("a", 0) if a_side == "left" else counts.get("b", 0)
            row["right_wins"] = counts.get("a", 0) if a_side == "right" else counts.get("b", 0)
        rows.append(row)
    return rows


def pair_cut_table(results: list[dict]) -> list[dict]:
    counts: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for result in results:
        for pair in result.get("pairs") or []:
            cuts = pair.get("cuts") or {}
            for side, cut in cuts.items():
                if side not in ("a", "b") or not isinstance(cut, dict):
                    continue
                index = cut.get("index")
                if not isinstance(index, int) or index < 0:
                    continue
                counts[(str(pair.get("id")), side)][(index, str(cut.get("text", "")))] += 1
    rows = []
    for (pair_id, side), counter in counts.items():
        for (index, text), count in counter.most_common():
            rows.append(
                {
                    "pair": pair_id,
                    "side": side,
                    "index": index,
                    "line": index + 1,
                    "count": count,
                    "text": text,
                }
            )
    rows.sort(key=lambda row: (-row["count"], row["pair"], row["side"], row["line"]))
    return rows


def labels(pack: dict | None) -> tuple[dict, dict]:
    if not pack:
        return {}, {}
    item_labels = {
        item.get("id"): item.get("label") or item.get("id") for item in pack.get("items", [])
    }
    pair_labels = {pair.get("id"): pair for pair in pack.get("pairs", [])}
    return item_labels, pair_labels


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


def fmt_mean(value: float | None) -> str:
    return "–" if value is None else f"{value:.1f}"


RATING_KEYS = ("natural", "craft", "voice", "memory")


def rating_mean(result: dict, item: str) -> float | None:
    ratings = (result.get("ratings") or {}).get(item) or {}
    values = [ratings.get(key) for key in RATING_KEYS]
    values = [value for value in values if isinstance(value, (int, float))]
    return sum(values) / len(values) if values else None


def _ranks(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda index: values[index])
    ranks = [0.0] * len(values)
    index = 0
    while index < len(order):
        end = index
        while end + 1 < len(order) and values[order[end + 1]] == values[order[index]]:
            end += 1
        average = (index + end) / 2 + 1
        for position in range(index, end + 1):
            ranks[order[position]] = average
        index = end + 1
    return ranks


def spearman(xs: list[float], ys: list[float]) -> float | None:
    rx, ry = _ranks(xs), _ranks(ys)
    n = len(xs)
    mean_x, mean_y = sum(rx) / n, sum(ry) / n
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(rx, ry, strict=True))
    denominator = (sum((x - mean_x) ** 2 for x in rx) * sum((y - mean_y) ** 2 for y in ry)) ** 0.5
    return numerator / denominator if denominator else None


def data_checks(results: list[dict]) -> list[str]:
    checks = []
    for result in results:
        tester = result.get("tester", "?")
        order = result["order"]
        cuts = result.get("cuts") or {}
        missing = [item for item in order if item not in cuts]
        if missing:
            checks.append(f"{tester}: no weakest line for {', '.join(missing)}")
        means = {item: rating_mean(result, item) for item in order}
        if len(order) >= 3 and all(value is not None for value in means.values()):
            # Rank 1 is best; a high rating is best. A consistent tester has a
            # negative correlation. A positive one suggests the order was filled
            # weakest-at-top or the ratings were inverted.
            rho = spearman(
                [float(order.index(item) + 1) for item in order],
                [means[item] for item in order],
            )
            if rho is not None and rho > 0.5:
                checks.append(
                    f"{tester}: rank order and ratings point in opposite directions "
                    f"(rho={rho:+.2f}); check whether 'strongest at top' was followed"
                )
            top = order[0]
            if means[top] == min(means.values()) and len(set(means.values())) > 1:
                checks.append(
                    f"{tester}: {top!r} is ranked #1 but has the lowest rating mean "
                    f"({means[top]:.1f})"
                )
    return checks


def score(results: list[dict], pack: dict | None, out_dir: Path, key: dict | None = None) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    ranks = rank_table(results)
    cuts = cut_table(results)
    pairs = pair_table(results, key)
    pair_cuts = pair_cut_table(results)
    w = kendall_w(results)
    checks = data_checks(results)
    item_labels, pair_labels = labels(pack)

    for row in ranks:
        row["label"] = item_labels.get(row["item"], row["item"])
    for row in cuts:
        row["label"] = item_labels.get(row["item"], row["item"])
    for row in pairs:
        pair = pair_labels.get(row["pair"], {})
        row["a_label"] = (pair.get("a") or {}).get("label", "A")
        row["b_label"] = (pair.get("b") or {}).get("label", "B")

    write_csv(
        out_dir / "summary.csv",
        ranks,
        [
            "item",
            "label",
            "n",
            "mean",
            "median",
            "top1",
            "borda",
            "sum_rank",
            "topic_mean",
            "natural_mean",
            "craft_mean",
            "voice_mean",
            "memory_mean",
        ],
    )
    write_csv(out_dir / "cuts.csv", cuts, ["item", "label", "index", "line", "count", "text"])
    write_csv(
        out_dir / "pair_cuts.csv",
        pair_cuts,
        ["pair", "side", "index", "line", "count", "text"],
    )
    write_csv(
        out_dir / "pairs.csv",
        pairs,
        [
            "pair",
            "a_label",
            "b_label",
            "left_label",
            "right_label",
            "a",
            "b",
            "tie",
            "total",
            "majority",
            "share",
            "left_wins",
            "right_wins",
        ],
    )

    testers = ", ".join(sorted(result["tester"] for result in results))
    rank_rows = [
        [
            position,
            row["label"],
            f"{row['mean']:.2f}",
            f"{row['median']:.1f}",
            row["top1"],
            row["borda"],
        ]
        for position, row in enumerate(ranks, 1)
    ]
    rating_rows = [
        [
            row["label"],
            fmt_mean(row["natural_mean"]),
            fmt_mean(row["craft_mean"]),
            fmt_mean(row["voice_mean"]),
            fmt_mean(row["memory_mean"]),
            fmt_mean(row["topic_mean"]),
        ]
        for row in ranks
    ]
    cut_rows = [[row["label"], row["line"], row["count"], row["text"][:80]] for row in cuts[:20]]
    pair_rows = [
        [
            row["pair"],
            row["a_label"],
            row["b_label"],
            row["a"],
            row["b"],
            row["tie"],
            f"{row['share']:.0%}",
        ]
        for row in pairs
    ]
    pair_cut_rows = [
        [row["pair"], row["side"].upper(), row["line"], row["count"], row["text"][:80]]
        for row in pair_cuts[:20]
    ]
    ranking_section = (
        [
            "## Ranking",
            "",
            markdown_table(["Rank", "Item", "Mean", "Median", "Top-1", "Borda"], rank_rows),
            "",
        ]
        if rank_rows
        else ["## Ranking", "", "_No item ranking in this pack._", ""]
    )
    rating_section = (
        [
            "## Ratings (1–5)",
            "",
            markdown_table(
                ["Item", "Natürlich", "Handwerk", "Stimme", "Bleibt hängen", "Thema"],
                rating_rows,
            ),
            "",
        ]
        if rating_rows
        else []
    )
    arms_section = []
    if key and pairs:
        arms = key.get("arms", {})
        left_label = arms.get("left", "left")
        right_label = arms.get("right", "right")
        left_wins = sum(int(row["left_wins"]) for row in pairs if row["left_wins"] != "")
        right_wins = sum(int(row["right_wins"]) for row in pairs if row["right_wins"] != "")
        ties = sum(int(row["tie"]) for row in pairs)
        arms_section = [
            "## Arms",
            "",
            markdown_table(
                ["Arm", "Wins", "Losses", "Ties"],
                [
                    [left_label, left_wins, right_wins, ties],
                    [right_label, right_wins, left_wins, ties],
                ],
            ),
            "",
        ]

    lines = [
        "# Taktwerk ranking summary",
        "",
        f"- Pack: `{results[0].get('pack')}`",
        f"- Testers: {len(results)} ({testers})",
        f"- Items: {len(ranks)}",
        f"- Kendall's W: {'n/a' if w is None else f'{w:.3f}'}",
        *(
            ["", "_n < 4: descriptive only; do not report agreement or generalise._"]
            if len(results) < 4
            else []
        ),
        "",
        "Lower mean rank is better. W near 1 means the testers agree on the order.",
        "",
        *ranking_section,
        *rating_section,
        "## Data checks",
        "",
        *([f"- {check}" for check in checks] if checks else ["_No data checks triggered._"]),
        "",
        "## Weakest lines",
        "",
        markdown_table(["Item", "Line", "Picked", "Text"], cut_rows)
        if cut_rows
        else "_No cuts recorded._",
        "",
        "## Pairwise",
        "",
        markdown_table(
            ["Pair", "A", "B", "A wins", "B wins", "Ties", "Majority share"],
            pair_rows,
        )
        if pair_rows
        else "_No pairwise results._",
        "",
        *arms_section,
        "## Pair cuts",
        "",
        markdown_table(["Pair", "Side", "Line", "Picked", "Text"], pair_cut_rows)
        if pair_cut_rows
        else "_No pair cuts recorded._",
        "",
    ]
    (out_dir / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    return {
        "ranks": ranks,
        "cuts": cuts,
        "pairs": pairs,
        "pair_cuts": pair_cuts,
        "w": w,
        "checks": checks,
    }


def self_test() -> int:
    results = [
        {
            "tool": TOOL,
            "version": VERSION,
            "pack": "test",
            "tester": "T01",
            "order": ["a", "b", "c"],
        },
        {
            "tool": TOOL,
            "version": VERSION,
            "pack": "test",
            "tester": "T02",
            "order": ["a", "c", "b"],
        },
        {
            "tool": TOOL,
            "version": VERSION,
            "pack": "test",
            "tester": "T03",
            "order": ["b", "a", "c"],
        },
    ]
    ranks = rank_table(results)
    assert [row["item"] for row in ranks] == ["a", "b", "c"]
    assert ranks[0]["mean"] == 4 / 3
    assert ranks[0]["top1"] == 2
    assert ranks[0]["borda"] == 5
    results[0]["topics"] = {"a": 5, "b": 3, "c": 1}
    results[1]["topics"] = {"a": 4, "b": 3, "c": 2}
    results[2]["topics"] = {"a": 5, "b": 2, "c": 1}
    results[0]["ratings"] = {"a": {"natural": 5, "craft": 4, "voice": 3, "memory": 2}}
    results[1]["ratings"] = {"a": {"natural": 4, "craft": 4, "voice": 3, "memory": 3}}
    ranks = rank_table(results)
    assert abs(ranks[0]["topic_mean"] - 14 / 3) < 1e-9
    assert abs(ranks[0]["natural_mean"] - 4.5) < 1e-9
    assert abs(ranks[0]["memory_mean"] - 2.5) < 1e-9
    assert abs(kendall_w(results) - 8 / 18) < 1e-9

    results[0]["cuts"] = {"a": {"index": 0, "text": "first"}}
    results[1]["cuts"] = {"a": {"index": 0, "text": "first"}}
    cuts = cut_table(results)
    assert cuts[0] == {"item": "a", "index": 0, "line": 1, "count": 2, "text": "first"}

    results[0]["pairs"] = [{"id": "p1", "choice": "a"}]
    results[1]["pairs"] = [{"id": "p1", "choice": "a"}]
    results[2]["pairs"] = [{"id": "p1", "choice": "b"}]
    pairs = pair_table(results)
    assert pairs[0]["a"] == 2 and pairs[0]["b"] == 1 and pairs[0]["majority"] == "a"
    assert abs(pairs[0]["share"] - 2 / 3) < 1e-9
    key = {
        "pairs": {"p1": {"a": "left", "b": "right"}},
        "arms": {"left": "Taktwerk", "right": "Baseline"},
    }
    keyed = pair_table(results, key)
    assert keyed[0]["left_wins"] == 2
    assert keyed[0]["right_wins"] == 1
    assert keyed[0]["left_label"] == "Taktwerk"
    results[0]["pairs"][0]["cuts"] = {"a": {"index": 0, "text": "erste Zeile"}}
    results[1]["pairs"][0]["cuts"] = {"a": {"index": 0, "text": "erste Zeile"}}
    pair_cuts = pair_cut_table(results)
    assert pair_cuts[0]["pair"] == "p1" and pair_cuts[0]["count"] == 2
    assert pair_cuts[0]["side"] == "a"
    inverted = [
        {
            "tester": "T99",
            "order": ["a", "b", "c"],
            "cuts": {},
            "ratings": {
                "a": {"natural": 1, "craft": 1, "voice": 1, "memory": 1},
                "b": {"natural": 3, "craft": 3, "voice": 3, "memory": 3},
                "c": {"natural": 5, "craft": 5, "voice": 5, "memory": 5},
            },
        }
    ]
    checks = data_checks(inverted)
    assert any("opposite" in check for check in checks), checks
    assert any("no weakest line" in check for check in checks), checks
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", nargs="*", type=Path)
    parser.add_argument("--pack", type=Path)
    parser.add_argument("--key", type=Path, help="key.json from make_pairs_pack.py")
    parser.add_argument("--out", type=Path, default=Path("out") / "ranking")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    if not args.results:
        parser.error("give a results directory or JSON files")
    try:
        results = load_results(args.results)
        pack = json.loads(args.pack.read_text(encoding="utf-8")) if args.pack else None
        key = json.loads(args.key.read_text(encoding="utf-8")) if args.key else None
        data = score(results, pack, args.out, key)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"testers: {len(results)}")
    print(f"items:   {len(data['ranks'])}")
    agreement = "n/a" if data["w"] is None else f"{data['w']:.3f}"
    print(f"W:       {agreement}")
    print(f"out:     {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
