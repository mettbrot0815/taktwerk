#!/usr/bin/env python3
"""Find candidate rhyme endings in a lyric, for a human ear to judge.

Usage:
  python rhyme_lab.py song.txt
  python rhyme_lab.py --internal song.txt
  python rhyme_lab.py --index study/
  python rhyme_lab.py --g2p phonemizer song.txt
  python rhyme_lab.py --json song.txt
  python rhyme_lab.py --self-test

The default is an orthographic heuristic. Optional G2P backends use IPA and
anchor the rhyme candidate at the last marked stress nucleus when the backend
provides stress marks. An unmarked transcription falls back to its last vowel
and is labelled unknown. Neither path decides whether a rhyme works in a
performance. Read it aloud.

Optional: phonemizer + eSpeak NG (maintained default) or epitran. Stdlib only
for the core; Python 3.12+. The archived gruut backend was removed in 5.26.0.
"""

import contextlib
import io
import json
import os
import re
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

from check_song import read_text

DIPHTHONGS = {
    "ei": "ai",
    "ai": "ai",
    "au": "au",
    "äu": "oi",
    "eu": "oi",
    "ou": "au",
    "oi": "oi",
    "ui": "ui",
}
LONG_GROUPS = {"ie": "i:"}
SUFFIXES = ("en", "er", "em", "es", "et", "e")
SHORT_CODAS = (
    "ss",
    "tt",
    "ck",
    "ll",
    "mm",
    "nn",
    "pp",
    "rr",
    "ff",
    "gg",
    "bb",
    "dd",
    "kk",
    "tz",
    "zz",
    "dt",
)
# Treat common diphthongs as one nucleus, but keep hiatus (e.g. /eː.ə/ in
# "gehen") as separate nuclei. A generic run-of-vowels regex merges both.
IPA_DIPHTHONGS = {
    "aɪ",
    "aʊ",
    "eɪ",
    "oʊ",
    "ɔɪ",
    "ɔʏ",
    "əʊ",
    "ɪə",
    "ʊə",
}
IPA_NUCLEI = re.compile(
    r"(?:aɪ|aʊ|eɪ|oʊ|ɔɪ|ɔʏ|əʊ|ɪə|ʊə|[aeiouyøœɛɔɪʊʌəɐɚɜɑɒæɨʉɯɤoʏ])"
    r"[ːˑ]?"
)


def content_lines(text: str) -> list[tuple[int, str]]:
    out = []
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith(("[", "(")):
            continue
        if line.upper().startswith(("TITLE:", "STYLE:", "EXCLUDE:")):
            continue
        out.append((number, line))
    return out


WORD_RE = re.compile(r"[^\W\d_]+(?:['’\-][^\W\d_]+)*", re.UNICODE)
VOWEL_RUN_RE = re.compile(r"[aeiouyäöüéèêáàâóòôúùûïë]+")


def words_in(line: str) -> list[str]:
    return WORD_RE.findall(line)


def last_word(line: str) -> str:
    words = words_in(line)
    return words[-1] if words else ""


def clean_word(word: str) -> str:
    """Normalise apostrophes/hyphens for lookup (geht's -> gehts)."""
    return re.sub(r"['’\-]", "", word)


def orthographic(word: str) -> dict | None:
    """Return a spelling-based candidate; lexical stress is unknown here."""
    w = clean_word(word).lower()
    suffix = ""
    for candidate in SUFFIXES:
        if w.endswith(candidate) and len(w) > len(candidate) + 1:
            w = w[: -len(candidate)]
            suffix = candidate
            break
    matches = list(VOWEL_RUN_RE.finditer(w))
    if not matches:
        return None
    match = matches[-1]
    group = match.group()
    after = w[match.end() :]
    if group in DIPHTHONGS:
        vowel, length = DIPHTHONGS[group], "long"
    elif group in LONG_GROUPS:
        vowel, length = LONG_GROUPS[group], "long"
    elif len(group) >= 2:
        vowel, length = group[0], "long"
    else:
        vowel = group
        if after.startswith("h"):
            length = "long"
        elif after.startswith(SHORT_CODAS):
            length = "short"
        elif re.fullmatch(r"[bcdfgklmnprstvzß]", after) and suffix:
            length = "long"
        elif len(after) > 1:
            length = "short"
        else:
            length = "unknown"
    return {
        "word": word,
        "vowel": vowel,
        "length": length,
        # Keep the stripped ending in the coda: Hund/Stunde and Kind/Kinder
        # share a stem but not an ending, so they must never compare as exact.
        "coda": (after + suffix) or "∅",
        "stress": "unknown",
        "ipa": None,
        "source": "orthographic",
    }


