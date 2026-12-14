#!/usr/bin/env python3
"""Build a blind same-brief A/B pack and its hidden key.

Usage:
  python make_pairs_pack.py --spec pairs.json
  python make_pairs_pack.py --spec pairs.json --out dist/pairs --seed <private>
  python make_pairs_pack.py --self-test

The spec:

  {
    "id": "gate-2026-12",
    "title": "Taktwerk — blinder A/B-Test",
    "intro": "Zwei Texte zum selben Brief. Welcher ist besser?",
    "arms": {"left": "Taktwerk", "right": "Baseline"},
    "pairs": [
      {"id": "b01", "brief": "W02 Arbeitszeit",
       "left": ["…"], "right": ["…"]}
    ]
  }

Each pair is randomly assigned to A/B with the seed. The HTML shows only A/B;
`key.json` maps A/B back to left/right and is kept outside the form. Score with
`score_rankings.py --key key.json`.

Maintainer tooling only; stdlib only; no network.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import tempfile
from datetime import date
from pathlib import Path

import make_pack

HERE = Path(__file__).resolve().parent


def lines_of(value) -> list[str]:
    if isinstance(value, str):
        return [line.strip() for line in value.splitlines() if line.strip()]
    if isinstance(value, list):
        if not all(isinstance(line, str) for line in value):
            raise ValueError("each side must be a list of string lines or a block of text")
        return [line.strip() for line in value if line.strip()]
    raise ValueError("each side must be a list of lines or a block of text")


def build(
    spec: dict, out_dir: Path, seed: int, key_out: Path | None = None
) -> tuple[Path, Path, Path]:
    if not isinstance(spec, dict):
        raise ValueError("spec must be a JSON object")
    pairs = spec.get("pairs")
    if not isinstance(pairs, list):
        raise ValueError("spec pairs must be a list")
    if len(pairs) < 2:
        raise ValueError("spec needs at least two pairs")
    rng = random.Random(seed)
    pack_pairs = []
    key_pairs = {}
    seen = set()
    for pair in pairs:
        if not isinstance(pair, dict):
            raise ValueError("every pair must be an object")
        pair_id = str(pair.get("id") or "").strip()
        if not pair_id:
            raise ValueError("every pair needs an id")
        if pair_id in seen:
            raise ValueError(f"duplicate pair id {pair_id!r}")
        seen.add(pair_id)
        left = lines_of(pair.get("left"))
        right = lines_of(pair.get("right"))
        if not left or not right:
            raise ValueError(f"pair {pair_id!r} needs text on both sides")
        flip = rng.random() < 0.5
        a_side, b_side = ("right", "left") if flip else ("left", "right")
        pack_pairs.append(
            {
                "id": pair_id,
                "context": str(pair.get("brief") or ""),
                "a": {"label": "A", "lines": right if flip else left},
                "b": {"label": "B", "lines": left if flip else right},
            }
        )
        key_pairs[pair_id] = {"a": a_side, "b": b_side}

    arms = spec.get("arms") or {"left": "left", "right": "right"}
    if not isinstance(arms, dict) or not all(
        isinstance(arms.get(side), str) and arms.get(side) for side in ("left", "right")
    ):
        raise ValueError("spec arms must name string labels for left and right")
    pack = {
        "id": str(spec.get("id") or f"pairs-{date.today().isoformat()}"),
        "title": str(spec.get("title") or "Taktwerk — blinder A/B-Test"),
        "intro": str(
            spec.get("intro")
            or "Zwei Texte zum selben Brief. Entscheide, welcher besser ist; "
            "sortiere nicht nach Thema."
        ),
        "items": [],
        "pairs": pack_pairs,
    }
    make_pack.validate(pack)
    html = make_pack.render(pack)
    key = {"pack": pack["id"], "seed": seed, "arms": arms, "pairs": key_pairs}

    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "rank.html"
    pack_path = out_dir / "pack.json"
    # The key never lives inside the distributable form folder by default:
    # it lands in a sibling "<form>-key" directory next to it.
    key_path = key_out or (out_dir.parent / f"{out_dir.name}-key" / "key.json")
    resolved_key = key_path.resolve()
    resolved_out = out_dir.resolve()
    if resolved_key == resolved_out or resolved_out in resolved_key.parents:
        raise ValueError("key file must not be inside the form output folder")
    key_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(html, encoding="utf-8", newline="\n")
    pack_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    key_path.write_text(json.dumps(key, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return html_path, pack_path, key_path


def self_test() -> int:
    spec = {
        "id": "test",
        "arms": {"left": "Taktwerk", "right": "Baseline"},
        "pairs": [
            {"id": "b01", "brief": "W02", "left": ["links eins"], "right": ["rechts eins"]},
            {
                "id": "b02",
                "brief": "W01",
                "left": "links zwei\nlinks drei",
                "right": ["rechts zwei"],
            },
        ],
    }
    with tempfile.TemporaryDirectory() as tmp:
        form_dir = Path(tmp) / "form"
        html_path, pack_path, key_path = build(spec, form_dir, seed=13)
        assert html_path.is_file() and pack_path.is_file() and key_path.is_file()
        assert key_path.parent == Path(tmp) / "form-key", key_path
        assert form_dir not in key_path.parents
        key = json.loads(key_path.read_text(encoding="utf-8"))
        assert key["arms"] == {"left": "Taktwerk", "right": "Baseline"}
        assert set(key["pairs"]) == {"b01", "b02"}
        assert all(set(side) == {"a", "b"} for side in key["pairs"].values())
        assert all(
            value in ("left", "right") for side in key["pairs"].values() for value in side.values()
        )
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
        assert [pair["a"]["label"] for pair in pack["pairs"]] == ["A", "A"]
        assert "Baseline" not in pack_path.read_text(encoding="utf-8")
        assert "Taktwerk" not in json.dumps(pack["pairs"], ensure_ascii=False)
        nested = {
            **spec,
            "pairs": [
                {"id": "b01", "left": [["x"]], "right": ["y"]},
                {"id": "b02", "left": ["y"], "right": ["z"]},
            ],
        }
        try:
            build(nested, Path(tmp) / "nested", seed=13)
        except ValueError as exc:
            assert "string lines" in str(exc), exc
        else:
            raise AssertionError("nested list lines were accepted")
        try:
            build({"pairs": "nope"}, Path(tmp) / "bad", seed=13)
        except ValueError as exc:
            assert "must be a list" in str(exc), exc
        else:
            raise AssertionError("string-shaped pairs were accepted")
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path)
    parser.add_argument("--out", type=Path, default=Path("dist") / "pairs")
    parser.add_argument(
        "--key-out",
        type=Path,
        default=None,
        help="key file path (default: sibling <out>-key/key.json, outside the form)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="private seed for the A/B assignment; required unless --self-test",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    if not args.spec:
        parser.error("--spec is required")
    if args.seed is None:
        parser.error("--seed is required for a real build; do not commit it")
    try:
        spec = json.loads(args.spec.read_text(encoding="utf-8"))
        html_path, pack_path, key_path = build(spec, args.out, args.seed, args.key_out)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"form: {html_path}")
    print(f"pack: {pack_path}")
    print(f"key:  {key_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
