#!/usr/bin/env python3
"""Validate a jobs.json render package before handing it to someone else.

Usage:
  python check_jobs.py [--strict] jobs.json [more.json ...]
  python check_jobs.py --self-test

A package is a JSON array of jobs. Every job needs order, id, title, style,
lyrics, model and settings; negative_style, source and optional are optional.
Source paths are relative to the jobs file. Text fields are checked with the
same rules as check_song.py, so one validator cannot pass what the other fails.
--strict treats warnings as failure; use it to accept a handoff.

Exit code 0 = no errors (warnings allowed), 1 = errors, 2 = bad usage.
Stdlib only; Python 3.12+. Needs check_song.py in the same folder.
"""

import json
import re
import sys
import tempfile
from pathlib import Path

import check_song

MODELS = {"v6", "v6.1", "v6-wild", "v6.1-wild", "v6-mini"}
REQUIRED = ("order", "id", "title", "style", "lyrics", "model", "settings")
OPTIONAL = ("negative_style", "source", "optional")
SETTINGS_RANGES = {"variety": (0, 4), "weirdness": (0, 100), "style_influence": (0, 100)}
SETTINGS_KEYS = (*SETTINGS_RANGES, "max_mode")
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def normalize(text: str) -> str:
    return " ".join(text.split())


def documented_models(path: Path) -> set[str]:
    """Read model labels from the first column of the Suno model table."""
    labels: set[str] = set()
    in_models = False
    for line in path.read_text("utf-8").splitlines():
        if line.startswith("## 1. Models and plans"):
            in_models = True
            continue
        if in_models and line.startswith("## "):
            break
        if in_models and line.startswith("|"):
            first = line.strip("|").split("|", 1)[0].strip()
            if first.startswith("`") and first.endswith("`"):
                labels.add(first.strip("`"))
    return labels


def no_duplicates(pairs: list[tuple[str, object]]) -> dict:
    data: dict = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"duplicate key {key!r}")
        data[key] = value
    return data


def load(path: Path) -> tuple[object, str, str]:
    raw, note = check_song.read_text(path)
    if raw is None:
        return None, note or "cannot read", ""
    try:
        return json.loads(raw, object_pairs_hook=no_duplicates), "", note or ""
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", ""
    except ValueError as exc:
        return None, f"invalid JSON: {exc}", ""


def looks_like_song(text: str) -> bool:
    return any(
        line.strip().upper().startswith(("TITLE:", "STYLE:", "EXCLUDE:"))
        for line in text.splitlines()
    )


def check_source(job: dict, base: Path, errors: list[str], warnings: list[str]) -> None:
    if "source" not in job:
        warnings.append("no source; add the lyric file so the package has provenance")
        return
    source = job["source"]
    if not isinstance(source, str) or not source.strip():
        errors.append("source must be a non-empty string")
        return
    path = Path(source)
    if path.is_absolute():
        errors.append("source must be relative to the jobs file")
        return
    try:
        target = (base / path).resolve()
        root = base.resolve()
    except OSError as exc:
        errors.append(f"source path invalid: {source} ({exc})")
        return
    if target != root and root not in target.parents:
        errors.append(f"source {source!r} leaves the package folder")
        return
    if not target.is_file():
        errors.append(f"source not found: {source}")
        return
    text, note = check_song.read_text(target)
    if text is None:
        errors.append(f"source unreadable: {source} ({note})")
        return
    if note:
        warnings.append(f"source {source!r} read as {note}; re-save it as UTF-8")
    if not text.strip():
        errors.append(f"source is empty: {source}")
        return
    if not looks_like_song(text):
        return

    song = check_song.parse(text)
    for field, key, label in (
        ("title", "title", "title"),
        ("style", "style", "style"),
    ):
        want = job.get(key)
        got = song[field]
        if isinstance(want, str) and got.strip() and got.strip() != want.strip():
            warnings.append(f"source {label} differs from the job; update the source or the job")
    if "negative_style" in job:
        want = job["negative_style"]
        got = song["exclude"]
        if isinstance(want, str) and got.strip() and got.strip() != want.strip():
            warnings.append(
                "source negative_style differs from the job; update the source or the job"
            )
    want_lyrics = job.get("lyrics")
    got_lyrics = song["lyrics"]
    if (
        isinstance(want_lyrics, str)
        and got_lyrics
        and normalize(got_lyrics) != normalize(want_lyrics)
    ):
        warnings.append("source lyrics differ from the job; update the source or the job")


