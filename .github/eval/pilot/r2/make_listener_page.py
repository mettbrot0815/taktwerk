#!/usr/bin/env python3
"""Build self-contained per-listener HTML pages for the round-2 blind test.

Usage:
  python make_listener_page.py --send-dir out/blind-test-r2/send
  python make_listener_page.py --pack out/blind-test-r2/send/T04.md [--out T04.html]
  python make_listener_page.py --self-test

The page is a convenience editor for the listener's own pack file. It embeds
exactly one listener pack (texts, briefs, instructions, answer block), asks
the five A/B choices plus the same optional confidence and reason fields,
and then produces the *same* ``T04.md`` file with only the answer block
filled in. ``decode.py`` reads that file unchanged: the stimuli section stays
byte-identical (after normalisation), so the pack hash check still holds.

The generated HTML contains the listener's stimuli and must be sent privately
to that one listener, exactly like the markdown pack. Never publish it while
round 2 is uncollected. Maintainer tooling only; stdlib only; Python 3.12+.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import r2lib  # noqa: E402

TEMPLATE_PATH = HERE / "listener_page.html"
PLACEHOLDER = "__LISTENER_PAGE_DATA__"
MAX_PACK_BYTES = 1024 * 1024

TASK_HEADING_RE = re.compile(r"^##[ \t]+(B\d{2})[ \t]+-[ \t]+(.+?)[ \t]*$", re.MULTILINE)
SET_HEADING_RE = re.compile(r"^###[ \t]+Set[ \t]+([AB])[ \t]*$", re.MULTILINE)
TAKE_HEADING_RE = re.compile(r"^####[ \t]+Take[ \t]+(\d+)[ \t]*$", re.MULTILINE)
BRIEF_RE = re.compile(r"^\*\*Brief:\*\*[ \t]*(.*?)[ \t]*$", re.MULTILINE)
ANSWER_LISTENER_RE = re.compile(r"^Listener:[ \t]*(\S+)[ \t]*$", re.MULTILINE)
TITLE_LISTENER_RE = re.compile(
    r"^#[ \t]+(T\d+)[ \t]+-[ \t]+Blind A/B, Runde 2[ \t]*$", re.MULTILINE
)
TAKES_PER_SET = 3


class PackError(ValueError):
    """The pack text does not have the frozen round-2 shape."""


def split_answer(raw: str) -> tuple[str, str]:
    """Return (stimuli, answer) with exactly one ``## Deine Antwort`` heading."""
    if not isinstance(raw, str) or not raw:
        raise PackError("pack is empty")
    count = raw.count(r2lib.ANSWER_HEADER)
    if count != 1:
        raise PackError(f"expected exactly one '{r2lib.ANSWER_HEADER}', found {count}")
    stimuli, answer = raw.split(r2lib.ANSWER_HEADER, 1)
    return stimuli, r2lib.ANSWER_HEADER + answer


def _parse_task(case: str, title: str, block: str) -> dict:
    brief_match = BRIEF_RE.search(block)
    if not brief_match or not brief_match.group(1).strip():
        raise PackError(f"{case}: Brief fehlt")
    brief = brief_match.group(1).strip()

    set_hits = list(SET_HEADING_RE.finditer(block))
    sets: dict[str, list[str]] = {}
    if [hit.group(1) for hit in set_hits] != ["A", "B"]:
        raise PackError(f"{case}: erwartet '### Set A' und '### Set B'")
    for index, hit in enumerate(set_hits):
        end = set_hits[index + 1].start() if index + 1 < len(set_hits) else len(block)
        body = block[hit.end() : end]
        take_hits = list(TAKE_HEADING_RE.finditer(body))
        if len(take_hits) != TAKES_PER_SET:
            raise PackError(f"{case}: Set {hit.group(1)} hat {len(take_hits)} statt 3 Takes")
        takes: list[str] = []
        for take_index, take_hit in enumerate(take_hits):
            take_end = (
                take_hits[take_index + 1].start() if take_index + 1 < len(take_hits) else len(body)
            )
            text = body[take_hit.end() : take_end].strip()
            if not text:
                raise PackError(f"{case}: Set {hit.group(1)} Take {take_index + 1} ist leer")
            if "## Deine Antwort" in text:
                raise PackError(f"{case}: Antwort-Abschnitt im Text")
            takes.append(text)
        sets[hit.group(1)] = takes
    return {"id": case, "title": title.strip(), "brief": brief, "sets": sets}


