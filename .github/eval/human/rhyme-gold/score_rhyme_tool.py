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
sys.path.insert(0, str(ROOT / "skills" / "taktwerk" / "scripts"))

import rhyme_lab  # noqa: E402

LABELS = ("perfect", "near", "assonance", "stem", "suffix", "not")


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


def _plain_str(value: object) -> str | None:
    """Plain-str copy of a real str value, else None.

    `__class__`-spoofed objects pass isinstance but are not str storage;
    str.__str__ on them raises TypeError, which must not leak. The
    isinstance itself is inside the try: a `__class__` property that
    raises must not leak either.
    """
    try:
        if not isinstance(value, str):
            return None
        return str.__str__(value)
    except Exception:
        return None


def _is_str(value: object) -> bool:
    """Guarded isinstance(str): a raising `__class__` reads as not-str."""
    try:
        return isinstance(value, str)
    except Exception:
        return False


def _safe_repr(value: object) -> str:
    try:
        # Plain-normalize: a __repr__ returning a str subclass with a
        # hostile __format__ must not defeat the error being built.
        return str.__str__(repr(value))
    except Exception:
        return object.__repr__(value)


def read_csv(path: Path, required: tuple[str, ...] = ()) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"{path}: empty CSV (no header row)")
        missing = [name for name in required if name not in reader.fieldnames]
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        return list(reader)


def load_labels(path: Path | None) -> dict[str, str]:
    if path is None or not path.exists():
        return {}
    out: dict[str, str] = {}
    seen: set[str] = set()
    for row in read_csv(path, required=("id", "label")):
        pair_id = (row.get("id") or "").strip()
        label = (row.get("label") or "").strip().lower()
        if not pair_id:
            if any((value or "").strip() for value in row.values()):
                raise ValueError(f"{path}: row without an id: {row!r}")
            continue
        if pair_id in seen:
            raise ValueError(f"{path}: duplicate id {pair_id!r}")
        seen.add(pair_id)
        if not label:
            continue  # blank template row
        if label not in LABELS:
            raise ValueError(f"{path}: {pair_id} has unknown label {label!r}")
        out[pair_id] = label
    return out


