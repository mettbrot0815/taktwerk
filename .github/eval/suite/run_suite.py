#!/usr/bin/env python3
"""Run the registered German-rap craft evaluation suite (W01-W14).

Standard library only. This is maintainer tooling, not part of the skill: it
is not packaged and the core scripts never import it.

Prompts are read verbatim from `../GERMAN-RAP-QUALITY.md` (markdown line
wraps are collapsed to single spaces). Every slot gets a fresh empty temp
directory and a fresh archived OpenCode session. A successful sample is never
re-run or overwritten; failed, empty or timed-out calls are recorded with
their attempt count and retried up to `--attempts`.

The CLI is called through its real executable, not the npm `.cmd` shim, so
the prompt is passed as one argument and stdout is read as UTF-8 bytes.

Usage:
    python .github/eval/suite/run_suite.py --out out/quality-2026-12-18 \\
        --only W03-1,W03-2,W03-3
    python .github/eval/suite/run_suite.py --out <dir> --model provider/model
    python .github/eval/suite/run_suite.py --package-zip <package.zip> --out <dir> \\
        --only W11-1,W11-2,W11-3

With `--package-zip`, non-skill config files are copied into a fresh config home
and the skill is installed only from the zip (`taktwerk/` files); every call
gets that isolated `XDG_CONFIG_HOME` and runs `--standalone` (a private server,
because the background service ignores `XDG_CONFIG_HOME`). The raw JSONL event
stream stays local.
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[3]
DOC = ROOT / ".github" / "eval" / "GERMAN-RAP-QUALITY.md"
RUNS = (1, 2, 3)
CASES = tuple(f"W{i:02d}" for i in range(1, 15))
WRITING = frozenset({"W01", "W02", "W03", "W04", "W05", "W06", "W07", "W10", "W13"})
REVIEW = frozenset({"W08", "W09", "W11", "W12", "W14"})
DEFAULT_MODEL = "opencode-go/deepseek-v4.1-flash"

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


def parse_cases(text: str) -> dict[str, str]:
    """Extract the fourteen fixed prompts from the markdown suite."""
    cases: dict[str, str] = {}
    for match in re.finditer(r"^### (W\d\d) [^\n]*\n(.*?)(?=^### |^## |\Z)", text, re.M | re.S):
        cid, block = match.group(1), match.group(2)
        if cid in cases:
            raise ValueError(f"duplicate case id: {cid}")
        prompt_match = re.search(r'^Prompt: "(.*?)"\s*$', block, re.M | re.S)
        if not prompt_match:
            raise ValueError(f"no Prompt: line in {cid}")
        prompt = " ".join(prompt_match.group(1).split())
        if not prompt:
            raise ValueError(f"empty prompt in {cid}")
        cases[cid] = prompt
    if tuple(sorted(cases)) != CASES:
        raise ValueError(f"expected {CASES}, found {tuple(sorted(cases))}")
    return cases


def valid_tags(cases: dict[str, str]) -> set[str]:
    return {f"{case}-{n}" for case in cases for n in RUNS}


def find_opencode(explicit: str | None = None) -> str:
    """Prefer the real executable; the npm .cmd shim cannot be spawned directly."""
    if explicit:
        path = Path(explicit)
        if not path.exists():
            raise SystemExit(f"opencode executable not found: {explicit}")
        if path.is_dir():
            raise SystemExit(f"opencode path is a directory, not an executable: {explicit}")
        return str(path)
    appdata = Path(os.environ.get("APPDATA", ""))
    candidates = [
        appdata / "npm/node_modules/@opencode/cli/bin/opencode.exe",
        appdata / "npm/node_modules/@opencode/cli/bin/opencode",
    ]
    candidates += [
        Path(path)
        for path in glob.glob(str(appdata / "npm/node_modules/@opencode/cli/bin/opencode*"))
    ]
    for candidate in candidates:
        if candidate.exists() and candidate.suffix.lower() != ".cmd":
            return str(candidate)
    raise SystemExit("opencode executable not found; pass --opencode")


def parse_events(raw: str) -> tuple[list[str], list[str], list[str], set[str]]:
    """Read OpenCode JSONL events: text parts, tool names, read paths, sessions."""
    texts: list[str] = []
    tools: list[str] = []
    reads: list[str] = []
    sessions: set[str] = set()
    for line in raw.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        part = event.get("part") if isinstance(event.get("part"), dict) else {}
        session_id = event.get("sessionID")
        if isinstance(session_id, str):
            sessions.add(session_id)
        if event.get("type") == "text" and part.get("type") == "text":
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


def load_meta(path: Path) -> list[dict]:
    """Load run-meta.json, rejecting malformed containers and rows."""
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError(f"{path}: run-meta must be a list of row objects")
    seen: set[str] = set()
    for row in data:
        if (
            not isinstance(row, dict)
            or not {"tag", "case", "run", "model", "exit"} <= set(row)
            or not isinstance(row["tag"], str)
            or not row["tag"].strip()
            or type(row["run"]) is not int
        ):
            raise ValueError(f"{path}: malformed metadata row: {row!r}")
        if row["tag"] in seen:
            raise ValueError(f"{path}: duplicate metadata tag: {row['tag']}")
        seen.add(row["tag"])
    return data


def resume_action(tag: str, sample_path: Path, meta: list[dict]) -> str:
    """skip captured samples, refuse orphan files, otherwise run."""
    if not sample_path.exists():
        return "run"
    if any(row.get("tag") == tag and row.get("exit") == 0 for row in meta):
        return "skip"
    return "refuse"


def git_value(*args: str) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(ROOT), *args],
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def opencode_config_source() -> Path | None:
    base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    source = base / "opencode"
    return source if source.is_dir() else None


def prepare_isolated_config(package_zip: Path, home: Path, source: Path | None = None) -> Path:
    """Install a packaged skill as the only skill under an isolated config home.

    Non-skill config files from ``source`` are copied so model/provider settings
    match a normal run; every skill directory comes only from the zip.
    """
    if not package_zip.is_file():
        raise ValueError(f"package zip not found: {package_zip.name}")
    config_dir = home / "opencode"
    if source is not None and source.is_dir():
        config_dir.mkdir(parents=True, exist_ok=True)
        for entry in sorted(source.iterdir()):
            if entry.name in {"skills", ".git"}:
                continue
            target = config_dir / entry.name
            if entry.is_dir():
                shutil.copytree(entry, target)
            elif entry.is_file():
                shutil.copy2(entry, target)
    skill_dir = config_dir / "skills" / "taktwerk"
    skill_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(package_zip) as archive:
        names = archive.namelist()
        if "taktwerk/SKILL.md" not in names:
            raise ValueError("package zip has no taktwerk/SKILL.md")
        infos = []
        for info in archive.infolist():
            if info.is_dir():
                continue
            name = info.filename
            parts = PurePosixPath(name).parts
            if (
                not name.startswith("taktwerk/")
                or "\\" in name
                or any(part in {"", ".", ".."} for part in parts)
                or parts[0] != "taktwerk"
            ):
                raise ValueError(f"package zip has an unsafe path: {name}")
            if stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError(f"package zip contains a symlink: {name}")
            infos.append(info)
        for info in infos:
            rel_parts = PurePosixPath(info.filename).parts[1:]
            target = skill_dir.joinpath(*rel_parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(info))
    if not (skill_dir / "SKILL.md").is_file():
        raise ValueError("package zip did not install taktwerk/SKILL.md")
    return home


def run_command(opts: argparse.Namespace, tag: str, prompt: str, attempt: int) -> list[str]:
    """Build the OpenCode call; isolated runs use a private server."""
    command = [opts.opencode]
    if getattr(opts, "isolated_config_home", None) is not None:
        command.append("--standalone")
    command += [
        "run",
        "--model",
        opts.model,
        "--auto",
        "--archived",
        "--format",
        "json",
        "--title",
        f"suite-{tag}-a{attempt}",
        prompt,
    ]
    return command


def capture(tag: str, prompt: str, opts: argparse.Namespace) -> dict:
    """Run one slot with retries; write sample files only on success."""
    kind = "writing" if tag.split("-", 1)[0] in WRITING else "review"
    out = opts.out
    run = int(tag.rsplit("-", 1)[1])
    env = None
    if getattr(opts, "isolated_config_home", None) is not None:
        env = os.environ.copy()
        env["XDG_CONFIG_HOME"] = str(opts.isolated_config_home)
    last = {"exit": None, "chars": 0, "tools": [], "reads": [], "session": "", "stderr": ""}
    for attempt in range(1, opts.attempts + 1):
        workdir = Path(tempfile.mkdtemp(prefix=f"taktwerk-suite-{tag}-"))
        try:
            proc = subprocess.run(
                run_command(opts, tag, prompt, attempt),
                cwd=workdir,
                capture_output=True,
                timeout=opts.timeout,
                env=env,
            )
        except subprocess.TimeoutExpired:
            last = {
                "exit": "timeout",
                "chars": 0,
                "tools": [],
                "reads": [],
                "session": "",
                "stderr": "",
            }
            print(json.dumps({"tag": tag, "attempt": attempt, "event": "timeout"}))
            time.sleep(min(3 * attempt, 15))
            continue
        except OSError as exc:
            last = {
                "exit": "spawn-error",
                "chars": 0,
                "tools": [],
                "reads": [],
                "session": "",
                "stderr": redact_local_paths(str(exc))[-300:],
            }
            print(json.dumps({"tag": tag, "attempt": attempt, "event": "spawn-error"}))
            time.sleep(min(3 * attempt, 15))
            continue

        raw = proc.stdout.decode("utf-8", errors="replace")
        texts, tools, reads, sessions = parse_events(raw)
        answer = "\n".join(text for text in texts if text.strip())
        last = {
            "exit": proc.returncode,
            "chars": len(answer),
            "tools": tools,
            "reads": sorted({portable_read_path(path, workdir) for path in reads}),
            "session": ",".join(sorted(sessions)),
            "stderr": redact_local_paths(proc.stderr.decode("utf-8", errors="replace"))[-300:],
        }
        if proc.returncode == 0 and len(answer) >= opts.min_chars:
            (out / f"{tag}.jsonl").write_text(raw, encoding="utf-8")
            (out / f"{tag}.prompt.txt").write_text(prompt + "\n", encoding="utf-8")
            (out / f"{tag}.md").write_text(answer + "\n", encoding="utf-8")
            last["attempts"] = attempt
            break
        print(
            json.dumps(
                {
                    "tag": tag,
                    "attempt": attempt,
                    "event": "empty-or-failed",
                    "exit": proc.returncode,
                    "chars": len(answer),
                }
            ),
            flush=True,
        )
        time.sleep(min(3 * attempt, 15))
    else:
        last["attempts"] = opts.attempts

    return {
        "tag": tag,
        "case": tag.split("-", 1)[0],
        "kind": kind,
        "run": run,
        "model": opts.model,
        "exit": last["exit"],
        "chars": last["chars"],
        "tools": last["tools"],
        "reads": last["reads"],
        "skill_loaded": "skill" in last["tools"],
        "session": last["session"],
        "attempts": last["attempts"],
        "stderr": last["stderr"],
        "skill_commit": opts.skill_commit,
        "skill_content_commit": opts.content_commit,
        "install": getattr(opts, "install_mode", "user-config"),
        "package_sha256": getattr(opts, "package_sha256", ""),
        "standalone": getattr(opts, "standalone_server", False),
    }


def self_test() -> int:
    cases = parse_cases(DOC.read_text(encoding="utf-8"))
    assert len(cases) == 14, cases
    assert set(WRITING) | set(REVIEW) == set(CASES)
    assert not (set(WRITING) & set(REVIEW))
    assert cases["W04"].startswith("Schreib einen kurzen, melodisch rappbaren Deutschrap-Hook")
    assert "Keine Reimpflicht." in cases["W04"]
    tags = valid_tags(cases)
    assert len(tags) == 42 and "W01-1" in tags and "W14-3" in tags and "W15-1" not in tags
    for bad in (
        "",
        "### W01 - x\nNo prompt here.",
        '### W01 - x\nPrompt: "eins"\n',
        '### W01 - x\nPrompt: "eins"\n### W01 - y\nPrompt: "zwei"\n',
    ):
        try:
            parse_cases(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid suite text was accepted: {bad!r}")

    raw = "\n".join(
        [
            '{"type":"text","sessionID":"s1","part":{"type":"text","text":null}}',
            '{"type":"text","sessionID":"s1","part":"oops"}',
            '{"type":"text","sessionID":"s1","part":{"type":"text","text":"Hallo"}}',
            '{"part":{"type":"tool","tool":"read","state":{"input":{"path":"x.md"}}}}',
            "not json at all",
            '{"type":"text","part":{"type":"text","text":42}}',
        ]
    )
    texts, tools, reads, sessions = parse_events(raw)
    assert texts == ["Hallo"], texts
    assert tools == ["read"], tools
    assert reads == ["x.md"], reads
    assert sessions == {"s1"}, sessions
    assert (
        portable_read_path(r"C:\Users\Alice\.config\opencode\skills\taktwerk\references\rap.md")
        == "skills/taktwerk/references/rap.md"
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

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        meta_path = root / "run-meta.json"
        meta_path.write_text('{"tag": "W03-1"}', encoding="utf-8")
        try:
            load_meta(meta_path)
        except ValueError as exc:
            assert "must be a list" in str(exc), exc
        else:
            raise AssertionError("dict-shaped run-meta was accepted")
        meta_path.write_text('[{"tag": "W03-1"}]', encoding="utf-8")
        try:
            load_meta(meta_path)
        except ValueError as exc:
            assert "malformed" in str(exc), exc
        else:
            raise AssertionError("incomplete metadata row was accepted")
        meta = [
            {
                "tag": "W03-1",
                "case": "W03",
                "run": 1,
                "model": DEFAULT_MODEL,
                "exit": 0,
            }
        ]
        meta_path.write_text(json.dumps(meta), encoding="utf-8")
        assert load_meta(meta_path) == meta
        sample = root / "W03-1.md"
        assert resume_action("W03-1", sample, meta) == "run"
        sample.write_text("text", encoding="utf-8")
        assert resume_action("W03-1", sample, meta) == "skip"
        assert resume_action("W03-2", sample, meta) == "refuse"

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = root / "source"
        (source / "skills" / "taktwerk").mkdir(parents=True)
        (source / "opencode.json").write_text('{"model": "x"}', encoding="utf-8")
        (source / "skills" / "taktwerk" / "SKILL.md").write_text("old", encoding="utf-8")
        (source / "skills" / "other").mkdir()
        package_zip = root / "taktwerk.zip"
        with zipfile.ZipFile(package_zip, "w") as archive:
            archive.writestr("taktwerk/SKILL.md", "new")
            archive.writestr("taktwerk/references/rap.md", "rap")
        prepared = prepare_isolated_config(package_zip, root / "home", source)
        skill = prepared / "opencode" / "skills" / "taktwerk"
        assert (prepared / "opencode" / "opencode.json").is_file()
        assert (skill / "SKILL.md").read_text(encoding="utf-8") == "new"
        assert (skill / "references" / "rap.md").is_file()
        assert not (prepared / "opencode" / "skills" / "other").exists()
        assert not (skill / ".github").exists()
        assert sha256_file(package_zip) == hashlib.sha256(package_zip.read_bytes()).hexdigest()
        bad = root / "bad.zip"
        with zipfile.ZipFile(bad, "w") as archive:
            archive.writestr("taktwerk/SKILL.md", "x")
            archive.writestr("taktwerk/../escape.md", "x")
        try:
            prepare_isolated_config(bad, root / "bad-home", None)
        except ValueError as exc:
            assert "unsafe path" in str(exc), exc
        else:
            raise AssertionError("zip path traversal was accepted")
        missing = root / "missing.zip"
        with zipfile.ZipFile(missing, "w") as archive:
            archive.writestr("other/SKILL.md", "x")
        try:
            prepare_isolated_config(missing, root / "missing-home", None)
        except ValueError as exc:
            assert "no taktwerk/SKILL.md" in str(exc), exc
        else:
            raise AssertionError("zip without SKILL.md was accepted")
    plain = argparse.Namespace(opencode="oc", model="p/m", isolated_config_home=None)
    command = run_command(plain, "W08-1", "prompt", 1)
    assert command[:2] == ["oc", "run"] and "--standalone" not in command, command
    isolated = argparse.Namespace(opencode="oc", model="p/m", isolated_config_home=Path("home"))
    command = run_command(isolated, "W08-1", "prompt", 1)
    assert command[:3] == ["oc", "--standalone", "run"], command
    print("self-test ok")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out", default="out/quality-suite", help="directory for samples and run-meta.json"
    )
    parser.add_argument("--only", default="", help="comma-separated tags, e.g. W03-1,W04-2")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--opencode", default=None)
    parser.add_argument("--attempts", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=1200, help="per-call timeout in seconds")
    parser.add_argument("--min-chars", type=int, default=40)
    parser.add_argument(
        "--package-zip",
        default=None,
        help="extract this package zip into an isolated config home and use only that skill copy",
    )
    parser.add_argument("--self-test", action="store_true")
    opts = parser.parse_args()
    if opts.self_test:
        return self_test()
    if opts.attempts < 1:
        parser.error("--attempts must be >= 1")
    if opts.timeout < 1:
        parser.error("--timeout must be >= 1")

    try:
        cases = parse_cases(DOC.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"error: {redact_local_paths(str(exc))}", file=sys.stderr)
        return 2
    opts.install_mode = "user-config"
    opts.package_sha256 = ""
    opts.isolated_config_home = None
    opts.standalone_server = False
    with tempfile.TemporaryDirectory(
        prefix="taktwerk-suite-config-", ignore_cleanup_errors=True
    ) as tmp_home:
        if opts.package_zip:
            package_zip = Path(opts.package_zip)
            try:
                opts.package_sha256 = sha256_file(package_zip)
                prepare_isolated_config(package_zip, Path(tmp_home), opencode_config_source())
            except (OSError, ValueError, zipfile.BadZipFile) as exc:
                print(f"error: {redact_local_paths(str(exc))}", file=sys.stderr)
                return 2
            opts.isolated_config_home = Path(tmp_home)
            opts.install_mode = "package-zip"
            opts.standalone_server = True
        return run_suite(opts, cases)


def run_suite(opts: argparse.Namespace, cases: dict[str, str]) -> int:
    opts.opencode = find_opencode(opts.opencode)
    opts.out = Path(opts.out)
    opts.out.mkdir(parents=True, exist_ok=True)
    opts.skill_commit = git_value("rev-parse", "HEAD") or "unknown"
    opts.content_commit = (
        git_value(
            "log",
            "-1",
            "--format=%H",
            "--",
            "skills/taktwerk/SKILL.md",
            "skills/taktwerk/references",
            "skills/taktwerk/scripts",
            "skills/taktwerk/tools",
            "skills/taktwerk/TESTING.md",
        )
        or "unknown"
    )
    meta_path = opts.out / "run-meta.json"
    try:
        meta = load_meta(meta_path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    requested = [tag.strip() for tag in opts.only.split(",") if tag.strip()]
    tags = requested or [f"{case}-{n}" for case in CASES for n in RUNS]
    unknown = [tag for tag in tags if tag not in valid_tags(cases)]
    if unknown:
        print(f"unknown tags: {', '.join(unknown)}", file=sys.stderr)
        return 2

    failures: list[str] = []
    for tag in tags:
        sample_path = opts.out / f"{tag}.md"
        action = resume_action(tag, sample_path, meta)
        if action == "skip":
            print(f"{tag}: already captured; skipping (never re-run/overwrite a sample)")
            continue
        if action == "refuse":
            print(
                f"{tag}: sample exists without successful metadata; refusing overwrite",
                file=sys.stderr,
            )
            failures.append(tag)
            continue
        prompt = cases[tag.split("-", 1)[0]]
        row = capture(tag, prompt, opts)
        if row["exit"] != 0:
            failures.append(tag)
        meta = [item for item in meta if item.get("tag") != tag] + [row]
        meta.sort(key=lambda item: (item.get("case", ""), item.get("run", 0)))
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print(
            json.dumps(
                {
                    key: row[key]
                    for key in (
                        "tag",
                        "kind",
                        "run",
                        "exit",
                        "chars",
                        "tools",
                        "reads",
                        "skill_loaded",
                        "attempts",
                    )
                },
                ensure_ascii=True,
            ),
            flush=True,
        )
    if failures:
        print(f"failed tags: {', '.join(failures)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