def parse_pack(raw: str) -> dict:
    """Parse a round-2 listener pack into the data the HTML page needs."""
    stimuli, answer = split_answer(raw)
    title_match = TITLE_LISTENER_RE.search(stimuli)
    answer_match = ANSWER_LISTENER_RE.search(answer)
    if not title_match:
        raise PackError("listener title '# T0x - Blind A/B, Runde 2' fehlt")
    if not answer_match:
        raise PackError("'Listener: T0x' im Antwort-Abschnitt fehlt")
    listener = title_match.group(1)
    if answer_match.group(1) != listener:
        found = answer_match.group(1)
        raise PackError(
            f"Listener-Codes widersprechen sich: Titel {listener}, Antwortblock {found}"
        )

    task_hits = list(TASK_HEADING_RE.finditer(stimuli))
    ids = [hit.group(1) for hit in task_hits]
    if ids != list(dict.fromkeys(ids)):
        raise PackError(f"doppelte Aufgaben-Codes: {ids}")
    if set(ids) != set(r2lib.CASES):
        raise PackError(f"erwartet Aufgaben {list(r2lib.CASES)}, gefunden {ids}")
    tasks: list[dict] = []
    for index, hit in enumerate(task_hits):
        end = task_hits[index + 1].start() if index + 1 < len(task_hits) else len(stimuli)
        tasks.append(_parse_task(hit.group(1), hit.group(2), stimuli[hit.end() : end]))

    for task in tasks:
        case = task["id"]
        for pattern, label in (
            (rf"^{case}: _[ \t]*$", "Wahl"),
            (rf"^{case} conf: _[ \t]*$", "Sicherheit"),
            (rf"^{case} reason:[ \t]*$", "Grund"),
        ):
            if len(re.findall(pattern, answer, flags=re.MULTILINE)) != 1:
                raise PackError(f"{case}: Platzhalter für {label} fehlt oder ist doppelt")
    return {"listener": listener, "tasks": tasks}


def clean_reason(value: object) -> str:
    """One safe line for the answer block, mirroring the page's cleanReason()."""
    return " ".join(str(value or "").split())[:300]


def build_completed_text(raw: str, tasks: list[dict], answers: dict) -> str:
    """Return the pack with only the answer block filled (reference implementation)."""
    stimuli, answer = split_answer(raw)
    if not isinstance(answers, dict):
        raise ValueError("answers must be a dict")
    tail = answer
    for task in tasks:
        case = task["id"]
        entry = answers.get(case)
        if not isinstance(entry, dict) or entry.get("choice") not in ("A", "B"):
            raise ValueError(f"keine Wahl für {case}")
        choice_re = re.compile(rf"^{case}: _[ \t]*$", re.MULTILINE)
        if not choice_re.search(tail):
            raise ValueError(f"Platzhalter fehlt: {case}")
        tail = choice_re.sub(f"{case}: {entry['choice']}", tail, count=1)
        confidence = entry.get("conf")
        if confidence in (1, 2, 3):
            conf_re = re.compile(rf"^{case} conf: _[ \t]*$", re.MULTILINE)
            if not conf_re.search(tail):
                raise ValueError(f"Sicherheits-Platzhalter fehlt: {case}")
            tail = conf_re.sub(f"{case} conf: {confidence}", tail, count=1)
        reason = clean_reason(entry.get("reason"))
        if reason:
            reason_re = re.compile(rf"^{case} reason:[ \t]*$", re.MULTILINE)
            if not reason_re.search(tail):
                raise ValueError(f"Grund-Platzhalter fehlt: {case}")
            tail = reason_re.sub(lambda _m, c=case, r=reason: f"{c} reason: {r}", tail, count=1)
    return stimuli + tail


def build_answer_block(raw: str, tasks: list[dict], answers: dict) -> str:
    """Return only the filled answer block (for the existing answer-only fallback)."""
    completed = build_completed_text(raw, tasks, answers)
    _stimuli, answer = split_answer(completed)
    return answer


def render_page(template: str, data: dict) -> str:
    """Embed one listener's pack into the template, safe for an inline <script>."""
    if template.count(PLACEHOLDER) != 1:
        raise ValueError(f"template must contain exactly one {PLACEHOLDER}")
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    if PLACEHOLDER in payload or "__EMBEDDED_" in payload:
        raise ValueError("pack contains a reserved placeholder prefix; refusing to embed")
    return template.replace(PLACEHOLDER, payload)


def extract_embedded(page: str) -> dict:
    marker = 'id="page-data">'
    start = page.index(marker) + len(marker)
    end = page.index("</script>", start)
    return json.loads(page[start:end])