def ipa_signature(word: str, backend) -> dict | None:
    """Anchor a rhyme candidate at the last IPA stress mark, if present.

    In a compound the last secondary stress can be relevant to the audible
    word ending, so both primary and secondary markers are retained. The
    returned signature remains a candidate, not an automatic rhyme verdict.
    """
    raw = backend(clean_word(word)).strip()
    ipa = re.sub(r"[̯͜͡]", "", re.sub(r"\s+", "", raw))
    matches = list(IPA_NUCLEI.finditer(ipa))
    if not matches:
        return None

    primary = ipa.rfind("ˈ")
    secondary = ipa.rfind("ˌ")
    stress_pos = max(primary, secondary)
    if stress_pos >= 0:
        match = next((item for item in matches if item.start() > stress_pos), None)
        if match is None:
            return None
        stress = "primary" if ipa[stress_pos] == "ˈ" else "secondary"
    else:
        # Some transliteration backends (notably Epitran) do not mark stress.
        # Keep a weak fallback, and expose that uncertainty to the caller.
        match = matches[-1]
        stress = "unknown"

    group = match.group()
    vowel = group.rstrip("ːˑ")
    if vowel in IPA_DIPHTHONGS:
        length = "diphthong"
    else:
        length = "long" if group.endswith(("ː", "ˑ")) else "short"
    coda = re.sub(r"[ˈˌ]", "", ipa[match.end() :]) or "∅"
    return {
        "word": word,
        "vowel": vowel,
        "length": length,
        "coda": coda,
        "stress": stress,
        "ipa": raw,
        "source": "ipa",
    }


def compare(a: dict, b: dict) -> str | None:
    if a["vowel"] != b["vowel"]:
        return None
    if a.get("source") != b.get("source"):
        return "uncertain"
    lengths = (a["length"], b["length"])
    if "unknown" in lengths:
        return "uncertain"
    if lengths[0] != lengths[1]:
        if "diphthong" in lengths:
            return "uncertain"
        return "quantity"
    if a["coda"] == b["coda"]:
        # Same spelling tail can be word-building, not rhyme. Keep the echo
        # label instead of promoting a shared stem or suffix to "exact".
        kind = echo(a["word"], b["word"])
        if kind:
            return kind
        return "exact"
    return "near"


PREFIXES = (
    "zurück",
    "heraus",
    "herein",
    "hinaus",
    "unter",
    "über",
    "durch",
    "nach",
    "raus",
    "rein",
    "ab",
    "an",
    "auf",
    "aus",
    "be",
    "ein",
    "ent",
    "er",
    "ge",
    "her",
    "hin",
    "mit",
    "um",
    "un",
    "ver",
    "vor",
    "weg",
    "zer",
    "zu",
)
ENDINGS = (
    "ieren",
    "ierung",
    "ungen",
    "ung",
    "heiten",
    "heit",
    "keiten",
    "keit",
    "schaft",
    "tionen",
    "tion",
    "lich",
    "isch",
)


ECHO_PAIR_LIMIT = 2000


def _prepare_echo(word: str) -> tuple[str, set[str]]:
    normalized = word.lower().replace(" ", "")
    stems = {normalized} | {
        normalized[len(p) :]
        for p in PREFIXES
        if normalized.startswith(p) and len(normalized) > len(p) + 3
    }
    return normalized, stems


