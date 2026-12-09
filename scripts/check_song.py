#!/usr/bin/env python3
"""Validate a TITLE / STYLE / EXCLUDE lyric file before spending credits.

Usage:
  python check_song.py song.txt [more.txt ...]
  python check_song.py --self-test
  python check_song.py --model legacy song.txt

Exit code 0 = no errors (warnings allowed), 1 = errors, 2 = bad usage.
Stdlib only; Python 3.9+.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

V6 = {"title": 80, "style": 1000, "exclude": 1000, "lyrics": 5000}
LEGACY = {"title": 80, "style": 200, "exclude": 200, "lyrics": 3000}

SECTIONS = {
    "intro",
    "verse",
    "pre-chorus",
    "chorus",
    "post-chorus",
    "hook",
    "bridge",
    "break",
    "breakdown",
    "build",
    "drop",
    "interlude",
    "instrumental",
    "final chorus",
    "outro",
    "end",
    "guitar solo",
    "solo",
    "rap",
    "spoken",
}

DE_FILLER = ("irgendwie", "eigentlich", "vielleicht", "wirklich", "ganz")
EN_FILLER = ("really", "somehow", "very", "truly")
SLOP = (
    "in der heutigen",
    "es ist wichtig zu beachten",
    "spielt eine wichtige rolle",
    "nicht nur",
    "sondern auch",
    "im herzen von",
    "atemberaubend",
    "das brennende herz",
    "die seele schreit",
    "regen wie tränen",
    "für immer",
    "gegen den strom",
    "aus der asche",
    "mehr als nur",
    "in a world where",
    "shattered soul",
    "endless night",
    "fading memories",
    "drowning in",
    "ghosts of you",
    "fire within",
    "neon",
    "echoes",
)
ABSTRACT = {
    "liebe",
    "schmerz",
    "freiheit",
    "ewigkeit",
    "schicksal",
    "seele",
    "traum",
    "träume",
    "hoffnung",
    "angst",
    "wahrheit",
    "zeit",
    "leben",
    "tod",
    "love",
    "pain",
    "soul",
    "freedom",
    "destiny",
    "dream",
    "hope",
    "fear",
    "truth",
    "eternity",
    "time",
    "life",
    "death",
}

NUM_WORDS = re.compile(
    r"\b(zwei|drei|vier|fünf|sechs|sieben|acht|neun|"
    r"zehn|elf|zwölf|zwanzig|dreißig|vierzig|fünfzig|sechzig|siebzig|achtzig|"
    r"neunzig|hundert|tausend|million|minute|minuten|sekunden|prozent|kills|"
    r"tode|gold|one|two|three|four|five|six|seven|eight|nine|ten|twenty|"
    r"hundred|thousand|minute|minutes|seconds|percent|kills|deaths|gold)\b",
    re.I,
)
SECTION_RE = re.compile(r"^\[([^\]]+)\]\s*$")
VOWELS = re.compile(r"[aeiouyäöü]+")
PAREN = re.compile(r"\(([^)]*)\)")
# v6 sings parentheses, so these read as backing vocals instead of directions.
DIRECTION = re.compile(
    r"\b(?:spoken|whispered|whisper|shouted|screamed|scream|sung|sing|"
    r"instrumental|solo|guitar|drums?|bass|build[ -]?up|drop|fade|pause|"
    r"repeat|twice|laughs?|ad ?libs?|gang vocals?|no vocals|"
    r"x\s?\d+|\d+\s?x)\b",
    re.I,
)


def parse(text: str) -> dict:
    title = style = exclude = ""
    body: list[str] = []
    started = False
    for raw in text.splitlines():
        line = raw.rstrip()
        upper = line.strip().upper()
        if upper.startswith("TITLE:"):
            title = line.split(":", 1)[1].strip()
        elif upper.startswith("STYLE:"):
            style = line.split(":", 1)[1].strip()
        elif upper.startswith("EXCLUDE:"):
            exclude = line.split(":", 1)[1].strip()
        elif not line.strip():
            if started:
                body.append("")
        else:
            started = True
            body.append(line)
    return {
        "title": title,
        "style": style,
        "exclude": exclude,
        "lyrics": "\n".join(body).strip(),
    }


def sections(lyrics: str) -> list[tuple[str, list[str]]]:
    out: list[tuple[str, list[str]]] = []
    current, lines = "", []
    for raw in lyrics.splitlines():
        m = SECTION_RE.match(raw.strip())
        if m:
            if current or lines:
                out.append((current, lines))
            current = m.group(1).strip()
            lines = []
        else:
            lines.append(raw.strip())
    if current or lines:
        out.append((current, lines))
    return out


def base_section(name: str) -> str:
    return re.split(r"[:|]", name)[0].strip().lower()


def syllables(line: str) -> int:
    total = 0
    for word in re.findall(r"[A-Za-zÄÖÜäöüß]+", line):
        groups = VOWELS.findall(word.lower())
        merged = 0
        for group in groups:
            if merged and group in ("i", "u") and "ie" in word.lower():
                continue
            merged += 1
        total += merged
    return total


def rhyme_key(line: str) -> str:
    words = re.findall(r"[A-Za-zÄÖÜäöüß]+", line)
    if not words:
        return ""
    word = words[-1].lower().translate(str.maketrans("äöü", "aou"))
    groups = list(VOWELS.finditer(word))
    return word[groups[-1].start() :] if groups else word


def scheme(lines: list[str]) -> str:
    letters, keys = [], []
    for line in lines:
        key = rhyme_key(line)
        if not key:
            continue
        if key not in keys:
            keys.append(key)
            letters.append(chr(65 + len(keys) - 1))
        else:
            letters.append(chr(65 + keys.index(key)))
    return "".join(letters)


def number_lines(lines: list[str]) -> list[str]:
    hits = []
    for line in lines:
        if line.startswith("[") or line.startswith("("):
            continue
        if re.search(r"\d", line) or NUM_WORDS.search(line):
            hits.append(line)
    return hits


def number_tokens(lines: list[str]) -> set[str]:
    tokens: set[str] = set()
    for line in lines:
        if line.startswith("[") or line.startswith("("):
            continue
        tokens.update(re.findall(r"\d+", line))
        tokens.update(t.lower() for t in NUM_WORDS.findall(line))
    return tokens


def check(path: Path, limits: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    song = parse(path.read_text(encoding="utf-8-sig"))
    title, style, exclude, lyrics = (
        song["title"],
        song["style"],
        song["exclude"],
        song["lyrics"],
    )

    if not title:
        errors.append("missing TITLE:")
    if not style:
        errors.append("missing STYLE:")
    if not lyrics:
        errors.append("no lyrics")

    if len(title) > limits["title"]:
        errors.append(f"title {len(title)} chars > {limits['title']}")
    if len(style) > limits["style"]:
        errors.append(f"style {len(style)} chars > {limits['style']}")
    elif len(style) < 120:
        warnings.append(f"style only {len(style)} chars; 120-300 steers better")
    elif len(style) > 400:
        warnings.append(f"style {len(style)} chars; over 400 usually dilutes")
    if len(exclude) > limits["exclude"]:
        errors.append(f"exclude {len(exclude)} chars > {limits['exclude']}")
    elif len(exclude) > 200:
        warnings.append(f"exclude {len(exclude)} chars; some APIs cap at 200")
    if len(lyrics) > limits["lyrics"]:
        errors.append(f"lyrics {len(lyrics)} chars > {limits['lyrics']}")
    elif len(lyrics) > 3000:
        warnings.append(f"lyrics {len(lyrics)} chars; over 3000 gets rushed")
    elif len(lyrics) < 600:
        warnings.append(f"lyrics only {len(lyrics)} chars; enough for a full song?")

    secs = sections(lyrics)
    names = [base_section(n) for n, _ in secs]
    unknown = sorted(
        {n for n in names if n and n not in SECTIONS and n.split(" ")[0] not in SECTIONS}
    )
    if unknown:
        warnings.append("unknown section tags: " + ", ".join(f"[{u}]" for u in unknown))
    if not any(n.startswith("verse") for n in names):
        errors.append("no [Verse] section")
    choruses = [lines for n, lines in secs if base_section(n) == "chorus"]
    finals = [lines for n, lines in secs if base_section(n) == "final chorus"]
    if not choruses:
        errors.append("no [Chorus] section")
    elif len(choruses) < 2:
        warnings.append("only one [Chorus]; a song usually needs a repeat")
    if not any(n == "end" for n in names):
        warnings.append("no [End]; the model may add a fade or a bonus chorus")

    def norm(lines):
        return [line.strip().lower() for line in lines if line.strip() and not line.startswith("(")]

    if len(choruses) > 1:
        first = norm(choruses[0])
        for i, other in enumerate(choruses[1:], 2):
            diff = sum(1 for a, b in zip(first, norm(other)) if a != b)
            diff += abs(len(first) - len(norm(other)))
            if diff > 1:
                warnings.append(
                    f"chorus {i} differs from chorus 1 by {diff} lines; "
                    "keep it verbatim to lock the melody"
                )
    if finals and choruses and norm(finals[0]) == norm(choruses[0]):
        warnings.append(
            "[Final Chorus] is identical to the first chorus; change one line so it pays"
        )

    seen: set[str] = set()
    for name, lines in secs:
        for line in lines:
            for inner in PAREN.findall(line):
                key = inner.strip().lower()
                if key and key not in seen and DIRECTION.search(inner):
                    seen.add(key)
                    warnings.append(
                        f"parentheses are sung, not directions: ({inner.strip()}) "
                        f"in [{name}]; move it into the section header"
                    )

    longs, odd = [], []
    for name, lines in secs:
        base = base_section(name)
        for line in lines:
            if not line or line.startswith("[") or line.startswith("("):
                continue
            count = syllables(line)
            if count > 16 and base not in ("intro", "outro"):
                longs.append(f"{count} syllables in [{name}]: {line}")
            if len(line) > 90:
                odd.append(f"{len(line)} chars in [{name}]: {line}")
    warnings.extend(longs)
    warnings.extend(odd)

    nums = number_tokens(lyrics.splitlines())
    if len(nums) > 2:
        lines = number_lines(lyrics.splitlines())
        warnings.append(
            f"{len(nums)} different numbers ({', '.join(sorted(nums))}); keep one, on the punchline"
        )
        for line in lines[:4]:
            warnings.append("  number: " + line)

    low = lyrics.lower()
    for phrase in SLOP:
        if phrase in low:
            warnings.append(f"slop phrase: {phrase!r}")
    for fill in DE_FILLER + EN_FILLER:
        if re.search(rf"\b{re.escape(fill)}\b", low):
            warnings.append(f"filler: {fill!r}")
    abstract = sorted({w for w in re.findall(r"[a-zäöüß]+", low) if w in ABSTRACT})
    if len(abstract) >= 3:
        warnings.append("abstract nouns: " + ", ".join(abstract))

    return errors, warnings


def report(path: Path, limits: dict) -> int:
    errors, warnings = check(path, limits)
    song = parse(path.read_text(encoding="utf-8-sig"))
    lyrics = song["lyrics"]
    secs = sections(lyrics)
    body = [line for _, lines in secs for line in lines if line and not line.startswith(("(", "["))]
    counts = [syllables(line) for line in body]
    print(f"{path}: {song['title'] or path.stem}")
    print(
        f"  style {len(song['style'])} | exclude {len(song['exclude'])} | "
        f"lyrics {len(lyrics)} | sections {len(secs)} | lines {len(body)}"
    )
    if counts:
        print(
            f"  syllables avg {sum(counts) / len(counts):.1f} "
            f"max {max(counts)} | number tokens {len(number_tokens(lyrics.splitlines()))}"
        )
    for name, lines in secs:
        text = [line for line in lines if line and not line.startswith(("(", "["))]
        if text:
            print(f"  {name or '(untagged)'}: {scheme(text)}")
    for e in errors:
        print(f"  ERROR {e}")
    for w in warnings:
        print(f"  warn  {w}")
    if not errors and not warnings:
        print("  clean")
    return 1 if errors else 0


def self_test() -> int:
    good = (
        "TITLE: Test Song\n"
        "STYLE: English vocals, street punk at 168 BPM, distorted power chords, "
        "D-beat drums, shouted male lead, gang vocals, raw live mix\n"
        "EXCLUDE: pop, autotune, ballad\n\n"
        "[Verse 1]\nThe door is open and the room is cold\n"
        "A chair still holds your coat\n\n"
        "[Chorus]\nWe go down to the river\nWe go down to the river\n\n"
        "[Verse 2]\nThe kettle ticks and the window shakes\nI count the cars that never stop\n\n"
        "[Chorus]\nWe go down to the river\nWe go down to the river\n\n"
        "[End]\n"
    )
    bad = "\n".join(("STYLE:" if line.startswith("STYLE:") else line) for line in good.splitlines())
    bad = "\n".join(
        line for line in bad.splitlines() if "[Chorus]" not in line and "river" not in line
    )
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "good.txt"
        p.write_text(good, encoding="utf-8")
        errors, warnings = check(p, V6)
        assert not errors, errors
        assert len(warnings) <= 2, warnings
        q = Path(tmp) / "bad.txt"
        q.write_text(bad, encoding="utf-8")
        errors, _ = check(q, V6)
        assert any("STYLE" in e for e in errors), errors
        assert any("Chorus" in e for e in errors), errors
        stage = good.replace("[End]", "[Bridge]\n(whispered) one more time\n\n[End]")
        s = Path(tmp) / "stage.txt"
        s.write_text(stage, encoding="utf-8")
        errors, warnings = check(s, V6)
        assert not errors, errors
        assert any("parentheses are sung" in w for w in warnings), warnings
    assert syllables("We go down to the river") == 7
    assert rhyme_key("river") == rhyme_key("river")
    assert rhyme_key("coat") != rhyme_key("cold")
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    limits = V6
    paths = []
    for arg in argv:
        if arg == "--self-test":
            return self_test()
        if arg == "--model" or arg.startswith("--model="):
            continue
        if arg == "legacy":
            continue
        paths.append(arg)
    if "--model" in argv:
        idx = argv.index("--model")
        if idx + 1 < len(argv) and argv[idx + 1] == "legacy":
            limits = LEGACY
    if "--model=legacy" in argv:
        limits = LEGACY
    paths = [p for p in paths if p not in ("--model", "legacy")]
    if not paths:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    missing = [p for p in paths if not Path(p).exists()]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    return max(report(Path(p), limits) for p in paths)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
