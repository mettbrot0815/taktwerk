#!/usr/bin/env python3
"""Validate a TITLE / STYLE / EXCLUDE lyric file before spending credits.

Usage:
  python check_song.py song.txt [more.txt ...]
  python check_song.py --lyrics-only draft.txt
  python check_song.py --verse-only verse.txt
  python check_song.py --rap verse.txt
  python check_song.py --facts source.txt song.txt
  python check_song.py --json song.txt
  python check_song.py --self-test

--lyrics-only reviews a pasted lyric without requiring TITLE or STYLE
(EXCLUDE is always optional);
--verse-only accepts a bare verse without a chorus or package; --rap forces the
rap profile for a bare draft; --facts checks whether each detected number token
appears in a provided source file. It is a token cross-check, not semantic or
factual verification: it cannot check what the number refers to or whether the
claim is true. --json prints one object per file. Missing sections become warnings
in both relaxed modes. Warnings also flag suspected style tags, v6.1 clean-lead
risk words (explicit terms plus contextual phrases), full songs with no
delivery/arrangement cue in any section header, and breath-like unknown tags such
as [breath]. Language checks are spot checks over short lists, not complete
detection. Files are read as UTF-8, then Windows-1252 with a warning; UTF-16 is
rejected.

Exit code 0 = no errors (warnings allowed), 1 = errors, 2 = bad usage.
Stdlib only; Python 3.12+.
"""

import codecs
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

V6 = {"title": 80, "style": 1000, "exclude": 1000, "lyrics": 5000}
# Lyrics and jobs packages are orders of magnitude below this; the cap turns a
# hostile or mistaken multi-gigabyte input into a named error, not an OOM.
MAX_FILE_BYTES = 5 * 1024 * 1024

SECTIONS = {
    # structural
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
    "part",
    "movement",
    "final chorus",
    "outro",
    "end",
    # vocal directions
    "male vocal",
    "female vocal",
    "duet",
    "harmony",
    "backing vocals",
    "choir",
    "rap",
    "spoken",
    "spoken word",
    "whisper",
    "belted",
    "scream",
    "ad-lib",
    "adlib",
    "humming",
    # instrumental and dynamic directions
    "guitar solo",
    "piano solo",
    "bass solo",
    "drum solo",
    "saxophone solo",
    "synth solo",
    "solo",
    "instrumental break",
    "fade in",
    "fade out",
    "crescendo",
    "decrescendo",
    "silence",
    "key change",
    "tempo",
}

DE_FILLER = ("irgendwie", "eigentlich", "vielleicht", "wirklich", "ganz")
EN_FILLER = ("really", "somehow", "very", "truly")
DE_TAGS = {"strophe", "refrain", "brücke", "bruecke"}
DE_TAG_MAP = {"strophe": "verse", "refrain": "chorus", "brücke": "bridge", "bruecke": "bridge"}
BREATH_TAGS = frozenset({"breath", "breathe", "inhale", "exhale", "pause", "pauses"})
SLOP = (
    "in der heutigen",
    "es ist wichtig zu beachten",
    "spielt eine wichtige rolle",
    "sondern auch",
    "im herzen von",
    "atemberaubend",
    "das brennende herz",
    "die seele schreit",
    "regen wie tränen",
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
    "neon lights",
    "echoes of you",
)
CLICHE = (
    "die stille spricht",
    "meine seele tanzt",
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

# A practical detector, not a complete number parser for German compounds.
# It covers common cardinals and compounds such as dreihundertfünfzig,
# zweitausend and zwölfhundert, but not fractions, ordinals or every loan.
_NUM_ONE_TO_NINE = r"(?:ein|zwei|drei|vier|fünf|sechs|sieben|acht|neun)"
_NUM_ONE_TO_NINE_BARE = r"(?:zwei|drei|vier|fünf|sechs|sieben|acht|neun)"
_NUM_TEENS = (
    r"(?:zehn|elf|zwölf|dreizehn|vierzehn|fünfzehn|sechzehn|siebzehn|"
    r"achtzehn|neunzehn)"
)
_NUM_TENS = r"(?:zwanzig|dreißig|vierzig|fünfzig|sechzig|siebzig|achtzig|neunzig)"
_NUM_UNDER_100 = (
    rf"(?:{_NUM_ONE_TO_NINE}|{_NUM_TEENS}|{_NUM_TENS}|"
    rf"{_NUM_ONE_TO_NINE}und{_NUM_TENS})"
)
# Bare "ein" is an article, not a cardinal ("eins" is the number); it only
# counts inside compounds such as einundzwanzig, einhundert and eintausend.
_NUM_BARE_UNDER_100 = (
    rf"(?:eins|{_NUM_ONE_TO_NINE_BARE}|{_NUM_TEENS}|{_NUM_TENS}|"
    rf"{_NUM_ONE_TO_NINE}und{_NUM_TENS})"
)
_NUM_SMALL = rf"(?:null|{_NUM_BARE_UNDER_100})"
_NUM_HUNDREDS = rf"(?:{_NUM_UNDER_100})?hundert"
_NUM_THOUSANDS = rf"(?:(?:(?:{_NUM_UNDER_100})?hundert|{_NUM_UNDER_100})?tausend)"
_NUM_UNDER_MILLION = (
    rf"(?:{_NUM_THOUSANDS}(?:{_NUM_HUNDREDS})?(?:{_NUM_SMALL})?|"
    rf"{_NUM_HUNDREDS}(?:{_NUM_SMALL})?|{_NUM_SMALL})"
)
NUM_WORDS = re.compile(
    rf"\b(?:{_NUM_UNDER_MILLION}|"
    rf"(?:eine|{_NUM_UNDER_100})?million(?:en)?|"
    rf"(?:eine|{_NUM_UNDER_100})?milliard(?:e|en))\b",
    re.I,
)
SECTION_RE = re.compile(r"^\[([^\]]+)\]\s*$")
VOWELS = re.compile(r"[aeiouyäöü]+")
DIPHTHONGS = {"ei", "ai", "au", "äu", "eu", "ie", "ey", "ay", "ou", "oi"}
LONG_VOWELS = {"aa", "ee", "oo", "uu"}
RAP_STYLE = re.compile(
    r"\b(?:rap|deutschrap|hip[- ]?hop|trap|drill|boom[- ]?bap|grime|phonk|"
    r"g-funk|horrorcore)\b",
    re.I,
)
PAREN = re.compile(r"\(([^)]*)\)")
# v6 sings parentheses, so these read as backing vocals instead of directions.
DIRECTION = re.compile(
    r"\b(?:spoken|whispered|whisper|shouted|screamed|scream|sung|sing|"
    r"instrumental|solo|guitar|drums?|bass|build[ -]?up|drop|fade|pause|"
    r"repeat|twice|laughs?|ad ?libs?|gang vocals?|no vocals|"
    r"x\s?\d+|\d+\s?x)\b",
    re.I,
)
NEGATION = re.compile(
    r"\b(?:no|without|avoid|ohne|kein(?:e|en|em|er|es)?|don['’]?t|"
    r"not(?!\s+(?:only|just|merely)))\s+[\w'’-]+",
    re.I,
)
SHORTHAND = re.compile(r"\b(?:x\s?\d+|\d+\s?x|twice|repeat)\b", re.I)
# Tuning/frequency words in STYLE are style cues, not a tuning control: Suno
# has no documented A4-reference field in song creation. Exact A=432 Hz needs
# about -31.8 cents in post (1200*log2(432/440)). Warning only; spot check.
TUNING_CLAIM = re.compile(
    r"\b(?:(?:a\s*=\s*)?(?:432|440|444|528)\s*hz\b|\ba\s*=\s*(?:432|440)\b|concert\s+pitch\b)",
    re.I,
)
# Placeholder/template leakage in STYLE or EXCLUDE (5.25.24). Brackets are
# lyric section cues, not STYLE/EXCLUDE metadata; template words/phrases are
# warnings, not errors, and legitimate labels with real values stay unflagged.
PLACEHOLDER_PHRASE = re.compile(
    r"\b(?:gef(?:ü|ue)hl\s*(?:&|und|\+)\s*energie|szenen-?grund|"
    r"freitext|template|platzhalter|placeholder|"
    r"keine\s+offiziellen\s+begriffe|no\s+official\s+list)\b",
    re.I,
)
BRACKET_TOKEN = re.compile(r"\[[^\]\n]{1,60}\]")
META_STIMMUNG = re.compile(r"\bstimmung\s*[:=]", re.I)
# v6.1 can turn a stacking word in Style or a hook cue, next to hall or wide
# reverb, into a choir or crowd stack on the hook. The guard warns; it never
# blocks, because a deliberate wall of voices is a valid choice.
STACK_RE = re.compile(
    r"\b(?:doubled|double[- ]tracked|double[- ]track(?:s|ing)?|"
    r"(?:harmony|vocal)\s+stacks?|stacked\s+(?:harmonies|harmony|vocals|voices)|"
    r"layered\s+(?:harmonies|harmony|vocals)|harmony\s+vocals|"
    r"backing\s+vocals?|gang[- ]vocals?|gang[- ]shouts?|gang[- ]chants?|"
    r"choirs?|crowds?|call[- ]and[- ]response)\b",
    re.I,
)
HALL_RE = re.compile(r"\b(?:reverb|hall|cathedral|cavernous)\b", re.I)
AD_LIB_RE = re.compile(r"\b(?:ad[- ]?libs?|adlibs?)\b", re.I)
HOOK_KINDS = ("chorus", "final chorus", "hook")
# v6.1 clean-lead risk vocabulary from references/suno.md §1 and genres.md §1
# (practice, not a guarantee; a deliberate wall or wet room stays possible).
# Generic words that are common in ordinary style prose ("big heart",
# "living room recording") are matched only with a production noun. This is a
# spot check for explicit cues, not language understanding.
STYLE_RISK_RE = re.compile(
    r"\b(?:anthem|anthemic|stadium|arena|festival|concert|hall|reverb|"
    r"echo|cathedral|cavernous|choirs?|crowds?|gang\s+vocals?|group\s+vocals?|"
    r"gang\s+(?:shouts?|chants?)|call[- ]and[- ]response|singalong|chant|"
    r"harmon(?:y|ies)|layered|stacked|doubled|double[- ]track(?:ed|ing)?|"
    r"backing\s+vocals?|"
    r"(?:big|huge|massive|epic)\s+(?:anthem|anthemic|chorus|choir|choirs|crowd|crowds|"
    r"hook|vocals?|voices?|wall|reverb|hall|room)|"
    r"wall\s+of\s+(?:sound|vocals?|voices?|choir|harmon(?:y|ies)|guitars?|"
    r"reverb)|"
    r"wide\s+(?:reverb|hall|stereo|chorus|vocals?|voice|mix|sound|stage|room)|"
    r"room\s+(?:ambien[cs]e|reverb|noise)|"
    r"(?:big|huge|large|wide|empty|wet|live|echoing|cavernous)\s+room|"
    r"glossy\s+(?:production|mix|pop|polish|synth|sound|chorus|vocals?))\b",
    re.I,
)
# A bracket tag that looks like a pasted style prompt or field label can be
# sung or ignored in the lyrics and clash with STYLE. Heuristics, warnings only.
STYLE_TAG_LABELS = frozenset(
    {
        "style",
        "genre",
        "subgenre",
        "bpm",
        "tempo",
        "mood",
        "vibe",
        "instrument",
        "instruments",
        "vocal",
        "vocals",
        "voice",
        "voices",
        "language",
        "exclude",
        "negative",
        "production",
        "mix",
        "era",
        "decade",
        "topic",
        "theme",
        "key",
        "sound",
        "arrangement",
        "structure",
    }
)
STYLE_TAG_WORD_RE = re.compile(
    r"\b(?:acoustic|ambient|anthem|anthemic|arena|autotune|bass|big|blues|"
    r"boom[- ]?bap|catchy|choir|clean|concert|country|dance|dark|deutsch|drill|"
    r"drums?|dry|echo|edm?|electronic|english|epic|era|female|festival|folk|"
    r"german|glossy|guitar|hall|heavy|hip[- ]?hop|house|huge|indie|jazz|layered|"
    r"live|lo[- ]?fi|male|massive|metal|mix|piano|pop|production|punk|rap|raw|"
    r"reverb|rock|room|smooth|soft|stadium|stacked|synth|techno|trap|upbeat|"
    r"vocals?|wall|warm|wide)\b",
    re.I,
)
BPM_TAG_RE = re.compile(r"\b\d{2,3}\s*bpm\b", re.I)
BRACKET_RE = re.compile(r"\[([^\[\]]+)\]")
# German umlaut transliteration stems (ae/oe/ue written for ä/ö/ü). These are
# spelling spot checks over common stems, not complete language detection.
TRANSLIT_STEMS = (
    "schoen",
    "buendel",
    "koenn",
    "koennt",
    "moecht",
    "moeg",
    "gruen",
    "fuer",
    "fuehr",
    "waeh",
    "rueck",
    "laeuf",
    "haelt",
    "haett",
    "tuer",
    "hoer",
    "stoer",
    "fuehl",
    "kuehl",
    "mued",
    "mueh",
    "muess",
    "muesst",
    "kuend",
    "kuenst",
    "fuenf",
    "duenn",
    "suess",
    "gruess",
    "schluess",
    "faeh",
    "spaet",
    "zaehl",
    "schaetz",
    "schaed",
    "schlaeg",
    "traeg",
    "staerk",
    "staedt",
    "plaetz",
    "aender",
    "faeng",
    "haeng",
    "laess",
    "maedchen",
    "maerchen",
    "maerz",
    "naech",
    "naeher",
    "naem",
    "aehn",
    "aeuss",
    "haeus",
    "nueg",
    "gemues",
    "kuess",
    "fuess",
    "hoell",
    "hoeh",
    "hoech",
    "woert",
    "wuensch",
    "koerper",
    "koepf",
    "koeln",
    "oeffn",
    "oeffent",
    "toet",
    "noetig",
    "goett",
    "fluester",
    "fluecht",
    "fluegel",
    "kueche",
    "mueck",
    "muenz",
    "muend",
    "gemuet",
    "wuet",
    "traeum",
    "baeum",
    "raeum",
    "waerm",
    "laerm",
    "maecht",
    "maess",
    "kraeft",
    "klaer",
    "raeder",
    "vaeter",
    "muetter",
    "jaeger",
    "stueck",
    "glueck",
    "drueck",
    "lueck",
    "zueck",
    "tueck",
    "pflueck",
    "schmueck",
    "huegel",
    "voegel",
    "erloes",
    "loesung",
)
# "ueb" and "lueg" are matched at word start or after a German prefix only, so
# "Uebung"/"Luege" and "Ausuebung" are caught without flagging Quebec,
# blueberry or bluegrass.
TRANSLIT_PREFIXES = (
    "aus",
    "ein",
    "an",
    "auf",
    "ab",
    "be",
    "ver",
    "er",
    "ge",
    "ent",
    "zer",
    "vor",
    "zu",
    "zur",
    "nach",
    "mit",
    "um",
    "durch",
    "wieder",
    "ueber",
    "her",
    "hin",
    "dar",
    "los",
)
TRANSLIT_WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß]+")
TRANSLIT_STEM_RE = re.compile(r"(?:" + "|".join(TRANSLIT_STEMS) + r")", re.I)
TRANSLIT_PREFIX_RE = re.compile(r"^(?:" + "|".join(TRANSLIT_PREFIXES) + r")?(?:ueb|lueg)", re.I)
# Correct in Swiss German; only warn when the style does not name the variety.
TRANSLIT_SS = ("strasse", "grosse", "heisst")
# Word-order calques from English; warning phrases, not a grammar checker.
CALQUES = (
    re.compile(
        r"\bbekomm(?:e|st|t|en)?\s+(?:(?:so|ganz|sehr|total|echt)\s+)?müde\b",
        re.I,
    ),
    re.compile(r"\bdas ist,?\s+(?:wo|warum|wieso|weshalb)\b", re.I),
    re.compile(r"\bich habe\s+(?:kalt|warm|heiß)\b", re.I),
    re.compile(r"\b(?:ich\s+)?erinnere\s+(?:das|es)\b", re.I),
    re.compile(r"\b(?:das|es)\s+macht\s+Sinn\b", re.I),
    re.compile(r"\bam\s+ende\s+des\s+tages\b", re.I),
)
WEIL_V2_RE = re.compile(
    r"\bweil\s+(?:ich|du|er|sie|es|wir|ihr|sie)\s+"
    r"(?:habe|hast|hat|haben|habt|bin|bist|ist|sind|seid|"
    r"kann|kannst|können|könnt|will|willst|wollen|wollt|"
    r"muss|musst|müssen|müsst|darf|darfst|dürfen|dürft|"
    r"möchte|möchtest|möchten|weiß|weißt|wissen)\b",
    re.I,
)
# Common words whose umlaut was dropped outright (not ae/oe/ue transliteration).
# Conservative: excludes pairs where both spellings are valid German words.
DROPPED_UMLAUT = {
    "fur": "für",
    "uber": "über",
    "mussen": "müssen",
    "konnen": "können",
    "durfen": "dürfen",
    "zuruck": "zurück",
    "naturlich": "natürlich",
}
EN_STOP = {
    "the",
    "you",
    "and",
    "i",
    "we",
    "my",
    "your",
    "is",
    "are",
    "to",
    "of",
    "was",
    "he",
    "she",
    "it",
    "they",
    "me",
    "his",
    "her",
    "our",
    "their",
    "or",
    "but",
    "not",
    "no",
    "a",
    "an",
    "with",
    "for",
    "from",
    "on",
    "at",
    "by",
    "be",
    "been",
    "have",
    "has",
    "had",
    "do",
    "does",
    "did",
    "will",
    "would",
    "can",
    "could",
    "should",
    "if",
    "that",
    "this",
    "what",
    "who",
    "where",
    "when",
    "how",
    "just",
    "here",
    "there",
}