def _echo_pair(first: tuple[str, set[str]], second: tuple[str, set[str]]) -> str | None:
    x, stems_x = first
    y, stems_y = second
    if x == y:
        return None
    if any(len(s) >= 4 for s in stems_x & stems_y):
        return "stem"
    shared = 0
    while shared < min(len(x), len(y)) and x[-1 - shared] == y[-1 - shared]:
        shared += 1
    if any(x.endswith(e) and y.endswith(e) for e in ENDINGS):
        return "suffix"
    return "element" if shared >= 6 else None


def echo(a: str, b: str) -> str | None:
    """Spelling hint that word-building, not the line, produces a match.

    "stem": same remainder after one prefix. "element": shared last part of a
    compound (6+ letters). "suffix": shared productive ending. A hint only;
    the ear (and the gold labels) decide.
    """
    return _echo_pair(_prepare_echo(a), _prepare_echo(b))


def echo_hits(
    words: list[str], limit: int = ECHO_PAIR_LIMIT
) -> tuple[list[tuple[str, str, str]], int, int]:
    """Bounded echo scan: (hits, examined_pairs, total_pairs).

    Pairwise work is capped per group (stems precomputed once per word);
    a caller whose examined < total must say the scan was truncated.
    """
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
        raise ValueError("echo pair limit must be a non-negative integer")
    prepared = [_prepare_echo(word) for word in words]
    total = len(words) * (len(words) - 1) // 2
    hits: list[tuple[str, str, str]] = []
    examined = 0
    for index, first in enumerate(words):
        if examined >= limit:
            break
        for second_index in range(index + 1, len(words)):
            if examined >= limit:
                break
            examined += 1
            kind = _echo_pair(prepared[index], prepared[second_index])
            if kind:
                hits.append((kind, first, words[second_index]))
    return hits, examined, total


def collect(text: str, internal: bool, use_backend) -> list[dict]:
    findings = []
    signature = ipa_signature if use_backend else orthographic
    for number, line in content_lines(text):
        candidates = words_in(line) if internal else [last_word(line)]
        for word in candidates:
            if not word:
                continue
            info = signature(word, use_backend) if use_backend else signature(word)
            if info:
                info["line"] = number
                info["text"] = line
                findings.append(info)
    return findings


def groups(findings: list[dict]) -> list[tuple[str, list[dict]]]:
    """Group by vowel, quantity *and* stress level.

    A secondary-stress match never lands in the primary group: the skill's
    rap minimum treats it as the weaker claim and requires naming it.
    """
    grouped: dict[tuple[str, str, str], list[dict]] = defaultdict(list)
    for finding in findings:
        grouped[(finding["vowel"], finding["length"], finding["stress"])].append(finding)
    return sorted(
        (
            (f"{vowel} ({length}, {stress})", items)
            for (vowel, length, stress), items in grouped.items()
            if len(items) > 1
        ),
        key=lambda item: (-len(item[1]), item[0]),
    )


def _pair_total(items: list[dict]) -> int:
    words = {item["word"].lower() for item in items}
    return len(words) * (len(words) - 1) // 2


def relations(items: list[dict], limit: int = 20) -> list[dict]:
    """Pairwise compare() verdicts between distinct words, capped for output."""
    first_by_word: dict[str, dict] = {}
    for item in items:
        first_by_word.setdefault(item["word"].lower(), item)
    words = list(first_by_word.values())
    out = []
    for index, first in enumerate(words):
        for second in words[index + 1 :]:
            verdict = compare(first, second)
            if verdict is None:
                continue
            out.append({"a": first["word"], "b": second["word"], "relation": verdict})
            if len(out) >= limit:
                return out
    return out


def has_marked_stress(findings: list[dict], use_backend) -> bool:
    """True only when IPA output exists and every candidate has marked stress."""
    return bool(use_backend and findings) and all(item["stress"] != "unknown" for item in findings)


