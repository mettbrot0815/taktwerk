#!/usr/bin/env python3
"""Validate a TITLE / STYLE / EXCLUDE lyric file before spending credits.

Usage:
  python check_song.py song.txt [more.txt ...]
  python check_song.py --lyrics-only draft.txt
  python check_song.py --verse-only verse.txt
  python check_song.py --self-test

--lyrics-only reviews a pasted lyric without requiring TITLE, STYLE or EXCLUDE;
--verse-only accepts a verse without a chorus. Missing sections become warnings
in both relaxed modes.

Exit code 0 = no errors (warnings allowed), 1 = errors, 2 = bad usage.
Stdlib only; Python 3.12+.
"""

import re
import sys
from collections import Counter
from pathlib import Path

V6 = {"title": 80, "style": 1000, "exclude": 1000, "lyrics": 5000}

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
DE_TAGS = {"strophe", "refrain", "brücke", "bruecke"}
DE_TAG_MAP = {"strophe": "verse", "refrain": "chorus", "brücke": "bridge", "bruecke": "bridge"}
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
    r"\b(eins|zwei|drei|vier|fünf|sechs|sieben|acht|neun|"
    r"zehn|elf|zwölf|zwanzig|dreißig|vierzig|fünfzig|sechzig|siebzig|achtzig|"
    r"neunzig|hundert|tausend|million|"
    r"one|two|three|four|five|six|seven|eight|nine|ten|twenty|"
    r"hundred|thousand)\b",
    re.I,
)
SECTION_RE = re.compile(r"^\[([^\]]+)\]\s*$")
VOWELS = re.compile(r"[aeiouyäöü]+")
DIPHTHONGS = {"ei", "ai", "au", "äu", "eu", "ie", "ou", "oi", "ui"}
LONG_VOWELS = {"aa", "ee", "oo", "uu"}
RAP_STYLE = re.compile(r"\b(rap|hip[- ]?hop|trap|drill|boom[- ]?bap|grime|phonk)\b", re.I)
PAREN = re.compile(r"\(([^)]*)\)")
# v6 sings parentheses, so these read as backing vocals instead of directions.
DIRECTION = re.compile(
    r"\b(?:spoken|whispered|whisper|shouted|screamed|scream|sung|sing|"
    r"instrumental|solo|guitar|drums?|bass|build[ -]?up|drop|fade|pause|"
    r"repeat|twice|laughs?|ad ?libs?|gang vocals?|no vocals|"
    r"x\s?\d+|\d+\s?x)\b",
    re.I,
)
NEGATION = re.compile(r"\b(?:no|without|avoid|don['’]?t|not)\s+[\w'’-]+", re.I)
SHORTHAND = re.compile(r"\b(?:x\s?\d+|\d+\s?x|twice|repeat)\b", re.I)
TRANSLIT = (
    "schoen",
    "koennen",
    "moechte",
    "fuer",
    "ueber",
    "gruen",
    "waehrend",
    "moeglich",
    "strasse",
    "grosse",
    "heisst",
)
CALQUES = ("bekomme müde",)
EN_STOP = {"the", "you", "and", "i", "we", "my", "your", "is", "are", "to", "of", "was"}
DE_STOP = {"ich", "du", "wir", "und", "nicht", "der", "die", "das", "ein", "eine", "mit", "für"}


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


def en_section(name: str) -> str:
    base = base_section(name)
    head, _, rest = base.partition(" ")
    mapped = DE_TAG_MAP.get(head)
    if not mapped:
        return base
    return f"{mapped} {rest}".strip()


def section_kind(name: str) -> str:
    return re.sub(r"\s+\d+$", "", en_section(name))


def norm_line(line: str) -> str:
    return re.sub(r"[^\wäöüß]+", " ", line.lower()).strip()


def body_lines(secs: list[tuple[str, list[str]]]) -> list[str]:
    return [
        line.strip()
        for _, lines in secs
        for line in lines
        if line.strip() and not line.startswith(("(", "["))
    ]


