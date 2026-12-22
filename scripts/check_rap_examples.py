#!/usr/bin/env python3
"""Validate the four original 8-bar passages in the evaluation fixture.

Usage:
  python scripts/check_rap_examples.py [path/to/rap-examples.md]
  python scripts/check_rap_examples.py --self-test

Each fenced [Verse] passage must be a complete TITLE / STYLE / EXCLUDE package
with one eight-line verse and an [End] section. Lyrics are checked with
check_song.py in verse-only rap mode. Warnings are editorial prompts; they do
not certify rhyme or native idiom. Stdlib only; Python 3.12+.

The fixture lives in `.github/eval/fixtures/` and is not shipped with the skill:
the skill teaches the method, the repository keeps example passages for testing.
"""

import re
import sys
import tempfile
from pathlib import Path

SKILL_SCRIPTS = Path(__file__).resolve().parent.parent / "skills" / "taktwerk" / "scripts"
if str(SKILL_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SKILL_SCRIPTS))

import check_song  # noqa: E402

EXPECTED_EXAMPLES = 4
EXPECTED_BARS = 8
FENCE_RE = re.compile(r"```text\s*\n(.*?)\n```", re.S)
VERSE_RE = re.compile(r"(?m)^\[Verse(?:\s+\d+)?\]\s*$")


def extract_examples(document: str) -> list[str]:
    """Return fenced song packages containing a verse section."""
    return [
        match.group(1).strip()
        for match in FENCE_RE.finditer(document)
        if VERSE_RE.search(match.group(1))
    ]


def example_warnings(warnings: list[str]) -> list[str]:
    """Drop full-song-only warnings that cannot apply to 8-bar excerpts."""
    ignored_prefixes = (
        "lyrics only ",
        "title never appears in the lyric;",
    )
    return [warning for warning in warnings if not warning.startswith(ignored_prefixes)]


def validate_example(path: Path) -> tuple[list[str], list[str]]:
    """Check package fields, eight-bar shape, ending and lyric mechanics."""
    content, note = check_song.read_text(path)
    if content is None:
        return [note or "cannot read"], []
    song = check_song.parse(content)
    errors: list[str] = []
    warnings: list[str] = []

    for field in ("title", "style", "exclude"):
        if not song[field].strip():
            errors.append(f"missing {field.upper()} field")

    sections = check_song.sections(song["lyrics"])
    verses = [
        (
            name,
            [line for line in lines if line.strip() and not line.startswith(("(", "["))],
        )
        for name, lines in sections
        if check_song.section_kind(name) == "verse"
    ]
    if len(verses) != 1:
        errors.append(f"expected exactly one verse section, found {len(verses)}")
    elif len(verses[0][1]) != EXPECTED_BARS:
        errors.append(f"expected {EXPECTED_BARS} lyric bars, found {len(verses[0][1])}")
    if not any(check_song.section_kind(name) == "end" for name, _ in sections):
        errors.append("missing [End] section")

    lyric_errors, warnings = check_song.check(
        path,
        verse_only=True,
        rap_profile=True,
    )
    errors.extend(lyric_errors)
    return errors, example_warnings(warnings)


def self_test() -> int:
    fixture = """Example

```text
TITLE: Test
STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, warm bass, clear male rap vocal, dry mix
EXCLUDE: trap

[Verse 1]
Eine Zeile steht im Raum
Noch eine Zeile klingt
Dritte Zeile liegt im Takt
Vierte macht den Reim
Fünfte hält die Szene
Sechste dreht sie um
Siebte lässt noch Luft
Achte macht den Schluss

[End]
```

Not a song: `[Verse]`.
"""
    assert example_warnings(
        [
            "lyrics only 400 chars; enough for a full song?",
            "title never appears in the lyric; fine if deliberate",
            "filler: 'ganz'",
        ]
    ) == ["filler: 'ganz'"]

    blocks = extract_examples(fixture)
    assert len(blocks) == 1, blocks
    assert "TITLE: Test" in blocks[0]
    assert extract_examples("No fenced examples here") == []

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "fixture.txt"
        path.write_text(blocks[0] + "\n", encoding="utf-8")
        errors, _ = validate_example(path)
        assert not errors, errors
        path.write_text(blocks[0].replace("Achte macht den Schluss\n", ""), encoding="utf-8")
        errors, _ = validate_example(path)
        assert any("expected 8 lyric bars, found 7" in error for error in errors), errors
        path.write_text(blocks[0].replace("STYLE:", "NO_STYLE:"), encoding="utf-8")
        errors, _ = validate_example(path)
        assert any("missing STYLE field" in error for error in errors), errors

    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if any(arg in ("--help", "-h") for arg in argv):
        print(__doc__.strip())
        return 0
    if "--self-test" in argv:
        return self_test()
    if len(argv) > 1:
        print("usage: python check_rap_examples.py [rap-examples.md]", file=sys.stderr)
        return 2

    path = (
        Path(argv[0])
        if argv
        else (
            Path(__file__).resolve().parent.parent
            / ".github"
            / "eval"
            / "fixtures"
            / "rap-examples.md"
        )
    )
    if not path.exists():
        print(
            f"{path}: not found - evaluation fixture, not shipped with the skill",
            file=sys.stderr,
        )
        return 2
    content, note = check_song.read_text(path)
    if content is None:
        print(f"{path}: ERROR {note}", file=sys.stderr)
        return 1
    examples = extract_examples(content)
    if len(examples) != EXPECTED_EXAMPLES:
        print(
            f"{path}: expected {EXPECTED_EXAMPLES} annotated rap examples, found {len(examples)}",
            file=sys.stderr,
        )
        return 1

    failed = False
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for index, example in enumerate(examples, 1):
            title_match = re.search(r"(?m)^TITLE:\s*(.+)$", example)
            title = title_match.group(1).strip() if title_match else f"example-{index}"
            lyric_path = root / f"rap-example-{index}.txt"
            lyric_path.write_text(example + "\n", encoding="utf-8")
            errors, warnings = validate_example(lyric_path)
            if errors:
                failed = True
                for error in errors:
                    print(f"ERROR [{title}] {error}")
            else:
                print(f"ok    [{title}] ({len(warnings)} warning(s))")
                for warning in warnings:
                    print(f"      warn  {warning}")
    if failed:
        return 1
    print(f"{len(examples)} annotated 8-bar rap examples valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
