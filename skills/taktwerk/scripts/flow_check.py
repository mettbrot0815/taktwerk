#!/usr/bin/env python3
"""Estimate lyric density against a tempo and a chosen vocal pocket.

Usage:
  python flow_check.py --bpm 90 --profile boom-bap-relaxed verse.txt
  python flow_check.py --bpm 90 --profile boom-bap-technical --bars 16 verse.txt
  python flow_check.py --bpm 140 --profile trap-conversational song.txt
  python flow_check.py --bpm 90 --target-sps 6.2 --bars-per-line 0.5 verse.txt
  python flow_check.py --bpm 90 --syllables-per-bar 16 verse.txt
  python flow_check.py --json --bpm 90 verse.txt
  python flow_check.py --self-test

The checker estimates syllables per second from an approximate syllable count
and the seconds available in each line's bar allocation. Profiles are editorial
starting points, not genre standards. It warns only on outliers more than
TOLERANCE_SPS (1.5 syllables/s) outside the selected target; lines inside that
band are normal variation, because syllable counts are approximate and pockets
overlap. It cannot hear stress placement, subdivision, syncopation, breath, or
whether the performer sits ahead of or behind the beat. A warning means
"perform this line", not "rewrite it".

The legacy --syllables-per-bar option is an explicit fixed-capacity override.
Stdlib only; Python 3.12+.
"""

import contextlib
import io
import json
import math
import re
import sys
import tempfile
from pathlib import Path

import check_song

# Working targets derived from the repo's own illustrative syllables/bar ranges.
# They are transparent editorial presets, not measured German-rap norms.
# A line warns only when it is more than TOLERANCE_SPS away from the target:
# 1.5 syllables/s is wide enough to absorb approximate syllable counts,
# pocket overlap and one contrasting pocket, and narrow enough to catch a
# spoken 4-syllable hook line in a 12-syllable bar or a line that cannot fit.
TOLERANCE_SPS = 1.5
PROFILES = {
    "boom-bap-relaxed": 4.5,  # ~12 syllables/bar at 90 BPM
    "boom-bap-technical": 6.0,  # ~16 syllables/bar at 90 BPM
    "boom-bap-dense": 7.5,  # ~20 syllables/bar at 90 BPM
    "trap-half-time": 7.0,  # ~12 syllables/bar at 140 BPM
    "trap-conversational": 8.17,  # ~14 syllables/bar at 140 BPM
    "trap-fast": 11.08,  # ~19 syllables/bar at 140 BPM
}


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
    text: str,
    bpm: float,
    meter: tuple[int, int],
    target_sps: float,
    bars_per_line: float,
) -> tuple[list[dict], float]:
    song = check_song.parse(text)
    sections = check_song.sections(song["lyrics"])
    seconds = bar_seconds(bpm, meter)
    allocated_seconds = seconds * bars_per_line
    capacity = target_sps * allocated_seconds
    cursor = 1.0
    report_sections = []
    for name, lines in sections:
        section = {"name": name or "(untagged)", "lines": []}
        for line in lines:
            line = line.strip()
            if not line or line.startswith(("[", "(")):
                continue
            count = check_song.syllables(line)
            rate = count / allocated_seconds if allocated_seconds > 0 else 0.0
            bars_required = count / (target_sps * seconds) if target_sps > 0 else 0.0
            start = cursor
            section["lines"].append(
                {
                    "bar": round(start, 2),
                    "seconds": round((start - 1) * seconds, 2),
                    "syllables": count,
                    "syllables_per_second": round(rate, 2),
                    "capacity_syllables": round(capacity, 1),
                    "bars_required": round(bars_required, 2),
                    # Kept for consumers of the earlier JSON shape.
                    "needed_bars": math.ceil(bars_required) if bars_required else 0,
                    "line": line,
                }
            )
            cursor += bars_per_line
        report_sections.append(section)
    return report_sections, seconds


def target_warnings(sections: list[dict], bars: int, bars_per_line: float) -> list[str]:
    verse_sections = [s for s in sections if s["name"].lower().startswith(("verse", "strophe"))]
    if not verse_sections:
        return [f"--bars {bars}: no verse section found"]
    warnings = []
    for section in verse_sections:
        actual = len(section["lines"]) * bars_per_line
        if abs(actual - bars) > 0.0001:
            warnings.append(f"[{section['name']}] is {actual:g} bar(s); target {bars}")
    return warnings