def hook_of(secs: list[tuple[str, list[str]]]) -> tuple[str, int, str]:
    pairs = [(norm_line(line), line) for line in body_lines(secs)]
    if not pairs:
        return "", 0, ""
    norm, count = Counter(n for n, _ in pairs).most_common(1)[0]
    return next(line for n, line in pairs if n == norm), count, norm


def title_hits(title: str, secs: list[tuple[str, list[str]]]) -> int:
    target = norm_line(title)
    if not target:
        return 0
    return sum(norm_line(line).count(target) for line in body_lines(secs))


def language_mix(secs: list[tuple[str, list[str]]]) -> tuple[int, int]:
    de = en = 0
    for line in body_lines(secs):
        words = set(re.findall(r"[a-zäöüß]+", line.lower()))
        if words & DE_STOP:
            de += 1
        elif words & EN_STOP:
            en += 1
    return de, en


def syllable_nuclei(run: str) -> int:
    """Approximate the nuclei in a written vowel run.

    A diphthong or a doubled long vowel counts once; a hiatus counts each vowel.
    This is a spelling heuristic, not a pronunciation dictionary.
    """
    if run in LONG_VOWELS:
        return 1
    count = 0
    i = 0
    while i < len(run):
        if run[i : i + 2] in DIPHTHONGS:
            count += 1
            i += 2
        else:
            count += 1
            i += 1
    return count


def syllables(line: str) -> int:
    total = 0
    for word in re.findall(r"[A-Za-zÄÖÜäöüß]+", line):
        cleaned = word.lower().replace("qu", "q")
        total += sum(syllable_nuclei(run) for run in VOWELS.findall(cleaned))
    return total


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


