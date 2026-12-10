#!/usr/bin/env python3
"""Find candidate rhymes in a lyric, for the ear to judge.

Usage:
  python rhyme_lab.py song.txt
  python rhyme_lab.py --internal song.txt
  python rhyme_lab.py --index study/
  python rhyme_lab.py --json song.txt
  python rhyme_lab.py --self-test

This is an orthographic lab, not a rhyme engine. It groups line endings by
vowel and quantity, marks exact and near candidates, and prints the coda that
differs. It cannot hear stress, and spelling is not sound: `Miete`, `Liebe`,
`Hase` and `Hasse` are not the same rhyme. Treat every line as a question for
the ear, never as a verdict.

Optional: --g2p gruut|phonemizer|epitran uses IPA when that package is
installed. `gruut` + `gruut-lang-de` is the Windows-friendly default (pure
Python, no eSpeak binary); `phonemizer` needs eSpeak NG. Stdlib only for the
core; Python 3.12+.
"""

import json
import re
import sys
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


def words_in(line: str) -> list[str]:
    return re.findall(r"[A-Za-zÄÖÜäöüß]+", line)


def last_word(line: str) -> str:
    words = words_in(line)
    return words[-1] if words else ""


def orthographic(word: str) -> dict | None:
    w = word.lower()
    suffix = ""
    for candidate in SUFFIXES:
        if w.endswith(candidate) and len(w) > len(candidate) + 1:
            w = w[: -len(candidate)]
            suffix = candidate
            break
    matches = list(re.finditer(r"[aeiouäöü]+", w))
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
    return {"word": word, "vowel": vowel, "length": length, "coda": after or "∅"}


def ipa_signature(word: str, backend) -> dict | None:
    ipa = re.sub(r"ə$", "", backend(word).strip()).strip()
    matches = list(re.finditer(r"[aeiouyøœɛɔɪʊʌəɐɚɜɑɒæɨʉɯɤoʏ]+[ːˑ]?", ipa))
    if not matches:
        return None
    match = matches[-1]
    group = match.group()
    length = "long" if group.endswith(("ː", "ˑ")) else "short"
    vowel = group.rstrip("ːˑ")
    coda = ipa[match.end() :] or "∅"
    return {"word": word, "vowel": vowel, "length": length, "coda": coda}


def compare(a: dict, b: dict) -> str | None:
    if a["vowel"] != b["vowel"]:
        return None
    if a["length"] != b["length"] and "unknown" not in (a["length"], b["length"]):
        return "quantity"
    if a["coda"] == b["coda"]:
        return "exact" if a["length"] == b["length"] else "near"
    return "near"


def collect(text: str, internal: bool, backend) -> list[dict]:
    findings = []
    signature = ipa_signature if backend else orthographic
    for number, line in content_lines(text):
        candidates = words_in(line) if internal else [last_word(line)]
        for word in candidates:
            if not word:
                continue
            info = signature(word, backend) if backend else signature(word)
            if info:
                info["line"] = number
                info["text"] = line
                findings.append(info)
    return findings


def groups(findings: list[dict]) -> list[tuple[str, list[dict]]]:
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for finding in findings:
        grouped[(finding["vowel"], finding["length"])].append(finding)
    return sorted(
        (
            (f"{vowel} ({length})", items)
            for (vowel, length), items in grouped.items()
            if len(items) > 1
        ),
        key=lambda item: (-len(item[1]), item[0]),
    )


