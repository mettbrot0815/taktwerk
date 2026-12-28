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
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from r2lib import CASES, EXPECTED_LINES, normalise  # noqa: E402

ANNOTATION = re.compile(
    r"^(reim(analyse|markier\w*|plan|schema|stellen)\b|rhyme\b|silben\w*|"
    r"betonung\w*|anmerkung\w*|hinweis\w*|legende\b|tabelle\w*|"
    r"markierung\w*|prüfung\w*|selbstcheck\w*|metrik\w*|notizen?\w*|"
    r"bars?\s*(je|pro)\b|zeilen?\s*(je|pro)\b)",
    re.IGNORECASE,
)
# A kept line that still looks annotated must be flagged for an override,
# never silently shipped as lyric text.
SUSPECT = re.compile(
    r"^(rhyme|verse|hook|chorus|note|legend)\b",
    re.IGNORECASE,
)
STANDALONE_CAPS = re.compile(r"(?<![A-Za-zÄÖÜäöüß])[A-ZÄÖÜ]{2,}(?![A-Za-zÄÖÜäöüß])")
HEADING = re.compile(r"^#{1,6}\s")
BOLD_ONLY = re.compile(r"^\*\*[^*]+\*\*$")
RULE = re.compile(r"^[-*_]{3,}$")
TABLE = re.compile(r"^\|")
NUMBERED = re.compile(r"^\s*\d+[.)]\s+")
BULLET = re.compile(r"^\s*[-*•]\s+")
STRESS = re.compile(r"(?<=[a-zäöüß])([A-ZÄÖÜ]{2,})")
FENCE = re.compile(r"^\s*```")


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
        if FENCE.match(stripped):
            deleted.append(raw)
            continue
        # Bold-only lines are annotation titles in these samples
        # (**8 Bars ...**, **Reimanalyse**). Deleting one is recorded in
        # `deleted`; if it was really a lyric line, the count mismatch flags
        # the sample for an override instead of shipping a short lyric.
        if BOLD_ONLY.match(stripped):
            deleted.append(raw)
            continue
        if HEADING.match(stripped) or RULE.match(stripped):
            deleted.append(raw)
            continue
        if TABLE.match(stripped) or ANNOTATION.match(stripped):
            deleted.append(raw)
            continue
        line = clean_line(raw)
        if not line:
            deleted.append(raw)
            continue
        if line != stripped:
            notes.append(f"{stripped} -> {line}")
        line, changed = normalise_stress(line)
        if changed:
            notes.append(f"{stripped} -> {line}")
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
    if current is not None:
        blocks.append("\n".join(current))
    for block in blocks:
        kept, deleted, notes = filtered(block)
        if len(kept) == expected:
            return kept, deleted, notes, "fence"
    body = text
    kept, deleted, notes = filtered(body)
    return kept, deleted, notes, "auto"


def suspect_lines(kept: list[str]) -> list[str]:
    """Kept lines that still look like annotation or unnormalised stress."""
    flags = []
    for line in kept:
        if SUSPECT.match(line):
            flags.append(f"annotation-like line kept: {line}")
        elif STANDALONE_CAPS.search(line):
            flags.append(f"stressed-caps token kept: {line}")
    return flags


def structural_problems(lines: list[str]) -> list[str]:
    """Problems that make a clean text unsafe to ship in a pack."""
    problems = []
    if any(not line.strip() for line in lines):
        problems.append("blank internal line")
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("#"):
            problems.append(f"fence/heading line kept: {line}")
        if "## Deine Antwort" in line:
            problems.append("answer heading inside lyric text")
    return problems


def extract_one(tag: str, raw_text: str, expected: int, override: Path | None) -> tuple[dict, str]:
    raw_hash = hashlib.sha256(raw_text.encode("utf-8")).hexdigest().upper()
    if override is not None:
        clean = normalise(override.read_text(encoding="utf-8"))
        lines = clean.rstrip("\n").split("\n")
        problems = structural_problems(lines)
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
                "flags": problems,
                "ok": len(lines) == expected and not problems,
            },
            clean,
        )
    # No trim-to-count: a wrong count flags the sample for an override.
    kept, deleted, notes, method = pick_block(raw_text, expected)
    clean = ("\n".join(kept) + "\n") if kept else ""
    flags = suspect_lines(kept) + structural_problems(kept)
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
            "flags": flags[:400],
            "ok": len(kept) == expected and not flags,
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
    # No trim-to-count: a colon-ending first lyric line is never deleted to
    # force a match; the sample flags for an override instead.
    colon_first = (
        "Erste Zeile mit Doppelpunkt:\nZeile zwei\nZeile drei\n"
        "Zeile vier\nKurzer Ausschweifungssatz am Ende\n"
    )
    row, clean = extract_one("B04-A1", colon_first, 4, None)
    assert not row["ok"], row
    assert clean.startswith("Erste Zeile mit Doppelpunkt:"), clean
    # First qualifying fence wins, not the longest block.
    two_fences = (
        "```text\nEins\nZwei\nDrei\nVier\n```\n\n"
        "```text\nWrong one\nWrong two\nWrong three\nWrong four\nWrong five\n```\n"
    )
    row, clean = extract_one("B04-B1", two_fences, 4, None)
    assert row["ok"] and clean.startswith("Eins"), (row, clean)
    # Standalone stressed caps stay visible as a flag, not clean text.
    caps = "Ich hab es VERGESSEN\nZeile zwei\nZeile drei\nZeile vier\n"
    row, _ = extract_one("B04-A2", caps, 4, None)
    assert not row["ok"] and row["flags"], row
    # Inline numbering removal is recorded in the ledger notes.
    row, _ = extract_one("B02-A1", annotated, 8, None)
    assert any("Ich leg den Zettel" in note for note in row["normalised"]), row["normalised"]
    # Overrides with structural problems are not ok.
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "B04-A1.txt"
        bad.write_text("Eins\n\nDrei\nVier\n", encoding="utf-8")
        row, _ = extract_one("B04-A1", "raw", 4, bad)
        assert not row["ok"] and row["flags"], row
        bad.write_text("Eins\n## Deine Antwort\nDrei\nVier\n", encoding="utf-8")
        row, _ = extract_one("B04-A1", "raw", 4, bad)
        assert not row["ok"] and row["flags"], row
    # Unclosed fence with a bold-only first line: no bogus fence word may be
    # counted as a lyric line; the sample must flag for an override.
    unclosed = "```text\n**Echte Zeile eins**\nZwei\nDrei\nVier\n"
    row, clean = extract_one("B04-B1", unclosed, 4, None)
    assert not row["ok"], row
    assert clean.splitlines()[0] != "text", clean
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