DE_STOP = {
    "ich",
    "du",
    "er",
    "sie",
    "es",
    "wir",
    "ihr",
    "mir",
    "mich",
    "dir",
    "dich",
    "uns",
    "euch",
    "mein",
    "meine",
    "dein",
    "deine",
    "sein",
    "seine",
    "und",
    "oder",
    "aber",
    "doch",
    "nicht",
    "kein",
    "keine",
    "der",
    "die",
    "das",
    "den",
    "dem",
    "des",
    "ein",
    "eine",
    "einer",
    "einem",
    "einen",
    "mit",
    "für",
    "von",
    "zu",
    "auf",
    "aus",
    "bei",
    "nach",
    "vor",
    "über",
    "unter",
    "ist",
    "sind",
    "war",
    "waren",
    "hat",
    "haben",
    "bin",
    "bist",
    "wird",
    "werden",
    "im",
    "am",
    "an",
    "als",
    "wenn",
    "dass",
    "weil",
    "wie",
    "was",
    "wer",
    "wo",
    "noch",
    "nur",
    "schon",
    "auch",
    "hier",
    "dort",
    "um",
    "durch",
}

UTF32_BOMS = (codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)
UTF16_BOMS = (codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)


def read_text(path: Path) -> tuple[str | None, str | None]:
    """Read a lyric file with a Windows-friendly fallback.

    Returns (text, note). A note of "Windows-1252" means the file was not UTF-8
    and was decoded with the usual German Windows code page; the caller should
    ask for UTF-8. Returns (None, reason) when the file cannot be read.
    """
    try:
        size = path.stat().st_size
    except OSError as exc:
        return None, f"cannot read: {exc}"
    if size > MAX_FILE_BYTES:
        return None, f"file too large ({size} bytes > {MAX_FILE_BYTES}); split or trim it"
    try:
        data = path.read_bytes()
    except OSError as exc:
        return None, f"cannot read: {exc}"
    if len(data) > MAX_FILE_BYTES:
        return None, f"file too large ({len(data)} bytes > {MAX_FILE_BYTES}); split or trim it"
    if data.startswith(UTF32_BOMS):
        return None, "UTF-32 file; save it as UTF-8"
    if data.startswith(UTF16_BOMS):
        return None, "UTF-16 file; save it as UTF-8"
    if b"\x00" in data:
        return None, "binary or UTF-16 file; save it as UTF-8"
    try:
        return unicodedata.normalize("NFC", data.decode("utf-8-sig")), None
    except UnicodeDecodeError:
        try:
            return unicodedata.normalize("NFC", data.decode("cp1252")), "Windows-1252"
        except UnicodeDecodeError as exc:
            return None, f"not UTF-8 or Windows-1252 ({exc}); save it as UTF-8"


def load_song(path: Path) -> tuple[dict | None, str | None]:
    text, note = read_text(path)
    if text is None:
        return None, note
    return parse(text), note


FIELDS = (("TITLE:", "title"), ("STYLE:", "style"), ("EXCLUDE:", "exclude"))