def generate(pack_path: Path, out_path: Path, template: str | None = None) -> Path:
    """Read one pack markdown file and write the self-contained listener page."""
    raw_bytes = pack_path.read_bytes()
    if len(raw_bytes) > MAX_PACK_BYTES:
        raise PackError(f"{pack_path.name}: datei zu groß ({len(raw_bytes)} bytes)")
    raw = raw_bytes.decode("utf-8-sig")
    parsed = parse_pack(raw)
    template_text = template if template is not None else TEMPLATE_PATH.read_text(encoding="utf-8")
    data = {"listener": parsed["listener"], "raw": raw, "tasks": parsed["tasks"]}
    page = render_page(template_text, data)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(page, encoding="utf-8", newline="\n")
    return out_path


def build_synthetic_pack(listener: str = "T04", order=("B01", "B02", "B03", "B04", "B05")) -> str:
    """Build a synthetic pack through the real r2lib builder (test fixture only)."""
    briefs = {case: f"Schreib etwas zu {case}." for case in r2lib.CASES}
    clean = {}
    for case in r2lib.CASES:
        for side in ("A", "B"):
            for number in (1, 2, 3):
                clean[f"{case}-{side}{number}"] = (
                    f"{case} {side}{number} Zeile eins\nZeile zwei, {side}."
                )
    assignment = {}
    for case in r2lib.CASES:
        assignment[case] = {
            "set_a_tags": [f"{case}-A1", f"{case}-A2", f"{case}-A3"],
            "set_b_tags": [f"{case}-B1", f"{case}-B2", f"{case}-B3"],
        }
    text, _stimuli = r2lib.build_pack(listener, order, briefs, assignment, clean)
    return text


