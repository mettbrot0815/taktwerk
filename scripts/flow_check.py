#!/usr/bin/env python3
"""Estimate the bar grid for a lyric at a given tempo.

Usage:
  python flow_check.py --bpm 90 song.txt
  python flow_check.py --bpm 90 --bars 16 verse.txt
  python flow_check.py --bpm 90 --bars-per-line 0.5 song.txt
  python flow_check.py --json --bpm 90 song.txt
  python flow_check.py --self-test

This is arithmetic, not audio. It counts syllables with the same spelling
heuristic as check_song.py, places each line on a bar grid, and flags lines that
need more bars than the pocket gives them. --bars N checks each verse section
against N bars. It cannot hear the beat, the pocket, or the stress. Read the line
aloud before changing it.

Options: --bpm (default 90), --meter (default 4/4), --syllables-per-bar
(default 16), --bars-per-line (default 1.0), --bars (per-verse target).
Stdlib only; Python 3.12+.
"""

import json
import math
import re
import sys
from pathlib import Path

import check_song


def parse_meter(value: str) -> tuple[int, int]:
    match = re.fullmatch(r"(\d+)/(\d+)", value.strip())
    if not match:
        raise ValueError(f"meter must look like 4/4, got {value!r}")
    beats, unit = int(match.group(1)), int(match.group(2))
    if beats < 1 or unit not in (2, 4, 8, 16):
        raise ValueError(f"unsupported meter {value!r}")
    return beats, unit


def bar_seconds(bpm: float, meter: tuple[int, int]) -> float:
    beats, unit = meter
    return beats * (4 / unit) * 60 / bpm


def estimate(
    text: str, bpm: float, meter: tuple[int, int], syllables_per_bar: int, bars_per_line: float
):
    song = check_song.parse(text)
    sections = check_song.sections(song["lyrics"])
    seconds = bar_seconds(bpm, meter)
    cursor = 1.0
    report = []
    for name, lines in sections:
        section = {"name": name or "(untagged)", "lines": []}
        for line in lines:
            line = line.strip()
            if not line or line.startswith(("[", "(")):
                continue
            count = check_song.syllables(line)
            needed = max(1, math.ceil(count / syllables_per_bar)) if count else 0
            start = cursor
            section["lines"].append(
                {
                    "bar": round(start, 2),
                    "seconds": round((start - 1) * seconds, 2),
                    "syllables": count,
                    "needed_bars": needed,
                    "line": line,
                }
            )
            cursor += bars_per_line
        report.append(section)
    return report, seconds


def target_warnings(sections: list[dict], bars: int, per_line: float) -> list[str]:
    verse_sections = [s for s in sections if s["name"].lower().startswith("verse")]
    if not verse_sections:
        return [f"--bars {bars}: no verse section found"]
    warnings = []
    for section in verse_sections:
        actual = len(section["lines"]) * per_line
        if actual != bars:
            warnings.append(f"[{section['name']}] is {actual:g} bar(s); target {bars}")
    return warnings


def report(
    text: str,
    label: str,
    bpm: float,
    meter: tuple[int, int],
    per_bar: int,
    per_line: float,
    as_json: bool,
    bars: int | None = None,
):
    sections, seconds = estimate(text, bpm, meter, per_bar, per_line)
    warnings = []
    for section in sections:
        for item in section["lines"]:
            if item["needed_bars"] > per_line:
                warnings.append(
                    f"[{section['name']}] line {item['line']!r} needs "
                    f"{item['needed_bars']} bar(s) at {per_bar} syllables; "
                    f"the pocket gives {per_line:g}"
                )
    if bars is not None:
        warnings.extend(target_warnings(sections, bars, per_line))
    if as_json:
        print(
            json.dumps(
                {
                    "path": label,
                    "bpm": bpm,
                    "meter": f"{meter[0]}/{meter[1]}",
                    "bar_seconds": round(seconds, 3),
                    "syllables_per_bar": per_bar,
                    "bars_per_line": per_line,
                    "bars_target": bars,
                    "sections": sections,
                    "warnings": warnings,
                },
                ensure_ascii=False,
            )
        )
        return 0
    print(
        f"{label}: {bpm:g} BPM, {meter[0]}/{meter[1]}, bar {seconds:.2f} s, "
        f"{per_bar} syllables/bar, {per_line:g} bar/line"
    )
    for section in sections:
        print(f"[{section['name']}]")
        for item in section["lines"]:
            print(
                f"  bar {item['bar']:>5}  {item['seconds']:>6.2f}s  "
                f"{item['syllables']:>2} syll  {item['line']}"
            )
    for warning in warnings:
        print(f"  warn  {warning}")
    if not warnings:
        print("  every line fits the pocket at this setting")
    print("  estimate only; the ear and the take decide.")
    return 0


