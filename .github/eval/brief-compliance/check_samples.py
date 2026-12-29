#!/usr/bin/env python3
"""Structural brief-compliance check for recorded DEEP samples.

Usage:
  python .github/eval/brief-compliance/check_samples.py [--self-test]

This checks recorded responses against fixed brief contracts (package fields,
section order and lengths, hook repetition, required words, BPM, evidence
lines) plus manifest integrity (sequential unique case ids, every case file
present, no unreferenced sample). It is a structural regression check, not
quality or native evidence.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SAMPLES = ROOT / "2026-12-29"


def parse_sample(text: str) -> dict:
    lines = text.splitlines()
    fields = {}
    for key in ("TITLE", "STYLE", "EXCLUDE"):
        m = re.search(rf"^{key}:\s*(.*\S)?\s*$", text, re.M)
        if m:
            fields[key] = (m.group(1) or "").strip()
    sections: list[dict] = []
    evidence: list[str] = []
    current: dict | None = None
    in_evidence = False
    for raw in lines:
        stripped = raw.strip()
        if not in_evidence and re.match(r"^(EVIDENCE|DEEP EVIDENCE)\s*:?", stripped, re.I):
            in_evidence = True
            current = None
            continue
        if in_evidence:
            if stripped:
                evidence.append(stripped)
            continue
        header = re.match(r"^\[([^\]]+)\]\s*$", stripped)
        if header:
            name = re.split(r"\s*[:\-]\s*", header.group(1), maxsplit=1)[0].strip().lower()
            if name == "chorus":
                name = "hook"
            current = {"name": name, "lines": []}
            sections.append(current)
            continue
        if current is not None and stripped:
            current["lines"].append(stripped)
    return {"fields": fields, "sections": sections, "evidence": evidence}


def check_case(case: dict, text: str) -> list[str]:
    errors: list[str] = []
    parsed = parse_sample(text)
    for key in ("TITLE", "STYLE", "EXCLUDE"):
        if not parsed["fields"].get(key):
            errors.append(f"missing package field {key}:")
    expected = [[str(n).strip().lower(), int(c)] for n, c in case["sections"]]
    got = [[s["name"], len(s["lines"])] for s in parsed["sections"]]
    for i in range(max(len(expected), len(got))):
        if i >= len(got):
            errors.append(f"missing section {expected[i][0]}")
        elif i >= len(expected):
            errors.append(f"unexpected section {got[i][0]}")
        elif got[i][0] != expected[i][0]:
            errors.append(f"section order: expected {expected[i][0]}, got {got[i][0]}")
        elif got[i][1] != expected[i][1]:
            errors.append(f"{got[i][0]} line count: expected {expected[i][1]}, got {got[i][1]}")
    if case.get("repeat_hook"):
        hooks = ["\n".join(s["lines"]) for s in parsed["sections"] if s["name"] == "hook"]
        if len(hooks) < 2 or any(h != hooks[0] for h in hooks[1:]):
            errors.append("hook blocks differ")
    style = parsed["fields"].get("STYLE", "")
    if case.get("bpm") and not re.search(rf"\b{int(case['bpm'])}\s*BPM\b", style, re.I):
        errors.append(f"STYLE missing {case['bpm']} BPM")
    lyrics = "\n".join(line for s in parsed["sections"] for line in s["lines"])
    for word in case.get("required_words", case.get("required", [])):
        if word.casefold() not in lyrics.casefold():
            errors.append(f"missing required word in lyrics: {word}")
    for word in case.get("forbidden_words", []):
        if word.casefold() in lyrics.casefold():
            errors.append(f"forbidden word in lyrics: {word}")
    if "char_range" in case:
        low, high = (int(v) for v in case["char_range"])
        if not low <= len(lyrics) <= high:
            errors.append(f"char range: lyrics {len(lyrics)} outside {low}-{high}")
    ev = " ".join(parsed["evidence"]).lower()
    if not parsed["evidence"]:
        errors.append("missing EVIDENCE block")
    else:
        for key in case.get("evidence", ["references", "delivery", "checker"]):
            if key not in ev:
                errors.append(f"evidence missing {key}")
    return errors


def manifest_errors(data: dict, sample_files: set[str] | None = None) -> list[str]:
    """Check that case ids, case files and on-disk samples agree."""
    errors: list[str] = []
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        return ["briefs.json: missing non-empty cases list"]
    ids = [str(case.get("id", "")) for case in cases]
    duplicates = sorted({case_id for case_id in ids if ids.count(case_id) > 1})
    if duplicates:
        errors.append(f"duplicate case ids: {', '.join(duplicates)}")
    expected = [f"B{index:02d}" for index in range(1, len(cases) + 1)]
    if ids != expected:
        errors.append(f"case ids are not sequential B01..B{len(cases):02d}")
    files = [str(case.get("file", "")) for case in cases]
    duplicate_files = sorted({name for name in files if files.count(name) > 1})
    if duplicate_files:
        errors.append(f"duplicate sample files: {', '.join(duplicate_files)}")
    if sample_files is not None:
        missing = sorted(set(files) - sample_files)
        if missing:
            errors.append(f"missing sample files: {', '.join(missing)}")
        unreferenced = sorted(sample_files - set(files))
        if unreferenced:
            errors.append(f"unreferenced sample files: {', '.join(unreferenced)}")
    return errors


def self_test() -> int:
    good = (
        "TITLE: Test\nSTYLE: German rap, Boom-Bap, 90 BPM\nEXCLUDE: trap, autotune\n\n"
        "[Verse 1]\n" + "\n".join(f"Zeile {i} im Test" for i in range(1, 5)) + "\n\n"
        "[Hook]\nHook eins\nHook zwei\n\n"
        "[Verse 2]\n" + "\n".join(f"Andere {i} im Test" for i in range(1, 5)) + "\n\n"
        "[Hook]\nHook eins\nHook zwei\n\n"
        "EVIDENCE:\nreferences read: craft, delivery, rap\ndelivery map: uniform\nchecker: passed\n"
    )
    case = {
        "id": "T01",
        "file": "samples/T01.txt",
        "sections": [["Verse 1", 4], ["Hook", 2], ["Verse 2", 4], ["Hook", 2]],
        "bpm": 90,
        "required": ["Test"],
        "repeat_hook": True,
    }
    assert check_case(case, good) == [], check_case(case, good)
    hook_errors = check_case(case, good.replace("Hook zwei", "Hook drei", 1))
    assert any("hook" in e.lower() for e in hook_errors), "hook mismatch missed"
    bpm_errors = check_case(case, good.replace("90 BPM", "80 BPM"))
    assert any("BPM" in e for e in bpm_errors), "bpm mismatch missed"
    required_errors = check_case(case, good.replace("Test", "Probe"))
    assert any("missing required" in e.lower() for e in required_errors), "required word missed"
    line_errors = check_case(case, good.replace("Zeile 4 im Test\n", ""))
    assert any("line count" in e.lower() for e in line_errors), "line count missed"
    forbidden_errors = check_case({**case, "forbidden_words": ["Zeile"]}, good)
    assert any("forbidden" in e.lower() for e in forbidden_errors), forbidden_errors
    assert check_case({**case, "forbidden_words": ["verboten"]}, good) == []
    range_errors = check_case({**case, "char_range": [1, 20]}, good)
    assert any("char range" in e.lower() for e in range_errors), range_errors
    assert check_case({**case, "char_range": [1, 10000]}, good) == []
    no_checker = good.replace("checker: passed\n", "")
    assert any("evidence missing checker" in e for e in check_case(case, no_checker))
    assert check_case({**case, "evidence": ["references", "delivery"]}, no_checker) == []

    manifest = {
        "cases": [
            {"id": "B01", "file": "samples/B01.txt"},
            {"id": "B02", "file": "samples/B02.txt"},
        ]
    }
    two_files = {"samples/B01.txt", "samples/B02.txt"}
    assert manifest_errors(manifest, two_files) == []
    duplicate_id = {"cases": [manifest["cases"][0], {**manifest["cases"][1], "id": "B01"}]}
    assert any("duplicate case ids" in e for e in manifest_errors(duplicate_id, two_files))
    duplicate_file = {
        "cases": [manifest["cases"][0], {**manifest["cases"][1], "file": "samples/B01.txt"}]
    }
    assert any("duplicate sample files" in e for e in manifest_errors(duplicate_file, two_files))
    unordered = {"cases": [manifest["cases"][1], manifest["cases"][0]]}
    assert any("sequential" in e for e in manifest_errors(unordered, two_files))
    missing = manifest_errors(manifest, {"samples/B01.txt"})
    assert any("missing sample files" in e for e in missing)
    unreferenced = manifest_errors(manifest, two_files | {"samples/B03.txt"})
    assert any("unreferenced sample files" in e for e in unreferenced)
    print("self-test ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    data = json.loads((SAMPLES / "briefs.json").read_text(encoding="utf-8"))
    sample_files = {
        path.relative_to(SAMPLES).as_posix() for path in (SAMPLES / "samples").glob("*.txt")
    }
    failures = [f"manifest: {err}" for err in manifest_errors(data, sample_files)]
    for case in data["cases"]:
        path = SAMPLES / case["file"]
        if not path.is_file():
            continue  # reported by manifest_errors
        text = path.read_text(encoding="utf-8")
        for err in check_case(case, text):
            failures.append(f"{case['id']}: {err}")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"brief compliance ok: {len(data['cases'])} cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
