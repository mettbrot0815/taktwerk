"""Build the round-2 key and the three listener packs from the clean samples.

The key is written once per seed and holds the A/B side, the shown take order and
the SHA-256 of every pack's stimuli. Rebuild the packs and the key together; a
pack edited after the key was written will fail the decode.

Usage:
    python make_packs.py --samples out/blind-test-r2/clean \
        --briefs briefs.json --out out/blind-test-r2/packs \
        --key out/blind-test-r2/key.json --model opencode/deepseek-v4.1-flash-free \
        --skill-commit 7d1a02d
"""

from __future__ import annotations

import argparse
import hashlib
import json
import secrets
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from r2lib import (  # noqa: E402
    BRIEF_ORDER,
    CASES,
    EXPECTED_LINES,
    build_key,
    build_pack,
    sha256_text,
)

HANDOUT = """# Blind-test round 2 - handout

Send one file per listener. Do not send `key.json` and do not say which side is
which. Each listener returns the same file with only the answer block edited; do
not retype their choices.

| Listener | File |
|---|---|
| T04 | `T04.md` |
| T05 | `T05.md` |
| T06 | `T06.md` |

## Message to send with each pack

Hi! Im Anhang sind fünf kurze Rap-Aufgaben. Zu jeder Aufgabe gibt es zwei Sets
(A und B) mit je drei Versionen. Wähle pro Aufgabe das Set, das du lieber selbst
geschrieben hättest. Ein Unentschieden gibt es nicht. Am Ende der Datei ist ein
Abschnitt "Deine Antwort": da trägst du pro Aufgabe A oder B ein, sonst änderst
du nichts und schickst die Datei so zurück.

Bitte vorab: Deutsch ist deine Mutter- oder nahezu Muttersprache, du kennst die
Texte nicht, du machst das allein, ohne KI, und du sprichst mit niemandem über
die Auswahl, bis alle drei zurück sind. Danke!

## On return

- Save every returned file exactly as it arrives, before reading another one.
- Do not open `key.json` until all three files are in.
- Verify the key hash printed by `make_packs.py` against the pre-registration
  amendment, then run `decode.py`.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--samples", default="out/blind-test-r2/clean")
    ap.add_argument("--briefs", default=str(Path(__file__).with_name("briefs.json")))
    ap.add_argument("--out", default="out/blind-test-r2/packs")
    ap.add_argument("--key", default="out/blind-test-r2/key.json")
    ap.add_argument("--model", default="opencode/deepseek-v4.1-flash-free")
    ap.add_argument("--skill-commit", default="")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument(
        "--force",
        action="store_true",
        help="overwrite an existing key and packs (seed rotation)",
    )
    opts = ap.parse_args()

    samples = Path(opts.samples)
    key_path = Path(opts.key)
    out = Path(opts.out)
    if (key_path.exists() or any((out / f"{x}.md").exists() for x in ("T04", "T05", "T06"))) and (
        not opts.force
    ):
        raise SystemExit("key or packs already exist; pass --force to rebuild (seed rotation)")
    briefs = json.loads(Path(opts.briefs).read_text(encoding="utf-8"))
    if not isinstance(briefs, dict) or not all(isinstance(value, str) for value in briefs.values()):
        raise SystemExit("briefs file must be an object mapping case ids to strings")
    if list(briefs) != list(CASES):
        raise SystemExit(f"briefs file must define {CASES} in order")
    clean, missing = {}, []
    for case in CASES:
        for arm in ("A", "B"):
            for n in (1, 2, 3):
                tag = f"{case}-{arm}{n}"
                path = samples / f"{tag}.txt"
                if not path.exists():
                    missing.append(tag)
                    continue
                text = path.read_text(encoding="utf-8").strip("\n")
                lines = text.split("\n")
                if len(lines) != EXPECTED_LINES[case]:
                    raise SystemExit(f"{tag}: {len(lines)} lines, expected {EXPECTED_LINES[case]}")
                clean[tag] = text
    if missing:
        raise SystemExit(f"missing clean samples: {', '.join(missing)}")

    # 128-bit draw; the seed itself is never printed or committed. Only the key
    # hash below is the public commitment.
    seed = opts.seed if opts.seed is not None else secrets.randbelow(1 << 128)
    key = build_key(seed, briefs, opts.model, opts.skill_commit)
    out.mkdir(parents=True, exist_ok=True)
    key["packs"] = {}
    for listener in key["listeners"]:
        pack, stimuli = build_pack(
            listener, BRIEF_ORDER[listener], briefs, key["listeners"][listener], clean
        )
        (out / f"{listener}.md").write_text(pack, encoding="utf-8", newline="\n")
        key["packs"][listener] = {
            "sha256": sha256_text(stimuli),
            "bytes": len(pack.encode("utf-8")),
        }
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.write_text(json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (out / "HANDOUT.md").write_text(HANDOUT, encoding="utf-8", newline="\n")

    digest = hashlib.sha256(key_path.read_bytes()).hexdigest().upper()
    print(f"key  {key_path}  sha256 {digest}")
    for listener in key["listeners"]:
        print(f"{listener}  {key['packs'][listener]['bytes']:>7} bytes  {out / (listener + '.md')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
