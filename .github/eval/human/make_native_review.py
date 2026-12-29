#!/usr/bin/env python3
"""Generate the hosted native-review pages (docs/native-review*.html).

Usage:
  python make_native_review.py            # write docs/native-review*.html
  python make_native_review.py --check    # exit 1 if any docs copy is stale
  python make_native_review.py --self-test

The template (.github/eval/human/native-review.html) carries the review items
and pack metadata placeholders. This script fills the full eight-item page and
seven short quick-pack pages A-G (short items, single long items, or pack G
combining the two remaining long texts, ca. 3-8 minutes) from the fixture and
example files, so the hosted pages stay in sync with the texts and questions
in NATIVE-REVIEW.md. The pages keep answers in the browser only; reviewers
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
PACK_PLACEHOLDER = "__EMBEDDED_NATIVE_REVIEW_PACK__"
PAGE_REVISION = "2026-12-29-r5"
MAIN_PACK = {
    "id": "",
    "revision": PAGE_REVISION,
    "title": "Taktwerk · Muttersprachliche Textprüfung",
    "lede": (
        "Acht kurze Deutschrap-Texte lesen, kurz einschätzen, fertig. "
        "Dauert ca. 15 Minuten. Alles bleibt in deinem Browser; am Ende Datei "
        "oder Text zurückschicken."
    ),
    "heading": "Die acht Texte",
}
QUICK_PACKS = (
    {
        "id": "a",
        "filename": "native-review-quick-a.html",
        "lede": (
            "Päckchen A: zwei kurze Texte (je 8 Bars), etwa 3 Minuten. Lies "
            "beide Texte, tippe pro Text vier kurze Einschätzungen (optional "
            "eine Notiz) und schick Datei oder Text zurück. Alles bleibt in "
            "deinem Browser."
        ),
        "heading": "Päckchen A: Laufzettel + Rückgabe",
        "ids": ("laufzettel", "rueckgabe"),
    },
    {
        "id": "b",
        "filename": "native-review-quick-b.html",
        "lede": (
            "Päckchen B: zwei kurze Texte (je 8 Bars), etwa 3 Minuten. Lies "
            "beide Texte, tippe pro Text vier kurze Einschätzungen (optional "
            "eine Notiz) und schick Datei oder Text zurück. Alles bleibt in "
            "deinem Browser."
        ),
        "heading": "Päckchen B: Nicht rangehen + Spätschicht",
        "ids": ("nicht-rangehen", "spaetschicht"),
    },
    {
        "id": "c",
        "filename": "native-review-quick-c.html",
        "lede": (
            "Päckchen C: Technik §1 + §2, ein kurzes Beispiel, etwa 3 Minuten. "
            "Lies den Text, tippe vier kurze Einschätzungen (optional eine "
            "Notiz) und schick Datei oder Text zurück. Alles bleibt in deinem "
            "Browser."
        ),
        "heading": "Päckchen C: Technik §1 + §2",
        "ids": ("technik-1-2",),
    },
    {
        "id": "d",
        "filename": "native-review-quick-d.html",
        "lede": (
            "Päckchen D: Kaliber, ein vollständiger Song, etwa 4–5 Minuten. "
            "Lies den Text, tippe vier kurze Einschätzungen (optional eine "
            "Notiz) und schick Datei oder Text zurück. Alles bleibt in deinem "
            "Browser."
        ),
        "heading": "Päckchen D: Kaliber",
        "ids": ("kaliber",),
    },
    {
        "id": "e",
        "filename": "native-review-quick-e.html",
        "lede": (
            "Päckchen E: Zeugenzeile, ein 16-Bar-Text, etwa 3–4 Minuten. Lies "
            "den Text, tippe vier kurze Einschätzungen (optional eine Notiz) "
            "und schick Datei oder Text zurück. Alles bleibt in deinem Browser."
        ),
        "heading": "Päckchen E: Zeugenzeile",
        "ids": ("zeugenzeile",),
    },
    {
        "id": "f",
        "filename": "native-review-quick-f.html",
        "lede": (
            "Päckchen F: Technik §6, ein kurzes Beispiel, etwa 3 Minuten. Lies "
            "den Text, tippe vier kurze Einschätzungen (optional eine Notiz) "
            "und schick Datei oder Text zurück. Alles bleibt in deinem Browser."
        ),
        "heading": "Päckchen F: Technik §6",
        "ids": ("technik-6",),
    },
    {
        "id": "g",
        "filename": "native-review-quick-g.html",
        "lede": (
            "Päckchen G: Kaliber + Zeugenzeile – die zwei Texte, für die uns noch "
            "eine unabhängige Rückmeldung fehlt. Lies beide in Ruhe (gern laut), "
            "tippe je Text vier kurze Einschätzungen und schick am Ende Text oder "
            "Datei zurück. Etwa 7–8 Minuten; alles bleibt in deinem Browser."
        ),
        "heading": "Päckchen G: Kaliber + Zeugenzeile",
        "ids": ("kaliber", "zeugenzeile"),
    },
)

TAG_TRANSLATIONS = {
    "[Verse 1]": "[Strophe 1]",
    "[Verse 2]": "[Strophe 2]",
    "[Hook: spoken, full beat]": "[Hook: gesprochen, voller Beat]",
    "[Hook: spoken, full beat, last line changed]": (
        "[Hook: gesprochen, voller Beat, letzte Zeile geändert]"
    ),
    "[End]": "[Ende]",
}


def rap_block(text: str, number: int) -> str:
    match = re.search(rf"## {number}\..*?```text\n(.*?)\n```", text, re.S)
    if not match:
        raise ValueError(f"no rap-example text block for section {number}")
    return match.group(1)


def review_text(raw: str) -> str:
    """Return the German review passage: no Suno metadata, German section tags."""
    lines: list[str] = []
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith(("TITLE:", "STYLE:", "EXCLUDE:")):
            continue
        if not stripped:
            if lines and lines[-1] != "":
                lines.append("")
            continue
        translated = TAG_TRANSLATIONS.get(stripped)
        if translated is None and stripped.startswith("[") and stripped.endswith("]"):
            raise ValueError(f"untranslated section tag in review text: {stripped}")
        lines.append(translated if translated is not None else line.rstrip())
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def technique_blocks(text: str, number: int) -> list[str]:
    match = re.search(rf"^## {number}\..*?(?=^## \d+\.|\Z)", text, re.S | re.M)
    if not match:
        raise ValueError(f"no technique section {number}")
    blocks = re.findall(r"```text\n(.*?)\n```", match.group(0), re.S)
    if not blocks:
        raise ValueError(f"no text block in technique section {number}")
    return [block.strip() for block in blocks]


def build_items() -> list[dict]:
    rap = RAP_EXAMPLES.read_text(encoding="utf-8")
    tech = TECHNIQUE.read_text(encoding="utf-8")
    kaliber = KALIBER.read_text(encoding="utf-8").strip()
    zeugenzeile = ZEUGENZEILE.read_text(encoding="utf-8").strip()
    tech_1 = "\n".join(technique_blocks(tech, 1))
    tech_2 = "\n".join(technique_blocks(tech, 2))
    tech_12 = (
        "§1 · Binnenreim ohne reimgetriebene Syntax\n\n"
        f"{tech_1}\n\n"
        "§2 · Ein einsilbiger Reim, der dem Satz dient\n\n"
        f"{tech_2}"
    )
    tech_6 = "\n".join(technique_blocks(tech, 6))
    return [
        {
            "id": "laufzettel",
            "title": "Laufzettel",
            "subtitle": "Battle / Punchline · 8 Bars · 90 BPM",
            "text": review_text(rap_block(rap, 1)),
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
                "„Stichwort / nicht“ sind keine sauberen Reime. Stimmt das?",
            ],
        },
        {
            "id": "rueckgabe",
            "title": "Rückgabe",
            "subtitle": "Storytelling · 8 Bars · 90 BPM",
            "text": review_text(rap_block(rap, 2)),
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
            "subtitle": "Trap / melodisch · 8 Bars · 140 BPM (halbes Tempo)",
            "text": review_text(rap_block(rap, 3)),
            "questions": [
                "Baut die Wiederholung Druck auf – oder wirkt sie auf der Seite (ohne "
                "Beat) wie Füllsel?",
                "Würde diese Sprecherfigur 2026 „mir wird davon flau“ sagen – oder "
                "klingt das zu weich/gesetzt für das Trap-Register?",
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
            "text": review_text(rap_block(rap, 4)),
            "questions": [
                "Liest sich die Kamerafahrt (Kiosk → Bus → Kiosk) als eine Szene?",
                "Ist „Über dem Kiosk brennt noch Licht, die Straße bleibt still“ ein "
                "echter Schluss – oder zu leise/weich?",
                "Stimmt es, dass die letzten beiden Zeilenenden „aus“ / „still“ "
                "weder Reim noch Assonanz bilden?",
            ],
            "annotations": [
                "Die ersten sechs Zeilenenden (Mal / Dienstkleidung / Kurve / "
                "weiterschläft / „ab sofort“ / groß) bilden kein Reimschema. Stimmt das?",
            ],
        },
        {
            "id": "technik-1-2",
            "title": "Technik §1 + §2",
            "subtitle": "Binnenreim & einsilbiger Reim · 90 BPM",
            "text": tech_12,
            "questions": [
                "Reimen sich „Spalte“ und „halte“ sauber auf „-alte“ (mitten in der Zeile)?",
                "Reimen sich „Offene Posten / doppelte Kosten“ sauber? (Posten und "
                "Kosten sind zweisilbig, mit kurzem offenem o-Laut.)",
                "Reimt sich bei „kalkuliert / notiert / halbiert“ nur die Endsilbe "
                "„-iert“ – egal, wie viele Silben das Wort hat?",
                "Stimmt es, dass „kalkuliert / notiert“ in §2 nur auf der letzten Silbe "
                "reimt (-liert / -tiert) – kein dreisilbiger Reim?",
                "Decken sich die Betonungsskizzen (SPAL-te, HAL-te, SAU-ber, "
                "kal-ku-LIERT, no-TIERT) mit deiner natürlichen Betonung?",
            ],
            "annotations": [
                "Spalte / halte: zweisilbiger Binnenreim auf /altə/ – gleicher betonter "
                "Reimrest, anderer Anlaut.",
                "Offene Posten / doppelte Kosten: zweisilbiger Binnenreim auf [ɔstn̩] "
                "(Posten [ˈpɔstn̩], Kosten [ˈkɔstn̩], beide mit kurzem offenem /ɔ/); "
                "zugleich Wortfeld-Parallelismus, keine Multi-Kette.",
                "kalkuliert / notiert / halbiert: einsilbige Reimkette auf /iːɐ̯t/ "
                "(kalkuliert innen, notiert/halbiert am Zeilenende), kein Multi. §2: "
                "kalkuliert / notiert = einsilbiger Reim auf -liert / -tiert, kein "
                "dreisilbiger Multi.",
                "Wiederholtes „Summe“: gewollte Betonung und Selbstkorrektur, keine "
                "verpasste Variation.",
                "Die letzten zwei Zeilen führen die Szene weiter, statt den Punkt zu "
                "erklären; die Handlung bleibt konkret, keine erzwungene Punchline.",
                "Betonungsskizze (nur Wortbetonung, kein Beat-Raster):",
                "SPAL-te für SPAL-te, ich HAL-te den ZET-tel ins LICHT",
                "OF-fe-ne POS-ten, DOP-pel-te KOS-ten, ich LEG sie dir HIN",
                "Du hast SAU-ber kal-ku-LIERT, ich hab JE-de SCHICHT no-TIERT",
                "Die Großschreibung zeigt nur die Wortbetonung, nicht wo Kick oder Snare landen.",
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
                "Stimmen die Reimannotationen: „Kunden / Stunden“ = zweisilbiger "
                "Binnenreim, „Bericht / Gesicht“ = einsilbiger Endreim?",
                "Stimmt die Einordnung, dass „rausgerechnet / angerechnet“ nicht "
                "reimen (die Betonung liegt auf RAUS- bzw. AN-, nur gleich gebaut) "
                "und „Lohn / falsch“ kein Reim ist?",
                "Decken sich die Betonungsskizzen (KUN-den, STUN-den, RAUS/AN, "
                "beRICHT, GeSICHT) mit deiner natürlichen Betonung?",
                "Ist „Der Druck war falsch“ als Auflösung zu bequem – oder eine "
                "funktionierende Ausrede?",
            ],
            "annotations": [
                "Kunden / Stunden: zweisilbiger Binnenreim auf /ʊndən/ (KUN-den / "
                "STUN-den) in Takt 1.",
                "Bericht / Gesicht: einsilbiger Endreim auf /ɪçt/ über die Takte 3–4.",
                "rausgerechnet / angerechnet: teilen die nicht hauptbetonte, aber "
                "vollvokalische und nebentonige Folge „-gerechnet“ (Nebenton auf "
                "„rech-“), aber die Hauptakzente liegen auf verschiedenen Präfixen "
                "(RAUS- / AN-); morphologischer Parallelismus, kein primärbetonter "
                "Reim und kein Multi.",
                "Lohn / falsch: kein Reim; zählt nicht, nur weil die Zeilen ein "
                "semantisches Paar bilden.",
                "Die letzten zwei Takte führen von der Anklage zu einer sichtbaren "
                "Korrektur; das leise Eingeständnis ist eine vorbereitete Auflösung, "
                "keine garantierte Pointe.",
                "Betonungsskizze (nur Wortbetonung, kein Beat-Raster):",
                "Du zählst die KUN-den, ich die STUN-den, die du mir nicht zahlst",
                "Du hast die Pause RAUSgerechnet, ich hab sie ANgerechnet",
                "Du blätterst durch die Liste, doch die Nachtschicht fehlt im beRICHT",
                "Ich zeig dir jede Stunde, du siehst mir nicht ins GeSICHT",
                "Die Großschreibung ist kein Beat-Raster.",
            ],
        },
        {
            "id": "kaliber",
            "title": "Kaliber",
            "subtitle": "Vollständiger Song · 90 BPM · gesprochener Hook",
            "text": review_text(kaliber),
            "note": "Hinweis: Der Eigentümer hat Kaliber früher seitenweise bearbeitet. "
            "Bist du unabhängig davon? Bitte oben unter „Hinweis (optional)“ vermerken.",
            "questions": [
                "Wer spricht – und was verändert sich im Lauf des Textes?",
                "Endet der Text mit einem Bild, das vorher vorbereitet wurde, oder "
                "taucht plötzlich ein neuer Gegenstand auf? Begründe kurz.",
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
            "subtitle": "16 Bars · 90 BPM",
            "text": review_text(zeugenzeile),
            "note": "Diese Zeile prüft Sprache und Endreim-Design, nicht das Renderverhalten.",
            "questions": [
                "Wer spricht – und worum geht es?",
                "Was verändert sich im Lauf des Textes?",
                "Welche Zeilenenden hörst du als Reim, als unreinen Reim oder als keinen Reim?",
                "Hilft die ungereimte Strecke oder wirkt sie holprig?",
                "Welche Zeilen würdest du zuerst streichen – und warum?",
            ],
            "annotations": [
                "Keine formale Reim-Annotation; beschreibe in der Notiz unten, welche "
                "Endungen du hörst.",
            ],
        },
    ]


def embedded_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def render(template: str, items: list[dict], pack: dict | None = None) -> str:
    for placeholder in (ITEMS_PLACEHOLDER, PACK_PLACEHOLDER):
        if template.count(placeholder) != 1:
            raise ValueError(f"template must contain exactly one {placeholder}")
    payload = embedded_json(items)
    pack_payload = embedded_json(pack or {})
    if "__EMBEDDED_" in payload or "__EMBEDDED_" in pack_payload:
        raise ValueError("items or pack contain the placeholder prefix; refusing to embed")
    return template.replace(ITEMS_PLACEHOLDER, payload).replace(PACK_PLACEHOLDER, pack_payload)


def generate_outputs(items: list[dict] | None = None) -> dict[Path, str]:
    template = TEMPLATE.read_text(encoding="utf-8")
    items = items if items is not None else build_items()
    by_id = {item["id"]: item for item in items}
    outputs = {OUTPUT: render(template, items, MAIN_PACK)}
    for spec in QUICK_PACKS:
        selected = [by_id[item_id] for item_id in spec["ids"]]
        meta = {
            "id": spec["id"],
            "revision": PAGE_REVISION,
            "title": f"Taktwerk · Muttersprachliche Textprüfung · Päckchen {spec['id'].upper()}",
            "lede": spec["lede"],
            "heading": spec["heading"],
        }
        outputs[ROOT / "docs" / spec["filename"]] = render(template, selected, meta)
    return outputs


def generate() -> str:
    return generate_outputs()[OUTPUT]


def extract_items(page: str) -> list[dict]:
    marker = 'id="native-review-data">'
    start = page.index(marker) + len(marker)
    end = page.index("</script>", start)
    data = json.loads(page[start:end])
    if not isinstance(data, list):
        raise ValueError("embedded review data is not a list")
    return data


def extract_pack(page: str) -> dict:
    marker = 'id="native-review-pack">'
    start = page.index(marker) + len(marker)
    end = page.index("</script>", start)
    data = json.loads(page[start:end])
    if not isinstance(data, dict):
        raise ValueError("embedded pack data is not an object")
    return data


def self_test() -> int:
    items = build_items()
    assert PAGE_REVISION == "2026-12-29-r5", PAGE_REVISION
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
    assert "[Strophe 1]" in by_id["laufzettel"]["text"]
    assert "[Ende]" in by_id["laufzettel"]["text"]
    assert "als wär er ein Beleg" in by_id["laufzettel"]["text"]
    assert "Du kannst den Auftritt auswendig — nur dich selbst nicht" in by_id["laufzettel"]["text"]
    spätschicht_text = by_id["spaetschicht"]["text"]
    assert "Über dem Kiosk brennt noch Licht, die Straße bleibt still" in spätschicht_text
    assert "Die Stadt macht Überstunden" not in by_id["spaetschicht"]["text"]
    assert "’nen Tresen, eine Uhr" in by_id["kaliber"]["text"]
    assert "ich bind nicht mal die Schuhe" in by_id["kaliber"]["text"]
    assert "[Hook: gesprochen, voller Beat]" in by_id["kaliber"]["text"]
    assert "dreh mich nicht um" in by_id["zeugenzeile"]["text"]
    tech_12 = by_id["technik-1-2"]
    tech_6 = by_id["technik-6"]
    assert tech_12["text"].startswith("§1 · Binnenreim ohne reimgetriebene Syntax")
    assert "§2 · Ein einsilbiger Reim, der dem Satz dient" in tech_12["text"]
    assert "mehrsilbiger Reim" not in tech_12["text"] + tech_12["subtitle"]
    assert "Spalte für Spalte, ich halte den Zettel ins Licht" in tech_12["text"]
    assert "Du hast sauber kalkuliert\nIch hab jede Schicht notiert" in tech_12["text"]
    assert "Stichwort / nicht" in by_id["laufzettel"]["annotations"][0]
    assert "wer du bist" not in by_id["laufzettel"]["annotations"][0]
    assert "weder Reim noch Assonanz" in by_id["spaetschicht"]["questions"][2]
    assert "aus / auf" not in json.dumps(items, ensure_ascii=False)
    assert "zu weich/gesetzt" in by_id["nicht-rangehen"]["questions"][1]
    assert len(by_id["technik-1-2"]["questions"]) == 5
    assert len(by_id["technik-6"]["questions"]) == 6
    assert len(by_id["kaliber"]["questions"]) == 4
    assert len(by_id["zeugenzeile"]["questions"]) == 5
    assert any("Endsilbe" in q and "-iert" in q for q in by_id["technik-1-2"]["questions"])
    assert any("kein dreisilbiger Reim" in q for q in by_id["technik-1-2"]["questions"])
    assert any("Nebenton" in a for a in tech_6["annotations"])
    assert "Nebenton" in tech_6["annotations"][2]
    assert tech_6["text"].startswith("Du zählst die Kunden")
    assert "Dann änderst du die Zahl ganz still" in tech_6["text"]
    assert "```" not in tech_12["text"] + tech_6["text"]
    assert any("Betonungsskizze" in a for a in tech_12["annotations"])
    assert any("Betonungsskizze" in a for a in tech_6["annotations"])
    forbidden = (
        "TITLE:",
        "STYLE:",
        "EXCLUDE:",
        "Internal sound",
        "What the technique",
        "A multi that",
        "Bad lesson",
        "Technical boom-bap",
        "Sound audit",
        "Stress sketch",
        "Content and syntax",
        "Adversarial contrast",
        "Near-Rhyme",
    )
    for item in items:
        blob = json.dumps(item, ensure_ascii=False)
        for bad in forbidden:
            assert bad not in blob, (item["id"], bad)
        for english_tag in (
            "[Verse 1]",
            "[Verse 2]",
            "[End]",
            "[Hook: spoken, full beat]",
            "[Hook: spoken, full beat, last line changed]",
        ):
            assert english_tag not in item["text"], (item["id"], english_tag)
    for item in items:
        assert item["text"].strip(), item["id"]
        assert item["questions"], item["id"]
        assert item["annotations"], item["id"]

    # Rendering: placeholders parses back, '<' escaped in both payloads.
    template = (
        f'<script type="application/json" id="native-review-data">{ITEMS_PLACEHOLDER}</script>\n'
        f'<script type="application/json" id="native-review-pack">{PACK_PLACEHOLDER}</script>'
    )
    hostile = [{"id": "x", "text": "</script><script>alert(1)</script>"}]
    hostile_pack = {"id": "x", "title": "</script><script>alert(1)</script>"}
    rendered = render(template, hostile, hostile_pack)
    assert rendered.count("</script>") == 2
    assert "\\u003c/script>" in rendered
    assert extract_items(rendered) == hostile
    assert extract_pack(rendered) == hostile_pack

    template_text = TEMPLATE.read_text(encoding="utf-8")
    assert template_text.count(ITEMS_PLACEHOLDER) == 1
    assert template_text.count(PACK_PLACEHOLDER) == 1
    assert '<html lang="de">' in template_text
    for marker in (
        'id="export-json"',
        'id="native-review-pack"',
        'id="pack-links"',
        "taktwerk-native-review-v2",
        "version: 2",
        "Muttersprachliche Textprüfung",
        "PACK.id",
        "Betonung / Sprechbarkeit",
        "Reimklang / -design (keine Annotation)",
        "rev-writeup",
        "writeUpHelp",
        "pageRevision",
        "renderPassage",
        "collectGaps",
        'pack: PACK.id || "full"',
        '["uncertain", "weiß nicht"]',
        "native-review-quick-g.html",
        'list="role-options"',
        'list="region-options"',
        "autoDone",
        "Antworten als Text kopieren",
        'id="share-text"',
        "shareText",
        "navigator.share",
        "AbortError",
        "Antworten teilen / senden",
    ):
        assert marker in template_text, marker
    assert len(QUICK_PACKS) == 7
    assert len({spec["id"] for spec in QUICK_PACKS}) == 7
    assert len({spec["filename"] for spec in QUICK_PACKS}) == 7
    packs = {spec["id"]: spec for spec in QUICK_PACKS}
    assert packs["g"]["filename"] == "native-review-quick-g.html"
    assert packs["g"]["ids"] == ("kaliber", "zeugenzeile")
    assert "7" in packs["g"]["lede"] and "8" in packs["g"]["lede"]
    for old_english in (
        "Native German Review",
        "Taktwerk Native Review",
        "Taktwerk-Eval-Kits",
        "Reim-Checks",
    ):
        assert old_english not in template_text, old_english

    outputs = generate_outputs(items)
    expected_paths = {OUTPUT} | {ROOT / "docs" / spec["filename"] for spec in QUICK_PACKS}
    assert set(outputs) == expected_paths, set(outputs) ^ expected_paths
    covered: list[str] = []
    for spec in QUICK_PACKS:
        quick_page = outputs[ROOT / "docs" / spec["filename"]]
        assert ITEMS_PLACEHOLDER not in quick_page and PACK_PLACEHOLDER not in quick_page
        quick_items = extract_items(quick_page)
        assert [item["id"] for item in quick_items] == list(spec["ids"])
        assert quick_items == [by_id[item_id] for item_id in spec["ids"]]
        quick_meta = extract_pack(quick_page)
        assert quick_meta["id"] == spec["id"]
        assert quick_meta["heading"] == spec["heading"]
        assert quick_meta["revision"] == PAGE_REVISION
        assert spec["id"].upper() in quick_meta["title"]
        covered.extend(spec["ids"])
    assert set(covered) == set(by_id)
    assert len(covered) == 10  # eight items; Kaliber + Zeugenzeile also appear in pack G
    g_page = ROOT / "docs" / "native-review-quick-g.html"
    assert [item["id"] for item in extract_items(outputs[g_page])] == ["kaliber", "zeugenzeile"]
    g_pack = extract_pack(outputs[g_page])
    assert (
        g_pack["id"] == "g"
        and "Kaliber" in g_pack["heading"]
        and "Zeugenzeile" in g_pack["heading"]
    )
    page = outputs[OUTPUT]
    assert ITEMS_PLACEHOLDER not in page and PACK_PLACEHOLDER not in page
    embedded = extract_items(page)
    assert embedded == items
    assert extract_pack(page)["id"] == ""
    assert extract_pack(page)["revision"] == PAGE_REVISION
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit 1 if any docs/native-review*.html copy is stale",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    outputs = generate_outputs()
    if args.check:
        stale = []
        for path, generated in outputs.items():
            current = path.read_text(encoding="utf-8") if path.is_file() else ""
            if current != generated:
                stale.append((path, generated))
        if not stale:
            print(f"{len(outputs)} native-review pages up to date")
            return 0
        path, generated = stale[0]
        current = path.read_text(encoding="utf-8") if path.is_file() else ""
        diff = list(
            difflib.unified_diff(
                current.splitlines(),
                generated.splitlines(),
                fromfile=f"{path.relative_to(ROOT)} (committed)",
                tofile=f"{path.relative_to(ROOT)} (regenerated)",
                lineterm="\n",
            )
        )
        print("\n".join(diff[:40]), file=sys.stderr)
        for path, _ in stale:
            print(
                f"{path.relative_to(ROOT)} is stale; run .github/eval/human/make_native_review.py",
                file=sys.stderr,
            )
        return 1
    for path, generated in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(generated, encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT)} ({len(generated.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