def report(text: str, label: str, internal: bool, use_backend, as_json: bool) -> int:
    findings = collect(text, internal, use_backend)
    rhyme_groups = groups(findings)
    if as_json:
        print(
            json.dumps(
                {
                    "path": label,
                    "internal": internal,
                    "source": "ipa" if use_backend else "orthographic",
                    "stress_marked": has_marked_stress(findings, use_backend),
                    "groups": [
                        {
                            "vowel": key,
                            "stress": items[0]["stress"],
                            "words": [
                                {
                                    "word": item["word"],
                                    "line": item["line"],
                                    "coda": item["coda"],
                                    "length": item["length"],
                                    "stress": item["stress"],
                                    "ipa": item["ipa"],
                                }
                                for item in items
                            ],
                            "relations": relations(items),
                            "relations_total": _pair_total(items),
                            "relations_truncated": len(relations(items)) < _pair_total(items),
                        }
                        for key, items in rhyme_groups
                    ],
                },
                ensure_ascii=False,
            )
        )
        return 0

    print(f"{label}: {len(findings)} candidate word(s)")
    if use_backend:
        print("  IPA candidates anchored at the last marked stress; the ear decides.")
        if any(item["stress"] == "unknown" for item in findings):
            print("  warn  stress is unmarked for at least one word; fallback is low-confidence")
    else:
        print("  orthographic candidates only; word stress and actual pronunciation are unknown")
    for key, items in rhyme_groups:
        rendered = ", ".join(
            f"{item['word']}({item['line']},{item['coda']},{item['stress']})" for item in items
        )
        print(f"  {key}: {rendered}")
        codas = {item["coda"] for item in items}
        if len(codas) > 1:
            print("    different codas: compare as near-rhyme candidates")
        for relation in relations(items):
            print(f"    pair {relation['a']}/{relation['b']}: {relation['relation']}")
        total_pairs = _pair_total(items)
        if total_pairs > 20:
            print(f"    relations truncated: showing first 20 of {total_pairs} pairs")
        words = list(dict.fromkeys(item["word"] for item in items))
        hits, examined, echo_total = echo_hits(words)
        for kind, first, second in hits:
            print(
                f"    {kind} echo: {first} / {second} - "
                "possible word-building echo; the ear decides"
            )
        if examined < echo_total:
            print(f"    echo scan truncated: first {examined} of {echo_total} pairs")
        if items and items[0]["stress"] == "secondary":
            print("    secondary stress only: weaker match; do not sell as the required multi")
    if not rhyme_groups:
        print("  no repeated vowel group found")
    print("  candidate finder, not a rhyme verdict.")
    return 0


def backend(name: str):
    if name in ("", "none"):
        return None
    try:
        if name == "phonemizer":
            from phonemizer import phonemize
            from phonemizer.backend.espeak.wrapper import EspeakWrapper
            from phonemizer.separator import Separator

            portable = Path(__file__).resolve().parent.parent / "tools" / "espeak" / "eSpeak NG"
            if (portable / "libespeak-ng.dll").is_file():
                EspeakWrapper.set_library(str(portable / "libespeak-ng.dll"))
                EspeakWrapper.set_data_path(str(portable / "espeak-ng-data"))
            return lambda word: phonemize(
                word,
                language="de",
                backend="espeak",
                separator=Separator(phone="", syllable="", word=""),
                strip=True,
                with_stress=True,
            )
        if name == "epitran":
            import epitran

            try:
                return epitran.Epitran("deu-Latn").transliterate
            except UnicodeDecodeError as exc:
                raise SystemExit(
                    "epitran could not read its German data under the current Windows code page; "
                    "set PYTHONUTF8=1 and retry (or use --g2p phonemizer)"
                ) from exc
    except ImportError as exc:
        raise SystemExit(f"--g2p {name} is not installed: {exc}") from exc
    raise SystemExit(f"unknown --g2p backend {name!r}; use phonemizer or epitran")


