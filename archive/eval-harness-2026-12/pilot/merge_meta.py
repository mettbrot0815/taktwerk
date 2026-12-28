#!/usr/bin/env python3
"""Merge per-worker pilot metadata into one run-meta.json.

Each worker writes its own `--out` directory, so the metadata is scattered.
This script collects every `run-meta.json` under `--root`, adds any existing
rows from `--existing`, deduplicates by tag, sorts, and writes one file.

Usage:
  python merge_meta.py --root ../../../out/blind-test/par \
      --existing ../../../out/blind-test/samples/run-meta.json \
      --out ../../../out/blind-test/samples/run-meta.json
  python merge_meta.py --self-test
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return [data]
    if isinstance(data, list) and all(isinstance(row, dict) for row in data):
        return data
    raise ValueError(f"{path}: metadata must be an object or a list of objects")


_INVISIBLE = (
    "\ufeff\u200b\u200c\u200d\u200e\u200f\u2060\u2061\u2062\u2063\u2064"
    "\u2066\u2067\u2068\u2069\u206a\u206b\u206c\u206d\u206e\u206f\u061c"
)


def _strip_invisible(value: str) -> str:
    """Single-pass end scan over whitespace + invisible format chars."""
    start, end = 0, len(value)
    while start < end and (value[start].isspace() or value[start] in _INVISIBLE):
        start += 1
    while end > start and (value[end - 1].isspace() or value[end - 1] in _INVISIBLE):
        end -= 1
    return value[start:end]


def _add(rows: dict[str, dict], row: dict, source: Path) -> None:
    tag = row.get("tag")
    if tag is None:
        return
    if not isinstance(tag, str):
        raise ValueError(f"{source}: metadata tag must be a string, got {tag!r}")
    tag = _strip_invisible(tag)  # padded tags must not bypass dedup
    if not tag:
        return  # whitespace/invisible-only tag: junk row, skipped
    # Store a normalized copy: the caller's dict is never mutated or aliased.
    try:
        row = copy.deepcopy(row)
    except Exception as exc:  # uncopyable values (locks, handles) in direct calls
        raise ValueError(f"{source}: metadata row cannot be copied ({exc})") from exc
    row["tag"] = tag
    try:
        # No sort_keys: non-string keys serialize the way merge() writes
        # them (converted to strings), so they stay accepted.
        dumped = json.dumps(row, ensure_ascii=False)
    except (TypeError, ValueError, RecursionError) as exc:
        raise ValueError(
            f"{source}: metadata row for tag {tag!r} is not JSON-serializable ({exc})"
        ) from exc

    def _no_duplicate_keys(pairs: list) -> dict:
        obj: dict = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError(f"duplicate JSON key {key!r}")
            obj[key] = value
        return obj

    try:
        # Encoders can collide distinct keys (1 and "1") into duplicate
        # JSON keys; reloading would silently drop the first value.
        json.loads(dumped, object_pairs_hook=_no_duplicate_keys)
    except ValueError as exc:
        raise ValueError(
            f"{source}: metadata row for tag {tag!r} has duplicate JSON keys ({exc})"
        ) from exc
    if tag in rows:

        def _canonical(text: str) -> str:
            return json.dumps(
                json.loads(text, object_pairs_hook=_no_duplicate_keys),
                sort_keys=True,
                ensure_ascii=False,
            )

        try:
            stored_dumped = json.dumps(rows[tag], ensure_ascii=False)
            canonical_stored = _canonical(stored_dumped)
        except (TypeError, ValueError, RecursionError) as exc:
            if "duplicate JSON key" in str(exc):
                raise ValueError(
                    f"{source}: stored row for tag {tag!r} has duplicate JSON keys ({exc})"
                ) from exc
            raise ValueError(
                f"{source}: stored row for tag {tag!r} is not JSON-serializable ({exc})"
            ) from exc
        if canonical_stored != _canonical(dumped):
            raise ValueError(f"duplicate tag {tag!r} with differing rows ({source})")
    rows[tag] = row


def merge(root: Path, existing: Path | None, out: Path) -> list[dict]:
    rows: dict[str, dict] = {}
    if existing:
        for row in read_rows(existing):
            _add(rows, row, existing)
    root_files = sorted(root.glob("*/run-meta.json")) if root.is_dir() else []
    for meta_path in root_files:
        for row in read_rows(meta_path):
            _add(rows, row, meta_path)
    merged = sorted(
        rows.values(),
        key=lambda r: (
            str(r.get("case") or ""),
            str(r.get("arm") or ""),
            r.get("run") if type(r.get("run")) is int else 0,
        ),
    )
    if not merged and out.is_file():
        try:
            existing_rows = read_rows(out)
        except ValueError:
            existing_rows = []
        if existing_rows:
            raise ValueError(
                f"refusing to overwrite {out} ({len(existing_rows)} rows) with an empty merge"
            )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(merged, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return merged


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        par = root / "par"
        (par / "W01-A1").mkdir(parents=True)
        (par / "W01-A1" / "run-meta.json").write_text(
            json.dumps([{"tag": "W01-A1", "case": "W01", "arm": "A", "run": 1}]),
            encoding="utf-8",
        )
        (par / "W02-B1").mkdir(parents=True)
        (par / "W02-B1" / "run-meta.json").write_text(
            json.dumps([{"tag": "W02-B1", "case": "W02", "arm": "B", "run": 1}]),
            encoding="utf-8",
        )
        out = root / "samples" / "run-meta.json"
        merged = merge(par, None, out)
        assert [r["tag"] for r in merged] == ["W01-A1", "W02-B1"]
        assert json.loads(out.read_text(encoding="utf-8"))[1]["tag"] == "W02-B1"
        # A typo'd root must not overwrite the real metadata with [].
        try:
            merge(root / "does-not-exist", None, out)
        except ValueError as exc:
            assert "refusing to overwrite" in str(exc), exc
        else:
            raise AssertionError("empty merge overwrote existing metadata")
        assert json.loads(out.read_text(encoding="utf-8"))
        # Duplicate tags with differing content are an error, not a silent win.
        (par / "W01-A1" / "run-meta.json").write_text(
            json.dumps([{"tag": "W01-A1", "case": "W01", "arm": "A", "run": 1, "model": "other"}]),
            encoding="utf-8",
        )
        clash = root / "clash"
        (clash / "W01-A1").mkdir(parents=True)
        (clash / "W01-A1" / "run-meta.json").write_text(
            json.dumps([{"tag": "W01-A1", "case": "W01", "arm": "A", "run": 1, "model": "mine"}]),
            encoding="utf-8",
        )
        try:
            merge(clash, par / "W01-A1" / "run-meta.json", root / "merged.json")
        except ValueError as exc:
            assert "duplicate tag" in str(exc), exc
        else:
            raise AssertionError("differing duplicate tags were accepted")
        # A string-shaped worker file is a named error, not a crash in row.get.
        bad = root / "bad.json"
        bad.write_text(json.dumps("hello"), encoding="utf-8")
        try:
            read_rows(bad)
        except ValueError as exc:
            assert "must be an object" in str(exc), exc
        else:
            raise AssertionError("string metadata was accepted")
        # An unhashable/non-string tag is a named error, not a TypeError.
        (par / "W02-B1" / "run-meta.json").write_text(
            json.dumps([{"tag": ["W02-B1"], "case": "W02", "arm": "B", "run": 1}]),
            encoding="utf-8",
        )
        try:
            merge(par, None, root / "badtag.json")
        except ValueError as exc:
            assert "must be a string" in str(exc), exc
        else:
            raise AssertionError("non-string metadata tag was accepted")
        # A whitespace-only tag is a junk row, skipped like a missing tag.
        junk: dict[str, dict] = {}
        _add(junk, {"tag": " ", "case": "W01"}, root / "junk.json")
        assert junk == {}, junk
        _add(junk, {"tag": " W01-A1 ", "case": "W01"}, root / "junk.json")
        assert list(junk) == ["W01-A1"], junk
        assert junk["W01-A1"]["tag"] == "W01-A1", junk
        # The clean twin of a padded row is the same row, not a clash.
        _add(junk, {"tag": "W01-A1", "case": "W01"}, root / "junk.json")
        try:
            _add(junk, {"tag": "W01-A1", "case": "W02"}, root / "junk.json")
        except ValueError as exc:
            assert "duplicate tag" in str(exc), exc
        else:
            raise AssertionError("padded duplicate tag was accepted")
        # Invisible-padded tags normalize the same way; invisible-only skip.
        inv: dict[str, dict] = {}
        _add(inv, {"tag": "\u200bW01-A1\u200b", "case": "W01"}, root / "junk.json")
        assert list(inv) == ["W01-A1"] and inv["W01-A1"]["tag"] == "W01-A1", inv
        _add(inv, {"tag": "\u200b", "case": "W01"}, root / "junk.json")
        assert list(inv) == ["W01-A1"], inv
        # Stored rows are copies: mutating the caller's dict afterwards
        # must surface as a differing duplicate, not silently rewrite.
        shared = {"tag": " W02-B1 ", "v": 1}
        _add(inv, shared, root / "junk.json")
        assert shared["tag"] == " W02-B1 ", shared  # caller's row untouched
        shared["v"] = 2
        try:
            _add(inv, shared, root / "junk.json")
        except ValueError as exc:
            assert "duplicate tag" in str(exc), exc
        else:
            raise AssertionError("aliased row mutation was accepted")
        # Unserializable values fail by name at _add time, not as TypeError.
        try:
            _add({}, {"tag": "T", "v": {1, 2}}, root / "junk.json")
        except ValueError as exc:
            assert "JSON-serializable" in str(exc), exc
        else:
            raise AssertionError("unserializable row was accepted")
        # Non-string keys serialize like merge() writes them: accepted, and
        # the string-keyed twin canonicalizes to the same row.
        keyed: dict[str, dict] = {}
        _add(keyed, {"tag": "T", 1: "a"}, root / "junk.json")
        _add(keyed, {"tag": "T", "1": "a"}, root / "junk.json")
        assert list(keyed) == ["T"], keyed
        # A stored row mutated into unserializable shape fails by name.
        keyed["T"]["v"] = {1, 2}
        try:
            _add(keyed, {"tag": "T", "1": "a"}, root / "junk.json")
        except ValueError as exc:
            assert "stored row" in str(exc), exc
        else:
            raise AssertionError("mutated stored row was accepted")
        # A stored row mutated into colliding keys is named as such.
        colliding: dict[str, dict] = {}
        _add(colliding, {"tag": "T", 1: "a"}, root / "junk.json")
        colliding["T"]["1"] = "b"
        try:
            _add(colliding, {"tag": "T", 1: "a"}, root / "junk.json")
        except ValueError as exc:
            assert "duplicate JSON keys" in str(exc) and "stored row" in str(exc), exc
        else:
            raise AssertionError("stored duplicate keys were accepted")
        # Keys that stringify collidingly (1 and "1") must not slip through.
        try:
            _add({}, {"tag": "T", 1: "a", "1": "b"}, root / "junk.json")
        except ValueError as exc:
            assert "duplicate JSON keys" in str(exc), exc
        else:
            raise AssertionError("colliding JSON keys were accepted")
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE / "../../../out/blind-test/par")
    parser.add_argument("--existing", type=Path, default=None)
    parser.add_argument(
        "--out",
        type=Path,
        default=HERE / "../../../out/blind-test/samples/run-meta.json",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        merged = merge(args.root, args.existing, args.out)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"merged {len(merged)} rows into {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