def self_test() -> int:
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    assert template.count(PLACEHOLDER) == 1

    # 1. Parsing: normal order and the rotated T05/T06 order.
    raw = build_synthetic_pack("T04")
    parsed = parse_pack(raw)
    assert parsed["listener"] == "T04"
    assert [t["id"] for t in parsed["tasks"]] == list(r2lib.CASES)
    assert parsed["tasks"][0]["title"] == r2lib.LABELS["B01"]
    assert parsed["tasks"][0]["brief"] == "Schreib etwas zu B01."
    assert parsed["tasks"][0]["sets"]["A"] == [
        "B01 A1 Zeile eins\nZeile zwei, A.",
        "B01 A2 Zeile eins\nZeile zwei, A.",
        "B01 A3 Zeile eins\nZeile zwei, A.",
    ]
    rotated = parse_pack(build_synthetic_pack("T05", order=("B03", "B04", "B05", "B01", "B02")))
    assert rotated["listener"] == "T05"
    assert [t["id"] for t in rotated["tasks"]] == ["B03", "B04", "B05", "B01", "B02"]

    # 2. Malformed packs are refused with a clear error.
    for broken, needle in (
        (raw.replace("## Deine Antwort", "## Deine Antwort\n## Deine Antwort"), "exactly one"),
        (raw.replace("#### Take 3", "Kein Take-Heading mehr", 1), "2 statt 3 Takes"),
        (raw.replace("Listener: T04", "Listener: T05"), "widersprechen"),
        (raw.replace("B02: _", "B02: x"), "Platzhalter"),
        (raw.replace("## B05 - ", "## B01 - "), "doppelte"),
        (raw.replace("## B05 - ", "## B99 - "), "erwartet Aufgaben"),
        (raw.replace("**Brief:** Schreib etwas zu B01.", ""), "Brief"),
    ):
        try:
            parse_pack(broken)
        except PackError as exc:
            assert needle in str(exc), f"{needle!r} not in {exc!r}"
        else:
            raise AssertionError(f"malformed pack accepted ({needle})")

    # 3. Filling: choices, confidence and reason parse back; stimuli are unchanged.
    tasks = parsed["tasks"]
    answers = {
        "B01": {"choice": "A", "conf": 3, "reason": "  schlechte\nZeile  mit   $&  "},
        "B02": {"choice": "B", "conf": None, "reason": ""},
        "B03": {"choice": "A", "conf": 1, "reason": ""},
        "B04": {"choice": "B", "conf": 2, "reason": "zu glatt"},
        "B05": {"choice": "A", "conf": None, "reason": ""},
    }
    completed = build_completed_text(raw, tasks, answers)
    original_stimuli, _ = r2lib.split_pack(raw)
    returned_stimuli, _ = r2lib.split_pack(completed)
    assert returned_stimuli == original_stimuli
    assert r2lib.sha256_text(returned_stimuli) == r2lib.sha256_text(original_stimuli)
    # The page edits only the answer block: the raw stimuli prefix is byte-identical.
    assert completed.split(r2lib.ANSWER_HEADER)[0] == raw.split(r2lib.ANSWER_HEADER)[0]
    parsed_answer = r2lib.parse_answer(completed)
    assert parsed_answer["mode"] == "file", parsed_answer
    assert parsed_answer["listener"] == "T04"
    assert parsed_answer["choices"] == {"B01": "A", "B02": "B", "B03": "A", "B04": "B", "B05": "A"}
    assert parsed_answer["confidence"] == {"B01": 3, "B03": 1, "B04": 2}
    assert parsed_answer["reasons"] == {"B01": "schlechte Zeile mit $&", "B04": "zu glatt"}
    assert parsed_answer["problems"] == [] and parsed_answer["warnings"] == []
    assert "B01: _" not in completed and "B02 conf: _" in completed  # untouched placeholders stay
    assert "\nB01 conf: 3\n" in completed and "\nB01 reason: schlechte Zeile mit $&\n" in completed

    # Answer-only fallback: heading plus block, no stimuli.
    block = build_answer_block(raw, tasks, answers)
    assert block.startswith(r2lib.ANSWER_HEADER)
    parsed_block = r2lib.parse_answer(block)
    assert parsed_block["mode"] == "answer-only"
    assert parsed_block["choices"] == parsed_answer["choices"]
    assert parsed_block["reasons"] == parsed_answer["reasons"]

    # 4. Incomplete answers and missing placeholders are refused.
    try:
        build_completed_text(raw, tasks, {"B01": {"choice": "A"}})
    except ValueError as exc:
        assert "B02" in str(exc)
    else:
        raise AssertionError("incomplete answers accepted")
    try:
        build_completed_text(raw.replace("B04: _", "B04: A"), tasks, answers)
    except ValueError as exc:
        assert "B04" in str(exc)
    else:
        raise AssertionError("missing placeholder accepted")
    assert clean_reason("  a\n b  ") == "a b"
    assert clean_reason("x" * 400) == "x" * 300

    # 5. Rendering: hostile lyrics cannot break out of the inline JSON block.
    hostile_raw = raw.replace("B01 A1 Zeile eins", "</script><script>alert(1)</script>")
    hostile_parsed = parse_pack(hostile_raw)
    data = {"listener": "T04", "raw": hostile_raw, "tasks": hostile_parsed["tasks"]}
    page = render_page(template, data)
    assert PLACEHOLDER not in page
    assert "<script>alert(1)</script>" not in page
    assert "\\u003c/script>" in page
    assert page.count("</script>") == template.count("</script>")
    embedded = extract_embedded(page)
    assert embedded == data
    assert (
        extract_embedded(render_page(template, {"listener": "T04", "raw": raw, "tasks": tasks}))[
            "raw"
        ]
        == raw
    )
    # Placeholder count and reserved prefixes are enforced.
    for bad_template in (
        template.replace(PLACEHOLDER, ""),
        template.replace(PLACEHOLDER, PLACEHOLDER * 2),
    ):
        try:
            render_page(bad_template, data)
        except ValueError:
            pass
        else:
            raise AssertionError("template placeholder count not enforced")
    try:
        render_page(template, {"listener": "T04", "raw": PLACEHOLDER, "tasks": []})
    except ValueError:
        pass
    else:
        raise AssertionError("reserved placeholder prefix was embedded")

    # 6. The template itself exposes the required accessible controls and no network API.
    for needle in (
        'id="page-data"',
        'id="confirm-check"',
        'id="choose-A"',
        'id="choose-B"',
        'id="next-btn"',
        'id="download-btn"',
        'id="copy-btn"',
        "buildCompletedText",
    ):
        assert needle in template, needle
    for forbidden in ("fetch(", "XMLHttpRequest", "sendBeacon", "http://", "https://"):
        assert forbidden not in template, forbidden

    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--self-test", action="store_true", help="run the built-in checks")
    parser.add_argument(
        "--send-dir", type=Path, help="folder with T04.md ... T06.md; writes T0x.html next to them"
    )
    parser.add_argument("--pack", type=Path, help="one listener pack markdown file")
    parser.add_argument(
        "--out", type=Path, help="output HTML path for --pack (default: same name, .html)"
    )
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    try:
        if args.send_dir:
            if args.pack or args.out:
                parser.error("--send-dir cannot be combined with --pack/--out")
            if not args.send_dir.is_dir():
                raise PackError(f"send folder not found: {args.send_dir}")
            packs = sorted(args.send_dir.glob("T[0-9][0-9].md"))
            if not packs:
                raise PackError(f"no T0x.md pack files in {args.send_dir}")
            for pack in packs:
                out = generate(pack, pack.with_suffix(".html"))
                print(f"wrote {out}")
            return 0
        if args.pack:
            if not args.pack.is_file():
                raise PackError(f"pack not found: {args.pack}")
            out = args.out or args.pack.with_suffix(".html")
            generate(args.pack, out)
            print(f"wrote {out}")
            return 0
    except (PackError, OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    parser.error("use --pack, --send-dir or --self-test")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