def report(
    text: str,
    label: str,
    bpm: float,
    meter: tuple[int, int],
    target_sps: float,
    profile: str,
    bars_per_line: float,
    as_json: bool,
    bars: int | None = None,
    legacy_syllables_per_bar: int | None = None,
) -> int:
    sections, seconds = estimate(text, bpm, meter, target_sps, bars_per_line)
    allocated_seconds = seconds * bars_per_line
    capacity = target_sps * allocated_seconds
    warnings = []
    for section in sections:
        for item in section["lines"]:
            rate = item["syllables_per_second"]
            direction = _density_direction(rate, target_sps)
            if direction:
                warnings.append(
                    f"[{section['name']}] line {item['line']!r} estimates "
                    f"{rate:.2f} syllables/s ({direction} the {target_sps:.2f} target by "
                    f"more than the {TOLERANCE_SPS:g} syllables/s tolerance); "
                    f"profile {profile!r} is an editorial pocket, not a rule"
                )
    if bars is not None:
        warnings.extend(target_warnings(sections, bars, bars_per_line))
    # No lyric lines (empty file or metadata only) is an error, not a pass:
    # without this the report prints a vacuous "every line is within target"
    # and exits 0, which an automated caller reads as a passed check.
    no_lyrics = sum(len(section["lines"]) for section in sections) == 0
    if as_json:
        print(
            json.dumps(
                {
                    "path": label,
                    "bpm": bpm,
                    "meter": f"{meter[0]}/{meter[1]}",
                    "bar_seconds": round(seconds, 3),
                    "profile": profile,
                    "target_syllables_per_second": target_sps,
                    "tolerance_syllables_per_second": TOLERANCE_SPS,
                    "band_syllables_per_second": [
                        round(max(0.0, target_sps - TOLERANCE_SPS), 2),
                        round(target_sps + TOLERANCE_SPS, 2),
                    ],
                    "bars_per_line": bars_per_line,
                    "capacity_syllables": round(capacity, 1),
                    "legacy_syllables_per_bar": legacy_syllables_per_bar,
                    "bars_target": bars,
                    "error": "no lyrics" if no_lyrics else None,
                    "sections": sections,
                    "warnings": warnings,
                    "limitations": [
                        "syllable counts are approximate",
                        "stress, syncopation, subdivisions and performance are not analysed",
                    ],
                },
                ensure_ascii=False,
            )
        )
        return 1 if no_lyrics else 0
    if no_lyrics:
        for warning in warnings:
            print(f"  warn  {warning}")
        print(f"{label}: ERROR no lyrics (nothing to estimate)", file=sys.stderr)
        return 1
    print(
        f"{label}: {bpm:g} BPM, {meter[0]}/{meter[1]}, bar {seconds:.2f} s, "
        f"{bars_per_line:g} bar/line, {allocated_seconds:.2f} s allocated"
    )
    print(
        f"  profile {profile}: {target_sps:.2f} syllables/s "
        f"(outliers beyond ±{TOLERANCE_SPS:g}; about {capacity:.1f} syllables in this allocation)"
    )
    for section in sections:
        print(f"[{section['name']}]")
        for item in section["lines"]:
            print(
                f"  bar {item['bar']:>5}  {item['seconds']:>6.2f}s  "
                f"{item['syllables']:>2} syll  "
                f"{item['syllables_per_second']:>4.1f} syll/s  "
                f"{item['line']}"
            )
    for warning in warnings:
        print(f"  warn  {warning}")
    if not warnings:
        print(
            f"  every line is within ±{TOLERANCE_SPS:g} syllables/s of the selected density target"
        )
    print("  estimate only; the ear and the take decide.")
    return 0


