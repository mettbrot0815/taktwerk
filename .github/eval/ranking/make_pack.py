#!/usr/bin/env python3
"""Build a self-contained ranking form for beta testers.

Usage:
  python make_pack.py
  python make_pack.py --with-kaliber
  python make_pack.py --pack my-pack.json --out dist/ranking
  python make_pack.py --self-test

The default pack uses the four 8-bar examples in
`.github/eval/fixtures/rap-examples.md` and the 16-bar example. The output is one
HTML file with the pack embedded, so a tester can open it without a server,
rank, and export JSON.

Maintainer tooling only: it is not part of the skill package and core scripts
never import it.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
RAP_EXAMPLES = ROOT / ".github" / "eval" / "fixtures" / "rap-examples.md"
EXAMPLE_16 = ROOT / "examples" / "example-de-rap-16.txt"
EXAMPLE_SONG = ROOT / "examples" / "example-de.txt"
TEMPLATE = HERE / "rank.html"
PLACEHOLDER = "__PACK_JSON__"

HEADING = re.compile(r"^## (\d+)\.\s+(.+?)\s+—\s+„(.+?)“\s*$", re.M)
FENCE = re.compile(r"```text\n(.*?)\n```", re.S)
BPM = re.compile(r"at\s+(\d+)\s+BPM", re.I)


def slugify(text: str) -> str:
    text = text.lower()
    for source, target in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        text = text.replace(source, target)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def parse_package(text: str) -> dict:
    title = style = ""
    body: list[str] = []
    for raw in text.splitlines():
        line = raw.rstrip()
        upper = line.upper()
        if upper.startswith("TITLE:"):
            title = line.split(":", 1)[1].strip()
        elif upper.startswith("STYLE:"):
            style = line.split(":", 1)[1].strip()
        elif upper.startswith("EXCLUDE:"):
            continue
        elif line.strip():
            body.append(line.strip())
    if not title or not body:
        raise ValueError("package has no TITLE or no lyric lines")
    bpm = BPM.search(style)
    return {
        "title": title,
        "bpm": bpm.group(1) if bpm else "",
        "lines": body,
    }


def examples_pack(with_kaliber: bool) -> dict:
    text = RAP_EXAMPLES.read_text(encoding="utf-8")
    items = []
    for match in HEADING.finditer(text):
        mode = match.group(2).strip()
        title = match.group(3).strip()
        tail = text[match.end() :]
        fence = FENCE.search(tail)
        if not fence:
            raise ValueError(f"no fenced package after {title!r}")
        package = parse_package(fence.group(1))
        bpm = f", {package['bpm']} BPM" if package["bpm"] else ""
        items.append(
            {
                "id": slugify(title),
                "label": title,
                "context": f"{mode}, 8 Bars{bpm}",
                "lines": package["lines"],
            }
        )
    if not items:
        raise ValueError("no rap examples found")

    verse = parse_package(EXAMPLE_16.read_text(encoding="utf-8"))
    bpm = f", {verse['bpm']} BPM" if verse["bpm"] else ""
    items.append(
        {
            "id": slugify(verse["title"]),
            "label": verse["title"],
            "context": f"16 Bars{bpm}",
            "lines": verse["lines"],
        }
    )

    if with_kaliber:
        song = parse_package(EXAMPLE_SONG.read_text(encoding="utf-8"))
        bpm = f", {song['bpm']} BPM" if song["bpm"] else ""
        items.append(
            {
                "id": slugify(song["title"]),
                "label": song["title"],
                "context": f"Full song{bpm}",
                "lines": song["lines"],
            }
        )

    variant = "-kaliber" if with_kaliber else ""
    extra = " und der vollständige Kaliber-Song" if with_kaliber else ""
    return {
        "id": f"examples{variant}-{date.today().isoformat()}",
        "title": "Taktwerk — Beispiel-Ranking" + (" mit Kaliber" if with_kaliber else ""),
        "intro": (
            "Einmalige Einschätzung der Beispieltexte, nicht Teil des "
            f"Song-Workflows. Vier 8-Bar-Beispiele, ein 16er{extra}. Lies alle "
            "Texte einmal, dann sortiere sie: oben der stärkste, unten der "
            "schwächste. Wähle pro Text die schwächste Zeile und bewerte "
            "Natürlichkeit, Handwerk, eigene Stimme, Merkbarkeit und Thema. "
            "Es gibt keine richtige Antwort."
        ),
        "items": items,
    }


def validate(pack: dict) -> None:
    items = pack.get("items") or []
    pairs = pack.get("pairs") or []
    if not isinstance(items, list) or not isinstance(pairs, list):
        raise ValueError("pack items and pairs must be lists")
    if len(items) < 2 and len(pairs) < 2:
        raise ValueError("pack needs at least two items or two pairs")
    ids = [item.get("id") for item in items]
    if any(not item_id for item_id in ids):
        raise ValueError("every item needs an id")
    if len(set(ids)) != len(ids):
        raise ValueError("item ids must be unique")
    for item in items:
        if not item.get("label"):
            raise ValueError(f"item {item.get('id')!r} has no label")
        lines = item.get("lines")
        if not isinstance(lines, list):
            raise ValueError(f"item {item.get('id')!r} needs a lines list")
        lyric_lines = [line for line in lines if line.strip() and not line.strip().startswith("[")]
        if len(lyric_lines) < 4:
            raise ValueError(f"item {item.get('id')!r} needs at least four lyric lines")
    for pair in pack.get("pairs", []):
        for side in ("a", "b"):
            lines = (pair.get(side) or {}).get("lines")
            if not isinstance(lines, list) or not lines:
                raise ValueError(f"pair {pair.get('id')!r} needs side {side} with lines")


def render(pack: dict) -> str:
    """Return the self-contained HTML for a pack, without writing anything."""
    validate(pack)
    template = TEMPLATE.read_text(encoding="utf-8")
    if PLACEHOLDER not in template:
        raise ValueError(f"{TEMPLATE} has no {PLACEHOLDER} placeholder")
    payload = json.dumps(pack, ensure_ascii=False).replace("</", "<\\/")
    return template.replace(PLACEHOLDER, payload)


def build(pack: dict, out_dir: Path) -> tuple[Path, Path]:
    html = render(pack)
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "rank.html"
    pack_path = out_dir / "pack.json"
    html_path.write_text(html, encoding="utf-8", newline="\n")
    pack_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return html_path, pack_path


def self_test() -> int:
    assert slugify("Rückgabe") == "rueckgabe"
    assert slugify("Nicht rangehen") == "nicht-rangehen"
    package = parse_package(
        "TITLE: Test\nSTYLE: German vocals, boom-bap at 90 BPM\nEXCLUDE: pop\n\n"
        "[Verse 1]\nZeile eins\nZeile zwei\n\n[End]\n"
    )
    assert package["title"] == "Test"
    assert package["bpm"] == "90"
    assert package["lines"] == ["[Verse 1]", "Zeile eins", "Zeile zwei", "[End]"]
    pack = examples_pack(with_kaliber=False)
    validate(pack)
    assert len(pack["items"]) == 5
    assert pack["id"].startswith("examples-")
    full = examples_pack(with_kaliber=True)
    validate(full)
    assert len(full["items"]) == 6
    assert full["id"].startswith("examples-kaliber-")
    assert full["id"] != pack["id"]
    assert all(item["id"] for item in pack["items"])
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", type=Path, help="custom pack JSON; default builds the examples")
    parser.add_argument("--out", type=Path, default=ROOT / "dist" / "ranking")
    parser.add_argument("--with-kaliber", action="store_true", help="add the full Kaliber song")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    try:
        pack = (
            json.loads(args.pack.read_text(encoding="utf-8"))
            if args.pack
            else examples_pack(args.with_kaliber)
        )
        html_path, pack_path = build(pack, args.out)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"pack:  {pack_path}")
    print(f"form:  {html_path}")
    print(f"items: {len(pack['items'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