def report(text: str, label: str, internal: bool, backend, as_json: bool) -> int:
    findings = collect(text, internal, backend)
    if as_json:
        print(
            json.dumps(
                {
                    "path": label,
                    "internal": internal,
                    "groups": [
                        {
                            "vowel": key,
                            "words": [
                                {"word": f["word"], "line": f["line"], "coda": f["coda"]}
                                for f in items
                            ],
                        }
                        for key, items in groups(findings)
                    ],
                },
                ensure_ascii=False,
            )
        )
        return 0
    print(f"{label}: {len(findings)} candidate word(s)")
    kind = "IPA" if backend else "orthographic"
    print(f"  {kind} candidates; the ear decides. Not a rhyme verdict.")
    for key, items in groups(findings):
        rendered = ", ".join(f"{f['word']}({f['line']},{f['coda']})" for f in items)
        print(f"  {key}: {rendered}")
        codas = {f["coda"] for f in items}
        if len(codas) > 1:
            print("    different codas: near rhymes, not perfect ones")
    if not groups(findings):
        print("  no repeated vowel group found")
    return 0


def backend(name: str):
    if name in ("", "none"):
        return None
    try:
        if name == "gruut":
            from gruut import sentences

            def gruut_backend(word: str) -> str:
                parts = []
                for sentence in sentences(word, lang="de-de"):
                    for item in sentence:
                        if item.phonemes:
                            parts.extend(item.phonemes)
                return " ".join(parts)

            return gruut_backend
        if name == "phonemizer":
            from phonemizer import phonemize
            from phonemizer.backend.espeak.wrapper import EspeakWrapper

            portable = Path(__file__).resolve().parent.parent / "tools" / "espeak" / "eSpeak NG"
            if (portable / "libespeak-ng.dll").is_file():
                EspeakWrapper.set_library(str(portable / "libespeak-ng.dll"))
                EspeakWrapper.set_data_path(str(portable / "espeak-ng-data"))
            return lambda word: phonemize(word, language="de", backend="espeak")
        if name == "epitran":
            import epitran

            return epitran.Epitran("deu-Latn").transliterate
    except ImportError as exc:
        raise SystemExit(f"--g2p {name} is not installed: {exc}") from exc
    raise SystemExit(f"unknown --g2p backend {name!r}; use gruut, phonemizer or epitran")


def self_test() -> int:
    def check_pair(a: str, b: str, expected: str | None) -> None:
        result = compare(orthographic(a), orthographic(b))
        assert result == expected, (a, b, result, expected)

    check_pair("Haus", "Maus", "exact")
    check_pair("Herz", "Schmerz", "exact")
    check_pair("Tag", "Schlag", "exact")
    check_pair("Stadt", "Staat", "quantity")
    check_pair("Hase", "Hasse", "quantity")
    check_pair("Miete", "Liebe", "near")
    check_pair("Haus", "Laub", "near")
    check_pair("Tag", "Takt", "near")
    check_pair("Licht", "Stift", "near")
    check_pair("lieben", "bleiben", None)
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
    }
    fake = lambda word: ipa[word]  # noqa: E731
    assert compare(ipa_signature("Haus", fake), ipa_signature("Maus", fake)) == "exact"
    assert compare(ipa_signature("Stadt", fake), ipa_signature("Staat", fake)) == "quantity"
    assert compare(ipa_signature("Miete", fake), ipa_signature("Liebe", fake)) == "near"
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
    internal = "--internal" in argv
    as_json = "--json" in argv
    g2p = ""
    paths: list[str] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--internal":
            i += 1
            continue
        if arg == "--json":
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
        paths.append(arg)
        i += 1
    if not paths:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    use_backend = backend(g2p)
    try:
        for raw in paths:
            path = Path(raw)
            if path.is_dir():
                files = sorted(p for p in path.rglob("*") if p.suffix.lower() in (".txt", ".md"))
                for file in files:
                    text, note = read_text(file)
                    if text is None:
                        print(f"{file}: ERROR {note}", file=sys.stderr)
                        continue
                    report(text, str(file), internal, use_backend, as_json)
                continue
            text, note = read_text(path)
            if text is None:
                print(f"{path}: ERROR {note}", file=sys.stderr)
                continue
            report(text, str(path), internal, use_backend, as_json)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"g2p failed: {exc}; see tools/g2p/README.md", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
