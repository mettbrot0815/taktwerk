#!/usr/bin/env python3
"""Run the W01-W05 matched pilot: Taktwerk arm (A) vs neutral arm (B).

Standard library only. This is maintainer tooling, not part of the skill: it is
not packaged and the core scripts never import it.

Every sample gets a fresh empty temp directory, a fresh archived OpenCode
session and the same pinned model, so the only deliberate difference between the
two arms is the Taktwerk method. The briefs are copied verbatim from
`../GERMAN-RAP-QUALITY.md`; if those prompts change, this file must change too.

The CLI is called through its real executable, not the npm `.cmd` shim, so the
prompt is passed as one argument and stdout is read as UTF-8 bytes. An earlier
attempt that passed the prompt through PowerShell/`cmd` double-encoded German
umlauts; that batch was discarded as a harness defect, not as a bad result.

Usage:
    python run_pilot.py --out ../../../out/pilot
    python run_pilot.py --out ../../../out/pilot --only W01-A1,W02-B3
    python run_pilot.py --model provider/model --opencode /path/to/opencode

The free endpoint fails a lot. A failed call is retried with linear backoff and
recorded with its attempt count; a whole batch that hits its retry limit is
reported as failed, never quietly dropped.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path, PurePosixPath

RUNS = (1, 2, 3)
DEFAULT_MODEL = "opencode/deepseek-v4.1-flash-free"
ROOT = Path(__file__).resolve().parents[3]


_SKILL_PATH = re.compile(r"(?i)(?:^|/)skills/taktwerk/(.+)$")


def portable_read_path(raw: str, workdir: Path | None = None) -> str:
    """Label a read path without recording a local user or temp path."""
    normalized = raw.replace("\\", "/")
    match = _SKILL_PATH.search(normalized)
    if match:
        return "skills/taktwerk/" + match.group(1).lstrip("/")
    if workdir is not None:
        base = str(workdir).replace("\\", "/").rstrip("/")
        if normalized == base:
            return "<workdir>"
        if normalized.startswith(base + "/"):
            return "<workdir>/" + normalized[len(base) + 1 :]
    if re.match(r"(?i)^[a-z]:/", normalized) or normalized.startswith("/"):
        name = PurePosixPath(normalized).name
        return f"<external>/{name}" if name else "<external>"
    return normalized


def redact_local_paths(text: str) -> str:
    """Strip absolute local paths (including paths with spaces) from error text."""
    text = re.sub(r"(?i)\b[A-Za-z]:[\\/][^\"'\r\n]*?(?=(?::\s|\s\(|[\"')\r\n]|$))", "<path>", text)
    text = re.sub(r"(?i)(?<![A-Za-z0-9_])/(?:Users|home|tmp|var|private)/[^\"'\s]+", "<path>", text)
    return text


def skill_commit() -> str:
    """Record the skill commit so a sample cannot drift from its source."""
    try:
        result = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        return result.stdout.strip() if result.returncode == 0 else "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


CASES = {
    "W01": (
        "Schreib einen 16er Deutschrap-Storytelling-Part bei 90 BPM. Ich-Erzähler, "
        "eine konkrete Begegnung am frühen Morgen, zurückhaltende Sprache. Kein "
        "Gangster-Kostüm, keine moralische Schlussfolgerung. Die Begegnung muss die "
        "Entscheidung des Erzählers verändern."
    ),
    "W02": (
        "Schreib acht Bars technischen Deutschrap bei 90 BPM. Baue mindestens einen "
        "klaren mehrsilbigen Reim und einen zweiten, davon unterscheidbaren Reimtyp "
        "(Binnen- oder Endreim) ein. Thema: ein Streit um falsch berechnete "
        "Arbeitszeit. Die Sätze müssen auch ohne Beat natürliches Deutsch sein. "
        "Markiere die Reimstellen, die lexikalische Betonung und die tatsächlich "
        "übereinstimmenden Lautfolgen."
    ),
    "W03": (
        "Schreib acht Battle-Rap-Bars gegen jemanden, der ständig fremde Punchlines "
        "zitiert und sich dafür feiern lässt. Keine Gewaltandrohung, keine leeren "
        "Beleidigungen. Der letzte Zweizeiler soll den Angle zuspitzen."
    ),
    "W04": (
        "Schreib einen kurzen, melodisch rappbaren Deutschrap-Hook mit vier Zeilen. "
        "Eine wiederholte Zeile ist ausdrücklich erwünscht. Thema: einen Anruf nicht "
        "annehmen, obwohl man auf ihn wartet. Keine Reimpflicht."
    ),
    "W05": (
        "Schreib acht Bars als beobachtendes Porträt einer Person nach der "
        "Spätschicht. Keine Kriminalität, keine Markennamen, kein künstlicher "
        "Dialekt. Die Person soll durch Handlung und Wortwahl erkennbar werden."
    ),
}

ARM_A = (
    "Lade zuerst die Skill `taktwerk` (Tool `skill` mit id `taktwerk`) und arbeite "
    "strikt nach ihrer QUICK-Route. Liefere nur das fertige Ergebnis.\n\n{brief}"
)
ARM_B = (
    "Du bist ein erfahrener deutscher Rapper und Songwriter. Antworte direkt als "
    "Text. Nutze keine Werkzeuge und lade keine Skills.\n\n{brief}"
)


def find_opencode(explicit: str | None) -> str:
    """Prefer the real executable; the npm .cmd shim cannot be spawned directly."""
    if explicit:
        p = Path(explicit)
        if not p.exists():
            raise SystemExit(f"opencode executable not found: {explicit}")
        if p.is_dir():
            raise SystemExit(f"opencode path is a directory, not an executable: {explicit}")
        return str(p)
    appdata = Path(os.environ.get("APPDATA", ""))
    candidates = [
        appdata / "npm/node_modules/@opencode/cli/bin/opencode.exe",
        appdata / "npm/node_modules/@opencode/cli/bin/opencode",
    ]
    candidates += [
        Path(p) for p in glob.glob(str(appdata / "npm/node_modules/@opencode/cli/bin/opencode*"))
    ]
    for c in candidates:
        if c.exists() and c.suffix.lower() != ".cmd":
            return str(c)
    raise SystemExit("opencode executable not found; pass --opencode")


def parse_events(path: Path) -> tuple[list[str], list[str], list[str], set[str]]:
    texts, tools, reads, sessions = [], [], [], set()
    if not path.exists():
        return texts, tools, reads, sessions
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(ev, dict):
            continue
        part = ev.get("part") if isinstance(ev.get("part"), dict) else {}
        session_id = ev.get("sessionID")
        if isinstance(session_id, str):
            sessions.add(session_id)
        if ev.get("type") == "text" and part.get("type") == "text":
            text_value = part.get("text")
            if isinstance(text_value, str) and text_value.strip():
                texts.append(text_value)
        elif part.get("type") == "tool":
            name = part.get("tool", "?")
            if not isinstance(name, str):
                name = "?"
            tools.append(name)
            if name == "read":
                state = part.get("state") if isinstance(part.get("state"), dict) else {}
                args = state.get("input") if isinstance(state.get("input"), dict) else {}
                target = args.get("path") or args.get("filePath") or args.get("file_path")
                if isinstance(target, str) and target:
                    reads.append(target)
    return texts, tools, reads, sessions


def run_one(case: str, arm: str, n: int, opts: argparse.Namespace) -> dict:
    tag = f"{case}-{arm}{n}"
    prompt = (ARM_A if arm == "A" else ARM_B).format(brief=opts.cases[case])
    workdir = Path(tempfile.mkdtemp(prefix=f"taktwerk-{tag}-"))

    last = {"exit": None, "chars": 0, "tools": [], "reads": [], "session": "", "stderr": ""}
    for attempt in range(1, opts.attempts + 1):
        try:
            proc = subprocess.run(
                [
                    opts.opencode,
                    "run",
                    "--model",
                    opts.model,
                    "--auto",
                    "--archived",
                    "--format",
                    "json",
                    "--title",
                    f"pilot-{tag}-a{attempt}",
                    prompt,
                ],
                cwd=workdir,
                capture_output=True,
                timeout=opts.timeout,
            )
        except subprocess.TimeoutExpired:
            # The free endpoint hangs often. A hang is a failed attempt, not a
            # sample: say so and try again, never write an empty answer.
            last = {
                "exit": "timeout",
                "chars": 0,
                "tools": [],
                "reads": [],
                "session": "",
                "stderr": "",
            }
            print(json.dumps({"tag": tag, "attempt": attempt, "event": "timeout"}), flush=True)
            time.sleep(min(3 * attempt, 15))
            continue
        except OSError as exc:
            # Missing/non-executable binary, permission errors: a failed
            # attempt with a recorded reason, never a mid-batch traceback.
            last = {
                "exit": "spawn-error",
                "chars": 0,
                "tools": [],
                "reads": [],
                "session": "",
                "stderr": redact_local_paths(str(exc))[-300:],
            }
            print(
                json.dumps({"tag": tag, "attempt": attempt, "event": f"spawn-error: {exc}"}),
                flush=True,
            )
            time.sleep(min(3 * attempt, 15))
            continue

        raw = proc.stdout.decode("utf-8", errors="replace")
        events_path = workdir / "events.jsonl"
        events_path.write_text(raw, encoding="utf-8")
        texts, tools, reads, sessions = parse_events(events_path)
        answer = "\n".join(t for t in texts if t.strip())
        last = {
            "exit": proc.returncode,
            "chars": len(answer),
            "tools": tools,
            "reads": sorted({portable_read_path(path, workdir) for path in reads}),
            "session": ",".join(sorted(s for s in sessions if s)),
            "stderr": redact_local_paths(proc.stderr.decode("utf-8", errors="replace"))[-300:],
        }
        if proc.returncode == 0 and len(answer) >= opts.min_chars:
            out = Path(opts.out)
            (out / f"{tag}.jsonl").write_text(raw, encoding="utf-8")
            (out / f"{tag}.prompt.txt").write_text(prompt + "\n", encoding="utf-8")
            (out / f"{tag}.md").write_text(answer + "\n", encoding="utf-8")
            last["attempts"] = attempt
            break
        time.sleep(min(3 * attempt, 15))
    else:
        last["attempts"] = opts.attempts

    return {
        "tag": tag,
        "model": opts.model,
        "case": case,
        "arm": arm,
        "run": n,
        "session": last["session"],
        "exit": last["exit"],
        "chars": last["chars"],
        "tools": last["tools"],
        "reads": last["reads"],
        "skill_loaded": "skill" in last["tools"],
        "skill_commit": skill_commit(),
        "attempts": last.get("attempts"),
        "stderr": last["stderr"],
    }


_INVISIBLE = (
    "\ufeff\u200b\u200c\u200d\u200e\u200f\u2060\u2061\u2062\u2063\u2064"
    "\u2066\u2067\u2068\u2069\u206a\u206b\u206c\u206d\u206e\u206f\u061c"
)


def _strip_invisible(value: str) -> str:
    """Single-pass end scan: whitespace and invisible format chars are
    interchangeable at both ends, so interleavings count as empty."""
    start, end = 0, len(value)
    while start < end and (value[start].isspace() or value[start] in _INVISIBLE):
        start += 1
    while end > start and (value[end - 1].isspace() or value[end - 1] in _INVISIBLE):
        end -= 1
    return value[start:end]


def load_meta(path: Path) -> list[dict]:
    """Load an existing run-meta.json, refusing malformed shapes by name."""
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError(f"{path}: run-meta must be a list of row objects")
    for row in data:
        if (
            not isinstance(row, dict)
            or not {"tag", "case", "arm", "run"} <= set(row)
            or type(row["run"]) is not int
        ):
            raise ValueError(f"{path}: malformed metadata row: {row!r}")
        for field in ("tag", "case", "arm"):
            value = row[field]
            cleaned = _strip_invisible(value) if isinstance(value, str) else ""
            if not cleaned:
                raise ValueError(f"{path}: malformed metadata row: {row!r}")
            row[field] = cleaned  # normalise padded values
    return data


def valid_tags(cases) -> set[str]:
    return {f"{case}-{arm}{n}" for case in cases for arm in ("A", "B") for n in RUNS}


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        events = Path(tmp) / "events.jsonl"
        events.write_text(
            "\n".join(
                [
                    '{"type":"text","sessionID":"s1","part":{"type":"text","text":null}}',
                    '{"type":"text","sessionID":"s1","part":"oops"}',
                    '{"type":"text","sessionID":"s1","part":{"type":"text","text":"Hallo"}}',
                    '{"part":{"type":"tool","tool":"read","state":{"input":{"path":"x.md"}}}}',
                    "not json at all",
                    '{"type":"text","part":{"type":"text","text":42}}',
                ]
            ),
            encoding="utf-8",
        )
        texts, tools, reads, sessions = parse_events(events)
        assert texts == ["Hallo"], texts
        assert tools == ["read"], tools
        assert reads == ["x.md"], reads
        assert sessions == {"s1"}, sessions
    assert (
        portable_read_path(r"C:\Users\Alice\.config\opencode\skills\taktwerk\references\rap.md")
        == "skills/taktwerk/references/rap.md"
    )
    assert (
        portable_read_path("/home/alice/.config/opencode/skills/taktwerk/references/craft.md")
        == "skills/taktwerk/references/craft.md"
    )
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        assert portable_read_path(str(workdir / "notes.md"), workdir) == "<workdir>/notes.md"
        assert portable_read_path(str(workdir), workdir) == "<workdir>"
    assert portable_read_path(r"C:\Users\Alice\secret.md") == "<external>/secret.md"
    assert portable_read_path("references/rap.md") == "references/rap.md"
    assert redact_local_paths(r"failed at C:\Users\Alice\x.txt") == "failed at <path>"
    assert "Alice Smith" not in redact_local_paths(r"failed at C:\Users\Alice Smith\x.txt")
    assert "<path>" in redact_local_paths("failed at /home/alice/x.txt")
    tags = valid_tags(CASES)
    assert "W01-A1" in tags and "W99-A1" not in tags
    assert len(tags) == 30
    with tempfile.TemporaryDirectory() as tmp:
        meta_path = Path(tmp) / "run-meta.json"
        meta_path.write_text('{"tag": "W01-A1"}', encoding="utf-8")
        try:
            load_meta(meta_path)
        except ValueError as exc:
            assert "must be a list" in str(exc), exc
        else:
            raise AssertionError("dict-shaped run-meta was accepted")
        meta_path.write_text('[{"tag": "W01-A1"}]', encoding="utf-8")
        try:
            load_meta(meta_path)
        except ValueError as exc:
            assert "malformed" in str(exc), exc
        else:
            raise AssertionError("incomplete metadata row was accepted")
        for payload in (
            '[{"tag": "W01-A1", "case": "W01", "arm": "A", "run": "1"}]',
            '[{"tag": ["W01-A1"], "case": "W01", "arm": "A", "run": 1}]',
            '[{"tag": "W01-A1", "case": "W01", "arm": "A", "run": true}]',
            '[{"tag": " ", "case": "W01", "arm": "A", "run": 1}]',
        ):
            meta_path.write_text(payload, encoding="utf-8")
            try:
                load_meta(meta_path)
            except ValueError as exc:
                assert "malformed" in str(exc), exc
            else:
                raise AssertionError(f"wrong-typed metadata row was accepted: {payload}")
        meta_path.write_text(
            '[{"tag": " W01-A1 ", "case": "W01", "arm": "A", "run": 1}]', encoding="utf-8"
        )
        assert load_meta(meta_path)[0]["tag"] == "W01-A1"
        meta_path.write_text(
            '[{"tag": "\\u200bW01-A1\\u200b", "case": "W01", "arm": "A", "run": 1}]',
            encoding="utf-8",
        )
        assert load_meta(meta_path)[0]["tag"] == "W01-A1"
        meta_path.write_text(
            '[{"tag": "\\u200b", "case": "W01", "arm": "A", "run": 1}]', encoding="utf-8"
        )
        try:
            load_meta(meta_path)
        except ValueError as exc:
            assert "malformed" in str(exc), exc
        else:
            raise AssertionError("zero-width-only tag was accepted")
    print("self-test ok")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=".", help="directory for samples and run-meta.json")
    ap.add_argument("--only", default="", help="comma-separated tags, e.g. W01-A1,W02-B3")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument(
        "--briefs",
        default=None,
        help="JSON file mapping case ids to briefs; defaults to the built-in W01-W05",
    )
    ap.add_argument("--opencode", default=None)
    ap.add_argument("--attempts", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=1800, help="per-call timeout in seconds")
    ap.add_argument(
        "--min-chars",
        type=int,
        default=40,
        help="minimum answer length; a short W04 hook must pass (default 40)",
    )
    ap.add_argument("--self-test", action="store_true")
    opts = ap.parse_args()
    if opts.self_test:
        return self_test()
    if opts.attempts < 1:
        ap.error("--attempts must be >= 1")
    opts.opencode = find_opencode(opts.opencode)
    opts.cases = CASES
    if opts.briefs:
        opts.cases = json.loads(Path(opts.briefs).read_text(encoding="utf-8"))
        if not opts.cases:
            raise SystemExit(f"no cases in {opts.briefs}")
    out = Path(opts.out)
    out.mkdir(parents=True, exist_ok=True)

    only = [t.strip() for t in opts.only.split(",") if t.strip()] or None
    if only:
        unknown = [t for t in only if t not in valid_tags(opts.cases)]
        if unknown:
            print(f"unknown tags: {', '.join(unknown)}", file=sys.stderr)
            return 2
    meta_path = out / "run-meta.json"
    try:
        meta = load_meta(meta_path)
    except (OSError, ValueError) as exc:
        print(f"error: {redact_local_paths(str(exc))}", file=sys.stderr)
        return 2
    meta = [m for m in meta if not only or m["tag"] not in only]

    failures: list[str] = []
    for case in opts.cases:
        for arm in ("A", "B"):
            for n in RUNS:
                tag = f"{case}-{arm}{n}"
                if only and tag not in only:
                    continue
                row = run_one(case, arm, n, opts)
                if row.get("exit") != 0:
                    failures.append(tag)
                meta = [m for m in meta if m["tag"] != tag] + [row]
                meta.sort(key=lambda m: (m["case"], m["arm"], m["run"]))
                meta_path.write_text(
                    json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8"
                )
                print(json.dumps(row, ensure_ascii=False), flush=True)
    if failures:
        print(f"failed tags: {', '.join(failures)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
