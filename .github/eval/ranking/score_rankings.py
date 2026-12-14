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
import math
import statistics
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

TOOL = "taktwerk-rank"
VERSION = 1
RATING_RANGE = (1, 5)


def _valid_rating(value: object) -> bool:
    return (
        type(value) in (int, float)
        and math.isfinite(value)
        and RATING_RANGE[0] <= value <= RATING_RANGE[1]
    )


def _validate_result(data: object, path: Path) -> None:
    """Reject malformed tester files at the load boundary, with the filename."""
    if not isinstance(data, dict):
        raise ValueError(f"{path}: top level must be a JSON object")
    if (
        data.get("tool") != TOOL
        or type(data.get("version")) is not int
        or data.get("version") != VERSION
    ):
        raise ValueError(f"{path}: not a {TOOL} v{VERSION} result")
    pack = data.get("pack")
    if not isinstance(pack, str) or not pack.strip():
        raise ValueError(f"{path}: missing pack id")
    tester = data.get("tester")
    if not isinstance(tester, str) or not tester.strip():
        raise ValueError(f"{path}: missing tester")
    order = data.get("order")
    if not isinstance(order, list) or not all(isinstance(x, str) and x for x in order):
        raise ValueError(f"{path}: order must be a list of item id strings")
    if len(set(order)) != len(order):
        raise ValueError(f"{path}: order contains duplicate item ids")
    pairs = data.get("pairs") or []
    if len(order) < 2 and not pairs:
        raise ValueError(f"{path}: order is too short and there are no pairs")
    raw_topics = data.get("topics")
    topics = {} if raw_topics is None else raw_topics
    if not isinstance(topics, dict) or not all(_valid_rating(v) for v in topics.values()):
        raise ValueError(f"{path}: topics must be numbers in {RATING_RANGE[0]}-{RATING_RANGE[1]}")
    unknown_topics = set(topics) - set(order)
    if unknown_topics:
        raise ValueError(f"{path}: topics for items not in order: {sorted(unknown_topics)}")
    raw_ratings = data.get("ratings")
    ratings = {} if raw_ratings is None else raw_ratings
    if not isinstance(ratings, dict):
        raise ValueError(f"{path}: ratings must be an object of objects")
    unknown_ratings = set(ratings) - set(order)
    if unknown_ratings:
        raise ValueError(f"{path}: ratings for items not in order: {sorted(unknown_ratings)}")
    for item, per_axis in ratings.items():
        if not isinstance(per_axis, dict) or not all(_valid_rating(v) for v in per_axis.values()):
            raise ValueError(f"{path}: ratings.{item} must be numbers in 1-5")
    raw_cuts = data.get("cuts")
    cuts = {} if raw_cuts is None else raw_cuts
    if not isinstance(cuts, dict):
        raise ValueError(f"{path}: cuts must be an object")
    unknown_cuts = set(cuts) - set(order)
    if unknown_cuts:
        raise ValueError(f"{path}: cuts for items not in order: {sorted(unknown_cuts)}")
    for item, cut in cuts.items():
        if (
            not isinstance(cut, dict)
            or type(cut.get("index")) is not int
            or cut["index"] < 0
            or ("text" in cut and not isinstance(cut["text"], str))
        ):
            raise ValueError(f"{path}: cuts.{item} needs a non-negative integer index")
    if not isinstance(pairs, list):
        raise ValueError(f"{path}: pairs must be a list")
    seen_pairs: set[str] = set()
    for pair in pairs:
        if not isinstance(pair, dict) or not isinstance(pair.get("id"), str) or not pair["id"]:
            raise ValueError(f"{path}: every pair needs a string id")
        if pair["id"] in seen_pairs:
            raise ValueError(f"{path}: duplicate pair id {pair['id']!r} for one tester")
        seen_pairs.add(pair["id"])
        choice = pair.get("choice")
        if choice is not None and choice not in ("a", "b", "tie"):
            raise ValueError(f"{path}: pair {pair['id']}: invalid choice {choice!r}")
        raw_pair_cuts = pair.get("cuts")
        pair_cuts = {} if raw_pair_cuts is None else raw_pair_cuts
        if not isinstance(pair_cuts, dict) or not all(
            side in ("a", "b")
            and isinstance(c, dict)
            and type(c.get("index")) is int
            and c["index"] >= 0
            and ("text" not in c or isinstance(c["text"], str))
            for side, c in pair_cuts.items()
        ):
            raise ValueError(
                f"{path}: pair {pair['id']}: cuts need integer indexes, string text, sides a/b"
            )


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
            data = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
        _validate_result(data, path)
        tester = data["tester"].strip()
        if tester in seen:
            raise ValueError(f"{path}: duplicate tester {tester!r}")
        seen.add(tester)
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

        def _mapping(result: dict, field: str) -> dict:
            value = result.get(field)
            return value if isinstance(value, dict) else {}

        topics = [_mapping(result, "topics").get(item) for result in results]
        topics = [topic for topic in topics if _valid_rating(topic)]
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
        for axis in ("natural", "craft", "voice", "memory"):
            values = []
            for result in results:
                per_item = _mapping(result, "ratings").get(item)
                if isinstance(per_item, dict) and _valid_rating(per_item.get(axis)):
                    values.append(per_item[axis])
            row[f"{axis}_mean"] = sum(values) / len(values) if values else None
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
        cuts = result.get("cuts") if isinstance(result.get("cuts"), dict) else {}
        for item, cut in cuts.items():
            if not isinstance(cut, dict):
                continue
            index = cut.get("index")
            if type(index) is not int or index < 0:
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