def self_test() -> int:
    assert abs(bar_seconds(90, (4, 4)) - 2.6667) < 0.001
    assert abs(bar_seconds(120, (3, 4)) - 1.5) < 0.001
    assert abs(bar_seconds(140, (4, 4)) - (240 / 140)) < 0.001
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
        "EXCLUDE: pop\n\n"
        "[Verse 1]\n"
        "Ich zähl die Stunden bis der Morgen kommt\n"
        "Ich zähl die Stunden bis der Morgen kommt\n"
        "Ich zähl die Stunden bis der Morgen kommt\n"
        "Ich zähl die Stunden bis der Morgen kommt\n\n"
        "[End]\n"
    )
    relaxed_sps = PROFILES["boom-bap-relaxed"]
    sections, seconds = estimate(text, 90, (4, 4), relaxed_sps, 1.0)
    assert seconds > 2.6
    assert len(sections[0]["lines"]) == 4
    first = sections[0]["lines"][0]
    assert first["syllables"] == 10
    assert first["bars_required"] < 1.0

    # A faster tempo shortens the available seconds; a tempo-aware profile
    # expresses a correspondingly faster pocket in syllables per second.
    trap_sps = PROFILES["trap-half-time"]
    sections, fast_seconds = estimate(text, 140, (4, 4), trap_sps, 1.0)
    assert fast_seconds < seconds
    assert abs(trap_sps * fast_seconds - 12.0) < 0.05

    long_line = "Ich zähl die Stunden bis der Morgen kommt und noch einen Tag"
    sections, _ = estimate(
        text.replace("Ich zähl die Stunden bis der Morgen kommt", long_line, 1),
        90,
        (4, 4),
        relaxed_sps,
        1.0,
    )
    assert sections[0]["lines"][0]["bars_required"] > 1.0
    assert target_warnings(sections, 4, 1.0) == []
    assert target_warnings(sections, 8, 1.0)

    sections, _ = estimate(text, 90, (4, 4), relaxed_sps, 0.5)
    assert sections[0]["lines"][0]["bars_required"] > 0.5
    assert _density_warnings(sections, relaxed_sps)

    # Empty and metadata-only inputs fail with exit 1 and no vacuous pass
    # line; JSON mode reports the same as an "error" field.
    with tempfile.TemporaryDirectory() as td:
        empty = Path(td) / "empty.txt"
        empty.write_text("", encoding="utf-8")
        meta_only = Path(td) / "meta.txt"
        meta_only.write_text("TITLE: Nur Titel\n", encoding="utf-8")
        for path in (empty, meta_only):
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = main(["--bpm", "88", str(path)])
            assert code == 1, path
            assert "no lyrics" in err.getvalue()
            assert "every line is within" not in out.getvalue()
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--json", "--bpm", "88", str(empty)])
        assert code == 1
        assert json.loads(out.getvalue())["error"] == "no lyrics"
        # --bars warnings survive the no-lyrics path in text mode too.
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--bpm", "88", "--bars", "16", str(empty)])
        assert code == 1
        assert "no verse section found" in out.getvalue()
        # Both sides of the target warn: a short line is under-density too.
        short_line = "Ich zähle bis zum Morgen"
        short_text = text.replace("Ich zähl die Stunden bis der Morgen kommt", short_line, 1)
        short_sections, _ = estimate(short_text, 90, (4, 4), relaxed_sps, 1.0)
        short_rate = short_sections[0]["lines"][0]["syllables_per_second"]
        assert 2.6 <= short_rate <= 3.0, short_rate
        short_file = Path(td) / "short.txt"
        short_file.write_text(short_text, encoding="utf-8")
        base_line = "Ich zähl die Stunden bis der Morgen kommt"
        # The 10-syllable baseline (3.75 syll/s) is inside the 4.50 ± 1.5 band;
        # only the short line (under 3.0 syll/s) is an outlier.
        assert _density_warnings(short_sections, relaxed_sps) == [short_line]
        clean_text = text.replace(base_line, base_line + " und geh")
        clean_sections, _ = estimate(clean_text, 90, (4, 4), relaxed_sps, 1.0)
        assert clean_sections[0]["lines"][0]["syllables"] == 12
        assert _density_warnings(clean_sections, relaxed_sps) == []
        # Band edges: 16 syllables/bar at 90 BPM (6.00 syll/s) is at the top
        # edge of relaxed and stays quiet; 18 (6.75) and 4 (1.50) are outliers.
        assert _density_direction(6.0, relaxed_sps) is None, _density_direction(6.0, relaxed_sps)
        assert _density_direction(3.0, relaxed_sps) is None
        assert _density_direction(6.75, relaxed_sps) == "over"
        assert _density_direction(1.5, relaxed_sps) == "under"
        assert _density_direction(4.5, relaxed_sps) is None
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--bpm", "90", "--profile", "boom-bap-relaxed", str(short_file)])
        assert code == 0, err.getvalue()
        assert "under the 4.50 target by more than the 1.5 syllables/s tolerance" in (
            out.getvalue()
        ), out.getvalue()
        # Regression pin for the shipped Kaliber example (present only in a
        # repository checkout; package installs skip this block): with the
        # default relaxed profile, only the two short spoken hook lines are
        # outliers, not the 12-16 syllable narrative verses.
        fixture = Path(__file__).resolve().parents[3] / "examples" / "example-de.txt"
        if fixture.is_file():
            content, note = check_song.read_text(fixture)
            assert content is not None, note
            example_sections, _ = estimate(content, 90, (4, 4), relaxed_sps, 1.0)
            outliers = _density_warnings(example_sections, relaxed_sps)
            assert outliers == ["Sie liegt noch da", "Sein Zettel bleibt hier"], outliers
        # --rap belongs to check_song.py; an unknown option is rejected, not a no-op.
        ok = Path(td) / "ok.txt"
        ok.write_text(text, encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--rap", "--bpm", "90", str(ok)])
        assert code == 2, err.getvalue()
        assert "unknown option '--rap'" in err.getvalue(), err.getvalue()
    print("self-test ok")
    return 0


def _density_direction(
    rate: float, target_sps: float, tolerance_sps: float = TOLERANCE_SPS
) -> str | None:
    if rate > target_sps + tolerance_sps + 0.0001:
        return "over"
    if rate < target_sps - tolerance_sps - 0.0001:
        return "under"
    return None


def _density_warnings(sections: list[dict], target_sps: float) -> list[str]:
    return [
        item["line"]
        for section in sections
        for item in section["lines"]
        if _density_direction(item["syllables_per_second"], target_sps)
    ]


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
        print("\nProfiles (warnings only beyond ±1.5 syllables/s):")
        for name, rate in PROFILES.items():
            print(f"  {name}: {rate:.2f} syllables/s")
        return 0
    if "--self-test" in argv:
        return self_test()

    as_json = False
    bpm = 90.0
    meter_text = "4/4"
    profile = "boom-bap-relaxed"
    target_sps = None
    legacy_syllables_per_bar = None
    bars_per_line = 1.0
    bars = None
    paths: list[str] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--json":
            as_json = True
            i += 1
            continue
        if arg in (
            "--bpm",
            "--meter",
            "--profile",
            "--target-sps",
            "--syllables-per-bar",
            "--bars-per-line",
            "--bars",
        ):
            if i + 1 >= len(argv):
                print(f"{arg} needs a value", file=sys.stderr)
                return 2
            value = argv[i + 1]
            try:
                if arg == "--bpm":
                    bpm = float(value)
                elif arg == "--meter":
                    meter_text = value
                elif arg == "--profile":
                    profile = value
                elif arg == "--target-sps":
                    target_sps = float(value)
                elif arg == "--syllables-per-bar":
                    legacy_syllables_per_bar = int(value)
                elif arg == "--bars":
                    bars = int(value)
                else:
                    bars_per_line = float(value)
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
    if (
        not math.isfinite(bpm)
        or bpm <= 0
        or not math.isfinite(bars_per_line)
        or bars_per_line <= 0
        or (
            target_sps is not None
            and (not math.isfinite(target_sps) or target_sps < 0.1 or target_sps > 50.0)
        )
        or (bars is not None and bars <= 0)
    ):
        print(
            "bpm, density (0.1-50 syllables/s), bars-per-line and bars must be "
            "positive finite values",
            file=sys.stderr,
        )
        return 2
    if profile not in PROFILES:
        print(f"unknown profile {profile!r}; choose from {', '.join(PROFILES)}", file=sys.stderr)
        return 2
    if legacy_syllables_per_bar is not None and (
        legacy_syllables_per_bar <= 0 or target_sps is not None
    ):
        print(
            "--syllables-per-bar must be positive and cannot be combined with --target-sps",
            file=sys.stderr,
        )
        return 2

    missing = [path for path in paths if not Path(path).exists()]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    try:
        meter = parse_meter(meter_text)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 2

    if legacy_syllables_per_bar is not None:
        target_sps = legacy_syllables_per_bar / bar_seconds(bpm, meter)
        profile_label = f"legacy:{legacy_syllables_per_bar}-syllables-per-bar"
    elif target_sps is not None:
        profile_label = "custom"
    else:
        target_sps = PROFILES[profile]
        profile_label = profile

    exit_code = 0
    for raw in paths:
        path = Path(raw)
        content, note = check_song.read_text(path)
        if content is None:
            print(f"{path}: ERROR {note}", file=sys.stderr)
            exit_code = 1
            continue
        exit_code = max(
            exit_code,
            report(
                content,
                str(path),
                bpm,
                meter,
                target_sps,
                profile_label,
                bars_per_line,
                as_json,
                bars,
                legacy_syllables_per_bar,
            ),
        )
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
