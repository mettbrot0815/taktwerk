#!/usr/bin/env python3
"""Generate the hosted session page (docs/session.html) from the template.

Usage:
  python make_session_page.py            # write docs/session.html
  python make_session_page.py --check    # exit 1 if docs/session.html is stale
  python make_session_page.py --self-test

The template (.github/eval/human/session.html) carries two placeholders.
This script fills them with the two datasets the strict session needs, so
the hosted page works with zero file loads:

- __EMBEDDED_PAIRS_JSON__: the rhyme-labelling pairs (rhyme-gold/pairs.csv)
  as a JSON string, sanitized to the four safe columns
  (id, pair_a, pair_b, context). The source column and the stratum column
  are the sampling answer key and must never reach the page source, so
  they are dropped here, before embedding — not merely hidden at load.
- __EMBEDDED_RANKING_PACK_JSON__: the frozen example ranking pack
  (examples_pack from ../ranking/make_pack.py) as a JSON object.

The round-2 listener packs are deliberately NOT embedded: while round 2 is
uncollected, embedding all three listener files would leak the relative
flips between them. They stay file-loaded by design.

Generation is deterministic: the ranking pack id is frozen to
examples-2026-12-13 (make_pack.py dates it dynamically), and the output
is byte-stable across runs — that is what --check enforces in CI.
Maintainer tooling only; stdlib only; Python 3.12+.
"""

import argparse
import csv
import difflib
import importlib.util
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TEMPLATE = HERE / "session.html"
OUTPUT = ROOT / "docs" / "session.html"
PAIRS_SOURCE = HERE / "rhyme-gold" / "pairs.csv"
MAKE_PACK = ROOT / ".github" / "eval" / "ranking" / "make_pack.py"

PAIRS_PLACEHOLDER = "__EMBEDDED_PAIRS_JSON__"
PACK_PLACEHOLDER = "__EMBEDDED_RANKING_PACK_JSON__"
SAFE_COLUMNS = ("id", "pair_a", "pair_b", "context")
# examples_pack() stamps today's date; the hosted page must regenerate
# byte-identically, so the pack id is frozen to the historical pack.
FROZEN_PACK_ID = "examples-2026-12-13"


def sanitize_pairs_csv(text: str) -> str:
    """Reduce a pairs CSV to the safe columns, preserving order and values."""
    reader = csv.DictReader(io.StringIO(text.lstrip("\ufeff")))
    if reader.fieldnames is None or not set(SAFE_COLUMNS) <= set(reader.fieldnames):
        raise ValueError(f"pairs source needs columns {SAFE_COLUMNS}, got {reader.fieldnames}")
    if len(reader.fieldnames) != len(set(reader.fieldnames)):
        raise ValueError(f"pairs source has duplicate columns: {reader.fieldnames}")
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(SAFE_COLUMNS)
    for row in reader:
        if None in row:
            raise ValueError(f"pairs row has more fields than the header: {row[None]}")
        writer.writerow([row.get(column) or "" for column in SAFE_COLUMNS])
    return out.getvalue()


def embedded_json(value: object) -> str:
    """JSON text safe to inline in a <script> block (no raw '<' anywhere)."""
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def render(template: str, pairs_text: str, pack: dict) -> str:
    result = template
    for placeholder, content in (
        (PAIRS_PLACEHOLDER, embedded_json(pairs_text)),
        (PACK_PLACEHOLDER, embedded_json(pack)),
    ):
        # embeddedJson() in the page refuses any block containing the
        # placeholder prefix, so refuse to generate such a page at all.
        if "__EMBEDDED_" in content:
            raise ValueError("embedded content contains the placeholder prefix; refusing to embed")
        if result.count(placeholder) != 1:
            raise ValueError(f"template must contain exactly one {placeholder}")
        result = result.replace(placeholder, content)
    return result


def frozen_ranking_pack() -> dict:
    spec = importlib.util.spec_from_file_location("taktwerk_make_pack", MAKE_PACK)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load {MAKE_PACK}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    pack = module.examples_pack(with_kaliber=False)
    pack["id"] = FROZEN_PACK_ID
    module.validate(pack)
    return pack


def generate() -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    pairs_text = sanitize_pairs_csv(PAIRS_SOURCE.read_text(encoding="utf-8-sig"))
    return render(template, pairs_text, frozen_ranking_pack())