def _dict_pairs(result: dict) -> list[dict]:
    pairs = result.get("pairs")
    if not isinstance(pairs, list):
        return []
    return [pair for pair in pairs if isinstance(pair, dict)]


def pair_table(results: list[dict], key: dict | None = None) -> list[dict]:
    pair_ids = sorted(
        {
            pair.get("id")
            for result in results
            for pair in _dict_pairs(result)
            if isinstance(pair.get("id"), str) and pair.get("id")
        }
    )
    keys = (key or {}).get("pairs", {})
    if not isinstance(keys, dict):
        raise ValueError("key pairs must be an object")
    raw_arms = (key or {}).get("arms", {})
    arms = raw_arms if isinstance(raw_arms, dict) else {}
    for pair_id in pair_ids:
        side = keys.get(pair_id)
        if side is not None and (
            not isinstance(side, dict) or {side.get("a"), side.get("b")} != {"left", "right"}
        ):
            raise ValueError(f"key pair {pair_id!r}: a/b must map to left and right exactly once")
    rows = []
    for pair_id in pair_ids:
        choices = [
            pair.get("choice")
            for result in results
            for pair in _dict_pairs(result)
            if pair.get("id") == pair_id
        ]
        counts = Counter(choice for choice in choices if choice in ("a", "b", "tie"))
        total = sum(counts.values())
        if not total:
            continue
        ranked = counts.most_common()
        majority, count = ranked[0]
        if len(ranked) > 1 and ranked[1][1] == count:
            majority = "tie"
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
        for pair in _dict_pairs(result):
            cuts = pair.get("cuts") if isinstance(pair.get("cuts"), dict) else {}
            for side, cut in cuts.items():
                if side not in ("a", "b") or not isinstance(cut, dict):
                    continue
                index = cut.get("index")
                if type(index) is not int or index < 0:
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
    items = pack.get("items") if isinstance(pack.get("items"), list) else []
    pairs = pack.get("pairs") if isinstance(pack.get("pairs"), list) else []
    item_labels = {
        item.get("id"): item.get("label") or item.get("id")
        for item in items
        if isinstance(item, dict)
    }
    pair_labels = {pair.get("id"): pair for pair in pairs if isinstance(pair, dict)}
    return item_labels, pair_labels


_INVISIBLE = (
    "\ufeff\u200b\u200c\u200d\u200e\u200f\u2060\u2061\u2062\u2063\u2064"
    "\u2066\u2067\u2068\u2069\u206a\u206b\u206c\u206d\u206e\u206f\u061c"
)


def _csv_safe(value: object) -> object:
    """Neutralise spreadsheet formula cells from untrusted tester text."""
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


def fmt_mean(value: float | None) -> str:
    return "–" if value is None else f"{value:.1f}"


RATING_KEYS = ("natural", "craft", "voice", "memory")


def rating_mean(result: dict, item: str) -> float | None:
    ratings = result.get("ratings") if isinstance(result.get("ratings"), dict) else {}
    per_item = ratings.get(item) if isinstance(ratings.get(item), dict) else {}
    values = [per_item.get(key) for key in RATING_KEYS]
    values = [value for value in values if _valid_rating(value)]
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


def _one_line(value: object) -> str:
    return str(value).replace("\r", " ").replace("\n", " ")


