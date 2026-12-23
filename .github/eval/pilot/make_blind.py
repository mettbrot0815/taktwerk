#!/usr/bin/env python3
"""Build blind scoring packs from pilot samples.

Maintainer tooling for `run_pilot.py`, not part of the skill. Each sample gets a
random four-letter ID; the arm is not recoverable from the pack. The key file
maps IDs back to tags and must not be given to a judge.

A note on blinding. Some runs prepend an agent narration line ("I'll load the
skill first.") or a heading. Those lines are not lyric and one of them names the
method, which would unblind that sample. The filter below therefore drops lines
that match the narration patterns *for every sample alike*; it never edits lyric
text, never drops a line that could be lyric, and the untouched raw answer stays
in `<tag>.md` and `<tag>.jsonl`. State it in the ledger when a sample was hit.

Usage: python make_blind.py --samples ../../../out/pilot --seed <private>
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
import tempfile
from pathlib import Path

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
# Deliberately narrow. A broad "starts with I'll" rule could eat a lyric line;
# these patterns only match an agent announcing that it is about to load a skill.
NARRATION = re.compile(
    r"^(i'?ll (load|read|open|check) (the )?(?:\w+ )?skill\b|"
    r"i (will|am going to) (load|read|open|check) (the )?(?:\w+ )?skill\b|"
    r"loaded the skill\b|"
    r"(lade|ich lade|als nächstes lade ich) (zuerst |jetzt )?(die |den )?skill\b)",
    re.IGNORECASE,
)
SKILL_HEADING = re.compile(r"^#{1,6}\s+.*\b(skill|taktwerk)\b", re.IGNORECASE)


def strip_narration(text: str) -> tuple[str, int]:
    keep, dropped = [], 0
    for line in text.splitlines():
        stripped = line.strip()
        if stripped and (NARRATION.match(stripped) or SKILL_HEADING.match(stripped)):
            dropped += 1
            continue
        keep.append(line.rstrip())
    return "\n".join(keep).strip(), dropped


def resolve_key_path(out: Path, key_out: Path | None) -> Path:
    """Keep the key outside the folder of blind packs."""
    resolved_key = key_out or (out.parent / f"{out.name}-key" / "key.json")
    resolved_out = out.resolve()
    resolved = resolved_key.resolve()
    if resolved == resolved_out or resolved_out in resolved.parents:
        raise ValueError("key file must not be inside the packs output folder")
    return resolved_key


def ensure_output_dir(out: Path, explicit: bool) -> None:
    """Refuse an explicit output folder holding anything but old blind packs."""
    if not explicit:
        return
    if out.exists() and not out.is_dir():
        raise ValueError(f"output path is not a directory: {out}")
    if not out.is_dir():
        return
    unexpected = sorted(
        path.name
        for path in out.iterdir()
        if not (path.is_file() and (path.name.startswith("blind-") or path.name == "key.json"))
    )
    if unexpected:
        raise ValueError(
            "output folder is not empty (only previous blind packs are replaced): "
            + ", ".join(unexpected[:5])
        )


def self_test() -> int:
    text, dropped = strip_narration(
        "I'll load the Taktwerk skill first.\n"
        "## Taktwerk version\n"
        "# Skill geladen\n"
        "Echte Zeile eins\n"
        "I'll load the truck tomorrow\n"
    )
    assert dropped == 3, (text, dropped)
    assert "Echte Zeile eins" in text
    assert "truck" in text
    text, dropped = strip_narration("I'll load the skill first.\n")
    assert text == "" and dropped == 1
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        out = root / "packs"
        assert resolve_key_path(out, None) == root / "packs-key" / "key.json"
        try:
            resolve_key_path(out, out / "key.json")
        except ValueError as exc:
            assert "inside" in str(exc)
        else:
            raise AssertionError("key inside the packs folder was accepted")
        ensure_output_dir(out, explicit=False)
        out.mkdir()
        (out / "blind-W01-forward.md").write_text("old pack", encoding="utf-8")
        (out / "notes.txt").write_text("user file", encoding="utf-8")
        ensure_output_dir(out, explicit=False)
        try:
            ensure_output_dir(out, explicit=True)
        except ValueError as exc:
            assert "not empty" in str(exc) and "notes.txt" in str(exc)
        else:
            raise AssertionError("explicit non-empty output folder was accepted")
        (out / "notes.txt").unlink()
        ensure_output_dir(out, explicit=True)
    print("self-test ok")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--samples", default=".", help="directory holding <tag>.md files")
    ap.add_argument("--out", default=None, help="output directory (default: samples)")
    ap.add_argument(
        "--seed",
        type=int,
        default=None,
        help="private seed for the blind assignment; required unless --self-test",
    )
    ap.add_argument(
        "--key-out",
        type=Path,
        default=None,
        help="key file path (default: sibling <out>-key/key.json, outside the packs)",
    )
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        raise SystemExit(self_test())
    if args.seed is None:
        ap.error("--seed is required for a real build; do not commit it")
    root = Path(args.samples)
    out = Path(args.out or args.samples)
    try:
        key_path = resolve_key_path(out, args.key_out)
        ensure_output_dir(out, args.out is not None)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2) from None
    out.mkdir(parents=True, exist_ok=True)

    rng = random.Random(args.seed)  # fixed seed: the assignment is reproducible
    packs, key, dropped, empty, fence_rejected = {}, {}, {}, [], []
    for case in ("W01", "W02", "W03", "W04", "W05"):
        items = []
        for arm in ("A", "B"):
            for n in (1, 2, 3):
                tag = f"{case}-{arm}{n}"
                path = root / f"{tag}.md"
                if not path.exists() or path.stat().st_size < 40:
                    continue
                text, d = strip_narration(path.read_text(encoding="utf-8"))
                if d:
                    dropped[tag] = d
                if not text:
                    empty.append(tag)
                    continue
                if any(line.strip().startswith("```") for line in text.splitlines()):
                    fence_rejected.append(tag)
                    continue
                sid = "".join(rng.choice(ALPHABET) for _ in range(4))
                while sid in key:
                    sid = "".join(rng.choice(ALPHABET) for _ in range(4))
                key[sid] = tag
                items.append((sid, arm, text))
        rng.shuffle(items)
        packs[case] = items

    if not any(packs.values()):
        print("error: no usable samples found; nothing written", file=sys.stderr)
        raise SystemExit(2)
    written: set[str] = set()
    for case, items in packs.items():
        for order in ("forward", "reverse"):
            seq = items if order == "forward" else list(reversed(items))
            doc = [
                f"# Blind pack {case} ({order} order, {len(seq)} texts)",
                "",
                "The IDs are anonymous. Do not guess which system wrote what;",
                "score the text in front of you.",
                "",
            ]
            for sid, _arm, text in seq:
                doc += [f"## Text {sid}", "", "```text", text, "```", ""]
            name = f"blind-{case}-{order}.md"
            (out / name).write_text("\n".join(doc), encoding="utf-8")
            written.add(name)
    # Remove packs from earlier runs so a stale pack can never sit beside a
    # freshly written key that does not describe it.
    removed = 0
    for stale in out.glob("blind-*.md"):
        if stale.name not in written:
            stale.unlink()
            removed += 1
    # Key last and outside the packs folder: a crash while writing packs must
    # never leave a fresh key beside stale packs it does not describe, and the
    # packs can be shared without the mapping. Remove an old in-folder key from
    # earlier builds so it cannot be mistaken for the new mapping.
    legacy_key = out / "key.json"
    if legacy_key.exists() and legacy_key.resolve() != key_path.resolve():
        legacy_key.unlink()
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.write_text(json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    print(
        json.dumps(
            {
                "texts": {k: len(v) for k, v in packs.items()},
                "key": len(key),
                "narration_lines_dropped": dropped,
                "empty_after_strip": empty,
                "fence_rejected": fence_rejected,
                "stale_packs_removed": removed,
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
