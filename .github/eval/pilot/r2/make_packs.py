"""Build the round-2 key and the three listener packs from the clean samples.

The key is written once per seed and holds the A/B side, the shown take order and
the SHA-256 of every pack's stimuli. Rebuild the packs and the key together; a
pack edited after the key was written will fail the decode.

Usage:
    python make_packs.py --samples out/blind-test-r2/clean \
        --briefs briefs.json --out out/blind-test-r2/packs \
        --key out/blind-test-r2/key.json --model opencode/deepseek-v4.1-flash-free \
        --skill-commit 8b36c87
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

# Canonical SHA-256 (indent=1 JSON of the five briefs in CASES order) of the
# frozen briefs. Changing a brief requires a pre-registration amendment and a
# new value here, in the same commit.
EXPECTED_BRIEFS_SHA256 = "3236C63AE3B0A9345BD8BD8A85FCB09D266406CE3C0FCE9FF6FCD988F24B5A27"


def verify_ledger(ledger_path: Path, samples: Path) -> dict[str, str]:
    """Return {tag: clean_sha256} or refuse: signed ledger, hashes matching."""
    if not ledger_path.is_file():
        raise SystemExit(f"extraction ledger not found: {ledger_path}")
    try:
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"extraction ledger is unreadable: {ledger_path} ({exc})") from exc
    if not isinstance(ledger, dict):
        raise SystemExit(f"{ledger_path}: extraction ledger must be a JSON object")
    samples_rows = ledger.get("samples")
    if not isinstance(samples_rows, list):
        raise SystemExit(f"{ledger_path}: ledger samples must be a list of row objects")
    rows: dict[str, dict] = {}
    for row in samples_rows:
        if (
            not isinstance(row, dict)
            or not isinstance(row.get("tag"), str)
            or not isinstance(row.get("clean_sha256"), str)
        ):
            raise SystemExit(f"{ledger_path}: malformed ledger sample row: {row!r}")
        if row["tag"] in rows:
            raise SystemExit(f"{ledger_path}: duplicate ledger tag {row['tag']!r}")
        rows[row["tag"]] = row
    if ledger.get("ok") is not True or ledger.get("signed_off") is not True:
        raise SystemExit("extraction ledger is not signed off; run extract.py build + sign first")
    expected_tags = [f"{case}-{arm}{n}" for case in CASES for arm in ("A", "B") for n in (1, 2, 3)]
    missing = [tag for tag in expected_tags if tag not in rows]
    extra = sorted(set(rows) - set(expected_tags))
    if extra:
        raise SystemExit(f"extraction ledger contains unknown samples: {', '.join(extra)}")
    if missing:
        raise SystemExit(f"extraction ledger is missing samples: {', '.join(missing)}")
    hashes: dict[str, str] = {}
    for tag in expected_tags:
        path = samples / f"{tag}.txt"
        if not path.is_file():
            raise SystemExit(f"clean sample not found: {path}")
        actual = (
            hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest().upper()
        )
        if actual != rows[tag].get("clean_sha256"):
            raise SystemExit(f"{tag}: clean file does not match the signed ledger")
        hashes[tag] = actual
    return hashes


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


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--samples", default="out/blind-test-r2/clean")
    ap.add_argument("--briefs", default=str(Path(__file__).with_name("briefs.json")))
    ap.add_argument("--out", default="out/blind-test-r2/packs")
    ap.add_argument("--key", default="out/blind-test-r2/key.json")
    ap.add_argument("--ledger", default="out/blind-test-r2/extraction.json")
    ap.add_argument("--model", default="opencode/deepseek-v4.1-flash-free")
    ap.add_argument("--skill-commit", default="")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument(
        "--force",
        action="store_true",
        help="overwrite an existing key and packs (seed rotation)",
    )
    ap.add_argument("--self-test", action="store_true")
    opts = ap.parse_args(argv)

    if opts.self_test:
        return self_test()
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
    canonical = json.dumps({case: briefs[case] for case in CASES}, ensure_ascii=False, indent=1)
    briefs_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest().upper()
    if briefs_hash != EXPECTED_BRIEFS_SHA256:
        raise SystemExit(
            "briefs do not match the frozen pre-registered text "
            f"(sha256 {briefs_hash}); amend the pre-registration first"
        )
    verify_ledger(Path(opts.ledger), samples)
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


def self_test() -> int:
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        clean_dir = root / "clean"
        clean_dir.mkdir()
        rows = []
        for case in CASES:
            for arm in ("A", "B"):
                for n in (1, 2, 3):
                    tag = f"{case}-{arm}{n}"
                    text = "\n".join(f"Zeile {i} {tag}" for i in range(EXPECTED_LINES[case])) + "\n"
                    (clean_dir / f"{tag}.txt").write_text(text, encoding="utf-8", newline="\n")
                    rows.append(
                        {
                            "tag": tag,
                            "clean_sha256": hashlib.sha256(text.encode("utf-8"))
                            .hexdigest()
                            .upper(),
                        }
                    )
        ledger = root / "extraction.json"
        ledger.write_text(
            json.dumps({"ok": True, "signed_off": True, "samples": rows}), encoding="utf-8"
        )
        briefs = Path(__file__).with_name("briefs.json")
        args = [
            "--samples",
            str(clean_dir),
            "--briefs",
            str(briefs),
            "--out",
            str(root / "packs"),
            "--key",
            str(root / "key.json"),
            "--ledger",
            str(ledger),
            "--seed",
            "42",
            "--force",
        ]
        assert main(args) == 0
        assert (root / "packs" / "T04.md").is_file()
        # Tampering with a clean file after sign-off is refused.
        (clean_dir / "B01-A1.txt").write_text("tampered\n", encoding="utf-8")
        try:
            main(args)
        except SystemExit as exc:
            assert "does not match" in str(exc), exc
        else:
            raise AssertionError("tampered clean sample was accepted")
        # An unsigned ledger is refused before any hash check.
        ledger.write_text(
            json.dumps({"ok": True, "signed_off": False, "samples": rows}), encoding="utf-8"
        )
        try:
            verify_ledger(ledger, clean_dir)
        except SystemExit as exc:
            assert "not signed off" in str(exc), exc
        else:
            raise AssertionError("unsigned ledger was accepted")
        # Malformed ledger shapes are refused by name, never a traceback.
        malformed = [
            ("[1, 2]", "must be a JSON object"),
            ('{"ok": true, "signed_off": true, "samples": {"B01-A1": {}}}', "must be a list"),
            ('{"ok": true, "signed_off": true, "samples": ["oops"]}', "malformed"),
            (
                json.dumps(
                    {
                        "ok": True,
                        "signed_off": True,
                        "samples": [rows[0], rows[0]],
                    }
                ),
                "duplicate",
            ),
            ("not json at all", "unreadable"),
            (
                json.dumps({"ok": "false", "signed_off": "no", "samples": rows}),
                "not signed off",
            ),
            (
                json.dumps(
                    {
                        "ok": True,
                        "signed_off": True,
                        "samples": rows + [{"tag": "ZZZ-extra", "clean_sha256": "AB"}],
                    }
                ),
                "unknown samples",
            ),
        ]
        for payload, expected in malformed:
            ledger.write_text(payload, encoding="utf-8")
            try:
                verify_ledger(ledger, clean_dir)
            except SystemExit as exc:
                assert expected in str(exc), (expected, exc)
            else:
                raise AssertionError(f"malformed ledger was accepted: {payload[:40]}")
    print("self-test ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