def _cross_check(results: list[dict], pack: dict | None, key: dict | None) -> None:
    """Refuse to score results against a different pack or key than their own."""
    pack_id = results[0].get("pack") if results else None
    if key is not None and key.get("pack") != pack_id:
        raise ValueError(f"key belongs to pack {key.get('pack')!r}, results belong to {pack_id!r}")
    result_pair_ids = {
        pair.get("id") for result in results for pair in _dict_pairs(result) if pair.get("id")
    }
    key_pairs = None
    if key is not None:
        # An arms-only key (no pairs) is valid for ranking-only results;
        # coverage/equality below still bind whenever pairs actually exist.
        raw_key_pairs = key.get("pairs")
        key_pairs = {} if raw_key_pairs is None else raw_key_pairs
        if not isinstance(key_pairs, dict):
            raise ValueError("key pairs must be an object")
        for pair_id, side in key_pairs.items():
            if not isinstance(side, dict) or {side.get("a"), side.get("b")} != {"left", "right"}:
                raise ValueError(
                    f"key pair {pair_id!r}: a/b must map to left and right exactly once"
                )
        missing = result_pair_ids - set(key_pairs)
        if missing:
            raise ValueError(f"key does not cover result pairs: {sorted(missing)}")
    if pack is None:
        return
    if pack.get("id") != pack_id:
        raise ValueError(f"pack id {pack.get('id')!r} does not match results pack {pack_id!r}")
    items = pack.get("items") if isinstance(pack.get("items"), list) else []
    item_ids = {item.get("id") for item in items if isinstance(item, dict) and item.get("id")}
    if item_ids != set(results[0].get("order") or []):
        raise ValueError("results do not rank the items in this pack")
    # Cut indexes must point inside the pack's lines when the pack carries
    # them; an invented index/text must not be scored as evidence.
    lines_by_item = {
        item.get("id"): item["lines"]
        for item in items
        if isinstance(item, dict) and item.get("id") and isinstance(item.get("lines"), list)
    }
    pack_pairs = pack.get("pairs") if isinstance(pack.get("pairs"), list) else []
    pair_side_lines: dict[str, dict[str, list]] = {}
    for pair in pack_pairs:
        if not isinstance(pair, dict) or not pair.get("id"):
            continue
        sides = {}
        for side in ("a", "b"):
            side_obj = pair.get(side)
            if isinstance(side_obj, dict) and isinstance(side_obj.get("lines"), list):
                sides[side] = side_obj["lines"]
        if sides:
            pair_side_lines[pair["id"]] = sides

    def _check_cut(lines: list | None, cut: object, what: str) -> None:
        if lines is None:
            return
        index = cut.get("index") if isinstance(cut, dict) else None
        if type(index) is not int:
            raise ValueError(f"{what} cut needs an integer index")
        if not 0 <= index < len(lines):
            raise ValueError(f"{what} cut index {index} out of range ({len(lines)} lines)")
        line_text = lines[index] if isinstance(lines[index], str) else None
        # The index must point at a real lyric line carrying its text:
        # in-range index + invented text is still invented evidence.
        # Text comparison strips surrounding whitespace (pack-version
        # trailing-space drift must not abort an otherwise valid run).
        if (
            line_text is None
            or not line_text.strip()
            or line_text.strip().startswith("[")
            or (
                isinstance(cut, dict)
                and "text" in cut
                and not (isinstance(cut["text"], str) and cut["text"].strip() == line_text.strip())
            )
        ):
            raise ValueError(f"{what} cut at line {index + 1} does not match the pack line")

    for result in results:
        tester = result.get("tester", "?")
        cuts = result.get("cuts") if isinstance(result.get("cuts"), dict) else {}
        for item_id, cut in cuts.items():
            _check_cut(lines_by_item.get(item_id), cut, f"item {item_id!r} in {tester}:")
        for pair in _dict_pairs(result):
            pair_cuts = pair.get("cuts") if isinstance(pair.get("cuts"), dict) else {}
            for side, cut in pair_cuts.items():
                lines = pair_side_lines.get(pair.get("id"), {}).get(side)
                _check_cut(lines, cut, f"pair {pair.get('id')!r} side {side!r} in {tester}:")
    if pack.get("pairs") is not None:
        pack_pair_ids = {
            pair.get("id") for pair in pack_pairs if isinstance(pair, dict) and pair.get("id")
        }
        unknown = result_pair_ids - pack_pair_ids
        if unknown:
            raise ValueError(f"results contain pairs not in this pack: {sorted(unknown)}")
        if key_pairs is not None and set(key_pairs) != pack_pair_ids:
            raise ValueError(
                "key pairs do not match this pack's pairs "
                f"(missing in key: {sorted(pack_pair_ids - set(key_pairs))}, "
                f"extra in key: {sorted(set(key_pairs) - pack_pair_ids)})"
            )


