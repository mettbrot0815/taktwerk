"""Decode the returned round-2 packs and score the blind test.

The listener edits only the answer block and returns the file. This script reads
whatever filenames came back, groups them by the declared `Listener:` code,
checks that the stimuli section is byte-identical to the pack the key was built
from, and scores the choices against the key.

Usage:
    python decode.py --packs out/blind-test-r2/packs \
        --submissions out/blind-test-r2/submissions \
        --key out/blind-test-r2/key.json \
        --expect-key-sha256 <hash> --json out/blind-test-r2/result.json
    python decode.py --self-test
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from r2lib import (  # noqa: E402
    ANSWER_HEADER,
    BRIEF_ORDER,
    CASES,
    EXPECTED_LINES,
    band,
    binom_upper,
    build_key,
    build_pack,
    normalise,
    parse_answer,
    sha256_text,
    split_pack,
    wilson,
)


class DecodeError(Exception):
    pass


def collect_submissions(folder: Path) -> tuple[dict[str, dict], list[str]]:
    found: dict[str, dict] = {}
    warnings: list[str] = []
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.suffix.lower() not in (".md", ".txt"):
            continue
        try:
            text = path.read_text(encoding="utf-8-sig")
            parsed = parse_answer(text)
        except (UnicodeDecodeError, ValueError) as exc:
            warnings.append(f"{path.name}: skipped ({exc})")
            continue
        listener = parsed["listener"]
        if not listener:
            warnings.append(f"{path.name}: skipped (no Listener: line)")
            continue
        if not parsed["choices"]:
            warnings.append(f"{path.name}: skipped (no choice lines)")
            continue
        if listener in found:
            raise DecodeError(
                f"{listener}: two returned files ({found[listener]['path'].name}, {path.name})"
            )
        found[listener] = {"path": path, "text": text, "parsed": parsed}
    return found, warnings


def score(
    packs: Path,
    submissions: Path,
    key_path: Path,
    expect_hash: str | None,
    allow_answer_only: bool = False,
) -> dict:
    raw = key_path.read_bytes()
    key_hash = hashlib.sha256(raw).hexdigest().upper()
    if expect_hash and key_hash != expect_hash.strip().upper():
        raise DecodeError(f"key hash {key_hash} does not match the commitment {expect_hash}")
    key = json.loads(raw.decode("utf-8"))
    if not packs.exists():
        raise DecodeError(f"pack folder not found: {packs}")

    found, warnings = collect_submissions(
        submissions if submissions.is_dir() else submissions.parent
    )
    rows = []
    missing = [x for x in key["listeners"] if x not in found]
    if missing:
        raise DecodeError(f"missing returned files for: {', '.join(missing)}")

    for listener in key["listeners"]:
        entry = found[listener]
        parsed = entry["parsed"]
        text = entry["text"]
        pack_path = packs / f"{listener}.md"
        if not pack_path.exists():
            raise DecodeError(f"{listener}: pack file missing: {pack_path}")
        pack_text = pack_path.read_text(encoding="utf-8")
        expected = key["packs"][listener]["sha256"]
        pack_stimuli, _ = split_pack(pack_text)
        if sha256_text(pack_stimuli) != expected:
            raise DecodeError(
                f"{listener}: the pack file does not match the key; rebuild the packs"
            )
        verified = parsed["mode"] == "file"
        if verified:
            if normalise(text).count(ANSWER_HEADER) != 1:
                raise DecodeError(f"{listener}: answer heading missing or duplicated")
            stimuli, _ = split_pack(text)
            actual = sha256_text(stimuli)
            if actual != expected:
                raise DecodeError(
                    f"{listener}: the stimuli section was edited "
                    f"(hash {actual[:12]} != {expected[:12]})"
                )
        elif not allow_answer_only:
            raise DecodeError(
                f"{listener}: only the answer block came back; "
                "rerun with --allow-answer-only to accept it"
            )
        if parsed["listener"] != listener:
            raise DecodeError(f"{listener}: file declares {parsed['listener']}")
        if parsed["problems"]:
            raise DecodeError(f"{listener}: " + "; ".join(parsed["problems"]))
        absent = [case for case in CASES if case not in parsed["choices"]]
        if absent:
            raise DecodeError(f"{listener}: no choice for {', '.join(absent)}")
        for case in CASES:
            side = parsed["choices"][case]
            side_arm = key["listeners"][listener][case][f"set_{side.lower()}_arm"]
            rows.append(
                {
                    "listener": listener,
                    "case": case,
                    "choice": side,
                    "chosen_arm": side_arm,
                    "skill": side_arm == "A",
                    "confidence": parsed["confidence"].get(case),
                    "source": entry["path"].name,
                    "stimuli_verified": verified,
                }
            )

    total = sum(1 for row in rows if row["skill"])
    n = len(rows)
    per_listener = {
        x: sum(1 for r in rows if r["listener"] == x and r["skill"]) for x in key["listeners"]
    }
    per_brief = {c: sum(1 for r in rows if r["case"] == c and r["skill"]) for c in CASES}
    high = [r for r in rows if r["confidence"] == 3]
    low, high_ci = wilson(total, n)
    return {
        "key_sha256": key_hash,
        "key_seed": key.get("seed"),
        "n": n,
        "total": total,
        "band": band(total),
        "p_one_sided": binom_upper(total, n),
        "wilson95": [round(low, 4), round(high_ci, 4)],
        "per_listener": per_listener,
        "per_brief": per_brief,
        "confidence_3": {
            "n": len(high),
            "skill": sum(1 for r in high if r["skill"]),
        },
        "stimuli_verified": {
            x: all(r["stimuli_verified"] for r in rows if r["listener"] == x)
            for x in key["listeners"]
        },
        "rows": rows,
        "warnings": warnings,
    }


def report(result: dict) -> str:
    lines = ["listener " + " ".join(f"{c:>4}" for c in CASES) + "  total"]
    for listener, per_case in _by_listener(result).items():
        lines.append(
            listener
            + " ".join(f"{'S' if per_case[c] else '.':>4}" for c in CASES)
            + f"  {sum(per_case.values())}/5"
        )
    lines.append("")
    lines.append(f"total {result['total']}/{result['n']}  p={result['p_one_sided']:.4f}")
    lines.append(f"band  {result['band']}")
    return "\n".join(lines)


def _by_listener(result: dict) -> dict[str, dict[str, bool]]:
    out: dict[str, dict[str, bool]] = {}
    for row in result["rows"]:
        out.setdefault(row["listener"], {})[row["case"]] = row["skill"]
    return out


def self_test() -> int:
    briefs = json.loads((Path(__file__).with_name("briefs.json")).read_text(encoding="utf-8"))
    key = build_key(1234, briefs, "test/model", "test-commit")
    clean = {}
    for case in CASES:
        for arm in ("A", "B"):
            for n in (1, 2, 3):
                tag = f"{case}-{arm}{n}"
                clean[tag] = "\n".join(
                    f"{tag} line {i}" for i in range(1, EXPECTED_LINES[case] + 1)
                )
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        packs = root / "packs"
        packs.mkdir()
        key["packs"] = {}
        for listener in key["listeners"]:
            pack, stimuli = build_pack(
                listener, BRIEF_ORDER[listener], briefs, key["listeners"][listener], clean
            )
            (packs / f"{listener}.md").write_text(pack, encoding="utf-8")
            key["packs"][listener] = {"sha256": sha256_text(stimuli)}
        key_path = root / "key.json"
        key_path.write_text(json.dumps(key), encoding="utf-8")

        submissions = root / "submissions"
        submissions.mkdir()
        pairs = [(x, c) for x in key["listeners"] for c in key["brief_order"][x]]
        targets = {}
        for index, (listener, case) in enumerate(pairs):
            side = "A" if key["listeners"][listener][case]["set_a_arm"] == "A" else "B"
            if index >= 7:
                side = "B" if side == "A" else "A"
            targets.setdefault(listener, {})[case] = side
        for listener, choices in targets.items():
            text = (packs / f"{listener}.md").read_text(encoding="utf-8")
            for case, side in choices.items():
                text = re.sub(rf"^{case}: _", f"{case}: **{side}**", text, count=1, flags=re.M)
            (submissions / f"{listener}.md").write_text(text, encoding="utf-8")

        result = score(packs, submissions, key_path, None)
        assert result["total"] == 7, result["total"]
        assert result["n"] == 15
        assert result["band"] == "no superiority claim", result["band"]
        assert 0 < result["p_one_sided"] < 1

        tampered = submissions / "T04.md"
        text = tampered.read_text(encoding="utf-8").replace("B01-A1 line 1", "B01-A1 line X", 1)
        tampered.write_text(text, encoding="utf-8")
        try:
            score(packs, submissions, key_path, None)
        except DecodeError as exc:
            assert "edited" in str(exc), exc
        else:
            raise AssertionError("tampered stimuli were not rejected")
        text = (packs / "T04.md").read_text(encoding="utf-8")
        for case, side in targets["T04"].items():
            text = re.sub(rf"^{case}: _", f"{case}: {side.lower()}", text, count=1, flags=re.M)
        tampered.write_text(text, encoding="utf-8")
        result = score(packs, submissions, key_path, None)
        assert result["total"] == 7

        # answer-only fallback: refused by default, accepted on request, and
        # recorded as unverified
        (submissions / "T05.md").unlink()
        answer_only = "Listener: T05\n\n" + "\n".join(
            f"{case}: {side}" for case, side in targets["T05"].items()
        )
        (submissions / "T05-answer.txt").write_text(answer_only + "\n", encoding="utf-8")
        try:
            score(packs, submissions, key_path, None)
        except DecodeError as exc:
            assert "answer block" in str(exc), exc
        else:
            raise AssertionError("answer-only file was accepted without the flag")
        result = score(packs, submissions, key_path, None, allow_answer_only=True)
        assert result["total"] == 7
        assert result["stimuli_verified"]["T05"] is False
        assert result["stimuli_verified"]["T04"] is True

        assert parse_answer("Listener: T04\n" + ANSWER_HEADER + "\nB01: **A**\n")["choices"] == {
            "B01": "A"
        }
    print("self-test ok")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--packs", default="out/blind-test-r2/packs")
    ap.add_argument("--submissions", default="out/blind-test-r2/submissions")
    ap.add_argument("--key", default="out/blind-test-r2/key.json")
    ap.add_argument("--expect-key-sha256", default="")
    ap.add_argument(
        "--allow-answer-only",
        action="store_true",
        help="accept a reply that carries only the declared listener and the choices",
    )
    ap.add_argument("--json", default="")
    ap.add_argument("--self-test", action="store_true")
    opts = ap.parse_args()
    if opts.self_test:
        return self_test()
    try:
        result = score(
            Path(opts.packs),
            Path(opts.submissions),
            Path(opts.key),
            opts.expect_key_sha256 or None,
            allow_answer_only=opts.allow_answer_only,
        )
    except DecodeError as exc:
        print(f"cannot score: {exc}")
        return 2
    print(report(result))
    unverified = [x for x, ok in result["stimuli_verified"].items() if not ok]
    if unverified:
        print("answer-only, stimuli not verifiable: " + ", ".join(unverified))
    if result["warnings"]:
        print("\nwarnings: " + "; ".join(result["warnings"]))
    if opts.json:
        Path(opts.json).write_text(
            json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )
        print(f"wrote {opts.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
