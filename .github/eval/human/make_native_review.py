#!/usr/bin/env python3
"""Generate the hosted native-review page (docs/native-review.html).

Usage:
  python make_native_review.py            # write docs/native-review.html
  python make_native_review.py --check    # exit 1 if the docs copy is stale
  python make_native_review.py --self-test

The template (.github/eval/human/native-review.html) carries one placeholder.
This script fills it with the eight review items built from the fixture and
example files, so the hosted page stays in sync with the texts and questions
in NATIVE-REVIEW.md. The page keeps answers in the browser only; reviewers
download/copy their answers and send them back.

Maintainer tooling only; stdlib only; Python 3.12+.
"""

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TEMPLATE = HERE / "native-review.html"
OUTPUT = ROOT / "docs" / "native-review.html"
RAP_EXAMPLES = ROOT / ".github" / "eval" / "fixtures" / "rap-examples.md"
TECHNIQUE = ROOT / ".github" / "eval" / "fixtures" / "rap-technique-examples.md"
KALIBER = ROOT / "examples" / "example-de.txt"
ZEUGENZEILE = ROOT / "examples" / "example-de-rap-16.txt"
ITEMS_PLACEHOLDER = "__EMBEDDED_NATIVE_REVIEW_ITEMS__"


def rap_block(text: str, number: int) -> str:
    match = re.search(rf"## {number}\..*?```text\n(.*?)\n```", text, re.S)
    if not match:
        raise ValueError(f"no rap-example text block for section {number}")
    return match.group(1)


def technique_section(text: str, number: int) -> str:
    match = re.search(rf"^## {number}\..*?(?=^## \d+\.|\Z)", text, re.S | re.M)
    if not match:
        raise ValueError(f"no technique section {number}")
    return match.group(0).strip()