def validate_settings(job: dict, errors: list[str], warnings: list[str]) -> None:
    if "settings" not in job:
        return
    settings = job["settings"]
    if not isinstance(settings, dict):
        errors.append("settings must be an object")
        return
    for key in SETTINGS_KEYS:
        if key not in settings:
            errors.append(f"settings missing {key!r}")
    for key, (low, high) in SETTINGS_RANGES.items():
        if key not in settings:
            continue
        value = settings[key]
        if isinstance(value, bool) or not isinstance(value, int):
            errors.append(f"settings.{key} must be an integer {low}-{high}")
        elif not low <= value <= high:
            errors.append(f"settings.{key}={value} outside {low}-{high}")
    if "max_mode" in settings and not isinstance(settings["max_mode"], bool):
        errors.append("settings.max_mode must be true or false")
    for key in sorted(set(settings) - set(SETTINGS_KEYS)):
        warnings.append(f"settings has unknown key {key!r}; ignored")


def validate_job(
    job: dict,
    base: Path,
    seen_ids: set[str],
    seen_orders: set[int],
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for key in REQUIRED:
        if key not in job:
            errors.append(f"missing key {key!r}")
    for key in sorted(set(job) - set(REQUIRED) - set(OPTIONAL)):
        errors.append(f"unknown key {key!r}; typo?")

    order = job.get("order")
    if "order" in job:
        if isinstance(order, bool) or not isinstance(order, int) or order < 1:
            errors.append("order must be an integer >= 1")
        elif order in seen_orders:
            errors.append(f"duplicate order {order}")
        else:
            seen_orders.add(order)

    jid = job.get("id")
    if "id" in job:
        if not isinstance(jid, str) or not jid:
            errors.append("id must be a non-empty string")
        elif len(jid) > 80:
            errors.append(f"id {len(jid)} chars > 80")
        elif not ID_RE.fullmatch(jid):
            errors.append("id must be lowercase kebab-case: a-z, 0-9, single hyphens")
        elif jid in seen_ids:
            errors.append(f"duplicate id {jid!r}")
        else:
            seen_ids.add(jid)

    title = job.get("title")
    if "title" in job:
        if not isinstance(title, str) or not title.strip():
            errors.append("title must be a non-empty string")
        elif "\n" in title or "\r" in title:
            errors.append("title must be one line")

    style = job.get("style")
    if "style" in job:
        if not isinstance(style, str) or not style.strip():
            errors.append("style must be a non-empty string")
        elif "\n" in style or "\r" in style:
            errors.append("style must be one line")

    lyrics = job.get("lyrics")
    if "lyrics" in job:
        if not isinstance(lyrics, str) or not lyrics.strip():
            errors.append("lyrics must be a non-empty string")
        elif any(
            line.strip().upper().startswith(("TITLE:", "STYLE:", "EXCLUDE:"))
            for line in lyrics.splitlines()
        ):
            errors.append("lyrics must not contain TITLE:/STYLE:/EXCLUDE: lines")

    model = job.get("model")
    if "model" in job:
        if not isinstance(model, str):
            errors.append("model must be a string")
        elif model not in MODELS:
            errors.append(f"model {model!r} not one of {', '.join(sorted(MODELS))}")
        elif model in {"v6.1", "v6.1-wild"}:
            warnings.append(
                f"model {model!r}: own v6.1 runs stacked stadium-choir/hall hooks "
                "(4/10 clean after hardening vs 10/10 on v6); prefer v6 for a dry "
                "single lead"
            )

    validate_settings(job, errors, warnings)

    if "negative_style" in job:
        negative = job["negative_style"]
        if not isinstance(negative, str):
            errors.append("negative_style must be a string")
        elif "\n" in negative or "\r" in negative:
            errors.append("negative_style must be one line")
    if "optional" in job and not isinstance(job["optional"], bool):
        errors.append("optional must be true or false")

    check_source(job, base, errors, warnings)

    negative = job.get("negative_style", "")
    text_ready = (
        isinstance(title, str)
        and bool(title.strip())
        and "\n" not in title
        and "\r" not in title
        and isinstance(style, str)
        and bool(style.strip())
        and "\n" not in style
        and "\r" not in style
        and isinstance(lyrics, str)
        and bool(lyrics.strip())
        and not any(
            line.strip().upper().startswith(("TITLE:", "STYLE:", "EXCLUDE:"))
            for line in lyrics.splitlines()
        )
        and isinstance(negative, str)
        and "\n" not in negative
        and "\r" not in negative
    )
    if text_ready:
        text = f"TITLE: {title}\nSTYLE: {style}\nEXCLUDE: {negative}\n\n{lyrics}\n"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "job.txt"
            path.write_text(text, encoding="utf-8")
            text_errors, text_warnings = check_song.check(path)
        errors.extend(text_errors)
        warnings.extend(text_warnings)

    return errors, warnings


def validate_jobs(
    data: object, base: Path
) -> tuple[list[str], list[str], list[tuple[str, list[str], list[str]]]]:
    if not isinstance(data, list):
        return (
            [f"top level must be a JSON array of jobs, got {type(data).__name__}"],
            [],
            [],
        )
    if not data:
        return ["no jobs; an empty package renders nothing"], [], []

    jobs = [job for job in data if isinstance(job, dict)]
    optional_flags = [job.get("optional") is True for job in jobs]
    mixed_optional = any(optional_flags) and not all(optional_flags)
    seen_ids: set[str] = set()
    seen_orders: set[int] = set()
    reports: list[tuple[str, list[str], list[str]]] = []

    for number, job in enumerate(data, 1):
        if not isinstance(job, dict):
            reports.append((f"job {number}", [f"expected an object, got {type(job).__name__}"], []))
            continue
        errors, warnings = validate_job(job, base, seen_ids, seen_orders)
        if mixed_optional and job.get("optional") is True:
            warnings.append("optional job in a file with required jobs; keep experiments separate")
        jid = job.get("id")
        label = f"job {number}"
        if isinstance(jid, str) and jid:
            label += f" {jid!r}"
        reports.append((label, errors, warnings))

    file_warnings: list[str] = []
    orders = [
        job["order"]
        for job in jobs
        if isinstance(job.get("order"), int) and not isinstance(job.get("order"), bool)
    ]
    if orders != sorted(orders):
        file_warnings.append("jobs are not sorted by order; sort them before handoff")
    return [], file_warnings, reports


def report_file(path: Path) -> tuple[int, int]:
    data, problem, note = load(path)
    if problem:
        print(f"{path}: ERROR {problem}")
        return 1, 0

    file_errors, file_warnings, reports = validate_jobs(data, path.parent)
    count = len(reports)
    print(f"{path}: {count} job{'s' if count != 1 else ''}")
    total_errors = len(file_errors)
    total_warnings = len(file_warnings) + (1 if note else 0)
    for error in file_errors:
        print(f"  ERROR {error}")
    for warning in file_warnings:
        print(f"  warn  {warning}")
    if note:
        print(f"  warn  read as {note}; re-save the file as UTF-8")

    for label, errors, warnings in reports:
        total_errors += len(errors)
        total_warnings += len(warnings)
        if not errors and not warnings:
            print(f"  {label}: ok")
            continue
        parts = []
        if errors:
            parts.append(f"{len(errors)} error{'s' if len(errors) != 1 else ''}")
        if warnings:
            parts.append(f"{len(warnings)} warning{'s' if len(warnings) != 1 else ''}")
        print(f"  {label}: {', '.join(parts)}")
        for error in errors:
            print(f"    ERROR {error}")
        for warning in warnings:
            print(f"    warn  {warning}")

    if total_errors or total_warnings:
        print(
            f"  {total_errors} error{'s' if total_errors != 1 else ''}, "
            f"{total_warnings} warning{'s' if total_warnings != 1 else ''}"
        )
    else:
        print("  package clean")
    return (1 if total_errors else 0), total_warnings


def self_test() -> int:
    style = (
        "English vocals, indie folk at 96 BPM, acoustic guitar, upright bass, "
        "brushed drums, close male vocal, warm room, live band, intimate mix, "
        "1970s folk rock"
    )
    lyrics = (
        "[Verse 1]\n"
        "The door is open and the room is cold\n"
        "A chair still holds your coat\n"
        "The kettle ticks and the window shakes\n"
        "I count the cars that never stop\n"
        "Your cup is on the table\n"
        "The sugar has gone hard\n\n"
        "[Chorus]\n"
        "We go down to the river\n"
        "We go down to the river\n"
        "We go down to the river\n"
        "We go down to the river\n\n"
        "[Verse 2]\n"
        "The lamp is out and the stairs are steep\n"
        "Your name is chalk on the kitchen wall\n"
        "I fold the map and I lock the door\n"
        "I leave the light on in the hall\n"
        "The garden gate is swinging\n"
        "The papers in the yard\n\n"
        "[Chorus]\n"
        "We go down to the river\n"
        "We go down to the river\n"
        "We go down to the river\n"
        "We go down to the river\n\n"
        "[Bridge]\n"
        "I keep the key under the stone\n"
        "I keep your number in my hand\n"
        "I know the road back to your house\n"
        "I know you will not understand\n\n"
        "[Chorus]\n"
        "We go down to the river\n"
        "We go down to the river\n"
        "We go down to the river\n"
        "We go down to the river\n\n"
        "[End]\n"
    )
    good = {
        "order": 1,
        "id": "river-song",
        "title": "Down to the River",
        "style": style,
        "negative_style": "pop, autotune",
        "lyrics": lyrics,
        "source": "lyrics/river-song.txt",
        "model": "v6",
        "settings": {
            "variety": 0,
            "weirdness": 50,
            "style_influence": 60,
            "max_mode": False,
        },
        "optional": False,
    }
    source_text = (
        f"TITLE: {good['title']}\nSTYLE: {style}\nEXCLUDE: {good['negative_style']}\n\n{lyrics}\n"
    )

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "lyrics").mkdir()
        (root / "lyrics" / "river-song.txt").write_text(source_text, encoding="utf-8")

        file_errors, file_warnings, reports = validate_jobs([good], root)
        assert not file_errors, file_errors
        assert not file_warnings, file_warnings
        assert len(reports) == 1, reports
        _, errors, warnings = reports[0]
        assert not errors, errors
        assert not warnings, warnings

        _, _, reports = validate_jobs([good, dict(good)], root)
        combined = reports[0][1] + reports[1][1]
        assert any("duplicate id" in e for e in combined), combined
        assert any("duplicate order" in e for e in combined), combined

        _, _, reports = validate_jobs([dict(good, model="v5")], root)
        assert any("model" in e for e in reports[0][1]), reports[0][1]

        for model in sorted(MODELS):
            _, _, reports = validate_jobs([dict(good, model=model)], root)
            assert not reports[0][1], (model, reports[0][1])

        for model in ("v6.1", "v6.1-wild"):
            _, _, reports = validate_jobs([dict(good, model=model)], root)
            assert any("stadium-choir" in w for w in reports[0][2]), (model, reports[0][2])
        _, _, reports = validate_jobs([dict(good, model="v6")], root)
        assert not any("stadium-choir" in w for w in reports[0][2]), reports[0][2]

        risky_style = (
            "German vocals, dark trap at 140 BPM, doubled vocal, gang vocals, "
            "wide hall reverb, rapped hook, dry punchy mix"
        )
        _, _, reports = validate_jobs([dict(good, style=risky_style)], root)
        assert any("stacked-vocal cue" in w for w in reports[0][2]), reports[0][2]

        _, _, reports = validate_jobs([dict(good, style=style + ", ad-libs")], root)
        assert any("ad-libs in STYLE" in w for w in reports[0][2]), reports[0][2]

        hook_cue = lyrics.replace("[Chorus]", "[Chorus: gang vocals, hall reverb]", 1)
        _, _, reports = validate_jobs([dict(good, lyrics=hook_cue)], root)
        assert any("hook cue" in w for w in reports[0][2]), reports[0][2]

        _, _, reports = validate_jobs([dict(good, order=0)], root)
        assert any("order must be an integer >= 1" in e for e in reports[0][1]), reports[0][1]

        _, _, reports = validate_jobs([dict(good, optional="yes")], root)
        assert any("optional must be true or false" in e for e in reports[0][1]), reports[0][1]

        _, _, reports = validate_jobs([1], root)
        assert any("expected an object" in e for e in reports[0][1]), reports[0][1]

        bad_settings = {
            "variety": 5,
            "weirdness": "50",
            "style_influence": -1,
            "max_mode": "no",
        }
        _, _, reports = validate_jobs([dict(good, settings=bad_settings)], root)
        settings_errors = reports[0][1]
        assert sum(e.startswith("settings.") for e in settings_errors) == 4, settings_errors
        assert any("settings.variety=5 outside 0-4" in e for e in settings_errors), settings_errors
        _, _, reports = validate_jobs(
            [dict(good, settings=dict(good["settings"], variety=2))], root
        )
        assert not reports[0][1], reports[0][1]
        _, _, reports = validate_jobs([dict(good, settings=dict(good["settings"], extra=1))], root)
        assert any("unknown key" in w for w in reports[0][2]), reports[0][2]

        missing = {key: value for key, value in good.items() if key != "title"}
        _, _, reports = validate_jobs([missing], root)
        assert any("missing key 'title'" in e for e in reports[0][1]), reports[0][1]

        no_source = {key: value for key, value in good.items() if key != "source"}
        _, _, reports = validate_jobs([no_source], root)
        assert any("no source" in w for w in reports[0][2]), reports[0][2]

        _, _, reports = validate_jobs([dict(good, negativ_style="pop")], root)
        assert any("unknown key 'negativ_style'" in e for e in reports[0][1]), reports[0][1]

        _, _, reports = validate_jobs([dict(good, style=style + "\nno reverb")], root)
        assert any("style must be one line" in e for e in reports[0][1]), reports[0][1]
        assert not any("negation in STYLE" in w for w in reports[0][2]), reports[0][2]

        _, _, reports = validate_jobs([dict(good, lyrics=lyrics + "\nTITLE: hidden")], root)
        assert any("TITLE:/STYLE:/EXCLUDE:" in e for e in reports[0][1]), reports[0][1]

        _, _, reports = validate_jobs([dict(good, negative_style="pop\nautotune")], root)
        assert any("negative_style must be one line" in e for e in reports[0][1]), reports[0][1]

        _, _, reports = validate_jobs([dict(good, source="lyrics/missing.txt")], root)
        assert any("source not found" in e for e in reports[0][1]), reports[0][1]

        escape = dict(good, source="../outside.txt")
        pkg = root / "pkg"
        pkg.mkdir(exist_ok=True)
        (root / "outside.txt").write_text(
            source_text.replace("Down to the River", "Outside"), encoding="utf-8"
        )
        _, _, reports = validate_jobs([escape], pkg)
        assert any("leaves the package folder" in e for e in reports[0][1]), reports[0][1]

        absolute = str(root / "lyrics" / "river-song.txt")
        _, _, reports = validate_jobs([dict(good, source=absolute)], root)
        assert any("source must be relative" in e for e in reports[0][1]), reports[0][1]

        long_exclude = ", ".join(["pop"] * 80)
        _, _, reports = validate_jobs([dict(good, negative_style=long_exclude)], root)
        assert any("some APIs cap at 200" in w for w in reports[0][2]), reports[0][2]

        drift = source_text.replace("TITLE: Down to the River", "TITLE: Other Song")
        (root / "lyrics" / "drift.txt").write_text(drift, encoding="utf-8")
        _, _, reports = validate_jobs([dict(good, source="lyrics/drift.txt")], root)
        assert any("source title differs" in w for w in reports[0][2]), reports[0][2]

        no_end = lyrics.replace("\n[End]\n", "\n")
        _, _, reports = validate_jobs([dict(good, lyrics=no_end)], root)
        assert any("no [End]" in w for w in reports[0][2]), reports[0][2]

        _, _, reports = validate_jobs(
            [good, dict(good, id="spare-song", order=2, optional=True)], root
        )
        assert any("optional job" in w for w in reports[1][2]), reports[1][2]

        _, file_warnings, _ = validate_jobs(
            [dict(good, order=2), dict(good, id="other-song", order=1)], root
        )
        assert any("sorted" in w for w in file_warnings), file_warnings

        file_errors, _, _ = validate_jobs({}, root)
        assert any("top level" in e for e in file_errors), file_errors
        file_errors, _, _ = validate_jobs([], root)
        assert any("no jobs" in e for e in file_errors), file_errors

        bad_json = root / "bad.json"
        bad_json.write_text("[", encoding="utf-8")
        data, problem, _ = load(bad_json)
        assert data is None and problem.startswith("invalid JSON"), problem

        dupe_json = root / "dupe.json"
        dupe_json.write_text('[{"id": "a", "id": "b"}]', encoding="utf-8")
        data, problem, _ = load(dupe_json)
        assert data is None and "duplicate key" in problem, problem

        cp_json = root / "cp1252.json"
        cp_json.write_bytes(
            json.dumps([dict(good, title="Öl")], ensure_ascii=False).encode("cp1252")
        )
        data, problem, note = load(cp_json)
        assert not problem, problem
        assert note == "Windows-1252", note

        utf16_json = root / "utf16.json"
        utf16_json.write_bytes(json.dumps(good).encode("utf-16"))
        data, problem, _ = load(utf16_json)
        assert data is None and "UTF-16" in problem, problem

        cp_source = root / "lyrics" / "cp1252.txt"
        cp_source.write_bytes(source_text.replace("Down to the River", "Öl").encode("cp1252"))
        _, _, reports = validate_jobs([dict(good, source="lyrics/cp1252.txt")], root)
        assert any("Windows-1252" in w for w in reports[0][2]), reports[0][2]

    docs = Path(__file__).resolve().parent.parent / "references" / "suno.md"
    assert docs.exists(), docs
    documented = documented_models(docs)
    assert documented == MODELS, (
        f"check_jobs.MODELS {sorted(MODELS)} != documented models {sorted(documented)}"
    )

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
    paths: list[str] = []
    strict = False
    for arg in argv:
        if arg in ("--help", "-h"):
            print(__doc__.strip())
            return 0
        if arg == "--self-test":
            return self_test()
        if arg == "--strict":
            strict = True
            continue
        if arg.startswith("-"):
            print(f"unknown option {arg!r}; see --help", file=sys.stderr)
            return 2
        paths.append(arg)
    if not paths:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    missing = [p for p in paths if not Path(p).exists()]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    results = [report_file(Path(p)) for p in paths]
    code = max(result[0] for result in results)
    if strict and any(result[1] for result in results):
        code = max(code, 1)
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
