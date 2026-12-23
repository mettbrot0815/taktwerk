#!/usr/bin/env python3
"""List the words a German Suno take is most likely to blur.

Usage:
  python pronunciation_sheet.py song.txt
  python pronunciation_sheet.py --json song.txt
  python pronunciation_sheet.py --self-test

This is a checklist, not a verdict. It marks sch/tsch clusters, consonant
clusters, umlauts and ß, English-looking words, abbreviations and numbers, and
suggests the first fix to try. It cannot hear the render: judge two takes before
respelling anything.

Stdlib only; Python 3.12+.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

from check_song import read_text

ENGLISH_LOOKING = {
    "handy",
    "cool",
    "spirit",
    "kids",
    "flow",
    "beat",
    "style",
    "baby",
    "girl",
    "love",
    "time",
    "night",
    "party",
    "okay",
    "sorry",
    "nice",
    "fake",
    "real",
    "vibe",
    "hype",
    "game",
    "team",
    "job",
    "chill",
}
SUGGESTIONS = {
    "sch": "two or three are fine; swap one word before respelling",
    "cluster": "short note or before a breath; do not respell unless it fails twice",
    "umlaut": "keep ä/ö/ü/ß; transliteration is a one-word repair, not house style",
    "english": "expect German pronunciation; if it flips, respell that word once",
    "abbreviation": "write it how it is spoken (Ka-I for KI, Di-Dschei for DJ)",
    "number": "write it as words when it is sung (fünfundzwanzig, nicht 25)",
}


def content_lines(text: str) -> list[str]:
    out = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("[", "(")):
            continue
        if line.upper().startswith(("TITLE:", "STYLE:", "EXCLUDE:")):
            continue
        out.append(line)
    return out


def tokens(text: str) -> list[str]:
    return re.findall(r"[A-Za-zÄÖÜäöüß0-9]+", "\n".join(content_lines(text)))


def reasons(word: str) -> list[str]:
    lower = word.lower()
    found = []
    if "sch" in lower or "tsch" in lower:
        found.append("sch")
    elif re.search(r"[bcdfghjklmnpqrstvwxyzß]{3,}", lower):
        found.append("cluster")
    if re.search(r"[äöüß]", lower):
        found.append("umlaut")
    if lower in ENGLISH_LOOKING:
        found.append("english")
    if word.isupper() and len(word) >= 2 and word.isalpha():
        found.append("abbreviation")
    if any(char.isdigit() for char in word):
        found.append("number")
    return found


def analyze(text: str) -> list[dict]:
    raw = Counter(tokens(text))
    counts: Counter[str] = Counter()
    spelling: dict[str, str] = {}
    found_reasons: dict[str, set[str]] = {}
    for word, count in raw.items():
        lower = word.lower()
        counts[lower] += count
        spelling.setdefault(lower, word)
        # A lowercase occurrence may be followed by an uppercase abbreviation:
        # collect reasons across every raw spelling, not only the first one.
        found_reasons.setdefault(lower, set()).update(reasons(word))
    rows = []
    for lower, found_set in found_reasons.items():
        found = [reason for reason in SUGGESTIONS if reason in found_set]
        if not found:
            continue
        rows.append(
            {
                "word": spelling[lower],
                "count": counts[lower],
                "reasons": found,
                "suggestions": [SUGGESTIONS[reason] for reason in found],
            }
        )
    return sorted(rows, key=lambda row: (-row["count"], row["word"].lower()))


def report(text: str, label: str, as_json: bool) -> int:
    rows = analyze(text)
    if as_json:
        print(json.dumps({"path": label, "words": rows}, ensure_ascii=False))
        return 0
    print(f"{label}: {len(rows)} word(s) to check")
    print("  checklist, not a verdict; the take decides.")
    for row in rows:
        why = ", ".join(row["reasons"])
        print(f"  {row['word']:<18} x{row['count']:<2} {why}")
    if not rows:
        print("  nothing flagged")
    return 0


def self_test() -> int:
    text = (
        "[Verse 1]\n"
        "Der Herbst kommt, die Pflicht ruft, die Angst auch\n"
        "schön und heiß, Handy und KI, 25 Grad\n"
    )
    rows = {row["word"].lower(): row for row in analyze(text)}
    assert "cluster" in rows["herbst"]["reasons"], rows["herbst"]
    assert "cluster" in rows["pflicht"]["reasons"], rows["pflicht"]
    assert "cluster" in rows["angst"]["reasons"], rows["angst"]
    assert "sch" in rows["schön"]["reasons"], rows["schön"]
    assert "umlaut" in rows["schön"]["reasons"], rows["schön"]
    assert "english" in rows["handy"]["reasons"], rows["handy"]
    assert rows["herbst"]["count"] == 1, rows["herbst"]
    assert "abbreviation" in rows["ki"]["reasons"], rows["ki"]
    mixed = {row["word"].lower(): row for row in analyze("ki KI\n")}
    assert "abbreviation" in mixed["ki"]["reasons"], mixed
    assert "number" in rows["25"]["reasons"], rows["25"]
    assert "sch" in rows["heiß"]["reasons"] or "umlaut" in rows["heiß"]["reasons"]
    # Unknown options are usage errors (2), not unreadable files (1).
    assert main(["--bogus"]) == 2
    assert main([]) == 2
    # "--" ends option parsing; a dash-leading path after it is a file (1),
    # even when the filename spells a flag.
    assert main(["--", "-no-such-song.txt"]) == 1
    assert main(["--", "--self-test"]) == 1
    assert main(["--", "--help"]) == 1
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    if sys.version_info < (3, 12):
        print(
            "Python 3.12+ required (found "
            f"{sys.version.split()[0]}); run scripts/doctor.py for the full report",
            file=sys.stderr,
        )
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    # "--" ends option parsing: dash-leading filenames after it are paths,
    # and flag checks below apply to the options segment only.
    if "--" in argv:
        split = list(argv).index("--")
        options, rest = list(argv[:split]), list(argv[split + 1 :])
    else:
        options, rest = list(argv), []
    if any(arg in ("--help", "-h") for arg in options):
        print(__doc__.strip())
        return 0
    if "--self-test" in options:
        return self_test()
    as_json = "--json" in options
    unknown = [arg for arg in options if arg.startswith("-") and arg != "--json"]
    if unknown:
        print(f"unknown option {unknown[0]!r}; see --help", file=sys.stderr)
        return 2
    paths = [arg for arg in options if arg != "--json"] + rest
    if not paths:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    failed = False
    for raw in paths:
        path = Path(raw)
        text, note = read_text(path)
        if text is None:
            print(f"{path}: ERROR {note}", file=sys.stderr)
            failed = True
            continue
        report(text, str(path), as_json)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
