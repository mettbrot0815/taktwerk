"""Extract the lyric from each round-2 sample and write the extraction ledger.

Rules (same for both arms, deletions only): keep the lyric lines, drop headings,
numbering, rhyme tables, stress marks, IPA and agent notes. Never add, reorder or
rewrite a word. A sample that does not yield the expected line count is flagged;
it is cleaned by hand into `overrides/<tag>.txt` and the ledger records that.

Usage:
    python extract.py build --samples out/blind-test-r2/samples \
        --out out/blind-test-r2/clean --ledger out/blind-test-r2/extraction.json
    python extract.py sign --ledger out/blind-test-r2/extraction.json \
        --out out/blind-test-r2/clean
    python extract.py --self-test
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from r2lib import CASES, EXPECTED_LINES, normalise  # noqa: E402

ANNOTATION = re.compile(
    r"^(reim\w*|silben\w*|betonung\w*|anmerkung\w*|hinweis\w*|tabelle\w*|"
    r"markierung\w*|prüfung\w*|selbstcheck\w*|metrik\w*|notizen?\w*|"
    r"bars?\s*(je|pro)\b|zeilen?\s*(je|pro)\b)",
    re.IGNORECASE,
)
HEADING = re.compile(r"^#{1,6}\s")
BOLD_ONLY = re.compile(r"^\*\*[^*]+\*\*$")
RULE = re.compile(r"^[-*_]{3,}$")
TABLE = re.compile(r"^\|")
NUMBERED = re.compile(r"^\s*\d+[.)]\s+")
BULLET = re.compile(r"^\s*[-*•]\s+")
STRESS = re.compile(r"(?<=[a-zäöüß])([A-ZÄÖÜ]{2,})")
FENCE = re.compile(r"^\s*```")
PREAMBLE = re.compile(
    r"^(hier|das sind|gerne|klar|okay|alles klar|na klar|natürlich|"
    r"hier ist|hier kommt)\b",
    re.IGNORECASE,
)


def normalise_stress(line: str) -> tuple[str, bool]:
    fixed = STRESS.sub(lambda m: m.group(1).lower(), line)
    return fixed, fixed != line


def clean_line(raw: str) -> str:
    line = raw.strip()
    line = NUMBERED.sub("", line)
    line = BULLET.sub("", line)
    line = line.strip().strip("`").strip()
    if line.startswith("**") and line.endswith("**") and line.count("**") == 2:
        line = line[2:-2].strip()
    return line


def filtered(text: str) -> tuple[list[str], list[str], list[str]]:
    """Return (kept, deleted, normalised) for one block of text."""
    kept, deleted, notes = [], [], []
    for raw in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        stripped = raw.strip()
        if not stripped:
            continue
        if HEADING.match(stripped) or BOLD_ONLY.match(stripped) or RULE.match(stripped):
            deleted.append(raw)
            continue
        if TABLE.match(stripped) or ANNOTATION.match(stripped):
            deleted.append(raw)
            continue
        line = clean_line(raw)
        if not line:
            deleted.append(raw)
            continue
        line, changed = normalise_stress(line)
        if changed:
            notes.append(f"{raw.strip()} -> {line}")
        kept.append(line)
    return kept, deleted, notes


def pick_block(text: str, expected: int) -> tuple[list[str], list[str], list[str], str]:
    """Prefer a fenced block that already has the expected lyric line count."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    blocks, current = [], None
    for line in text.split("\n"):
        if FENCE.match(line):
            if current is None:
                current = []
            else:
                blocks.append("\n".join(current))
                current = None
            continue
        if current is not None:
            current.append(line)
    for block in sorted(blocks, key=lambda b: -len(b)):
        kept, deleted, notes = filtered(block)
        if len(kept) == expected:
            return kept, deleted, notes, "fence"
    body = text
    kept, deleted, notes = filtered(body)
    return kept, deleted, notes, "auto"


def trim_preamble(kept: list[str], expected: int) -> tuple[list[str], list[str]]:
    """Drop leading prose lines after the fact; recorded as deletions."""
    dropped = []
    while (
        len(kept) > expected
        and kept
        and (kept[0].endswith(":") or PREAMBLE.match(kept[0]) or len(kept[0].split()) > 24)
    ):
        dropped.append(kept.pop(0))
    return kept, dropped


def extract_one(tag: str, raw_text: str, expected: int, override: Path | None) -> tuple[dict, str]:
    raw_hash = hashlib.sha256(raw_text.encode("utf-8")).hexdigest().upper()
    if override is not None:
        clean = normalise(override.read_text(encoding="utf-8"))
        lines = clean.rstrip("\n").split("\n")
        return (
            {
                "tag": tag,
                "raw_sha256": raw_hash,
                "clean_sha256": hashlib.sha256(clean.encode("utf-8")).hexdigest().upper(),
                "raw_chars": len(raw_text),
                "clean_lines": len(lines),
                "expected_lines": expected,
                "method": "override",
                "deleted": [],
                "normalised": [],
                "ok": len(lines) == expected,
            },
            clean,
        )
    kept, deleted, notes, method = pick_block(raw_text, expected)
    if len(kept) > expected:
        kept, extra = trim_preamble(kept, expected)
        deleted += extra
        if extra:
            method += "+preamble"
    clean = ("\n".join(kept) + "\n") if kept else ""
    return (
        {
            "tag": tag,
            "raw_sha256": raw_hash,
            "clean_sha256": hashlib.sha256(clean.encode("utf-8")).hexdigest().upper(),
            "raw_chars": len(raw_text),
            "clean_lines": len(kept),
            "expected_lines": expected,
            "method": method,
            "deleted": deleted[:400],
            "normalised": notes[:400],
            "ok": len(kept) == expected,
        },
        clean,
    )