def self_test() -> int:
    def check_pair(a: str, b: str, expected: str | None) -> None:
        result = compare(orthographic(a), orthographic(b))
        assert result == expected, (a, b, result, expected)

    check_pair("Haus", "Maus", "exact")
    check_pair("Herz", "Schmerz", "exact")
    # Inflected forms must not collapse to the bare stem as "exact".
    check_pair("Hund", "Stunde", "near")
    check_pair("Kind", "Kinder", "near")
    check_pair("Haus", "hausen", "near")
    check_pair("Held", "Helden", "near")
    assert words_in("Ich sag's") == ["Ich", "sag's"]
    assert last_word("geht’s") == "geht’s"
    assert last_word("Café") == "Café"
    assert last_word("STRAẞE") == "STRAẞE"
    check_pair("Berechnung", "Verrechnung", "stem")
    check_pair("argumentieren", "dokumentieren", "suffix")
    check_pair("Minusstunden", "Überstunden", "element")
    check_pair("Tag", "Schlag", "uncertain")
    check_pair("Stadt", "Staat", "quantity")
    check_pair("Hase", "Hasse", "quantity")
    check_pair("Miete", "Liebe", "near")
    check_pair("Haus", "Laub", "near")
    check_pair("Tag", "Takt", "uncertain")
    check_pair("Licht", "Stift", "near")
    check_pair("lieben", "bleiben", None)
    assert echo("Berechnung", "Verrechnung") == "stem"
    assert echo("argumentieren", "dokumentieren") == "suffix"
    assert echo("Minusstunden", "Überstunden") == "element"
    assert echo("verschwunden", "gefunden") is None
    assert echo("Herz", "Schmerz") is None
    assert orthographic("Feuer")["vowel"] == "oi"
    assert orthographic("Sicherungen")["vowel"] == "u"
    assert orthographic("Sicherungen")["length"] == "short"
    assert orthographic("Familie") is not None

    ipa = {
        "Haus": "haʊs",
        "Maus": "maʊs",
        "Stadt": "ʃtat",
        "Staat": "ʃtaːt",
        "Miete": "ˈmiːtə",
        "Liebe": "ˈliːbə",
        "gesehen": "ɡəˈzeːən",
        "gehen": "ˈɡeːən",
        "klingeln": "ˈklɪŋələn",
        "singen": "ˈzɪŋən",
        "unmarkiert": "ʊnmaʁkiːɐ̯t",
        "Straßenbahnschaffner": "ˈʃtʁaːsənˌbaːnʃafnɐ",
        "Nebenbahnhof": "ˈneːbənˌbaːnhoːf",
    }
    fake = lambda word: ipa[word]  # noqa: E731
    assert ipa_signature("Haus", fake)["length"] == "diphthong"
    assert compare(ipa_signature("Haus", fake), ipa_signature("Maus", fake)) == "exact"
    assert compare(ipa_signature("Stadt", fake), ipa_signature("Staat", fake)) == "quantity"
    assert compare(ipa_signature("Miete", fake), ipa_signature("Liebe", fake)) == "near"
    assert ipa_signature("gesehen", fake)["stress"] == "primary"
    gesehen = ipa_signature("gesehen", fake)
    gehen = ipa_signature("gehen", fake)
    assert gesehen["vowel"] == "e" and gesehen["coda"] == "ən", gesehen
    assert gehen["vowel"] == "e" and gehen["coda"] == "ən", gehen
    assert compare(gesehen, gehen) == "exact"
    assert compare(ipa_signature("klingeln", fake), ipa_signature("singen", fake)) == "near"
    assert ipa_signature("unmarkiert", fake)["stress"] == "unknown"
    compound = ipa_signature("Straßenbahnschaffner", fake)
    assert compound["stress"] == "secondary"
    assert compound["vowel"] == "a"
    assert has_marked_stress([ipa_signature("Miete", fake)], fake)
    assert not has_marked_stress([ipa_signature("unmarkiert", fake)], fake)
    assert not has_marked_stress([], fake)
    # Groups separate stress levels; relations carry the compare() verdict.
    mixed = [
        ipa_signature("Miete", fake),
        ipa_signature("Liebe", fake),
        ipa_signature("Straßenbahnschaffner", fake),
        ipa_signature("Nebenbahnhof", fake),
    ]
    for item in mixed:
        item["line"] = 1
    grouped = groups(mixed)
    stress_labels = [key for key, _ in grouped]
    assert any("primary" in key for key in stress_labels), stress_labels
    assert any("secondary" in key for key in stress_labels), stress_labels
    rel = relations([ipa_signature("Haus", fake), ipa_signature("Maus", fake)])
    assert rel == [{"a": "Haus", "b": "Maus", "relation": "exact"}], rel
    # Echo scan is bounded: examined pairs stop at the limit and say so.
    hits, examined, total = echo_hits(["Berechnung", "Verrechnung", "Haus", "Maus"])
    assert ("stem", "Berechnung", "Verrechnung") in hits, hits
    assert examined == total == 6, (examined, total)
    capped_hits, capped_examined, capped_total = echo_hits([f"wort{i}" for i in range(10)], limit=5)
    assert capped_examined == 5 and capped_total == 45, (capped_examined, capped_total)
    assert len(capped_hits) <= 5
    try:
        echo_hits(["Haus", "Maus"], limit=-1)
    except ValueError as exc:
        assert "limit" in str(exc), exc
    else:
        raise AssertionError("negative echo limit was accepted")
    try:
        echo_hits(["Haus", "Maus"], limit="5")  # type: ignore[arg-type]
    except ValueError as exc:
        assert "limit" in str(exc), exc
    else:
        raise AssertionError("string echo limit was accepted")
    # Epitran's panphon data load can fail under a Windows cp1252 code page;
    # the backend must name the UTF-8-mode workaround instead of a raw traceback.
    original_epitran = sys.modules.get("epitran")

    class BrokenEpitran:
        def __init__(self, *args, **kwargs):
            raise UnicodeDecodeError("charmap", b"\x90", 0, 1, "invalid byte")

    sys.modules["epitran"] = type("BrokenEpitranModule", (), {"Epitran": BrokenEpitran})
    try:
        try:
            backend("epitran")
        except SystemExit as exc:
            assert "PYTHONUTF8=1" in str(exc), str(exc)
        else:
            raise AssertionError("broken epitran did not explain the UTF-8 workaround")
    finally:
        if original_epitran is None:
            sys.modules.pop("epitran", None)
        else:
            sys.modules["epitran"] = original_epitran
    # Unknown options are rejected instead of silently accepted as no-ops.
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "song.txt"
        path.write_text("Ich zähl die Stunden bis der Morgen kommt\n", encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--rap", str(path)])
        assert code == 2, err.getvalue()
        assert "unknown option '--rap'" in err.getvalue(), err.getvalue()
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
    if any(arg in ("--help", "-h") for arg in argv):
        print(__doc__.strip())
        return 0
    if "--self-test" in argv:
        return self_test()
    internal = "--internal" in argv
    as_json = "--json" in argv
    g2p = ""
    paths: list[str] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("--internal", "--json"):
            i += 1
            continue
        if arg == "--g2p":
            if i + 1 >= len(argv):
                print("--g2p needs a backend", file=sys.stderr)
                return 2
            g2p = argv[i + 1]
            i += 2
            continue
        if arg == "--index":
            if i + 1 >= len(argv):
                print("--index needs a folder", file=sys.stderr)
                return 2
            paths.append(argv[i + 1])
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
    use_backend = backend(g2p)
    exit_code = 0
    try:
        for raw in paths:
            path = Path(raw)
            if path.is_dir():
                files = []
                too_large = False
                visited = 0
                for dirpath, dirnames, filenames in os.walk(path, followlinks=False):
                    # Cap total entries walked (every suffix), not just the
                    # matching files: a tree of millions of other files must
                    # not be traversed in full before the cap can trigger.
                    visited += len(dirnames)
                    if visited > 10000:
                        too_large = True
                        break
                    for name in filenames:
                        visited += 1
                        if visited > 10000:
                            too_large = True
                            break
                        candidate = Path(dirpath) / name
                        if (
                            candidate.suffix.lower() in (".txt", ".md")
                            and not candidate.is_symlink()
                        ):
                            files.append(candidate)
                    if too_large:
                        break
                if too_large:
                    print(f"{path}: index too large (>10000 entries); skipped", file=sys.stderr)
                    exit_code = 1
                    continue
                files.sort()
            else:
                files = [path]
            for file in files:
                content, note = read_text(file)
                if content is None:
                    print(f"{file}: ERROR {note}", file=sys.stderr)
                    exit_code = 1
                    continue
                report(content, str(file), internal, use_backend, as_json)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"g2p failed: {exc}; see tools/g2p/README.md", file=sys.stderr)
        return 1
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