def extract_embedded(page: str, element_id: str) -> object:
    marker = f'id="{element_id}">'
    start = page.index(marker) + len(marker)
    end = page.index("</script>", start)
    return json.loads(page[start:end])


def self_test() -> int:
    # Sanitization: answer-key columns and their values never survive.
    synthetic = (
        "id,pair_a,pair_b,context,source,stratum\n"
        'p001,alpha,beta,"x, y",SECRET_SOURCE,SENTINEL_STRATUM\n'
    )
    sanitized = sanitize_pairs_csv(synthetic)
    assert sanitized.splitlines()[0] == "id,pair_a,pair_b,context"
    assert "SENTINEL_STRATUM" not in sanitized
    assert "SECRET_SOURCE" not in sanitized
    assert '"x, y"' in sanitized
    # BOM-prefixed sources (Excel on Windows) parse with a clean header.
    bom = sanitize_pairs_csv("\ufeff" + synthetic)
    assert bom.splitlines()[0] == "id,pair_a,pair_b,context"
    # Duplicate columns and ragged-long rows are loud errors, not silent edits.
    for malformed in (
        "id,id,pair_a,pair_b,context\np1,p1,a,b,c\n",
        "id,pair_a,pair_b,context\np1,a,b,c,extra\n",
    ):
        try:
            sanitize_pairs_csv(malformed)
        except ValueError:
            pass
        else:
            raise AssertionError(f"malformed pairs CSV accepted:\n{malformed}")

    # Rendering: placeholders replaced once, script-breaking '<' escaped,
    # and both embedded blocks parse back to the exact inputs.
    hostile_pairs = sanitized + "p002,</script><script>alert(1)</script>,wort,Kontext\n"
    pack = {"id": FROZEN_PACK_ID, "items": []}
    template = (
        f'<script type="application/json" id="embedded-pairs">{PAIRS_PLACEHOLDER}</script>\n'
        f'<script type="application/json" id="embedded-ranking-pack">{PACK_PLACEHOLDER}</script>\n'
    )
    rendered = render(template, hostile_pairs, pack)
    assert PAIRS_PLACEHOLDER not in rendered and PACK_PLACEHOLDER not in rendered
    assert rendered.count("</script>") == 2
    assert "\\u003c/script>" in rendered
    assert extract_embedded(rendered, "embedded-pairs") == hostile_pairs
    assert extract_embedded(rendered, "embedded-ranking-pack") == pack
    # A pack carrying the placeholder prefix would silently unseed in the
    # page; render() must refuse it instead.
    try:
        render(template, hostile_pairs, {"note": PAIRS_PLACEHOLDER})
    except ValueError:
        pass
    else:
        raise AssertionError("pack with placeholder prefix was embedded")

    # The hosted page opens in the facilitator view (strict), not the legacy
    # quick round; the quick round stays reachable through the toggle.
    template_text = TEMPLATE.read_text(encoding="utf-8")
    assert 'person: "P1", mode: "strict", persons' in template_text
    assert 'setMode(S.mode || "strict")' in template_text
    assert "Teilnehmer:in?" in template_text and "T04.html" in template_text
    # Real data: frozen pack builds and validates; page has no placeholders
    # left and the embedded pairs carry only the safe columns.
    real_pack = frozen_ranking_pack()
    assert real_pack["id"] == FROZEN_PACK_ID and real_pack["items"]
    page = generate()
    assert PAIRS_PLACEHOLDER not in page and PACK_PLACEHOLDER not in page
    pairs_again = extract_embedded(page, "embedded-pairs")
    assert isinstance(pairs_again, str)
    assert pairs_again.splitlines()[0] == "id,pair_a,pair_b,context"
    embedded_pack = extract_embedded(page, "embedded-ranking-pack")
    assert isinstance(embedded_pack, dict) and embedded_pack["id"] == FROZEN_PACK_ID
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if docs/session.html is stale")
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
                fromfile="docs/session.html (committed)",
                tofile="docs/session.html (regenerated)",
                lineterm="\n",
            )
        )
        print("\n".join(diff[:40]), file=sys.stderr)
        print(
            "docs/session.html is stale; run .github/eval/human/make_session_page.py",
            file=sys.stderr,
        )
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(generated, encoding="utf-8", newline="\n")
    print(f"wrote {OUTPUT.relative_to(ROOT)} ({len(generated.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