def build(samples: Path, out: Path, ledger: Path, overrides: Path) -> int:
    rows, bad = [], []
    out.mkdir(parents=True, exist_ok=True)
    for case in CASES:
        for arm in ("A", "B"):
            for n in (1, 2, 3):
                tag = f"{case}-{arm}{n}"
                sample = samples / f"{tag}.md"
                if not sample.exists():
                    bad.append(f"{tag}: missing sample")
                    continue
                override = overrides / f"{tag}.txt"
                row, clean = extract_one(
                    tag,
                    sample.read_text(encoding="utf-8"),
                    EXPECTED_LINES[case],
                    override if override.exists() else None,
                )
                (out / f"{tag}.txt").write_text(clean, encoding="utf-8", newline="\n")
                rows.append(row)
                if not row["ok"]:
                    bad.append(f"{tag}: {row['clean_lines']}/{row['expected_lines']} lines")
    ledger.parent.mkdir(parents=True, exist_ok=True)
    ledger.write_text(
        json.dumps({"ok": not bad, "signed_off": False, "samples": rows}, indent=1),
        encoding="utf-8",
    )
    for row in rows:
        print(
            f"{row['tag']} {row['clean_lines']:>2}/{row['expected_lines']:<2} "
            f"{row['method']:<14} {'ok' if row['ok'] else 'FLAG'}"
        )
    if bad:
        print("\n".join(bad))
        return 1
    return 0


def sign(ledger: Path, out: Path) -> int:
    data = json.loads(ledger.read_text(encoding="utf-8"))
    if not data.get("ok"):
        raise SystemExit("ledger is not ok; rebuild after fixing the flagged samples")
    for row in data["samples"]:
        clean = (out / f"{row['tag']}.txt").read_text(encoding="utf-8")
        actual = hashlib.sha256(clean.encode("utf-8")).hexdigest().upper()
        if actual != row["clean_sha256"]:
            raise SystemExit(f"{row['tag']}: clean file does not match the ledger")
    data["signed_off"] = True
    ledger.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print(f"signed off {len(data['samples'])} samples")
    return 0


def self_test() -> int:
    annotated = (
        "**8 Bars · 90 BPM**\n\n"
        "1. Ich leg den Zettel hin, hier fehlt eine ganze Schicht.\n"
        "2. Er dreht den Bildschirm um und sagt, das stimmt so nicht.\n"
        "3. Zwei Nächte, sechzehn Stunden, die sind einfach verschwunden.\n"
        "4. Und du sagst mir ins Gesicht, ich hätt die Zahl erfunden.\n"
        "5. Du ziehst die Pause doppelt ab, das steht nicht im Vertrag.\n"
        "6. Du sagst, das läuft bei allen so, seit dem ersten Tag.\n"
        "7. Ich hab die Schichten, die Pausen, die Nächte, und ich bleib.\n"
        "8. Sechzehn Stunden, ein Kugelschreiber: hier, unterschreib.\n\n"
        "Silben je Bar: 16, 18, 16, 15\n\n"
        "| Bars | Typ | Reim |\n|---|---|---|\n| 1-2 | Endreim | Schicht / nicht |\n"
    )
    row, clean = extract_one("B02-A1", annotated, 8, None)
    assert row["ok"], row
    assert row["method"] == "auto", row["method"]
    lines = clean.rstrip("\n").split("\n")
    assert lines[0].startswith("Ich leg"), lines[0]
    assert lines[-1].startswith("Sechzehn Stunden"), lines[-1]
    assert len(lines) == 8, lines
    stress, changed = normalise_stress("ich hab verSCHWUNden")
    assert changed and stress == "ich hab verschwunden", stress
    fenced = "Hier:\n\n```text\nA\nB\nC\nD\n```\n"
    row, clean = extract_one("B04-B2", fenced, 4, None)
    assert row["ok"] and row["method"] == "fence", row
    assert clean == "A\nB\nC\nD\n", clean
    print("self-test ok")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", nargs="?", default="build", choices=("build", "sign"))
    ap.add_argument("--samples", default="out/blind-test-r2/samples")
    ap.add_argument("--out", default="out/blind-test-r2/clean")
    ap.add_argument("--ledger", default="out/blind-test-r2/extraction.json")
    ap.add_argument("--overrides", default="out/blind-test-r2/overrides")
    ap.add_argument("--self-test", action="store_true")
    opts = ap.parse_args()
    if opts.self_test:
        return self_test()
    if opts.command == "sign":
        return sign(Path(opts.ledger), Path(opts.out))
    return build(Path(opts.samples), Path(opts.out), Path(opts.ledger), Path(opts.overrides))


if __name__ == "__main__":
    sys.exit(main())