def predict(pair_a: str, pair_b: str, backend=None) -> str:
    """Map the current tool output to one of the six human labels.

    `echo` is a spelling heuristic and is used before the phonetic comparison.
    Stem and suffix are therefore supported only while that heuristic remains
    in the scorer; the IPA path alone cannot predict them.
    """
    if pair_a.casefold() == pair_b.casefold():
        return "not"  # rubric: a repeated word is not a rhyme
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
    if (
        result == "exact"
        and left["stress"] != "unknown"
        and right["stress"] != "unknown"
        and left["stress"] != right["stress"]
    ):
        return "near"  # primary vs secondary is the weaker claim, never perfect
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
    seen: set[str] = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError(f"pair row must be an object: {_safe_repr(row)}")
        # Capture the id first (guarded), validate it, then capture the
        # remaining fields under the pair-named wrap: hostile mappings
        # must not mask the missing-id / duplicate errors.
        try:
            raw_id = row.get("id")
        except Exception as exc:
            raise ValueError(f"row lookup failed ({_safe_repr(exc)})") from exc
        plain_id = _plain_str(raw_id)
        pair_id = plain_id.strip() if plain_id is not None else ""
        if not pair_id:
            raise ValueError(f"pair row without an id: {_safe_repr(row)}")
        if pair_id in seen:
            raise ValueError(f"duplicate pair id {pair_id!r}")
        seen.add(pair_id)
        # Capture remaining row fields exactly once, plain-normalized via
        # str.__str__ (bypasses overridden __str__/__eq__/__getitem__):
        # hostile mappings/values must not smuggle a second answer in.
        try:
            raw_stratum = row.get("stratum")
            raw_a = row.get("pair_a")
            raw_b = row.get("pair_b")
        except Exception as exc:
            raise ValueError(f"pair {pair_id!r}: row lookup failed ({_safe_repr(exc)})") from exc
        plain_stratum = _plain_str(raw_stratum)
        stratum = plain_stratum.strip().lower() if plain_stratum is not None else ""
        raw_a = _plain_str(raw_a)
        raw_b = _plain_str(raw_b)
        # Capture presence and label exactly once: a mapping whose get /
        # __contains__ change answers between calls must not smuggle a
        # second, spoofed label into the fallback below.
        try:
            present = pair_id in truth
            label = truth.get(pair_id) if present else None
        except Exception as exc:
            raise ValueError(f"pair {pair_id!r}: truth lookup failed ({_safe_repr(exc)})") from exc
        label_is_str = _is_str(label)
        if label_is_str:
            plain_label = _plain_str(label)
            if plain_label is None:
                # Claimed str but no str storage: fail closed by name
                # rather than downgrading to the author's stratum.
                raise ValueError(f"pair {pair_id!r}: unknown expected category {_safe_repr(label)}")
            label = plain_label  # plain str: subclass hooks cannot spoof
        # Truthiness is read exactly once: a stateful label must not be
        # re-interrogated by the fallback below.
        if label_is_str:
            label_blank = not _strip_invisible(label)
            label_truthy = bool(label)
        elif label is None:
            label_blank = True
            label_truthy = False
        else:
            try:
                label_truthy = bool(label)
            except Exception as exc:
                raise ValueError(
                    f"pair {pair_id!r}: unknown expected category {_safe_repr(label)}"
                ) from exc
            label_blank = not label_truthy
        present_blank = present and label_blank
        words_blank = not (
            isinstance(raw_a, str)
            and isinstance(raw_b, str)
            and _has_visible(raw_a)
            and _has_visible(raw_b)
        )
        if stratum == "anchor" and (not present or (present_blank and words_blank)):
            continue  # template row: never scored, junk words and all
        validated_label: str | None = None
        if present and not present_blank:
            try:
                # Type first: a non-str label never reaches eq comparison,
                # so eq-spoofing objects cannot pass as a valid category.
                label_invalid = not isinstance(label, str) or label not in LABELS
            except Exception:
                label_invalid = True
            if label_invalid:
                # Name the invalid label itself, ahead of word validation.
                raise ValueError(f"pair {pair_id!r}: unknown expected category {_safe_repr(label)}")
            validated_label = label
        if not isinstance(raw_a, str) or not isinstance(raw_b, str):
            raise ValueError(f"pair {pair_id!r} needs pair_a and pair_b strings")
        pair_a = _strip_invisible(raw_a)
        pair_b = _strip_invisible(raw_b)
        if not _has_visible(pair_a) or not _has_visible(pair_b):
            raise ValueError(f"pair {pair_id!r} needs non-empty pair_a and pair_b strings")
        want = (
            validated_label if validated_label is not None else (label if label_truthy else stratum)
        )
        if not isinstance(want, str) or want not in LABELS:
            # Anchor rows without a truth label already continued above;
            # reaching here means truth itself carries an invalid label.
            raise ValueError(f"pair {pair_id!r}: unknown expected category {_safe_repr(want)}")
        got = predict(pair_a, pair_b, backend)
        predictions.append((want, got))
        if want != got:
            errors.append(
                {
                    "id": pair_id,
                    "pair_a": pair_a,
                    "pair_b": pair_b,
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
    metric = {
        "expected": "Agreement with expected category",
        "adjudicated": "Accuracy",
        "mixed": "Agreement (mixed ground truth)",
    }[truth_kind]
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
    assert predict("bist", "bist") == "not"  # rubric: repeated word is not a rhyme
    mixed_backend = {"Haus": "ˈhaʊs", "Maus": "ˌmaʊs"}
    assert predict("Haus", "Maus", lambda w: mixed_backend[w]) == "near"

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

    # Loader boundary: BOM parses, duplicates and unknown labels are refused.
    import tempfile

    header = "id,pair_a,pair_b,label\n"
    with tempfile.TemporaryDirectory() as tmp:
        bom = Path(tmp) / "bom.csv"
        bom.write_text(header + "p1,Haus,Maus,perfect\n", encoding="utf-8-sig")
        assert load_labels(bom) == {"p1": "perfect"}
        dup = Path(tmp) / "dup.csv"
        dup.write_text(header + "p1,Haus,Maus,perfect\np1,Haus,Maus,near\n", encoding="utf-8")
        try:
            load_labels(dup)
        except ValueError as exc:
            assert "duplicate" in str(exc), exc
        else:
            raise AssertionError("duplicate labels were accepted")
        bad = Path(tmp) / "bad.csv"
        bad.write_text(header + "p1,Haus,Maus,banana\n", encoding="utf-8")
        try:
            load_labels(bad)
        except ValueError as exc:
            assert "unknown label" in str(exc), exc
        else:
            raise AssertionError("unknown label was accepted")
        try:
            score([{"id": "p1", "pair_a": "Haus", "pair_b": "Maus", "stratum": "banana"}], {})
        except ValueError as exc:
            assert "unknown expected" in str(exc), exc
        else:
            raise AssertionError("unknown stratum was accepted")
        # A label-less adjudication file is an error, not a silent fallback
        # to the author's stratum.
        no_label = Path(tmp) / "nolabel.csv"
        no_label.write_text("id,comment\np1,x\n", encoding="utf-8")
        try:
            load_labels(no_label)
        except ValueError as exc:
            assert "missing columns" in str(exc), exc
        else:
            raise AssertionError("adjudication without a label column was accepted")
        # Whitespace around a pair id must not hide the native label.
        spaced = score(
            [{"id": "p1 ", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
            {"p1": "not"},
        )
        assert spaced["total"] == 1 and spaced["correct"] == 0, spaced
        assert spaced["errors"][0]["truth"] == "not", spaced
        try:
            score([{"id": "p9", "pair_a": "  ", "pair_b": "Maus", "stratum": "perfect"}], {})
        except ValueError as exc:
            assert "pair_a" in str(exc), exc
        else:
            raise AssertionError("a blank pair_a was scored")
        # Blank anchor/template rows are skipped before word validation.
        anchored = score([{"id": "p9", "pair_a": " ", "pair_b": "", "stratum": "anchor"}], {})
        assert anchored["total"] == 0, anchored
        # A falsy truth label counts as no label for the template skip.
        falsy_anchor = score(
            [{"id": "p9", "pair_a": " ", "pair_b": "", "stratum": "anchor"}], {"p9": ""}
        )
        assert falsy_anchor["total"] == 0, falsy_anchor
        # Invisible-only labels also count as blank for template rows.
        invisible_anchor = score(
            [{"id": "p9", "pair_a": " ", "pair_b": "", "stratum": "anchor"}],
            {"p9": "\u200b"},
        )
        assert invisible_anchor["total"] == 0, invisible_anchor
        # A present-but-blank label on a REAL anchor pair is an error.
        for blank_label in ("", " ", "\u200b", 0):
            try:
                score(
                    [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "anchor"}],
                    {"p9": blank_label},
                )
            except ValueError as exc:
                assert "unknown expected" in str(exc), exc
            else:
                raise AssertionError("present-blank anchor label was silently dropped")
        # A truthy invalid label is named before word validation fires.
        try:
            score(
                [{"id": "p9", "pair_a": " ", "pair_b": "", "stratum": "anchor"}],
                {"p9": True},
            )
        except ValueError as exc:
            assert "unknown expected category True" in str(exc), exc
        else:
            raise AssertionError("truthy invalid anchor label was not named")

        class _BadBool:
            def __bool__(self) -> bool:
                raise RuntimeError("boom")

        try:
            score(
                [{"id": "p9", "pair_a": " ", "pair_b": "", "stratum": "anchor"}],
                {"p9": _BadBool()},
            )
        except ValueError as exc:
            assert "unknown expected category" in str(exc), exc
        else:
            raise AssertionError("bool-raising label leaked a RuntimeError")

        class _BadEq:
            def __bool__(self) -> bool:
                return True

            def __eq__(self, other: object) -> bool:
                raise RuntimeError("eq-boom")

        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
                {"p9": _BadEq()},
            )
        except ValueError as exc:
            assert "unknown expected category" in str(exc), exc
        else:
            raise AssertionError("eq-raising label leaked a RuntimeError")

        class _BadRepr:
            def __bool__(self) -> bool:
                return True

            def __repr__(self) -> str:
                raise RuntimeError("repr-boom")

        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
                {"p9": _BadRepr()},
            )
        except ValueError as exc:
            assert "unknown expected category" in str(exc), exc
        else:
            raise AssertionError("repr-raising label leaked a RuntimeError")

        class _EqPerfect:
            def __bool__(self) -> bool:
                return True

            def __eq__(self, other: object) -> bool:
                return other == "perfect"

        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
                {"p9": _EqPerfect()},
            )
        except ValueError as exc:
            assert "unknown expected category" in str(exc), exc
        else:
            raise AssertionError("eq-spoofing label was scored as perfect")

        class _EvilStr(str):
            def __eq__(self, other: object) -> bool:
                return other == "perfect"

            __hash__ = str.__hash__

        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "near"}],
                {"p9": _EvilStr("banana")},
            )
        except ValueError as exc:
            assert "unknown expected category 'banana'" in str(exc), exc
        else:
            raise AssertionError("str-subclass spoof was scored")

        class _StrSpoof(str):
            def __str__(self) -> str:
                return "perfect"

        # __str__ overrides must not rewrite the underlying label value.
        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "near"}],
                {"p9": _StrSpoof("banana")},
            )
        except ValueError as exc:
            assert "unknown expected category 'banana'" in str(exc), exc
        else:
            raise AssertionError("str-spoofed label was accepted")
        spoof_scored = score(
            [{"id": "p9", "pair_a": _StrSpoof("Haus"), "pair_b": "Maus", "stratum": "perfect"}],
            {},
        )
        assert spoof_scored["correct"] == 1 and spoof_scored["errors"] == [], spoof_scored

        class _HostileRow(dict):
            def get(self, key, default=None):  # noqa: ANN001 - hostile row probe
                if key == "stratum":
                    raise RuntimeError("get-boom")
                return super().get(key, default)

        try:
            score(
                [
                    _HostileRow(
                        {"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}
                    )
                ],
                {},
            )
        except ValueError as exc:
            assert "row lookup failed" in str(exc), exc
        else:
            raise AssertionError("hostile row get leaked a RuntimeError")

        class _HostileIdRow(dict):
            def get(self, key, default=None):  # noqa: ANN001 - hostile row probe
                if key == "id":
                    raise RuntimeError("id-get-boom")
                return super().get(key, default)

        try:
            score(
                [
                    _HostileIdRow(
                        {"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}
                    )
                ],
                {},
            )
        except ValueError as exc:
            assert "row lookup failed" in str(exc), exc
        else:
            raise AssertionError("hostile id get leaked a RuntimeError")

        class _BadReprRow(dict):
            def __repr__(self) -> str:
                raise RuntimeError("repr-boom")

        try:
            score([_BadReprRow({"id": "  ", "pair_a": "Haus", "pair_b": "Maus"})], {})
        except ValueError as exc:
            assert "without an id" in str(exc), exc
        else:
            raise AssertionError("repr-raising row leaked a RuntimeError")

        class _EvilFormatStr(str):
            def __format__(self, spec: str = "") -> str:
                raise RuntimeError("format-boom")

        class _EvilReprRow(dict):
            def __repr__(self) -> str:  # type: ignore[override]
                return _EvilFormatStr("spoofed")  # type: ignore[return-value]

        try:
            score([_EvilReprRow({"id": " ", "pair_a": "Haus", "pair_b": "Maus"})], {})
        except ValueError as exc:
            assert "without an id" in str(exc), exc
        else:
            raise AssertionError("evil-format repr leaked a RuntimeError")

        class _SpoofStrObj:
            @property
            def __class__(self):  # type: ignore[override]
                return str

        try:
            score(
                [{"id": _SpoofStrObj(), "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
                {},
            )
        except ValueError as exc:
            assert "without an id" in str(exc), exc
        else:
            raise AssertionError("class-spoofed id leaked a TypeError")
        # A spoofed (storage-less) label fails closed by name instead of
        # silently downgrading to the author's stratum.
        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
                {"p9": _SpoofStrObj()},
            )
        except ValueError as exc:
            assert "unknown expected category" in str(exc), exc
        else:
            raise AssertionError("class-spoofed label was silently scored")

        class _RaisingClass:
            @property
            def __class__(self):  # type: ignore[override]
                raise RuntimeError("class-boom")

        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
                {"p9": _RaisingClass()},
            )
        except ValueError as exc:
            assert "unknown expected category" in str(exc), exc
        else:
            raise AssertionError("raising-__class__ label leaked a RuntimeError")

        class _Flip:
            calls = 0

            def __bool__(self) -> bool:
                type(self).calls += 1
                if type(self).calls == 1:
                    return False
                raise RuntimeError("second-bool-boom")

        flip_scored = score(
            [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
            {"p9": _Flip()},
        )
        assert flip_scored["total"] == 1 and flip_scored["correct"] == 1, flip_scored

        class _SplitDict(dict):
            def __contains__(self, key: object) -> bool:
                return False

            def get(self, key, default=None):  # noqa: ANN001 - hostile mapping probe
                payload = _EqPerfect()
                return payload if payload is not None else default

        # Capture-once: the spoofed second get is never consulted; the row
        # scores against its stratum ("near"), not the spoofed "perfect".
        split_scored = score(
            [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "near"}],
            _SplitDict(),
        )
        assert split_scored["total"] == 1 and split_scored["correct"] == 0, split_scored
        assert split_scored["errors"][0]["truth"] == "near", split_scored

        class _HostileDict(dict):
            def get(self, key, default=None):  # noqa: ANN001 - hostile mapping probe
                raise RuntimeError("get-boom")

        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "perfect"}],
                _HostileDict({"p9": "perfect"}),
            )
        except ValueError as exc:
            assert "truth lookup failed" in str(exc), exc
        else:
            raise AssertionError("hostile truth mapping leaked a RuntimeError")
        # Trailing invisible chars on a word do not change its prediction.
        trailing = score(
            [{"id": "p9", "pair_a": "Haus\u2061", "pair_b": "Maus", "stratum": "perfect"}],
            {},
        )
        assert trailing["total"] == 1 and trailing["correct"] == 1, trailing
        try:
            score(
                [{"id": "p9", "pair_a": "\u2061", "pair_b": "Maus", "stratum": "perfect"}],
                {},
            )
        except ValueError as exc:
            assert "pair_a" in str(exc), exc
        else:
            raise AssertionError("a U+2061-only pair_a was scored")
        try:
            score([{"id": "p9", "pair_a": "\u200b", "pair_b": "Maus", "stratum": "perfect"}], {})
        except ValueError as exc:
            assert "pair_a" in str(exc), exc
        else:
            raise AssertionError("a zero-width pair_a was scored")
        try:
            score(
                [{"id": "p9", "pair_a": "\u200b \u200b", "pair_b": "Maus", "stratum": "perfect"}],
                {},
            )
        except ValueError as exc:
            assert "pair_a" in str(exc), exc
        else:
            raise AssertionError("an interleaved-invisible pair_a was scored")
        # An anchor row WITH an invalid truth label must error, not vanish.
        try:
            score(
                [{"id": "p9", "pair_a": "Haus", "pair_b": "Maus", "stratum": "anchor"}],
                {"p9": "banana"},
            )
        except ValueError as exc:
            assert "unknown expected" in str(exc), exc
        else:
            raise AssertionError("invalid anchor truth label was silently dropped")
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, default=HERE / "pairs.csv")
    parser.add_argument("--adjudication", type=Path, default=None)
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
        rows = read_csv(args.pairs, required=("id", "pair_a", "pair_b"))
        if args.adjudication is None:
            default_adj = HERE / "adjudication.csv"
            adjudicated = load_labels(default_adj) if default_adj.exists() else {}
        elif args.adjudication.exists():
            adjudicated = load_labels(args.adjudication)
        else:
            raise ValueError(f"adjudication file not found: {args.adjudication}")
        data = score(rows, adjudicated, backend)
    except (OSError, KeyError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if adjudicated:
        row_ids = {
            row.get("id").strip()
            for row in rows
            if isinstance(row, dict) and isinstance(row.get("id"), str)
        }
        if row_ids and row_ids <= set(adjudicated):
            report(data, "adjudication.csv (native labels)", predictor, "adjudicated")
        else:
            report(
                data,
                "adjudication.csv (partial) + stratum fallback — NOT pure native accuracy",
                predictor,
                "mixed",
            )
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
