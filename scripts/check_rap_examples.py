#!/usr/bin/env python3
"""Validate the original rap passages embedded in references/rap-examples.md.

Usage:
  python scripts/check_rap_examples.py [path/to/rap-examples.md]
  python scripts/check_rap_examples.py --self-test

Each fenced [Verse] passage is extracted and checked with check_song.py in
verse-only rap mode. Warnings are reported but do not fail this fixture check:
they remain editorial prompts. The rhyme notes are not certified by this script.
Stdlib only; Python 3.12+.
"""

import re
import sys
import tempfile
from pathlib import Path

import check_song

FENCE_RE = re.compile(r"```text\s*\n(.*?)\n```", re.S)
VERSE_RE = re.compile(r"(?m)^\[Verse(?:\s+\d+)?\]\s*$")


def extract_examples(document: str) -> list[str]:
    """Return fenced song packages containing a verse section."""
    return [
        match.group(1).strip()
        for match in FENCE_RE.finditer(document)
        if VERSE_RE.search(match.group(1))
    ]


def self_test() -> int:
    fixture = """Example

```text
TITLE: Test
STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, warm bass, clear male rap vocal, dry mix
EXCLUDE: trap

[Verse 1]
Eine Zeile steht im Raum
Noch eine Zeile klingt
[End]
```

Not a song: `[Verse]`.
"""
    blocks = extract_examples(fixture)
    assert len(blocks) == 1, blocks
    assert "TITLE: Test" in blocks[0]
    assert extract_examples("No fenced examples here") == []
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
        else (Path(__file__).resolve().parent.parent / "references" / "rap-examples.md")
    )
    content, note = check_song.read_text(path)
    if content is None:
        print(f"{path}: ERROR {note}", file=sys.stderr)
        return 1
    examples = extract_examples(content)
    if not examples:
        print(f"{path}: no fenced [Verse] examples found", file=sys.stderr)
        return 1

    failed = False
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for index, example in enumerate(examples, 1):
            title_match = re.search(r"(?m)^TITLE:\s*(.+)$", example)
            title = title_match.group(1).strip() if title_match else f"example-{index}"
            lyric_path = root / f"rap-example-{index}.txt"
            lyric_path.write_text(example + "\n", encoding="utf-8")
            errors, warnings = check_song.check(
                lyric_path,
                verse_only=True,
                rap_profile=True,
            )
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
    print(f"{len(examples)} annotated rap examples valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