def parse(text: str) -> dict:
    """Split TITLE/STYLE/EXCLUDE from the lyric body.

    Fields are single-line and belong to the header block at the top.
    Duplicates, a field line inside the lyric, and a header value continued
    on the next physical line are recorded in ``field_errors`` (surfaced as
    errors by ``check``) instead of silently overwriting or stealing lines.
    Other consumers that only read ``lyrics`` are unaffected.
    """
    values: dict[str, str] = {"title": "", "style": "", "exclude": ""}
    seen: dict[str, int] = {}
    field_errors: list[str] = []
    body: list[str] = []
    started = False
    header_open = True
    previous_field: str | None = None
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        upper = line.strip().upper()
        field = next((name for name, _ in FIELDS if upper.startswith(name)), None)
        if field is not None:
            key = dict(FIELDS)[field]
            if started or not header_open:
                field_errors.append(
                    f"{field} inside the lyrics at line {lineno}; fields belong at the top"
                )
                previous_field = None
            elif key in seen:
                field_errors.append(
                    f"duplicate {field} at line {lineno} (first at line {seen[key]})"
                )
                previous_field = None
            else:
                seen[key] = lineno
                values[key] = line.split(":", 1)[1].strip()
                previous_field = field
            continue
        if not line.strip():
            if started:
                body.append("")
            # Blank lines inside the header block are harmless; they only end
            # the "continued on the next line" detection.
            previous_field = None
            continue
        # A section header right after a field line is structure, not a wrapped
        # field value; only plain text can be a continuation.
        if (
            header_open
            and seen
            and previous_field
            and not started
            and not line.strip().startswith("[")
        ):
            field_errors.append(f"{previous_field} continues on line {lineno}; keep it on one line")
        started = True
        header_open = False
        previous_field = None
        body.append(line)
    return {
        **values,
        "lyrics": "\n".join(body).strip(),
        "field_errors": field_errors,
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
    base = en_section(name)
    # A repeated-section shorthand is still that section: [Chorus x2] must not
    # become an unknown kind and trigger a false "no [Chorus] section" error.
    base = re.sub(r"\s+(?:[x×]\s*\d+|\d+\s*[x×]|twice|repeat)$", "", base, flags=re.I)
    return re.sub(r"\s+\d+$", "", base)


def norm_line(line: str) -> str:
    return re.sub(r"[^\wäöüß]+", " ", line.lower()).strip()


def chorus_norm_lines(lines: list[str]) -> list[str]:
    """Normalised chorus lines for repeat comparisons: one definition for
    the differs/identical warnings and the JSON final-chorus delta alike.
    Parenthetical and bracket lines are ignored by all three."""
    return [
        norm_line(line)
        for line in lines
        if line.strip() and not line.strip().startswith(("(", "["))
    ]


def body_lines(secs: list[tuple[str, list[str]]]) -> list[str]:
    return [
        line.strip()
        for _, lines in secs
        for line in lines
        if line.strip() and not line.strip().startswith(("(", "["))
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
    pattern = re.compile(rf"(?<!\w){re.escape(target)}(?!\w)")
    return sum(len(pattern.findall(norm_line(line))) for line in body_lines(secs))


def line_stopword_hits(line: str) -> tuple[int, int]:
    """Return (German, English) stopword hits for one line; a heuristic only."""
    words = set(re.findall(r"[a-zäöüß]+", line.lower()))
    return len(words & DE_STOP), len(words & EN_STOP)


def language_mix(secs: list[tuple[str, list[str]]]) -> tuple[int, int]:
    """Roughly classify lines by relative stopword hits; not language ID."""
    de = en = 0
    for line in body_lines(secs):
        de_hits, en_hits = line_stopword_hits(line)
        if de_hits > en_hits:
            de += 1
        elif en_hits > de_hits:
            en += 1
    return de, en


def english_line_hits(secs: list[tuple[str, list[str]]]) -> list[str]:
    """Lines that read as English even inside an otherwise German lyric.

    Deliberately conservative: at least four words and two English stopwords,
    with more English than German hits. A short code-switch such as "I love
    you" is not enough; the aim is to catch a full English sentence or line.
    """
    hits: list[str] = []
    for line in body_lines(secs):
        words = re.findall(r"[a-zäöüß]+", line.lower())
        if len(words) < 4:
            continue
        de_hits, en_hits = line_stopword_hits(line)
        if en_hits >= 2 and en_hits > de_hits:
            hits.append(line)
    return hits


def formal_address_hit(text: str) -> re.Match[str] | None:
    """Find clear formal address markers, avoiding possessive 'Ihr Lachen'.

    'Ihnen' is unambiguous. A capital 'Ihr' used as a subject pronoun is
    normally followed by a lowercase finite verb ('Ihr seid', 'Ihr kennt'),
    whereas possessive 'Ihr' precedes a capitalised noun ('Ihr Lachen').
    'Ihre/Ihren/...' are not treated as markers on their own because they are
    equally ordinary possessive forms ('ihre Reise' = her journey).
    """
    return re.search(r"\bIhnen\b|\bIhr[ \t]+[a-zäöüß]", text)


def syllable_nuclei(run: str) -> int:
    """Approximate the nuclei in a written vowel run.

    A listed vowel pair or a doubled long vowel counts once; a hiatus counts each
    vowel. This is a spelling heuristic, not a pronunciation dictionary.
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


def _word_syllables(word: str) -> int:
    cleaned = word.lower().replace("qu", "q")
    total = sum(syllable_nuclei(run) for run in VOWELS.findall(cleaned))
    # Spelling cannot hear every hiatus. These common seams/loans are split
    # where a written vowel pair or long-vowel spelling is pronounced apart.
    if cleaned.startswith(
        ("beend", "beerb", "beerd", "beehr", "geeh", "geerb", "geerd", "geeb", "ideen")
    ):
        total += 1
    # Familie = Fa-mi-lie (3); plural Familien = Fa-mi-li-en (4), where the
    # spelling run count alone yields only three nuclei.
    if cleaned.endswith("familien"):
        total += 1
    if "museum" in cleaned or "museen" in cleaned or cleaned.endswith(("eum", "eums")):
        total += 1
    if cleaned.startswith("ocean"):
        total -= 1
    # Common German/English loanwords where written vowel pairs are one nucleus.
    if "team" in cleaned or "beat" in cleaned:
        total -= 1
    if cleaned.startswith("aero"):
        total -= 1
    return total


def syllables(line: str) -> int:
    return sum(_word_syllables(word) for word in re.findall(r"[A-Za-zÄÖÜäöüß]+", line))


def number_lines(lines: list[str]) -> list[str]:
    hits = []
    for line in lines:
        if line.startswith("[") or line.startswith("("):
            continue
        if re.search(r"\d", line) or NUM_WORDS.search(line):
            hits.append(line)
    return hits


def _digit_tokens(text: str) -> set[str]:
    """Digit tokens: thousand separators normalised, decimals kept decimal.

    `1.000`/`2,500` -> `1000`/`2500`; `3,5` and `3,50` -> `3.5`;
    `3,05` -> `3.05` (fraction leading zeros are significant, trailing
    zeros are not); `1.234,56`/`1,234.56` -> `1234.56`.
    """
    tokens = set()
    pattern = (
        r"\d{1,3}(?:[.,]\d{3})+[.,]\d{1,2}(?!\d)"
        r"|\d{1,3}(?:[.,]\d{3})+(?!\d)"
        r"|\d+[.,]\d{1,2}(?!\d)"
        r"|\d+"
    )
    for match in re.finditer(pattern, text):
        raw = match.group()
        parts = re.split(r"[.,]", raw)
        if len(parts) > 2 and re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+[.,]\d{1,2}", raw):
            # thousand groups plus a decimal fraction
            whole = "".join(parts[:-1]).lstrip("0") or "0"
            frac = parts[-1].rstrip("0")
            tokens.add(f"{whole}.{frac}" if frac else whole)
        elif len(parts) > 2 or (len(parts) == 2 and len(parts[1]) == 3 and len(parts[0]) <= 3):
            tokens.add(raw.replace(".", "").replace(",", "").lstrip("0") or "0")
        elif len(parts) == 2:
            # A fraction that is all zeros is the integer value (`3,0` == `3`).
            whole = parts[0].lstrip("0") or "0"
            frac = parts[1].rstrip("0")
            tokens.add(f"{whole}.{frac}" if frac else whole)
        else:
            tokens.add(str(int(raw)))
    return tokens


def number_tokens(lines: list[str]) -> set[str]:
    tokens: set[str] = set()
    for line in lines:
        if line.startswith("[") or line.startswith("("):
            continue
        tokens.update(_digit_tokens(line))
        tokens.update(t.lower() for t in NUM_WORDS.findall(line))
    return tokens


def number_tokens_any(text: str) -> set[str]:
    tokens = _digit_tokens(text)
    tokens.update(t.lower() for t in NUM_WORDS.findall(text))
    return tokens


def stacking_warnings(style: str, secs: list[tuple[str, list[str]]]) -> list[str]:
    """Warn when Style or a hook header invites a v6.1 choir/hall vocal stack.

    Four patterns, all warnings, never errors:
    - ad-libs in Style (a global echo trigger; opt in per section instead);
    - a stacking term in Style together with reverb/hall/cathedral language;
    - a chorus/hook/final-chorus header that names a stack or hall reverb;
    - v6.1 clean-lead risk words in Style (explicit terms plus contextual
      production phrases; large-energy, group/response, vocal-thickness and
      room words; practice, not a guarantee).
    A deliberate stacked hook stays possible; the message says so.
    """
    warnings: list[str] = []
    adlibs = sorted({m.group(0).lower() for m in AD_LIB_RE.finditer(style)})
    if adlibs:
        warnings.append(
            f"ad-libs in STYLE ({adlibs[0]!r}); v6.1 can read that as sung echoes. "
            "Opt in with [Ad-lib] or sparse parentheses, or leave the track dry"
        )
    stacks = sorted({m.group(0).lower() for m in STACK_RE.finditer(style)})
    halls = sorted({m.group(0).lower() for m in HALL_RE.finditer(style)})
    if stacks and halls:
        warnings.append(
            f"stacked-vocal cue ({', '.join(stacks)}) with reverb/space "
            f"({', '.join(halls)}) in STYLE; v6.1 can turn the hook into a "
            "choir/hall stack. Keep one dry lead, or make the stack deliberate"
        )
    risk = sorted({m.group(0).lower() for m in STYLE_RISK_RE.finditer(style)})
    covered: set[str] = set()
    if stacks and halls:
        for phrase in stacks + halls:
            covered.add(phrase)
            covered.update(phrase.split())
    remaining = [w for w in risk if w not in covered]
    if remaining:
        warnings.append(
            f"suspected v6.1 risk word(s) in STYLE: {', '.join(remaining)}; on a "
            "picker without v6 these can steer a dry lead toward a choir/crowd or "
            "a wet room (practice, not a guarantee). Keep them only when the "
            "effect is intended"
        )
    for name, _ in secs:
        if section_kind(name) not in HOOK_KINDS:
            continue
        found = sorted({m.group(0).lower() for m in STACK_RE.finditer(name)})
        found += sorted({m.group(0).lower() for m in HALL_RE.finditer(name)})
        found += sorted({m.group(0).lower() for m in AD_LIB_RE.finditer(name)})
        if found:
            warnings.append(
                f"hook cue [{name}] carries {', '.join(found)}; v6.1 may stack the "
                "hook into a choir/crowd or hall wash. Cue one dry lead unless "
                "the stack is intended"
            )
    return warnings


def _short_tag(text: str, limit: int = 60) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[: limit - 3].rstrip() + "..."


def suspected_style_tag(name: str) -> bool:
    """True when a bracket tag looks like a pasted style prompt or field label."""
    text = name.strip()
    if not text:
        return False
    low = base_section(text)
    if (
        low in SECTIONS
        or low.split(" ", 1)[0] in SECTIONS
        or any(low.startswith(s + " ") for s in SECTIONS)
    ):
        return False
    head = re.split(r"[:=|]", text, maxsplit=1)[0].strip().lower()
    if head in STYLE_TAG_LABELS or head.split(" ", 1)[0] in STYLE_TAG_LABELS:
        return True
    if BPM_TAG_RE.search(text):
        return True
    words = STYLE_TAG_WORD_RE.findall(text)
    strong = {"choir", "crowd", "autotune", "reverb", "echo"}
    return len(words) >= 2 or any(w.lower() in strong for w in words)


def style_tag_warnings(style: str, lyrics: str) -> list[str]:
    """Warn about suspected style tags in the STYLE field and inline in lyrics.

    Full-line lyric headers are handled in check(): known section tags pass,
    unknown ones become a suspected-style-tag or unknown-section warning.
    """
    warnings: list[str] = []
    seen_style: set[str] = set()
    for m in BRACKET_RE.finditer(style):
        tag = m.group(1).strip()
        if not tag or tag.lower() in seen_style:
            continue
        seen_style.add(tag.lower())
        warnings.append(
            f"bracket tag [{_short_tag(tag)}] in STYLE; the style prompt is plain "
            "text, not lyric syntax - remove the brackets or move the tag to a "
            "lyric header"
        )
    seen_inline: set[str] = set()
    for raw in lyrics.splitlines():
        line = raw.strip()
        if not line or SECTION_RE.match(line):
            continue
        for m in BRACKET_RE.finditer(line):
            tag = m.group(1).strip()
            if not tag or tag.lower() in seen_inline:
                continue
            seen_inline.add(tag.lower())
            if tag.lower() in BREATH_TAGS:
                warnings.append(
                    f"breath-like tag [{_short_tag(tag)}] inside a lyric line; "
                    "not a known Suno direction - write the breath as a line break, "
                    "... or a syntactic rest (Suno may sing or ignore the tag)"
                )
            elif suspected_style_tag(tag):
                warnings.append(
                    f"suspected style tag [{_short_tag(tag)}] inside a lyric line; "
                    "style directions belong in STYLE, not in the lyric - Suno may "
                    "sing or ignore it"
                )
            else:
                warnings.append(
                    f"bracket tag [{_short_tag(tag)}] inside a lyric line; Suno may "
                    "sing or ignore it - put tags on their own line or remove it"
                )
    return warnings


def placeholder_warnings(style: str, exclude: str) -> list[str]:
    """Warn on placeholder/template tokens in STYLE or EXCLUDE.

    Brackets are legitimate lyric section cues, not STYLE/EXCLUDE metadata.
    """
    warnings: list[str] = []
    for field, text in (("STYLE", style), ("EXCLUDE", exclude)):
        if not text:
            continue
        for token in sorted({m.group(0) for m in BRACKET_TOKEN.finditer(text)}):
            warnings.append(
                f"bracket token in {field}: {token!r}; brackets belong in lyrics only - "
                "replace with a concrete word"
            )
        for phrase in sorted({m.group(0).lower() for m in PLACEHOLDER_PHRASE.finditer(text)}):
            warnings.append(
                f"placeholder/template text in {field}: {phrase!r}; "
                "replace with concrete scene words"
            )
        if META_STIMMUNG.search(text):
            warnings.append(
                f"meta label 'Stimmung:' in {field}; translate feeling/energy into "
                "concrete sound words"
            )
    return warnings


def duplicate_verse_warnings(secs: list[tuple[str, list[str]]]) -> list[str]:
    """Warn when two verse sections repeat the same lyrics word for word."""
    warnings: list[str] = []
    seen: dict[tuple[str, ...], str] = {}
    for name, lines in secs:
        if not section_kind(name).startswith("verse"):
            continue
        key = tuple(n for line in lines if (n := norm_line(line)))
        if not key:
            continue
        if key in seen:
            warnings.append(
                f"verse sections [{seen[key]}] and [{name}] have identical lyrics; "
                "rewrite one or make the repeat deliberate"
            )
        else:
            seen[key] = name
    return warnings


def verse_length_warnings(secs: list[tuple[str, list[str]]]) -> list[str]:
    """Warn when one verse is far shorter or longer than another verse."""
    verses: list[tuple[str, int]] = []
    for name, lines in secs:
        if section_kind(name) != "verse":
            continue
        count = sum(1 for line in lines if line.strip() and not line.strip().startswith(("(", "[")))
        if count:
            verses.append((en_section(name).title(), count))
    if len(verses) < 2:
        return []
    short = min(verses, key=lambda v: v[1])
    long = max(verses, key=lambda v: v[1])
    if long[1] >= 2 * short[1] and long[1] - short[1] >= 4:
        return [
            f"verse sections differ in length ([{long[0]}] {long[1]} lines vs "
            f"[{short[0]}] {short[1]} lines); check the bar count is intentional"
        ]
    return []


def effective_modes(
    song: dict,
    lyrics_only: bool,
    verse_only: bool,
    rap_profile: bool,
) -> tuple[bool, bool]:
    """Treat a package-less draft passed with --rap as a bare verse.

    ``--rap`` still forces the rap profile for a full package; it only relaxes
    the TITLE/STYLE/chorus requirements when the file has neither field.
    """
    if (
        not lyrics_only
        and not verse_only
        and rap_profile
        and not song["title"]
        and not song["style"]
    ):
        return lyrics_only, True
    return lyrics_only, verse_only


def check(
    path: Path,
    lyrics_only: bool = False,
    verse_only: bool = False,
    rap_profile: bool = False,
    facts: tuple[Path, ...] = (),
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    limits = V6
    song, note = load_song(path)
    if song is None:
        return [note or "cannot read"], []
    if note:
        warnings.append(f"read as {note}; re-save the file as UTF-8")
    errors.extend(song.get("field_errors") or [])
    title, style, exclude, lyrics = (
        song["title"],
        song["style"],
        song["exclude"],
        song["lyrics"],
    )
    lyrics_only, verse_only = effective_modes(song, lyrics_only, verse_only, rap_profile)

    if not (lyrics_only or verse_only):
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
    for claim in sorted({m.group(0).lower() for m in TUNING_CLAIM.finditer(style)}):
        warnings.append(
            f"tuning claim in STYLE: {claim!r}; prompt text is a style cue, not a "
            "tuning control (no A4 reference field). Exact A=432 Hz needs about "
            "-31.8 cents pitch shift in post (Studio Clip Pitch on Premier/Platinum, "
            "or a DAW)"
        )
    warnings.extend(placeholder_warnings(style, exclude))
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
    elif len(lyrics) < 600 and not (lyrics_only or verse_only):
        warnings.append(f"lyrics only {len(lyrics)} chars; enough for a full song?")

    secs = sections(lyrics)
    warnings.extend(stacking_warnings(style, secs))
    warnings.extend(style_tag_warnings(style, lyrics))
    warnings.extend(duplicate_verse_warnings(secs))
    warnings.extend(verse_length_warnings(secs))
    empty_lyric_kinds = {
        "verse",
        "chorus",
        "final chorus",
        "hook",
        "pre-chorus",
        "post-chorus",
        "bridge",
    }
    for name, lines in secs:
        if section_kind(name) in empty_lyric_kinds and not any(line.strip() for line in lines):
            warnings.append(f"empty section [{name}]; add lyrics or remove the header")
    raw_names = [base_section(n) for n, _ in secs]
    names = [en_section(n) for n, _ in secs]
    header_text: dict[str, str] = {}
    for original, _ in secs:
        header_text.setdefault(base_section(original), original)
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
    other_unknown: list[str] = []
    for name in sorted(unknown):
        if name in BREATH_TAGS:
            warnings.append(
                f"unknown section tag [{header_text.get(name, name)}]; breath/pause "
                "tags are not known Suno cues - write the breath as a line break, "
                "... or a syntactic rest (Suno may sing or ignore the tag)"
            )
        elif name.split(" ")[0] in DE_TAGS:
            warnings.append(f"German section tag [{name}] is often sung; use the English tag")
        elif suspected_style_tag(name):
            display = _short_tag(header_text.get(name, name))
            warnings.append(
                f"suspected style tag [{display}] used as a section header; it looks "
                "like a style direction, not a known section tag - Suno may sing or "
                "ignore it. Put style directions in STYLE and use a known tag like "
                "[Verse] or [Chorus]"
            )
        else:
            other_unknown.append(name)
    if other_unknown:
        warnings.append("unknown section tags: " + ", ".join(f"[{u}]" for u in other_unknown))
    missing = errors if not (lyrics_only or verse_only) else warnings
    bare_draft = not any(names)
    if not any(n.startswith("verse") for n in names) and not (lyrics_only or verse_only):
        missing.append("no [Verse] section")
    chorus_sections = [
        (name, lines)
        for name, lines in secs
        if section_kind(name) in ("chorus", "final chorus", "hook")
    ]
    finals = [lines for name, lines in chorus_sections if section_kind(name) == "final chorus"]
    if not chorus_sections and not verse_only and not (lyrics_only and bare_draft):
        missing.append("no [Chorus] section")
    elif len(chorus_sections) < 2 and not verse_only and not (lyrics_only and bare_draft):
        warnings.append("only one [Chorus]/[Hook]; a song usually needs a repeat")
    if (
        not verse_only
        and any(n.startswith("verse") for n in names)
        and chorus_sections
        and not any((":" in original or "|" in original) for original, _ in secs)
    ):
        warnings.append(
            "no delivery/arrangement cues in any section header; every section uses "
            "a bare tag - add short cues where pocket, energy or arrangement changes "
            "(e.g. [Verse 1: laid-back, sparse drums], [Hook: spoken, full beat])"
        )
    if not any(n == "end" for n in names) and not bare_draft:
        warnings.append("no [End]; the model may add a fade or a bonus chorus")
    # Scan every line after the first [End], even when a new section header
    # follows it; previously `[End]\n[Chorus]\ntext` hid the text under Chorus.
    after_end: list[str] = []
    end_seen = False
    for raw in lyrics.splitlines():
        stripped = raw.strip()
        if not stripped:
            continue
        header = SECTION_RE.match(stripped)
        if header:
            if not end_seen and section_kind(header.group(1)) == "end":
                end_seen = True
            continue
        if end_seen and not stripped.startswith(("(", "[")):
            after_end.append(stripped)
    if after_end:
        head = after_end[0]
        more = "" if len(after_end) == 1 else f" (+{len(after_end) - 1} more)"
        missing.append(
            f"lyric after [End]: {head[:40]!r}{more}; "
            "Suno may sing it or drop it - move it before [End] or remove it"
        )

    repeatable = [
        (name, lines) for name, lines in secs if section_kind(name) in ("chorus", "final chorus")
    ]
    if len(repeatable) > 1:
        first = chorus_norm_lines(repeatable[0][1])
        for i, (name, lines) in enumerate(repeatable[1:], 2):
            other = chorus_norm_lines(lines)
            diff = sum(1 for a, b in zip(first, other, strict=False) if a != b)
            diff += abs(len(first) - len(other))
            if diff > 1:
                label = "final chorus" if section_kind(name) == "final chorus" else f"chorus {i}"
                warnings.append(
                    f"{label} differs from chorus 1 by {diff} lines; "
                    "keep repeats verbatim and change one line in the final"
                )
    first_chorus = next(
        (lines for name, lines in repeatable if section_kind(name) == "chorus"), None
    )
    if (
        finals
        and first_chorus is not None
        and chorus_norm_lines(finals[-1]) == chorus_norm_lines(first_chorus)
    ):
        warnings.append(
            "[Final Chorus] is identical to the first chorus; change one line so it pays"
        )
    hooks = [(name, lines) for name, lines in secs if section_kind(name) == "hook"]
    if len(hooks) > 1:
        first_hook = chorus_norm_lines(hooks[0][1])
        for i, (_, lines) in enumerate(hooks[1:], 2):
            other_hook = chorus_norm_lines(lines)
            diff = sum(1 for a, b in zip(first_hook, other_hook, strict=False) if a != b)
            diff += abs(len(first_hook) - len(other_hook))
            if diff > 1:
                warnings.append(
                    f"hook {i} differs from hook 1 by {diff} lines; "
                    "repeat it verbatim or change one line deliberately"
                )
    hook, hook_count, hook_norm = hook_of(secs)
    if hook_norm and hook_count == 1 and not verse_only and not (lyrics_only and bare_draft):
        warnings.append("no line repeats; the hook may be buried")
    elif hook_norm and chorus_sections and not verse_only:
        chorus_counts = Counter(
            norm_line(line)
            for _, lines in chorus_sections
            for line in lines
            if line.strip() and not line.strip().startswith(("(", "["))
        )
        global_counts = Counter(norm_line(line) for line in body_lines(secs))
        inside = chorus_counts.get(hook_norm, 0)
        outside = hook_count - inside
        # Only lines repeated mostly inside the chorus can suppress the
        # warning: a chorus line whose own repeats mostly sit outside
        # inflates its global count without being a chorus hook.
        best_other_global = max(
            (
                global_counts[n]
                for n in chorus_counts
                if n != hook_norm and chorus_counts[n] * 2 > global_counts[n]
            ),
            default=0,
        )
        # Warn when the hook's repeats mostly sit outside the chorus and no
        # majority-inside chorus line repeats as often (globally): ties and
        # chorus-majority hooks stay silent.
        if outside > inside and hook_count > best_other_global:
            warnings.append(f"most repeated line sits outside the chorus: {hook!r}")

    def _syllables(lines: list[str]) -> list[int]:
        return [
            syllables(line)
            for line in lines
            if line.strip() and not line.strip().startswith(("(", "["))
        ]

    verse_syllables = [
        count
        for name, lines in secs
        if section_kind(name).startswith("verse")
        for count in _syllables(lines)
    ]
    chorus_syllables = [count for _name, lines in chorus_sections for count in _syllables(lines)]
    is_rap = rap_profile or bool(style and RAP_STYLE.search(style))
    if verse_syllables and chorus_syllables and not is_rap:
        verse_avg = sum(verse_syllables) / len(verse_syllables)
        chorus_avg = sum(chorus_syllables) / len(chorus_syllables)
        if chorus_avg > verse_avg + 2:
            warnings.append(
                f"chorus averages {chorus_avg:.1f} syllables vs verse {verse_avg:.1f}; "
                "sung hooks usually stay simpler than verses (spoken hooks excepted)"
            )
    if chorus_syllables and max(chorus_syllables) - min(chorus_syllables) > 10:
        warnings.append(
            f"chorus line lengths vary widely ({min(chorus_syllables)}-{max(chorus_syllables)} "
            "syllables); a repeated melodic shape usually keeps a tighter pattern"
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

    longs, odd, flat = [], [], []
    rap = rap_profile or bool(style and RAP_STYLE.search(style))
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
        if re.search(rf"\b{re.escape(phrase)}\b", low):
            warnings.append(
                f"possible stock phrase: {phrase!r}; check whether it has a function here"
            )
    for phrase in CLICHE:
        if re.search(rf"\b{re.escape(phrase)}\b", low):
            warnings.append(f"possible cliché: {phrase!r}; replace the image or make it concrete")
    for fill in DE_FILLER + EN_FILLER:
        if re.search(rf"\b{re.escape(fill)}\b", low):
            warnings.append(f"filler: {fill!r}")
    abstract = sorted({w for w in re.findall(r"[a-zäöüß]+", low) if w in ABSTRACT})
    if len(abstract) >= 3:
        warnings.append("abstract nouns: " + ", ".join(abstract))

    de_lines, en_lines = language_mix(secs)
    german_style = bool(style and re.search(r"\b(?:german|deutsch)\b", style, re.I))
    english_style = bool(style and re.search(r"\benglish\b", style, re.I))
    text = "\n".join(body_lines(secs))
    lang_marker = bool(re.search(r"\[[^\]]*\b(?:DE|EN)\b[^\]]*\]", lyrics))

    if german_style and en_lines > de_lines:
        warnings.append(
            f"STYLE says German vocals but {en_lines} of {de_lines + en_lines} "
            "classifiable lyric lines lean English; name the language once"
        )

    if de_lines >= 1 and de_lines > en_lines:
        if style and english_style:
            warnings.append("German lyric but STYLE says English vocals; state the language once")
        elif style and not german_style:
            warnings.append("German lyric but STYLE never names the language; add 'German vocals'")
        # A full English sentence can hide inside a long German lyric below the
        # old 20% threshold; report one line explicitly (or the ratio warning).
        ratio_trigger = en_lines >= 2 and en_lines * 5 >= de_lines + en_lines
        if ratio_trigger:
            if not lang_marker:
                warnings.append(
                    f"{en_lines} lines lean English by stop-word count among "
                    f"{de_lines + en_lines} classifiable lines; review any intentional "
                    "code-switching manually (this is not language identification)"
                )
        elif not lang_marker:
            full_english = english_line_hits(secs)
            if full_english:
                sample = full_english[0][:70]
                warnings.append(
                    f"{len(full_english)} line(s) read as English by stop-word count "
                    f"(e.g. {sample!r}); review any intentional code-switching manually "
                    "(this is not language identification)"
                )
        swiss = bool(
            style and re.search(r"\b(?:swiss|schweiz|schwyz|schweizerdeutsch)\b", style, re.I)
        )
        translit_hits = sorted(
            {
                word.lower()
                for word in TRANSLIT_WORD_RE.findall(text)
                if TRANSLIT_STEM_RE.search(word) or TRANSLIT_PREFIX_RE.match(word)
            }
        )
        for word in translit_hits:
            warnings.append(f"transliterated umlaut: {word!r}; keep the standard spelling")
        for word in TRANSLIT_SS:
            if not swiss and re.search(rf"\b{word}\b", text, re.I):
                warnings.append(
                    f"transliterated umlaut: {word!r}; keep the standard spelling "
                    "(ss is correct in Swiss German)"
                )
        calques = sorted(
            {match.group(0).lower() for pattern in CALQUES for match in pattern.finditer(text)}
        )
        for phrase in calques:
            warnings.append(f"calque: {phrase!r}; write the German phrase")
        for match in sorted({m.group(0).lower() for m in WEIL_V2_RE.finditer(text)}):
            warnings.append(
                f"suspected verb order after 'weil': {match!r}; put the verb at the end "
                "of the clause"
            )
        dropped = sorted(
            {
                word.lower()
                for word in TRANSLIT_WORD_RE.findall(text)
                if word.lower() in DROPPED_UMLAUT
            }
        )
        for word in dropped:
            warnings.append(
                f"dropped umlaut: {word!r}; keep the standard spelling {DROPPED_UMLAUT[word]!r}"
            )
        du_hit = re.search(r"\b(?:du|dich|dir|dein\w*)\b", text, re.I)
        formal_hit = formal_address_hit(text)
        if du_hit and formal_hit:
            warnings.append(
                f"mixes du and formal address (`{formal_hit.group(0)}`); pick one register"
            )
        for m in re.finditer(r"\b(?:19[0-9]{2}|20[0-9]{2})\b", text):
            warnings.append(f"year as digits: {m.group(0)}; write it out")

    if facts:
        source = ""
        for fact_path in facts:
            fact_text, fact_note = read_text(fact_path)
            if fact_text is None:
                errors.append(f"facts source unreadable: {fact_path} ({fact_note})")
            else:
                source += "\n" + fact_text
        if source:
            available = number_tokens_any(source)
            for token in sorted(number_tokens(lyrics.splitlines())):
                if token not in available:
                    warnings.append(
                        f"number token {token!r} not found in the facts source; "
                        "this token check does not verify the claim's meaning or truth"
                    )

    return errors, warnings


def analyze(
    path: Path,
    lyrics_only: bool = False,
    verse_only: bool = False,
    rap_profile: bool = False,
    facts: tuple[Path, ...] = (),
) -> tuple[dict | None, list[str], list[str]]:
    song, note = load_song(path)
    if song is None:
        return None, [note or "cannot read"], []
    lyrics_only, verse_only = effective_modes(song, lyrics_only, verse_only, rap_profile)
    errors, warnings = check(path, lyrics_only, verse_only, rap_profile, facts)
    lyrics = song["lyrics"]
    secs = sections(lyrics)
    body = [line for _, lines in secs for line in lines if line and not line.startswith(("(", "["))]
    counts = [syllables(line) for line in body]
    hook, hook_count, hook_norm = hook_of(secs)
    hook_in_chorus = False
    if hook_norm:
        in_chorus = sum(
            1
            for name, lines in secs
            if section_kind(name) in HOOK_KINDS
            for line in lines
            if line.strip() and not line.startswith(("(", "[")) and norm_line(line) == hook_norm
        )
        hook_in_chorus = in_chorus * 2 > hook_count
    hits = title_hits(song["title"], secs)
    choruses = [lines for n, lines in secs if section_kind(n) == "chorus"]
    finals = [lines for n, lines in secs if section_kind(n) == "final chorus"]
    chorus_lines = 0
    chorus_avg = 0.0
    if choruses:
        first = [line for line in choruses[0] if line and not line.startswith(("(", "["))]
        chorus_lines = len(first)
        chorus_avg = sum(syllables(line) for line in first) / len(first) if first else 0.0
    delta = None
    if finals and choruses:
        # One shared definition (chorus_norm_lines) for the delta and the
        # identical/differs warnings, so they cannot contradict each other.
        first = chorus_norm_lines(choruses[0])
        last = chorus_norm_lines(finals[-1])
        delta = sum(1 for a, b in zip(first, last, strict=False) if a != b) + abs(
            len(first) - len(last)
        )
    data = {
        "path": str(path),
        "title": song["title"] or path.stem,
        "has_title": bool(song["title"]),
        "mode": "lyrics-only" if lyrics_only else "verse-only" if verse_only else "song",
        "style_chars": len(song["style"]),
        "exclude_chars": len(song["exclude"]),
        "lyrics_chars": len(lyrics),
        "sections": len(secs),
        "lines": len(body),
        "syllables_avg": round(sum(counts) / len(counts), 1) if counts else 0.0,
        "syllables_max": max(counts) if counts else 0,
        "number_tokens": len(number_tokens(lyrics.splitlines())),
        "title_mentions": hits,
        "hook": hook,
        "hook_count": hook_count,
        "hook_in_chorus": hook_in_chorus,
        "chorus_lines": chorus_lines,
        "chorus_repeats": len(choruses),
        "chorus_syllables_avg": round(chorus_avg, 1),
        "final_chorus_delta": delta,
        "order": [re.split(r"[:|]", name)[0].strip() or "(untagged)" for name, _ in secs],
        "rap_profile": rap_profile or bool(song["style"] and RAP_STYLE.search(song["style"])),
        "encoding_note": note,
        "errors": errors,
        "warnings": warnings,
    }
    return data, errors, warnings


def report(
    path: Path,
    lyrics_only: bool = False,
    verse_only: bool = False,
    rap_profile: bool = False,
    facts: tuple[Path, ...] = (),
    as_json: bool = False,
) -> int:
    data, errors, warnings = analyze(path, lyrics_only, verse_only, rap_profile, facts)
    if data is None:
        if as_json:
            print(
                json.dumps(
                    {"path": str(path), "errors": errors, "warnings": []},
                    ensure_ascii=False,
                )
            )
        else:
            print(f"{path}: ERROR {errors[0]}")
        return 1
    if as_json:
        print(json.dumps(data, ensure_ascii=False))
        return 1 if errors else 0
    suffix = (
        " [lyrics only]"
        if data["mode"] == "lyrics-only"
        else " [verse only]"
        if data["mode"] == "verse-only"
        else ""
    )
    print(f"{path}: {data['title']}{suffix}")
    print(
        f"  style {data['style_chars']} | exclude {data['exclude_chars']} | "
        f"lyrics {data['lyrics_chars']} | sections {data['sections']} | lines {data['lines']}"
    )
    if data["lines"]:
        print(
            f"  syllables approx avg {data['syllables_avg']:.1f} "
            f"max {data['syllables_max']} | number tokens {data['number_tokens']}"
        )
    repeated_label = "hook" if data["hook_in_chorus"] else "most repeated line"
    if data["has_title"]:
        print(
            f"  title mentions {data['title_mentions']} | "
            f"{repeated_label} x{data['hook_count']}: {data['hook'][:60]}"
        )
    elif data["hook"]:
        print(f"  {repeated_label} x{data['hook_count']}: {data['hook'][:60]}")
    if data["chorus_lines"]:
        print(
            f"  chorus {data['chorus_lines']} lines x{data['chorus_repeats']}, "
            f"avg {data['chorus_syllables_avg']:.1f} syllables"
        )
    if data["final_chorus_delta"] is not None:
        print(f"  final chorus delta {data['final_chorus_delta']} line(s)")
    print("  order: " + " > ".join(data["order"]))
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
        "STYLE: English vocals, indie rock at 120 BPM, clean guitars, live drums, "
        "shouted male lead, gang vocals, raw live mix, bright room, 1990s\n"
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
    import contextlib
    import io
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "good.txt"
        p.write_text(good, encoding="utf-8")
        errors, warnings = check(p)
        assert not errors, errors
        assert len(warnings) <= 4, warnings
        assert any("suspected v6.1 risk word" in w for w in warnings), warnings
        assert any("no delivery/arrangement cues" in w for w in warnings), warnings

        def warns_for(text: str, **kwargs) -> list[str]:
            p.write_text(text, encoding="utf-8")
            errors, warnings = check(p, **kwargs)
            assert not errors, errors
            return warnings

        def errors_for(text: str, **kwargs) -> list[str]:
            p.write_text(text, encoding="utf-8")
            errors, _ = check(p, **kwargs)
            return errors

        q = Path(tmp) / "bad.txt"
        q.write_text(bad, encoding="utf-8")
        errors, _ = check(q)
        assert any("STYLE" in e for e in errors), errors
        assert any("Chorus" in e for e in errors), errors
        stage = good.replace("[End]", "[Bridge]\n(whispered) one more time\n\n[End]")
        assert any("parentheses are sung" in w for w in warns_for(stage))
        after_end = good.replace("[End]\n", "[End]\nOne more line\n")
        assert any("after [End]" in e for e in errors_for(after_end)), after_end
        assert any("after [End]" in w for w in warns_for(after_end, lyrics_only=True))
        assert any(
            "negation in STYLE" in w
            for w in warns_for(good.replace("English vocals,", "no autotune, English vocals,", 1))
        )
        tuned = warns_for(
            good.replace(
                "raw live mix",
                "raw live mix, tuned to A=432 Hz concert pitch",
                1,
            )
        )
        assert any("tuning claim in STYLE" in w and "432 hz" in w for w in tuned), tuned
        hum = warns_for(good.replace("raw live mix", "raw live mix, 60 Hz hum", 1))
        assert not any("tuning claim in STYLE" in w for w in hum), hum
        bracketed = warns_for(good.replace("raw live mix", "raw live mix, [mood]", 1))
        assert any("bracket token in STYLE" in w for w in bracketed), bracketed
        bracketed_verse = warns_for(good.replace("raw live mix", "raw live mix, [Verse]", 1))
        assert any("bracket token in STYLE" in w for w in bracketed_verse), bracketed_verse
        template = warns_for(
            good.replace(
                "English vocals, indie rock at 120 BPM",
                "English vocals, Stimmung: Gefuehl & Energie (Szenen-Grund), indie rock at 120 BPM",
                1,
            )
        )
        assert any("placeholder/template text in STYLE" in w for w in template), template
        assert any("meta label 'Stimmung:' in STYLE" in w for w in template), template
        leak_exclude = warns_for(
            good.replace("EXCLUDE: pop, autotune, ballad", "EXCLUDE: freitext", 1)
        )
        assert any("placeholder/template text in EXCLUDE" in w for w in leak_exclude), leak_exclude
        neg_exclude = warns_for(
            good.replace("EXCLUDE: pop, autotune, ballad", "EXCLUDE: no vocals", 1)
        )
        assert not any("placeholder" in w or "bracket token" in w for w in neg_exclude), neg_exclude
        empty_verse = warns_for(
            good.replace("[Verse 2]\nThe kettle", "[Verse 2]\n[Break]\nThe kettle", 1)
        )
        assert any("empty section [Verse 2]" in w for w in empty_verse), empty_verse
        dup_verse = warns_for(
            good.replace(
                "The kettle ticks and the window shakes\nI count the cars that never stop",
                "The door is open and the room is cold\nA chair still holds your coat",
                1,
            )
        )
        assert any("identical lyrics" in w for w in dup_verse), dup_verse
        lopsided = good.replace(
            "[Verse 1]\nThe door is open and the room is cold\nA chair still holds your coat",
            "[Verse 1]\nLine one here\nLine two here\nLine three here\nLine four here\n"
            "Line five here\nLine six here\nLine seven here\nLine eight here",
            1,
        )
        assert any(
            "verse sections differ in length" in w and "[Verse 1] 8 lines" in w
            for w in warns_for(lopsided)
        ), warns_for(lopsided)
        assert not any(
            "verse sections differ in length" in w
            for w in warns_for(
                good.replace(
                    "[Verse 2]\nThe kettle ticks and the window shakes\n"
                    "I count the cars that never stop",
                    "[Verse 2]\nThe kettle ticks and the window shakes",
                    1,
                )
            )
        )
        stacked = good.replace(
            "gang vocals, raw live mix",
            "doubled vocal, gang vocals, cathedral reverb, raw live mix",
            1,
        )
        assert any("stacked-vocal cue" in w for w in warns_for(stacked))
        assert any(
            "hook cue" in w
            for w in warns_for(
                good.replace(
                    "[Chorus]\nWe go down",
                    "[Chorus: gang vocals, big hall reverb]\nWe go down",
                    1,
                )
            )
        )
        bare_hook = good.split("\n\n", 1)[1].replace(
            "[Chorus]\nWe go down",
            "[Chorus: gang vocals, big hall reverb]\nWe go down",
            1,
        )
        assert any("hook cue" in w for w in warns_for(bare_hook, lyrics_only=True))
        assert any(
            "hook cue" in w
            for w in warns_for(
                good.replace("[Chorus]\nWe go down", "[Chorus: ad-libs]\nWe go down", 1)
            )
        )
        assert any(
            "ad-libs in STYLE" in w
            for w in warns_for(good.replace("raw live mix", "raw live mix, ad-libs", 1))
        )
        clean_style = good.replace(
            "English vocals, indie rock at 120 BPM, clean guitars, live drums, "
            "shouted male lead, gang vocals, raw live mix, bright room, 1990s",
            "English vocals, indie rock at 120 BPM, clean guitars, tight drums, "
            "shouted male lead, solo dry close-mic vocal, punchy analog mix, 1990s",
        )
        clean_style_warns = warns_for(clean_style)
        assert not any("suspected v6.1 risk word" in w for w in clean_style_warns), (
            clean_style_warns
        )
        cued_style = good.replace(
            "English vocals, indie rock at 120 BPM, clean guitars, live drums, "
            "shouted male lead, gang vocals, raw live mix, bright room, 1990s",
            "English vocals, indie rock at 120 BPM, clean guitars, tight drums, "
            "shouted male lead, doubled vocal, gang vocals, cathedral reverb, 1990s",
        )
        cued_warns = warns_for(cued_style)
        assert any("stacked-vocal cue" in w for w in cued_warns), cued_warns
        assert not any("suspected v6.1 risk word" in w for w in cued_warns), cued_warns
        assert any(
            "bracket tag [Piano] in STYLE" in w
            for w in warns_for(good.replace("raw live mix", "raw live mix [Piano]", 1))
        )
        style_tag = good.replace("[End]", "[Style: dark pop, 120 BPM]\n\n[End]")
        style_tag_warns = warns_for(style_tag)
        assert any(
            "suspected style tag [Style: dark pop, 120 BPM] used as a section header" in w
            for w in style_tag_warns
        ), style_tag_warns
        assert not any("unknown section tags" in w for w in style_tag_warns), style_tag_warns
        unknown_header_warns = warns_for(good.replace("[End]", "[Random Tag]\n\n[End]"))
        assert any("unknown section tags: [random tag]" in w for w in unknown_header_warns), (
            unknown_header_warns
        )
        assert not any("suspected style tag" in w for w in unknown_header_warns), (
            unknown_header_warns
        )
        inline_style = good.replace(
            "We go down to the river", "We go [dark pop 120 BPM] down to the river", 1
        )
        assert any(
            "suspected style tag [dark pop 120 BPM] inside a lyric line" in w
            for w in warns_for(inline_style)
        )
        inline_chosen = good.replace(
            "We go down to the river", "We go down [Choir] to the river", 1
        )
        inline_warns = warns_for(inline_chosen)
        assert any("bracket tag [Choir] inside a lyric line" in w for w in inline_warns), (
            inline_warns
        )
        assert not any("suspected style tag" in w for w in inline_warns), inline_warns
        clean_hook = good.replace(
            "gang vocals, raw live mix",
            "solo dry close-mic rap vocal, raw live mix",
            1,
        )
        assert not any("stacked-vocal cue" in w or "hook cue" in w for w in warns_for(clean_hook))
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
        assert any("no delivery/arrangement cues" in w for w in warns_for(good))
        assert not any(
            "no delivery/arrangement cues" in w
            for w in warns_for(good.replace("[Verse 1]", "[Verse 1: laid-back, sparse drums]", 1))
        )
        breath_warns = warns_for(good.replace("[End]", "[breath]\n\n[End]"))
        assert any("breath/pause tags" in w for w in breath_warns), breath_warns
        inline_breath = warns_for(
            good.replace("We go down to the river", "We go down [breath] to the river", 1)
        )
        assert any("breath-like tag [breath]" in w for w in inline_breath), inline_breath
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
        assert not any(
            phrase in w
            for w in warnings
            for phrase in (
                "Verse",
                "Chorus",
                "no [End]",
                "enough for a full song",
                "no line repeats",
            )
        ), warnings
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
        # Title appearance is reported in the stats, never warned: repeating
        # or placing the title is craft guidance, not a checker rule.
        assert not any("title" in w for w in warns_for(good))
        dense_chorus = (
            "TITLE: River Song\n"
            "STYLE: English vocals, pop at 112 BPM, bright piano, warm bass, live drums, "
            "clear male lead, modern radio mix, hopeful\n"
            "EXCLUDE: metal\n\n"
            "[Verse 1]\nRiver Song tonight\nShort line here\n\n"
            "[Chorus]\nThis is a very much longer chorus line that keeps going on\n"
            "Another quite extended chorus line follows right after it here now\n\n"
            "[Verse 2]\nRiver Song tonight\nShort line here\n\n"
            "[Chorus]\nThis is a very much longer chorus line that keeps going on\n"
            "Another quite extended chorus line follows right after it here now\n\n"
            "[End]\n"
        )
        dense_warns = warns_for(dense_chorus)
        assert any("chorus averages" in w for w in dense_warns), dense_warns
        assert not any("title" in w for w in dense_warns), dense_warns
        rap_dense = dense_chorus.replace("pop at 112 BPM", "Deutschrap at 90 BPM, boom-bap drums")
        assert not any("chorus averages" in w for w in warns_for(rap_dense))
        verse_repeat = good.replace(
            "The door is open and the room is cold\nA chair still holds your coat",
            "Same line again\nSame line again\nSame line again\nSame line again\nSame line again",
            1,
        )
        assert any("outside the chorus" in w for w in warns_for(verse_repeat))
        # A tie with a chorus line is not a loss: verse refrain x4 ties the
        # chorus hook x4 (2 per chorus, two choruses) and must not warn.
        verse_tie = good.replace(
            "The door is open and the room is cold\nA chair still holds your coat",
            "Same line again\nSame line again\nSame line again\nSame line again",
            1,
        )
        assert not any("outside the chorus" in w for w in warns_for(verse_tie))
        # Parenthetical lines are ignored by both the identical-final-chorus
        # warning and the JSON delta, so the two cannot contradict.
        paren_final = single.replace(
            "We go down to the river\nWe go down to the river\n\n[Verse 2]",
            "We go down to the river\nWe go down to the river\n(yeah yeah)\n\n[Verse 2]",
            1,
        )
        p.write_text(paren_final, encoding="utf-8")
        paren_data, _, paren_warns = analyze(p)
        assert paren_data["final_chorus_delta"] == 0, paren_data
        assert any("identical to the first chorus" in w for w in paren_warns), paren_warns
        # Punctuation-only changes are the same chorus under the one shared
        # definition: delta 0, identical warned, differs not warned.
        punct_final = single.replace(
            "[Final Chorus]\nWe go down to the river\nWe go down to the river",
            "[Final Chorus]\nWe go down to the river!\nWe go down, to the river.",
            1,
        )
        p.write_text(punct_final, encoding="utf-8")
        punct_data, _, punct_warns = analyze(p)
        assert punct_data["final_chorus_delta"] == 0, punct_data
        assert any("identical to the first chorus" in w for w in punct_warns), punct_warns
        assert not any("final chorus differs" in w for w in punct_warns), punct_warns
        # Hook placement, global counts: a chorus line repeated as often
        # globally (4 in chorus + 1 in verse) ties the verse refrain - no warn.
        shared_tie = (
            good.replace(
                "The door is open and the room is cold\nA chair still holds your coat",
                "Verse refrain line\n" * 4 + "Verse refrain line",
                1,
            )
            .replace("We go down to the river", "Chorus shared line")
            .replace(
                "The kettle ticks and the window shakes",
                "Chorus shared line",
                1,
            )
        )
        assert not any("outside the chorus" in w for w in warns_for(shared_tie))
        # A hook repeated mostly outside the chorus still warns, even with
        # one chorus appearance.
        mostly_outside = good.replace(
            "The door is open and the room is cold\nA chair still holds your coat",
            "Mostly outside line\n" * 4 + "Mostly outside line",
            1,
        ).replace(
            "[Chorus]\nWe go down to the river\nWe go down to the river\n\n[Verse 2]",
            "[Chorus]\nMostly outside line\nWe go down to the river\n"
            "We go down to the river\n\n[Verse 2]",
            1,
        )
        assert any("outside the chorus" in w for w in warns_for(mostly_outside))
        assert not any(
            "outside the chorus" in w for w in warns_for(mostly_outside, verse_only=True)
        )
        # A chorus line whose own repeats sit half outside its chorus does
        # not suppress the warning (its global count is inflated).
        inflated = (
            good.split("[Verse 1]")[0] + "[Verse 1]\nVerse refrain line\nVerse refrain line\n"
            "Verse refrain line\nVerse refrain line\n\n"
            + "[Chorus]\nShared chorus line\nShared chorus line\n\n"
            + "[Verse 2]\nShared chorus line\nShared chorus line\n\n[End]\n"
        )
        assert any("outside the chorus" in w for w in warns_for(inflated))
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
        assert language_mix([("Verse", ["Ich hab dich heute gesehen", "Wir gehen nach Haus"])]) == (
            2,
            0,
        )
        assert language_mix([("Verse", ["I saw you yesterday", "We go home now"])]) == (
            0,
            2,
        )
        assert language_mix([("Verse", ["Ich you"])]) == (0, 0)
        for expected in (
            "transliterated umlaut",
            "calque",
            "mixes du and formal address",
            "year as digits",
            "lines lean English by stop-word count",
        ):
            assert any(expected in w for w in german_warnings), (expected, german_warnings)
        # Short one-line German drafts still get the language spot checks.
        one_line = Path(tmp) / "one-line.txt"
        one_line.write_text("Ich hoer die Strasse nicht mehr", encoding="utf-8")
        one_warns = warns_for(one_line.read_text(encoding="utf-8"), lyrics_only=True)
        assert any("umlaut" in w for w in one_warns), one_warns
        # du + clear formal address warns; possessive 'Ihr Lachen' and plain
        # 'sie' do not. Bare 'Ihre' is not a marker because 'ihre Reise' can
        # simply mean 'her journey'.
        formal = Path(tmp) / "formal.txt"
        formal.write_text(
            "TITLE: Formal\nSTYLE: German vocals, pop\nEXCLUDE: \n\n"
            "[Verse 1]\nKannst du mir sagen, ob Ihnen die Reise gefällt\n\n[End]\n",
            encoding="utf-8",
        )
        assert any("mixes du and formal address" in w for w in check(formal)[1])
        ihr_subject = Path(tmp) / "ihr-subject.txt"
        ihr_subject.write_text(
            "TITLE: Ihr Subject\nSTYLE: German vocals, pop\nEXCLUDE: \n\n"
            "[Verse 1]\nKannst du mir sagen, ob Ihr kommen könnt\n\n[End]\n",
            encoding="utf-8",
        )
        assert any("mixes du and formal address" in w for w in check(ihr_subject)[1])
        ihr_lachen = Path(tmp) / "ihr-lachen.txt"
        ihr_lachen.write_text(
            "TITLE: Lachen\nSTYLE: German vocals, pop\nEXCLUDE: \n\n"
            "[Verse 1]\nHast du mich vergessen? Ihr Lachen brennt in meinem Kopf\n\n[End]\n",
            encoding="utf-8",
        )
        assert not any("mixes du and formal address" in w for w in check(ihr_lachen)[1])
        plain_sie = Path(tmp) / "plain-sie.txt"
        plain_sie.write_text(
            "TITLE: Plain\nSTYLE: German vocals, pop\nEXCLUDE: \n\n"
            "[Verse 1]\nKannst du sehen, wie sie lacht\n\n[End]\n",
            encoding="utf-8",
        )
        assert not any("mixes du and formal" in w for w in check(plain_sie)[1])
        # Two hook sections differing by more than one line are flagged.
        hooks = Path(tmp) / "hooks.txt"
        hooks.write_text(
            "TITLE: Hooks\nSTYLE: German vocals, pop\nEXCLUDE: \n\n"
            "[Hook]\nWir sind da\nWir sind laut\n\n"
            "[Hook]\nNur zu zweit\nNur für uns\n\n[End]\n",
            encoding="utf-8",
        )
        assert any("hook 2 differs from hook 1" in w for w in check(hooks)[1])
        calque = german.replace("Ich bekomme müde", "Das ist, warum ich hier bin")
        assert any("calque" in warning for warning in warns_for(calque))
        # Regression probes from the 2026-12-22 audit: transliterated umlauts,
        # calques, stock-phrase boundaries and narrowed risk-word cues.
        for probe in (
            "zurueck",
            "Bruecke",
            "laeuft",
            "haelt",
            "Tuer",
            "Uebung",
            "Ausuebung",
            "Buendel",
            "haette",
            "wuenschte",
            "koennte",
            "muesste",
        ):
            probe_text = german.replace(
                "Ich hab dich gesehen, du warst so schoen",
                f"Ich komme {probe} und du bleibst hier",
            )
            probe_warns = warns_for(probe_text)
            assert any("transliterated umlaut" in w and probe.lower() in w for w in probe_warns), (
                probe,
                probe_warns,
            )
        benign_text = german.replace(
            "Ich hab dich gesehen, du warst so schoen",
            "Ich mag Quebec, blueberry und bluegrass",
        )
        assert not any("transliterated umlaut" in w for w in warns_for(benign_text)), warns_for(
            benign_text
        )
        for phrase, line in (
            (
                "bekomme so müde",
                "Ich bekomme so müde und du merkst es nicht",
            ),
            (
                "das ist wo",
                "Ich sag das ist wo ich wohn und du bleibst hier",
            ),
        ):
            calque_probe = german.replace(
                "Ich bekomme müde, ich ruf dich an",
                line,
            ).replace(
                "Ich hab dich gesehen, du warst so schoen",
                "Wir warten hier bis morgen früh",
            )
            calque_warns = warns_for(calque_probe)
            assert any("calque" in w and phrase in w for w in calque_warns), (
                phrase,
                calque_warns,
            )
        for phrase, line in (
            ("ich erinnere das", "Ich erinnere das und du bleibst hier"),
            ("das macht sinn", "Das macht Sinn und du bleibst hier"),
            ("am ende des tages", "Am Ende des Tages sind wir hier"),
        ):
            probe = german.replace("Ich bekomme müde, ich ruf dich an", line).replace(
                "Ich hab dich gesehen, du warst so schoen",
                "Wir warten hier bis morgen früh",
            )
            probe_warns = warns_for(probe)
            assert any("calque" in w and phrase in w for w in probe_warns), (
                phrase,
                probe_warns,
            )
        for phrase, line in (
            ("die stille spricht", "Die Stille spricht und du bleibst hier"),
            ("meine seele tanzt", "Meine Seele tanzt und du bleibst hier"),
        ):
            probe = german.replace("Ich bekomme müde, ich ruf dich an", line).replace(
                "Ich hab dich gesehen, du warst so schoen",
                "Wir warten hier bis morgen früh",
            )
            probe_warns = warns_for(probe)
            assert any("cliché" in w and phrase in w for w in probe_warns), (
                phrase,
                probe_warns,
            )
        verb_order = german.replace(
            "Ich bekomme müde, ich ruf dich an",
            "Ich bleib hier weil ich habe keine Wahl",
        )
        assert any("verb order after 'weil'" in w for w in warns_for(verb_order))
        dropped = german.replace(
            "Ich hab dich gesehen, du warst so schoen",
            "Ich fahr fur dich uber den Fluss",
        )
        dropped_warns = warns_for(dropped)
        assert any("dropped umlaut" in w and "'fur'" in w for w in dropped_warns)
        assert any("dropped umlaut" in w and "'uber'" in w for w in dropped_warns)
        pruned = german.replace(
            "Ich hab dich gesehen, du warst so schoen",
            "Ich sing nicht nur für immer in mir",
        )
        assert not any("stock phrase" in w for w in warns_for(pruned))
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

        tagged = good.replace(
            "[End]",
            "[Male Vocal]\noh oh\n\n[Whisper]\npsst\n\n[Ad-lib]\nyeah\n\n[Piano Solo]\n\n[End]",
        )
        tag_warns = warns_for(tagged)
        assert not any("unknown section tags" in w for w in tag_warns), tag_warns
        assert not any("suspected style tag" in w for w in tag_warns), tag_warns

        final_only = (
            "TITLE: Final Only\n"
            "STYLE: German vocals, pop at 112 BPM, bright piano, warm bass, live drums, "
            "clear male lead, wide chorus, modern radio mix, hopeful\n"
            "EXCLUDE: metal, rap\n\n"
            "[Verse 1]\nDer Kiosk macht die Rollläden hoch\nDie Straße ist noch leer\n\n"
            "[Final Chorus]\nWir sind endlich da\nWir sind endlich da\n\n[End]\n"
        )
        final_warns = warns_for(final_only)
        assert not any("identical to the first chorus" in w for w in final_warns), final_warns

        mixed = (
            "TITLE: Mixed\n"
            "STYLE: English vocals, pop at 112 BPM, bright piano, warm bass, live drums, "
            "clear lead, wide chorus, modern radio mix, hopeful\n"
            "EXCLUDE: metal\n\n"
            "[Verse 1]\nI walk into the room\nThe window is open wide\n\n"
            "[Hook]\nKeep it up\nKeep it up\n\n"
            "[Chorus]\nWe go down to the river\nWe go down to the river\n\n"
            "[Final Chorus]\nWe go down to the river\nWe go down to the river\nOne more time\n\n"
            "[End]\n"
        )
        mixed_warns = warns_for(mixed)
        assert not any("differs from chorus 1" in w for w in mixed_warns), mixed_warns

        flat_rap = (
            "TITLE: Flat Rap\n"
            "STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, warm bass, "
            "clear male rap vocal, dry punchy mix, 1990s\n"
            "EXCLUDE: trap\n\n"
            "[Verse 1]\n"
            "Ich zähl die Stunden bis der Morgen kommt\n"
            "Ich zähl die Stunden bis der Morgen kommt\n"
            "Ich zähl die Stunden bis der Morgen kommt\n"
            "Ich zähl die Stunden bis der Morgen kommt\n\n"
            "[End]\n"
        )
        flat_rap_warns = warns_for(flat_rap, verse_only=True)
        assert not any("metrically flat" in w for w in flat_rap_warns), flat_rap_warns
        flat_pop = flat_rap.replace(
            "German vocals, Deutschrap at 90 BPM, boom-bap drums, warm bass, "
            "clear male rap vocal, dry punchy mix, 1990s",
            "German vocals, pop at 112 BPM, bright piano, warm bass, live drums, "
            "clear male lead, modern radio mix, hopeful",
        )
        assert any("metrically flat" in w for w in warns_for(flat_pop, verse_only=True))
        assert not any(
            "metrically flat" in w for w in warns_for(flat_pop, verse_only=True, rap_profile=True)
        )

        substring = (
            "TITLE: Fünf\n"
            "STYLE: German vocals, punk at 168 BPM, distorted power chords, D-beat drums, "
            "shouted male lead, gang vocals, raw live mix, belligerent\n"
            "EXCLUDE: pop\n\n"
            "[Verse 1]\nFünfzig Laternen brennen noch\nDie Straße ist leer\n\n"
            "[Chorus]\nFünfzig Laternen brennen noch\nFünfzig Laternen brennen noch\n\n"
            "[End]\n"
        )
        substring_warns = warns_for(substring)
        assert not any("title never appears" in w for w in substring_warns), substring_warns
        substring_data, _, _ = analyze(p)
        assert substring_data["title_mentions"] == 0, substring_data

        untagged = Path(tmp) / "untagged.txt"
        untagged.write_text(
            "TITLE: Untagged\n"
            "STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, warm bass, "
            "clear male rap vocal, dry punchy mix\n"
            "EXCLUDE: trap\n\n"
            "Eine Zeile ohne Tag\nNoch eine Zeile\n",
            encoding="utf-8",
        )
        errors, warnings = check(untagged, verse_only=True)
        assert not errors, errors
        assert not any("no [Verse]" in w for w in warnings), warnings

        bare_verse = Path(tmp) / "bare-verse.txt"
        bare_verse.write_text("Eine Zeile ohne Paket\nNoch eine Zeile\n", encoding="utf-8")
        errors, warnings = check(bare_verse, verse_only=True, rap_profile=True)
        assert not errors, errors
        assert not any("no [Verse]" in w for w in warnings), warnings
        # --rap alone must accept the same package-less draft (README example).
        errors, warnings = check(bare_verse, rap_profile=True)
        assert not errors, errors
        assert not any("no [Verse]" in w for w in warnings), warnings
        data, _, _ = analyze(bare_verse, rap_profile=True)
        assert data["mode"] == "verse-only", data
        # Bare modes must not emit full-song completeness warnings.
        for w in warnings:
            assert not any(
                phrase in w
                for phrase in (
                    "enough for a full song",
                    "no [End]",
                    "no [Chorus]",
                    "no line repeats",
                )
            ), w

        swiss = (
            "TITLE: Swiss\n"
            "STYLE: Swiss German vocals, indie rock at 120 BPM, clean guitars, dry drums, "
            "close male vocal, live band, warm room\n"
            "EXCLUDE: pop\n\n"
            "[Verse 1]\nDie Strasse ist leer und die Grosse Halle auch\n"
            "Ich geh nach Hause und mach das Licht nicht an\n\n"
            "[Chorus]\nDie Strasse ist leer\nDie Strasse ist leer\n\n"
            "[End]\n"
        )
        swiss_warns = warns_for(swiss)
        assert not any("'strasse'" in w or "'grosse'" in w for w in swiss_warns), swiss_warns
        plain_warns = warns_for(swiss.replace("Swiss German vocals", "German vocals"))
        assert any("'strasse'" in w for w in plain_warns), plain_warns
        assert any("'grosse'" in w for w in plain_warns), plain_warns

        cp = Path(tmp) / "cp1252.txt"
        cp.write_bytes(good.replace("Test Song", "Öl").encode("cp1252"))
        errors, warnings = check(cp)
        assert not errors, errors
        assert any("Windows-1252" in w for w in warnings), warnings
        utf16 = Path(tmp) / "utf16.txt"
        utf16.write_bytes(good.encode("utf-16"))
        errors, _ = check(utf16)
        assert any("UTF-16" in e for e in errors), errors
        errors, _ = check(Path(tmp))
        assert any("cannot read" in e for e in errors), errors
        bom = Path(tmp) / "bom.txt"
        bom.write_bytes(good.encode("utf-8-sig"))
        errors, warnings = check(bom)
        assert not errors, errors
        assert not any("Windows-1252" in w or "UTF-16" in w for w in warnings), warnings

        slop = good.replace(
            "The door is open and the room is cold\nA chair still holds your coat",
            "In der heutigen Welt ist irgendwie Liebe, Schmerz und Freiheit",
        )
        slop_warns = warns_for(slop)
        assert any("stock phrase" in w for w in slop_warns), slop_warns
        assert any("filler" in w for w in slop_warns), slop_warns
        assert any("abstract nouns" in w for w in slop_warns), slop_warns
        in_mir = warns_for(
            good.replace(
                "The door is open and the room is cold",
                "Das Feuer in mir brennt und niemand sieht es",
            )
        )
        assert not any("'in mir'" in w for w in in_mir), in_mir
        mein_mirko = warns_for(
            good.replace(
                "The door is open and the room is cold",
                "Mein Mirko steht am Fenster und schaut hinaus",
            )
        )
        assert not any("'in mir'" in w for w in mein_mirko), mein_mirko
        benign_risk = warns_for(
            good.replace(
                "English vocals, indie rock at 120 BPM, clean guitars, live drums, "
                "shouted male lead, gang vocals, raw live mix, bright room, 1990s",
                "English vocals, indie rock at 120 BPM, clean guitars, tight drums, "
                "shouted male lead, living room recording, big heart, 1990s",
            )
        )
        assert not any("suspected v6.1 risk word" in w for w in benign_risk), benign_risk
        explicit_risk = warns_for(good.replace("raw live mix", "raw live mix, big room reverb", 1))
        assert any("suspected v6.1 risk word" in w and "big room" in w for w in explicit_risk), (
            explicit_risk
        )

        facts_file = Path(tmp) / "facts.txt"
        facts_file.write_text("Coventry won the 1987 FA Cup final 3-2.", encoding="utf-8")
        sourced = good.replace(
            "The door is open and the room is cold",
            "In 1987 the door was open",
        )
        assert not any("facts source" in w for w in warns_for(sourced, facts=(facts_file,)))
        unsourced = good.replace(
            "The door is open and the room is cold",
            "In 1999 the door was open",
        )
        assert any(
            "1999" in w and "facts source" in w for w in warns_for(unsourced, facts=(facts_file,))
        )
        for number in ("dreihundertfünfzig", "zweitausend", "zwölfhundert"):
            compound = good.replace(
                "The door is open and the room is cold",
                f"Wir zählten {number} Jahre und die Tür war offen",
            )
            assert any(
                number in w and "facts source" in w
                for w in warns_for(compound, facts=(facts_file,))
            ), (number, warns_for(compound, facts=(facts_file,)))
        number_source = Path(tmp) / "number-facts.txt"
        number_source.write_text("dreihundertfünfzig zweitausend zwölfhundert", encoding="utf-8")
        for number in ("dreihundertfünfzig", "zweitausend", "zwölfhundert"):
            compound = good.replace(
                "The door is open and the room is cold",
                f"Wir zählten {number} Jahre und die Tür war offen",
            )
            assert not any(
                "facts source" in w for w in warns_for(compound, facts=(number_source,))
            ), (number, warns_for(compound, facts=(number_source,)))
        missing_facts = Path(tmp) / "missing-facts.txt"
        assert any("facts source unreadable" in e for e in errors_for(good, facts=(missing_facts,)))

        p.write_text(good, encoding="utf-8")
        data, errors, warnings = analyze(p)
        assert data is not None and data["title"] == "Test Song", data
        assert data["mode"] == "song"
        assert json.dumps(data)

        long_title = good.replace("TITLE: Test Song", "TITLE: " + "x" * 81)
        assert any("title 81 chars" in e for e in errors_for(long_title))
        long_lyrics = good.replace("[End]", "x" * 5001 + "\n[End]")
        assert any("lyrics 5" in e for e in errors_for(long_lyrics))

        # Audit 2026-12-29 regressions. [Chorus x2] is still a chorus: one
        # repeat-shorthand warning, never a false "no [Chorus] section" error.
        chorus_x2 = Path(tmp) / "chorus-x2.txt"
        chorus_x2.write_text(
            "TITLE: Chorus X2\nSTYLE: German vocals, boom-bap, 90 BPM, dry male rap\n"
            "EXCLUDE: \n\n[Verse 1]\nDie Straße schläft, nur der Kiosk summt leise\n"
            "[Chorus x2: rapped]\nDie Straße schläft, nur der Kiosk summt leise\n[End]\n",
            encoding="utf-8",
        )
        cx_errors, cx_warnings = check(chorus_x2)
        assert not cx_errors, cx_errors
        assert any("repeat shorthand" in w for w in cx_warnings), cx_warnings
        assert any("only one [Chorus]" in w for w in cx_warnings), cx_warnings
        assert section_kind("Chorus x2") == "chorus"
        assert section_kind("Strophe 2x") == "verse"

        # Text after the first [End] is caught even under a later header.
        end_header = Path(tmp) / "end-header.txt"
        end_header.write_text(
            "TITLE: End Header\nSTYLE: German vocals, 90 BPM boom-bap, dry male rap\n"
            "EXCLUDE: \n\n[Verse 1]\nDie Straße schläft, nur der Kiosk summt leise\n"
            "[Chorus]\nDie Straße schläft, nur der Kiosk summt leise\n"
            "[End]\n[Chorus: full beat]\nNach dem Ende kommt noch Text\n",
            encoding="utf-8",
        )
        eh_errors, _ = check(end_header)
        assert any("lyric after [End]" in e for e in eh_errors), eh_errors

        # One full English line inside a long German lyric is flagged; an
        # all-English lyric under German vocals is flagged too.
        one_english = Path(tmp) / "one-english.txt"
        one_english.write_text(
            "TITLE: Ein Satz\nSTYLE: German vocals, 90 BPM boom-bap, dusty drums, "
            "upright bass, dry male rap\nEXCLUDE: \n\n[Verse 1]\n"
            "Die Straße schläft, nur der Kiosk summt leise\n"
            "I don't know what to do tonight, I'm standing in the rain\n"
            "Der Schlüssel in der Hand ist schwer und kalt\n"
            "Auf dem Hof steht ein Fahrrad ohne Licht im Regen\n"
            "[Chorus]\nDie Straße schläft, nur der Kiosk summt leise\n"
            "Die Straße schläft, nur der Kiosk summt leise\n[End]\n",
            encoding="utf-8",
        )
        one_english_warns = check(one_english)[1]
        assert any("read as English" in w for w in one_english_warns), one_english_warns
        all_english = good.replace("English vocals,", "German vocals,", 1)
        assert any("STYLE says German vocals" in w for w in warns_for(all_english)), warns_for(
            all_english
        )

        # Only real years (1900-2099) are reported as years; 1000 Euro is not.
        no_year = german.replace(
            "Im Jahr 1989 war alles anders", "Ich zahl 1000 Euro für den Umzug"
        )
        assert not any("year as digits: 1000" in w for w in warns_for(no_year))
        assert any("year as digits: 1989" in w for w in german_warnings)

        # 'not only' is not a negation; German 'kein' is one.
        assert not any(
            "negation in STYLE" in w
            for w in warns_for(good.replace("raw live mix", "raw live mix, not only dry", 1))
        )
        assert any(
            "negation in STYLE" in w
            for w in warns_for(good.replace("raw live mix", "raw live mix, kein autotune", 1))
        )

        # NFC normalisation: an NFD title and NFC lyric line still match.
        nfd_text = unicodedata.normalize(
            "NFD",
            good.replace("TITLE: Test Song", "TITLE: Müde").replace(
                "The door is open and the room is cold",
                "Müde Augen schauen aus dem Fenster",
            ),
        )
        nfd_path = Path(tmp) / "nfd.txt"
        nfd_path.write_text(nfd_text, encoding="utf-8")
        nfd_data, _, _ = analyze(nfd_path)
        assert nfd_data is not None and nfd_data["title"] == "Müde"
        assert nfd_data["title_mentions"] == 1, nfd_data["title_mentions"]

        # Ordinary big drums and a dry room are not v6.1 stacking cues.
        dry_room = good.replace(
            "English vocals, indie rock at 120 BPM, clean guitars, live drums, "
            "shouted male lead, gang vocals, raw live mix, bright room, 1990s",
            "English vocals, indie rock at 120 BPM, big drums, dry room sound, "
            "clean guitars, tight drums, shouted male lead, solo dry close-mic vocal, "
            "punchy analog mix, 1990s",
        )
        assert not any("suspected v6.1 risk word" in w for w in warns_for(dry_room))

        # A repeated chorus line is a hook; a tied/repeated verse line is only
        # the most repeated line. The printed label must follow the evidence.
        hook_out = io.StringIO()
        with contextlib.redirect_stdout(hook_out):
            hook_data, _, _ = analyze(p)
            report(p)
        assert hook_data is not None and hook_data["hook_in_chorus"] is True
        assert "hook x4:" in hook_out.getvalue(), hook_out.getvalue()
        tie = Path(tmp) / "tie-hook.txt"
        tie.write_text(
            "TITLE: Tie\nSTYLE: German vocals, boom-bap, 90 BPM, dry male rap\n"
            "EXCLUDE: \n\n[Verse 1]\nRefrainzeile hier\nZweite Zeile hier\n\n"
            "[Chorus]\nRefrainzeile hier\nAndere Zeile hier\n\n[End]\n",
            encoding="utf-8",
        )
        tie_out = io.StringIO()
        with contextlib.redirect_stdout(tie_out):
            tie_data, tie_errors, _ = analyze(tie)
            assert not tie_errors, tie_errors
            report(tie)
        assert tie_data is not None and tie_data["hook_in_chorus"] is False, tie_data
        assert "most repeated line x2:" in tie_out.getvalue(), tie_out.getvalue()

        # CLI exit codes, not just in-process rules.
        cli_out = io.StringIO()
        with contextlib.redirect_stdout(cli_out):
            assert main([str(chorus_x2)]) == 0, cli_out.getvalue()
        with contextlib.redirect_stdout(io.StringIO()):
            assert main([str(end_header)]) == 1
        with contextlib.redirect_stdout(io.StringIO()):
            assert main(["--no-such-option"]) == 2
    assert suspected_style_tag("Style: dark pop")
    assert suspected_style_tag("120 BPM dark pop")
    assert suspected_style_tag("dark pop")
    assert not suspected_style_tag("Verse 1")
    assert not suspected_style_tag("Male Vocal 2")
    assert not suspected_style_tag("Random Tag")
    assert syllables("We go down to the river") == 7
    for word, count in {
        "Feuer": 2,
        "Treue": 2,
        "Bauer": 2,
        "Chaos": 2,
        "Familie": 3,
        "Familien": 4,
        "Ruine": 3,
        "Museum": 3,
        "Museen": 3,
        "Aerobic": 3,
        "Team": 1,
        "Beat": 1,
        "beenden": 3,
        "Money": 2,
        "Ocean": 2,
        "Theater": 3,
        "Quelle": 2,
        "Miete": 2,
        "Knie": 1,
        "See": 1,
        "Boot": 1,
        "Haus": 1,
        "Maus": 1,
        "Meyer": 2,
        "Hockey": 2,
    }.items():
        assert syllables(word) == count, (word, syllables(word))
    assert number_tokens(["Gold liegt auf dem Tisch"]) == set()
    assert number_tokens(["Ein Lappen, ein Magazin und eine Tür"]) == set()
    assert number_tokens(["eins, zwei, drei"]) == {"eins", "zwei", "drei"}
    assert number_tokens(["zwei Ideen und drei Fragen"]) == {"zwei", "drei"}
    assert number_tokens(["siebzehn Schritte", "einundzwanzig Tage"]) == {
        "siebzehn",
        "einundzwanzig",
    }
    assert number_tokens(["einhundert Jahre", "zweihundert Jahre"]) == {
        "einhundert",
        "zweihundert",
    }
    assert number_tokens(["dreihundertfünfzig Euro"]) == {"dreihundertfünfzig"}
    assert number_tokens(["zweitausend Jahre"]) == {"zweitausend"}
    assert number_tokens(["zwölfhundert Mal"]) == {"zwölfhundert"}
    assert number_tokens(["zweitausendfünfhundert"]) == {"zweitausendfünfhundert"}
    assert number_tokens(["Dreieck und Hundertwasser"]) == set()
    assert number_tokens(["1.000 Jahre", "2,500 Euro"]) == {"1000", "2500"}
    assert number_tokens(["1987 war das"]) == {"1987"}
    # Fraction leading zeros are significant (3,05 != 3,5); trailing are not.
    assert number_tokens(["3,05 Sterne"]) == {"3.05"}
    assert number_tokens(["3,50 Sterne"]) == {"3.5"}
    assert number_tokens(["3,5 Sterne", "01.05.1987"]) == {"3.5", "1.05", "1987"}
    assert number_tokens(["1.234,56 Euro"]) == {"1234.56"}
    assert number_tokens(["1,234.56 Euro"]) == {"1234.56"}
    assert number_tokens(["1.234.567 Punkte"]) == {"1234567"}
    assert number_tokens(["3,0 Sterne"]) == {"3"}
    assert number_tokens(["1.000,00 Euro"]) == {"1000"}
    # A section header directly after the header fields is structure, not a
    # wrapped field value.
    tight = good.replace("\n\n[Verse 1]", "\n[Verse 1]", 1)
    with tempfile.TemporaryDirectory() as tmp:
        tight_path = Path(tmp) / "tight.txt"
        tight_path.write_text(tight, encoding="utf-8")
        assert not any("continues on line" in e for e in check(tight_path)[0]), check(tight_path)[0]
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "fields.txt"
        duplicate = good.replace("STYLE:", "TITLE: Doppelganger\nSTYLE:", 1)
        p.write_text(duplicate, encoding="utf-8")
        assert any("duplicate TITLE:" in e for e in check(p)[0]), check(p)[0]
        inside = good.replace("The door is open and the room is cold", "STYLE: not a lyric line")
        p.write_text(inside, encoding="utf-8")
        assert any("inside the lyrics" in e for e in check(p)[0]), check(p)[0]
        wrapped = good.replace(
            "shouted male lead, gang vocals, raw live mix, bright room, 1990s",
            "shouted male lead, gang vocals,\nraw live mix, bright room, 1990s",
        )
        p.write_text(wrapped, encoding="utf-8")
        assert any("continues on line" in e for e in check(p)[0]), check(p)[0]
        # A duplicate field must not leave a stale "previous field" behind:
        # the plain line after it starts the body, it is not a continuation.
        dup_errors = parse("TITLE: One\nTITLE: Dup\nplain wrapped line\n")["field_errors"]
        assert any("duplicate TITLE:" in e for e in dup_errors), dup_errors
        assert not any("continues on line" in e for e in dup_errors), dup_errors
        oversized = Path(tmp) / "big.txt"
        oversized.write_bytes(b"x" * (MAX_FILE_BYTES + 1))
        assert any("too large" in e for e in check(oversized)[0]), check(oversized)[0]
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
    paths = []
    lyrics_only = False
    verse_only = False
    rap_profile = False
    as_json = False
    facts: list[Path] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("--help", "-h"):
            print(__doc__.strip())
            return 0
        if arg == "--self-test":
            return self_test()
        if arg in ("--lyrics-only", "-l"):
            lyrics_only = True
            i += 1
            continue
        if arg in ("--verse-only", "-v"):
            verse_only = True
            i += 1
            continue
        if arg in ("--rap", "-r"):
            rap_profile = True
            i += 1
            continue
        if arg == "--json":
            as_json = True
            i += 1
            continue
        if arg == "--facts":
            if i + 1 >= len(argv):
                print("--facts needs a path", file=sys.stderr)
                return 2
            facts.append(Path(argv[i + 1]))
            i += 2
            continue
        if arg.startswith("-"):
            print(f"unknown option {arg!r}; see --help", file=sys.stderr)
            return 2
        paths.append(arg)
        i += 1
    if not paths:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    missing = [p for p in paths if not Path(p).exists()]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    return max(
        report(Path(p), lyrics_only, verse_only, rap_profile, tuple(facts), as_json) for p in paths
    )


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