def check(
    path: Path, lyrics_only: bool = False, verse_only: bool = False
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    limits = V6
    song = parse(path.read_text(encoding="utf-8-sig"))
    title, style, exclude, lyrics = (
        song["title"],
        song["style"],
        song["exclude"],
        song["lyrics"],
    )

    if not lyrics_only:
        if not title:
            errors.append("missing TITLE:")
        if not style:
            errors.append("missing STYLE:")
    if not lyrics:
        errors.append("no lyrics")

    if len(title) > limits["title"]:
        errors.append(f"title {len(title)} chars > {limits['title']}")
    if style:
        if len(style) > limits["style"]:
            errors.append(f"style {len(style)} chars > {limits['style']}")
        elif len(style) < 120:
            warnings.append(f"style only {len(style)} chars; 120-300 steers better")
        elif len(style) > 400:
            warnings.append(f"style {len(style)} chars; over 400 usually dilutes")
    for phrase in sorted({m.group(0).lower() for m in NEGATION.finditer(style)} - {"no wave"}):
        warnings.append(f"negation in STYLE: {phrase!r}; put it in EXCLUDE")
    if len(exclude) > limits["exclude"]:
        errors.append(f"exclude {len(exclude)} chars > {limits['exclude']}")
    elif len(exclude) > 200:
        warnings.append(f"exclude {len(exclude)} chars; some APIs cap at 200")
    if len(lyrics) > limits["lyrics"]:
        errors.append(f"lyrics {len(lyrics)} chars > {limits['lyrics']}")
    elif len(lyrics) > 3000:
        warnings.append(
            f"long lyric input ({len(lyrics)} chars); review syllable density, "
            "section length and tempo - compression is model- and take-dependent"
        )
    elif len(lyrics) < 600:
        warnings.append(f"lyrics only {len(lyrics)} chars; enough for a full song?")

    secs = sections(lyrics)
    raw_names = [base_section(n) for n, _ in secs]
    names = [en_section(n) for n, _ in secs]
    for name, _ in secs:
        parts = re.split(r"[:|]", name, maxsplit=1)
        if SHORTHAND.search(parts[0]):
            warnings.append(f"repeat shorthand in [{name}]; paste the full section")
        if len(parts) > 1 and len(re.findall(r"[\w'’-]+", parts[1])) > 12:
            warnings.append(f"long cue in [{name}]; keep it under 12 words")
    verses = [n for n in names if re.fullmatch(r"verse\s*\d+", n)]
    for v in sorted({v for v in verses if verses.count(v) > 1}):
        warnings.append(f"[{v.title()}] used {verses.count(v)} times; number verses in order")
    unknown = sorted(
        {
            n
            for n in raw_names
            if n
            and n not in SECTIONS
            and n.split(" ")[0] not in SECTIONS
            and not SHORTHAND.search(n)
        }
    )
    for name in sorted(unknown):
        if name.split(" ")[0] in DE_TAGS:
            warnings.append(f"German section tag [{name}] is often sung; use the English tag")
    unknown = [name for name in unknown if name.split(" ")[0] not in DE_TAGS]
    if unknown:
        warnings.append("unknown section tags: " + ", ".join(f"[{u}]" for u in unknown))
    missing = errors if not lyrics_only else warnings
    if not any(n.startswith("verse") for n in names):
        missing.append("no [Verse] section")
    chorus_sections = [
        (name, lines)
        for name, lines in secs
        if section_kind(name) in ("chorus", "final chorus", "hook")
    ]
    finals = [lines for name, lines in chorus_sections if section_kind(name) == "final chorus"]
    if not chorus_sections and not verse_only:
        missing.append("no [Chorus] section")
    elif len(chorus_sections) < 2 and not verse_only:
        warnings.append("only one [Chorus]; a song usually needs a repeat")
    if not any(n == "end" for n in names):
        warnings.append("no [End]; the model may add a fade or a bonus chorus")

    def norm(lines):
        return [line.strip().lower() for line in lines if line.strip() and not line.startswith("(")]

    if len(chorus_sections) > 1:
        first = norm(chorus_sections[0][1])
        for i, (name, lines) in enumerate(chorus_sections[1:], 2):
            other = norm(lines)
            diff = sum(1 for a, b in zip(first, other, strict=False) if a != b)
            diff += abs(len(first) - len(other))
            if diff > 1:
                label = "final chorus" if section_kind(name) == "final chorus" else f"chorus {i}"
                warnings.append(
                    f"{label} differs from chorus 1 by {diff} lines; "
                    "keep repeats verbatim and change one line in the final"
                )
    if finals and chorus_sections and norm(finals[-1]) == norm(chorus_sections[0][1]):
        warnings.append(
            "[Final Chorus] is identical to the first chorus; change one line so it pays"
        )
    hook, hook_count, hook_norm = hook_of(secs)
    if hook_norm and hook_count == 1 and not verse_only:
        warnings.append("no line repeats; the hook may be buried")
    elif hook_norm and chorus_sections:
        in_chorus = any(
            hook_norm in [norm_line(line) for line in lines] for _, lines in chorus_sections
        )
        if not in_chorus:
            warnings.append(f"most repeated line sits outside the chorus: {hook!r}")
    if title and title_hits(title, secs) == 0:
        warnings.append("title never appears in the lyric; fine if deliberate")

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

    longs, odd, flat = [], [], []
    rap = bool(style and RAP_STYLE.search(style))
    long_limit = 24 if rap else 16
    for name, lines in secs:
        base = base_section(name)
        kind = section_kind(name)
        counts = []
        for line in lines:
            if not line or line.startswith("[") or line.startswith("("):
                continue
            count = syllables(line)
            counts.append(count)
            if count > long_limit and base not in ("intro", "outro"):
                longs.append(f"{count} syllables (approx.) in [{name}]: {line}")
            if len(line) > 90:
                odd.append(f"{len(line)} chars in [{name}]: {line}")
        if (
            not rap
            and kind.startswith("verse")
            and len(counts) >= 4
            and max(counts) - min(counts) <= 1
        ):
            flat.append(
                f"verse [{name}] is metrically flat ({min(counts)}-{max(counts)} syllables "
                f"approx.); break one line where the meaning turns"
            )
    warnings.extend(longs)
    warnings.extend(odd)
    warnings.extend(flat)

    nums = number_tokens(lyrics.splitlines())
    if len(nums) > 2:
        lines = number_lines(lyrics.splitlines())
        warnings.append(
            f"{len(nums)} different numbers ({', '.join(sorted(nums))}); check each earns its place"
        )
        for line in lines[:4]:
            warnings.append("  number: " + line)

    low = lyrics.lower()
    for phrase in SLOP:
        if phrase in low:
            warnings.append(
                f"possible stock phrase: {phrase!r}; check whether it has a function here"
            )
    for fill in DE_FILLER + EN_FILLER:
        if re.search(rf"\b{re.escape(fill)}\b", low):
            warnings.append(f"filler: {fill!r}")
    abstract = sorted({w for w in re.findall(r"[a-zäöüß]+", low) if w in ABSTRACT})
    if len(abstract) >= 3:
        warnings.append("abstract nouns: " + ", ".join(abstract))

    de_lines, en_lines = language_mix(secs)
    if de_lines >= 2 and de_lines > en_lines:
        text = "\n".join(body_lines(secs))
        if style and re.search(r"\benglish vocals\b", style, re.I):
            warnings.append("German lyric but STYLE says English vocals; state the language once")
        elif style and not re.search(r"\b(?:german|deutsch)\b", style, re.I):
            warnings.append("German lyric but STYLE never names the language; add 'German vocals'")
        if en_lines >= 2 and en_lines * 5 >= de_lines + en_lines:
            if not re.search(r"\[[^\]]*\b(?:DE|EN)\b[^\]]*\]", lyrics):
                warnings.append(
                    f"{en_lines} English lines among {de_lines + en_lines}; "
                    "mixed lines can flip the accent: tag sections or keep one language"
                )
        for word in TRANSLIT:
            if re.search(rf"\b{word}\b", text, re.I):
                warnings.append(f"transliterated umlaut: {word!r}; keep the standard spelling")
        for phrase in CALQUES:
            if phrase in text.lower():
                warnings.append(f"calque: {phrase!r}; write the German phrase")
        if re.search(r"\b(?:du|dich|dir|dein\w*)\b", text, re.I) and re.search(r"\bIhnen\b", text):
            warnings.append("mixes du and Sie (`Ihnen`); pick one register")
        for m in re.finditer(r"\b(?:1[0-9]{3}|20[0-9]{2})\b", text):
            warnings.append(f"year as digits: {m.group(0)}; write it out")

    return errors, warnings


def report(path: Path, lyrics_only: bool = False, verse_only: bool = False) -> int:
    errors, warnings = check(path, lyrics_only, verse_only)
    song = parse(path.read_text(encoding="utf-8-sig"))
    lyrics = song["lyrics"]
    secs = sections(lyrics)
    body = [line for _, lines in secs for line in lines if line and not line.startswith(("(", "["))]
    counts = [syllables(line) for line in body]
    suffix = " [lyrics only]" if lyrics_only else " [verse only]" if verse_only else ""
    print(f"{path}: {song['title'] or path.stem}{suffix}")
    print(
        f"  style {len(song['style'])} | exclude {len(song['exclude'])} | "
        f"lyrics {len(lyrics)} | sections {len(secs)} | lines {len(body)}"
    )
    if counts:
        print(
            f"  syllables approx avg {sum(counts) / len(counts):.1f} "
            f"max {max(counts)} | number tokens {len(number_tokens(lyrics.splitlines()))}"
        )
    hook, hook_count, _ = hook_of(secs)
    hits = title_hits(song["title"], secs)
    if song["title"]:
        print(f"  title mentions {hits} | hook x{hook_count}: {hook[:60]}")
    elif hook:
        print(f"  hook x{hook_count}: {hook[:60]}")
    choruses = [lines for n, lines in secs if section_kind(n) == "chorus"]
    finals = [lines for n, lines in secs if section_kind(n) == "final chorus"]
    if choruses:
        first = [line for line in choruses[0] if line and not line.startswith(("(", "["))]
        average = sum(syllables(line) for line in first) / len(first) if first else 0
        print(f"  chorus {len(first)} lines x{len(choruses)}, avg {average:.1f} syllables")
    if finals and choruses:
        first = [norm_line(line) for line in choruses[0] if line.strip()]
        last = [norm_line(line) for line in finals[0] if line.strip()]
        delta = sum(1 for a, b in zip(first, last, strict=False) if a != b) + abs(
            len(first) - len(last)
        )
        print(f"  final chorus delta {delta} line(s)")
    print(
        "  order: "
        + " > ".join(re.split(r"[:|]", name)[0].strip() or "(untagged)" for name, _ in secs)
    )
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
        errors, warnings = check(p)
        assert not errors, errors
        assert len(warnings) <= 2, warnings

        def warns_for(text: str) -> list[str]:
            p.write_text(text, encoding="utf-8")
            errors, warnings = check(p)
            assert not errors, errors
            return warnings

        q = Path(tmp) / "bad.txt"
        q.write_text(bad, encoding="utf-8")
        errors, _ = check(q)
        assert any("STYLE" in e for e in errors), errors
        assert any("Chorus" in e for e in errors), errors
        stage = good.replace("[End]", "[Bridge]\n(whispered) one more time\n\n[End]")
        assert any("parentheses are sung" in w for w in warns_for(stage))
        assert any(
            "negation in STYLE" in w
            for w in warns_for(good.replace("English vocals,", "no autotune, English vocals,", 1))
        )
        assert any(
            "repeat shorthand" in w for w in warns_for(good.replace("[Verse 2]", "[Verse 2 x2]", 1))
        )
        flat = (
            "[Verse 1]\nOne two three four five six\nOne two three four five six\n"
            "One two three four five six\nOne two three four five six\n\n"
            "[Chorus]\nWe go down to the river\nWe go down to the river\n\n[End]\n"
        )
        assert any("metrically flat" in w for w in warns_for(good.split("[Verse 1]")[0] + flat))
        assert not any("metrically flat" in w for w in warns_for(good))
        assert any(
            "long cue" in w
            for w in warns_for(
                good.replace(
                    "[Chorus]",
                    "[Chorus: kick, snare, hats, bass, guitar, keys, pads, gang vocals, "
                    "key change, double time, stop, go, end]",
                    1,
                )
            )
        )
        assert any(
            "used 2 times" in w for w in warns_for(good.replace("[Verse 2]", "[Verse 1]", 1))
        )
        assert any(
            "German section tag" in w
            for w in warns_for(good.replace("[End]", "[Strophe]\nEin letztes Wort\n\n[End]"))
        )
        german = (
            good.replace("[Verse 1]", "[Strophe 1]")
            .replace("[Verse 2]", "[Strophe 2]")
            .replace("[Chorus]", "[Refrain]")
        )
        german_warns = warns_for(german)
        assert any("German section tag" in w for w in german_warns), german_warns
        assert not any("no [Verse]" in w or "no [Chorus]" in w for w in german_warns), german_warns

        bare = (
            "[Verse 1]\nThe door is open and the room is cold\n"
            "A chair still holds your coat\n\n"
            "[Chorus]\nWe go down to the river\nWe go down to the river\n\n"
            "[End]\n"
        )
        p.write_text(bare, encoding="utf-8")
        errors, _ = check(p, lyrics_only=True)
        assert not errors, errors
        errors, _ = check(p)
        assert any("TITLE" in e for e in errors), errors
        unchecked = Path(tmp) / "bare.txt"
        unchecked.write_text("just one line with no tags\n", encoding="utf-8")
        errors, warnings = check(unchecked, lyrics_only=True)
        assert not errors, errors
        assert any("Verse" in w for w in warnings), warnings
        numbered = good.replace("[Chorus]", "[Chorus 1]", 1).replace("[Chorus]", "[Chorus 2]", 1)
        p.write_text(numbered, encoding="utf-8")
        assert not any("no [Chorus]" in e for e in check(p)[0]), numbered
        single = good.replace(
            "[Chorus]\nWe go down to the river\nWe go down to the river\n\n[End]",
            "[Final Chorus]\nWe go down to the river\nWe go down to the river\n\n[End]",
        )
        assert not any("only one [Chorus]" in w for w in warns_for(single))
        assert any("identical to the first chorus" in w for w in warns_for(single))
        one_off = single.replace(
            "[Final Chorus]\nWe go down to the river\nWe go down to the river",
            "[Final Chorus]\nWe go down to the river\nWe go down to the river\n"
            "We go down to the river",
        )
        one_warns = warns_for(one_off)
        assert not any("final chorus differs" in w for w in one_warns), one_warns
        assert not any("identical" in w for w in one_warns), one_warns
        two_off = single.replace(
            "[Final Chorus]\nWe go down to the river\nWe go down to the river",
            "[Final Chorus]\nWe go down to the river\nWe go down to the river\n"
            "We go down to the river\nWe go down to the river",
        )
        assert any("final chorus differs" in w for w in warns_for(two_off))
        assert any("title never appears" in w for w in warns_for(good))
        verse_repeat = good.replace(
            "The door is open and the room is cold\nA chair still holds your coat",
            "Same line again\nSame line again\nSame line again\nSame line again\nSame line again",
            1,
        )
        assert any("outside the chorus" in w for w in warns_for(verse_repeat))
        german = (
            "TITLE: Test\n"
            "STYLE: German vocals, indie rock at 120 BPM, clean guitars, dry drums, "
            "close male vocal, live band\n"
            "EXCLUDE: pop\n\n"
            "[Verse 1]\nIch hab dich gesehen, du warst so schoen\n"
            "Ich bekomme müde, ich ruf dich an\n\n"
            "[Chorus]\nWir gehen runter zum Fluss\nWir gehen runter zum Fluss\n\n"
            "[Verse 2]\nIm Jahr 1989 war alles anders\n"
            "The city never sleeps at night\nWe are young and we are free\n"
            "Ihnen gehört die Stadt, du weißt es noch\n\n"
            "[Chorus]\nWir gehen runter zum Fluss\nWir gehen runter zum Fluss\n\n"
            "[End]\n"
        )
        german_warnings = warns_for(german)
        for expected in (
            "transliterated umlaut",
            "calque",
            "mixes du and Sie",
            "year as digits",
            "English lines among",
        ):
            assert any(expected in w for w in german_warnings), (expected, german_warnings)
        missing_lang = german.replace("STYLE: German vocals,", "STYLE: ", 1)
        assert any("never names the language" in w for w in warns_for(missing_lang))
        wrong_lang = german.replace("German vocals,", "English vocals,", 1)
        assert any("says English vocals" in w for w in warns_for(wrong_lang))

        verse_only = (
            "TITLE: Test\n"
            "STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, rap vocals\n"
            "EXCLUDE: pop\n\n"
            "[Verse 1]\nZeile hier\nZeile hier\nZeile hier\nZeile hier\n\n[End]\n"
        )
        p.write_text(verse_only, encoding="utf-8")
        errors, _ = check(p)
        assert any("no [Chorus]" in e for e in errors), errors
        errors, _ = check(p, verse_only=True)
        assert not errors, errors
    assert syllables("We go down to the river") == 7
    for word, count in {
        "Feuer": 2,
        "Treue": 2,
        "Bauer": 2,
        "Chaos": 2,
        "Familie": 3,
        "Theater": 3,
        "Quelle": 2,
        "Miete": 2,
        "Knie": 1,
        "See": 1,
        "Boot": 1,
    }.items():
        assert syllables(word) == count, (word, syllables(word))
    assert number_tokens(["Gold liegt auf dem Tisch"]) == set()
    assert number_tokens(["zwei Ideen und drei Fragen"]) == {"zwei", "drei"}
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    paths = []
    lyrics_only = False
    verse_only = False
    for arg in argv:
        if arg in ("--help", "-h"):
            print(__doc__.strip())
            return 0
        if arg == "--self-test":
            return self_test()
        if arg in ("--lyrics-only", "-l"):
            lyrics_only = True
            continue
        if arg in ("--verse-only", "-v"):
            verse_only = True
            continue
        paths.append(arg)
    if not paths:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    missing = [p for p in paths if not Path(p).exists()]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    return max(report(Path(p), lyrics_only, verse_only) for p in paths)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