def build_items() -> list[dict]:
    rap = RAP_EXAMPLES.read_text(encoding="utf-8")
    tech = TECHNIQUE.read_text(encoding="utf-8")
    kaliber = KALIBER.read_text(encoding="utf-8").strip()
    zeugenzeile = ZEUGENZEILE.read_text(encoding="utf-8").strip()
    tech_12 = technique_section(tech, 1) + "\n\n" + technique_section(tech, 2)
    tech_6 = technique_section(tech, 6)
    return [
        {
            "id": "laufzettel",
            "title": "Laufzettel",
            "subtitle": "Battle / Punchline · 8 Bars · 90 BPM",
            "text": rap_block(rap, 1),
            "questions": [
                "Ist „Du kommst mit deinem Lebenslauf, als wär er ein Beleg“ ein Satz, "
                "den ein Rapper so sagen würde – oder klingt er geschrieben?",
                "Landet „wenn der Beat kurz aussetzt, weißt du nicht, wer du bist“ beim "
                "ersten Hören – oder braucht es die Erklärung?",
                "Ist „Angst, die sich verkleidet und im Türrahmen steht“ ein lebendiges "
                "Bild oder eine vertraute Personifikation?",
            ],
            "annotations": [
                "„Beleg / längst“, „passiert / bist“, „wegsieht / steht“ und "
                "„Stichwort / wer du bist“ sind als keine sauberen Reime (höchstens "
                "Assonanz) gekennzeichnet. Stimmt das?",
            ],
        },
        {
            "id": "rueckgabe",
            "title": "Rückgabe",
            "subtitle": "Storytelling · 8 Bars · 90 BPM",
            "text": rap_block(rap, 2),
            "questions": [
                "Ist die körperliche Abfolge (Klingelschild, Schlüssel, Schritte oben, "
                "Brief, Treppe) ohne Erklärung nachvollziehbar?",
                "Ist „Sie öffnet erst, als ich die Haustür hinter mir hab“ natürliches "
                "gesprochenes Deutsch – und trägt der Satz die Entscheidung?",
            ],
            "annotations": [
                "„April / Müll“ und „warm / Flur“ = keine Reime; „Brief / schrieb“ = "
                "unreiner Reim / Assonanz; „hinab / hab“ = klarer Endreim. Stimmt das?",
            ],
        },
        {
            "id": "nicht-rangehen",
            "title": "Nicht rangehen",
            "subtitle": "Trap / melodisch · 8 Bars · 140 BPM half-time",
            "text": rap_block(rap, 3),
            "questions": [
                "Baut die Wiederholung Druck auf – oder wirkt sie auf der Seite (ohne "
                "Beat) wie Füllsel?",
                "Würde diese Sprecherfigur 2026 „mir wird davon flau“ sagen – oder "
                "klingt es veraltet?",
                "Ist der ungeöffnete Bankbrief ein zweiter Druckpunkt oder ein "
                "unverbundenes Requisit?",
            ],
            "annotations": [
                "„Display / flau“ und „Bank / Rand“ sind als keine sauberen Reime "
                "gekennzeichnet. Stimmt das?",
            ],
        },
        {
            "id": "spaetschicht",
            "title": "Spätschicht",
            "subtitle": "Street / Gesellschaftsporträt · 8 Bars · 90 BPM",
            "text": rap_block(rap, 4),
            "questions": [
                "Liest sich die Kamerafahrt (Kiosk → Bus → Kiosk) als eine Szene?",
                "Ist „Über dem Kiosk brennt noch Licht, die Straße bleibt still“ ein "
                "echter Schluss – oder zu leise/weich?",
                "Stimmt die Einordnung „aus / auf“ = Assonanz, kein Endreim?",
            ],
            "annotations": [
                "Die ersten sechs Zeilenenden (Mal / Dienstkleidung / Kurve / "
                "weiterschläft / „ab sofort“ / groß) bilden kein Reimschema. Stimmt das?",
            ],
        },
        {
            "id": "technik-1-2",
            "title": "Technik §1 + §2",
            "subtitle": "Binnenreim & mehrsilbiger Reim · 90 BPM",
            "text": tech_12,
            "questions": [
                "Ist „Spalte / halte“ ein verteidigbarer zweisilbiger Binnenreim auf /altə/?",
                "Sind „Offene Posten / doppelte Kosten“ ein sauberer zweisilbiger "
                "Binnenreim auf [ɔstn̩] (beide kurzes offenes /ɔ/)?",
                "Ist „kalkuliert / notiert / halbiert“ eine einsilbige Endreimkette auf "
                "/iːɐ̯t/ (kein Multi)? Und §2: „kalkuliert / notiert“ einsilbiger Reim, "
                "kein dreisilbiger Multi?",
                "Decken sich die Betonungsskizzen (SPAL-te, HAL-te, SAU-ber, "
                "kal-ku-LIERT, no-TIERT) mit deiner natürlichen Betonung?",
            ],
            "annotations": [
                "Prüfe die vier Aussagen oben direkt am Text und an der Aussprache.",
            ],
        },
        {
            "id": "technik-6",
            "title": "Technik §6",
            "subtitle": "Technischer Boom-Bap · 8 Bars · 90 BPM",
            "text": tech_6,
            "questions": [
                "Passen die ersten vier Zeilen bei 90 BPM jeweils in einen Takt, ohne "
                "gehetzt zu klingen?",
                "Ist „für mich ist’s halber Lohn“ für diese Sprecherfigur glaubwürdige "
                "gesprochene Verdichtung?",
                "Stimmen die Annotationen: Kunden / Stunden = zweisilbiger Binnenreim "
                "/ʊndən/; Bericht / Gesicht = einsilbiger Endreim /ɪçt/; "
                "rausgerechnet / angerechnet = nur morphologischer Parallelismus, kein "
                "Reim (Akzent RAUS- / AN-); Lohn / falsch = kein Reim; Betonung KUN-den, "
                "STUN-den, RAUS/AN, beRICHT, GeSICHT?",
                "Ist „Der Druck war falsch“ als Auflösung zu bequem – oder eine "
                "funktionierende Ausrede?",
            ],
            "annotations": [
                "Prüfe die Rhyme- und Betonungsangaben oben direkt am gehörten Text.",
            ],
        },
        {
            "id": "kaliber",
            "title": "Kaliber",
            "subtitle": "Vollständiger Song · 90 BPM · gesprochener Hook",
            "text": kaliber,
            "note": "Hinweis: Der Eigentümer hat Kaliber früher seitenweise bearbeitet. "
            "Bist du unabhängig davon? Bitte in der Unabhängigkeits-Notiz vermerken.",
            "questions": [
                "Wer spricht, was verändert sich – und endet der Text auf einem "
                "vorbereiteten Bild oder auf einer Überraschungs-Requisite?",
                "Welche Zeilen würdest du zuerst streichen – und warum?",
                "Landet der gesprochene Hook – und zahlt die geänderte letzte Zeile ein?",
            ],
            "annotations": [
                "Keine Reim-Annotation im Text; prüfe stattdessen, ob der Hook und die "
                "Schlusszeile tragen.",
            ],
        },
        {
            "id": "zeugenzeile",
            "title": "Zeugenzeile",
            "subtitle": "16-Bar-Fixture · 90 BPM",
            "text": zeugenzeile,
            "note": "Diese Zeile prüft Sprache und Endreim-Design, nicht das Renderverhalten.",
            "questions": [
                "Wer spricht, worum geht es, was verändert sich?",
                "Welche Zeilenenden hörst du als Reim, Near-Rhyme oder keinen Reim? "
                "Hilft die ungereimte Strecke oder wirkt sie gebrochen?",
                "Welche Zeilen würdest du zuerst streichen – und warum?",
            ],
            "annotations": [
                "Keine formale Reim-Annotation; beschreibe oben, welche Endungen du hörst.",
            ],
        },
    ]