def score(results: list[dict], pack: dict | None, out_dir: Path, key: dict | None = None) -> dict:
    _cross_check(results, pack, key)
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

    testers = ", ".join(
        _one_line(result["tester"]) for result in sorted(results, key=lambda r: r["tester"])
    )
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
        f"- Pack: `{_one_line(results[0].get('pack'))}`",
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

    # Loader boundary: malformed files are refused with the filename, and
    # duplicate/invalid pair votes never reach the tables.
    def _load_error(payload: object, name: str) -> str:
        folder = Path(tempfile.mkdtemp())
        target = folder / name
        target.write_text(json.dumps(payload), encoding="utf-8")
        try:
            load_results([target])
        except ValueError as exc:
            return str(exc)
        raise AssertionError(f"{name} was accepted")

    base = {"tool": TOOL, "version": VERSION, "pack": "p", "tester": "T1", "order": ["a", "b"]}
    assert "top level" in _load_error([1, 2], "list.json")
    assert "topics" in _load_error({**base, "topics": {"a": True}}, "bool.json")
    assert "ratings" in _load_error({**base, "ratings": {"a": {"natural": 999}}}, "range.json")
    assert "ratings" in _load_error({**base, "ratings": {"a": 5}}, "scalar.json")
    dup_pairs = {**base, "pairs": [{"id": "p1", "choice": "a"}, {"id": "p1", "choice": "a"}]}
    assert "duplicate pair" in _load_error(dup_pairs, "dup.json")
    bad_choice = {**base, "pairs": [{"id": "p1", "choice": "x"}]}
    assert "invalid choice" in _load_error(bad_choice, "choice.json")
    unknown_cut = {**base, "cuts": {"zzz": {"index": 0, "text": "x"}}}
    assert "not in order" in _load_error(unknown_cut, "cut.json")
    assert "not a" in _load_error({**base, "version": True}, "boolver.json")
    assert "not in order" in _load_error({**base, "topics": {"zzz": 3}}, "topics.json")
    assert "not in order" in _load_error(
        {**base, "ratings": {"zzz": {"natural": 3}}}, "ratings.json"
    )
    bad_side = {
        **base,
        "pairs": [{"id": "p1", "choice": "a", "cuts": {"x": {"index": 0, "text": "t"}}}],
    }
    assert "cuts need" in _load_error(bad_side, "side.json")
    bad_text = {
        **base,
        "pairs": [{"id": "p1", "choice": "a", "cuts": {"a": {"index": 0, "text": 123}}}],
    }
    assert "cuts need" in _load_error(bad_text, "text.json")
    falsy_cuts = {**base, "pairs": [{"id": "p1", "choice": "a", "cuts": []}]}
    assert "cuts need" in _load_error(falsy_cuts, "falsycuts.json")
    assert _csv_safe("\u00a0=cmd") == "'\u00a0=cmd"
    assert _csv_safe("\u2003=cmd") == "'\u2003=cmd"
    assert _csv_safe("\u200d=cmd") == "'\u200d=cmd"
    assert _csv_safe("\u2061=cmd") == "'\u2061=cmd"

    tied = pair_table(
        [
            {"pairs": [{"id": "p1", "choice": "a"}]},
            {"pairs": [{"id": "p1", "choice": "b"}]},
        ]
    )
    assert tied[0]["majority"] == "tie", tied
    try:
        pair_table(
            [{"pairs": [{"id": "p1", "choice": "a"}]}],
            {"pairs": {"p1": {"a": "banana", "b": "left"}}, "arms": {}},
        )
    except ValueError as exc:
        assert "left and right" in str(exc), exc
    else:
        raise AssertionError("invalid key arms were accepted")

    # Pack/key cross-checks and CSV neutralisation.
    good_results = [
        {"tool": TOOL, "version": VERSION, "pack": "real", "tester": "T1", "order": ["x", "y"]}
    ]
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "out"
        try:
            score(good_results, {"id": "real", "items": [{"id": "other"}]}, out)
        except ValueError as exc:
            assert "do not rank" in str(exc), exc
        else:
            raise AssertionError("fabricated items were accepted against a pack")
        try:
            score(good_results, None, out, {"pack": "OTHER", "pairs": {}, "arms": {}})
        except ValueError as exc:
            assert "belongs to pack" in str(exc), exc
        else:
            raise AssertionError("a wrong-pack key was accepted")
        paired = [{**good_results[0], "pairs": [{"id": "p1", "choice": "a"}]}]
        try:
            score(
                paired,
                {"id": "real", "items": [{"id": "x"}, {"id": "y"}], "pairs": []},
                out,
            )
        except ValueError as exc:
            assert "not in this pack" in str(exc), exc
        else:
            raise AssertionError("pairs against an empty-pairs pack were accepted")
        # A key that does not cover the result pairs must not score arms 0-0.
        pack_with_pair = {
            "id": "real",
            "items": [{"id": "x"}, {"id": "y"}],
            "pairs": [{"id": "p1"}],
        }
        try:
            score(paired, pack_with_pair, out, {"pack": "real", "pairs": {}, "arms": {}})
        except ValueError as exc:
            assert "does not cover" in str(exc), exc
        else:
            raise AssertionError("a key missing a result pair was accepted")
        try:
            score(
                paired,
                pack_with_pair,
                out,
                {
                    "pack": "real",
                    "pairs": {
                        "p1": {"a": "left", "b": "right"},
                        "p2": {"a": "left", "b": "right"},
                    },
                    "arms": {},
                },
            )
        except ValueError as exc:
            assert "do not match this pack" in str(exc), exc
        else:
            raise AssertionError("a key with pairs outside the pack was accepted")
        # Invented weakest-line evidence outside the pack lines is refused.
        lined_pack = {
            "id": "real",
            "items": [
                {"id": "x", "lines": ["one", "two"]},
                {"id": "y", "lines": ["three", "four"]},
            ],
        }
        invented = [{**good_results[0], "cuts": {"x": {"index": 9999, "text": "invented"}}}]
        try:
            score(invented, lined_pack, out)
        except ValueError as exc:
            assert "out of range" in str(exc), exc
        else:
            raise AssertionError("an out-of-range cut index was accepted")
        pair_pack = {
            "id": "real",
            "items": [{"id": "x"}, {"id": "y"}],
            "pairs": [{"id": "p1", "a": {"lines": ["only"]}, "b": {"lines": ["one", "two"]}}],
        }
        bad_pair_cut = [
            {
                **good_results[0],
                "pairs": [{"id": "p1", "choice": "a", "cuts": {"a": {"index": 5, "text": "nope"}}}],
            }
        ]
        try:
            score(bad_pair_cut, pair_pack, out)
        except ValueError as exc:
            assert "out of range" in str(exc), exc
        else:
            raise AssertionError("an out-of-range pair cut index was accepted")
        # In-range index with invented text is still invented evidence.
        invented_text = [{**good_results[0], "cuts": {"x": {"index": 0, "text": "invented"}}}]
        try:
            score(invented_text, lined_pack, out)
        except ValueError as exc:
            assert "does not match" in str(exc), exc
        else:
            raise AssertionError("a cut with invented text was accepted")
        # A cut without an integer index, or at a blank pack line, is refused.
        no_index = [{**good_results[0], "cuts": {"x": {"text": "one"}}}]
        try:
            score(no_index, lined_pack, out)
        except ValueError as exc:
            assert "integer index" in str(exc), exc
        else:
            raise AssertionError("a cut without an index was accepted")
        blank_pack = {
            "id": "real",
            "items": [
                {"id": "x", "lines": ["one", "", "three"]},
                {"id": "y", "lines": ["four", "five"]},
            ],
        }
        blank_cut = [{**good_results[0], "cuts": {"x": {"index": 1, "text": ""}}}]
        try:
            score(blank_cut, blank_pack, out)
        except ValueError as exc:
            assert "does not match" in str(exc), exc
        else:
            raise AssertionError("a cut at a blank pack line was accepted")
        # An arms-only key (no pairs) still scores ranking-only results.
        arms_only = score(
            good_results,
            {"id": "real", "items": [{"id": "x"}, {"id": "y"}]},
            out,
            {"pack": "real", "arms": {"left": "L", "right": "R"}},
        )
        assert arms_only["ranks"], arms_only
        csv_path = Path(tmp) / "cuts.csv"
        write_csv(csv_path, [{"item": "=cmd|calc", "text": "plain"}], ["item", "text"])
        assert csv_path.read_text(encoding="utf-8").splitlines()[1].startswith("'=cmd"), (
            csv_path.read_text(encoding="utf-8")
        )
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
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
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