def self_test() -> int:
    assert abs(bar_seconds(90, (4, 4)) - 2.6667) < 0.001
    assert abs(bar_seconds(120, (3, 4)) - 1.5) < 0.001
    assert parse_meter("4/4") == (4, 4)
    assert parse_meter("3/4") == (3, 4)
    try:
        parse_meter("4/0")
    except ValueError:
        pass
    else:
        raise AssertionError("4/0 should be rejected")
    text = (
        "TITLE: Test\n"
        "STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, warm bass, "
        "clear male rap vocal, dry mix, 1990s\n"
        "EXCLUDE: trap\n\n"
        "[Verse 1]\n"
        "Ich zähl die Stunden bis der Morgen kommt\n"
        "Ich zähl die Stunden bis der Morgen kommt\n"
        "Ich zähl die Stunden bis der Morgen kommt\n"
        "Ich zähl die Stunden bis der Morgen kommt\n\n"
        "[End]\n"
    )
    sections, seconds = estimate(text, 90, (4, 4), 14, 1.0)
    assert seconds > 2.6
    assert len(sections[0]["lines"]) == 4
    assert sections[0]["lines"][0]["syllables"] == 10
    assert sections[0]["lines"][0]["needed_bars"] == 1
    long_line = "Ich zähl die Stunden bis der Morgen kommt und noch einen Tag"
    sections, _ = estimate(
        text.replace("Ich zähl die Stunden bis der Morgen kommt", long_line, 1), 90, (4, 4), 14, 1.0
    )
    assert sections[0]["lines"][0]["needed_bars"] == 2
    assert not target_warnings(sections, 4, 1.0)
    assert target_warnings(sections, 8, 1.0)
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
    as_json = "--json" in argv
    bpm = 90.0
    meter_text = "4/4"
    per_bar = 16
    per_line = 1.0
    bars = None
    paths: list[str] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--json":
            i += 1
            continue
        if arg in ("--bpm", "--meter", "--syllables-per-bar", "--bars-per-line", "--bars"):
            if i + 1 >= len(argv):
                print(f"{arg} needs a value", file=sys.stderr)
                return 2
            value = argv[i + 1]
            try:
                if arg == "--bpm":
                    bpm = float(value)
                elif arg == "--meter":
                    meter_text = value
                elif arg == "--syllables-per-bar":
                    per_bar = int(value)
                elif arg == "--bars":
                    bars = int(value)
                else:
                    per_line = float(value)
            except ValueError:
                print(f"bad value for {arg}: {value!r}", file=sys.stderr)
                return 2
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
    if bpm <= 0 or per_bar <= 0 or per_line <= 0 or (bars is not None and bars <= 0):
        print(
            "bpm, syllables-per-bar, bars-per-line and bars must be positive",
            file=sys.stderr,
        )
        return 2
    missing = [p for p in paths if not Path(p).exists()]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    try:
        meter = parse_meter(meter_text)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 2
    for raw in paths:
        path = Path(raw)
        text, note = check_song.read_text(path)
        if text is None:
            print(f"{path}: ERROR {note}", file=sys.stderr)
            continue
        report(text, str(path), bpm, meter, per_bar, per_line, as_json, bars)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