def embedded_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def render(template: str, items: list[dict]) -> str:
    if template.count(ITEMS_PLACEHOLDER) != 1:
        raise ValueError(f"template must contain exactly one {ITEMS_PLACEHOLDER}")
    payload = embedded_json(items)
    if "__EMBEDDED_" in payload:
        raise ValueError("items contain the placeholder prefix; refusing to embed")
    return template.replace(ITEMS_PLACEHOLDER, payload)


def generate() -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    return render(template, build_items())


def extract_items(page: str) -> list[dict]:
    marker = 'id="native-review-data">'
    start = page.index(marker) + len(marker)
    end = page.index("</script>", start)
    data = json.loads(page[start:end])
    if not isinstance(data, list):
        raise ValueError("embedded review data is not a list")
    return data


def self_test() -> int:
    items = build_items()
    assert len(items) == 8, len(items)
    assert [item["id"] for item in items] == [
        "laufzettel",
        "rueckgabe",
        "nicht-rangehen",
        "spaetschicht",
        "technik-1-2",
        "technik-6",
        "kaliber",
        "zeugenzeile",
    ]
    by_id = {item["id"]: item for item in items}
    assert "als wär er ein Beleg" in by_id["laufzettel"]["text"]
    assert "Du kannst den Auftritt auswendig — nur dich selbst nicht" in by_id["laufzettel"]["text"]
    spätschicht_text = by_id["spaetschicht"]["text"]
    assert "Über dem Kiosk brennt noch Licht, die Straße bleibt still" in spätschicht_text
    assert "Die Stadt macht Überstunden" not in by_id["spaetschicht"]["text"]
    assert "’nen Tresen, eine Uhr" in by_id["kaliber"]["text"]
    assert "ich bind nicht mal die Schuhe" in by_id["kaliber"]["text"]
    assert "dreh mich nicht um" in by_id["zeugenzeile"]["text"]
    for item in items:
        assert item["text"].strip(), item["id"]
        assert item["questions"], item["id"]
        assert item["annotations"], item["id"]

    # Rendering: one placeholder, embedded JSON parses back, '<' escaped.
    template = (
        f'<script type="application/json" id="native-review-data">{ITEMS_PLACEHOLDER}</script>'
    )
    hostile = [{"id": "x", "text": "</script><script>alert(1)</script>"}]
    rendered = render(template, hostile)
    assert rendered.count("</script>") == 1
    assert "\\u003c/script>" in rendered
    assert extract_items(rendered) == hostile

    template_text = TEMPLATE.read_text(encoding="utf-8")
    assert template_text.count(ITEMS_PLACEHOLDER) == 1
    for marker in ('id="export-json"', "taktwerk-native-review-v2", "version: 2"):
        assert marker in template_text, marker

    page = generate()
    assert ITEMS_PLACEHOLDER not in page
    embedded = extract_items(page)
    assert embedded == items
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit 1 if docs/native-review.html is stale",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    generated = generate()
    if args.check:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.is_file() else ""
        if current == generated:
            print(f"{OUTPUT.relative_to(ROOT)} is up to date")
            return 0
        diff = list(
            difflib.unified_diff(
                current.splitlines(),
                generated.splitlines(),
                fromfile="docs/native-review.html (committed)",
                tofile="docs/native-review.html (regenerated)",
                lineterm="\n",
            )
        )
        print("\n".join(diff[:40]), file=sys.stderr)
        print(
            "docs/native-review.html is stale; run .github/eval/human/make_native_review.py",
            file=sys.stderr,
        )
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(generated, encoding="utf-8", newline="\n")
    print(f"wrote {OUTPUT.relative_to(ROOT)} ({len(generated.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
