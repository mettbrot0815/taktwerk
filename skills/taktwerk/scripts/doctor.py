#!/usr/bin/env python3
"""Report what this host can run for Taktwerk.

Usage:
  python doctor.py
  python doctor.py --json
  python doctor.py --self-test

Checks Python 3.12+, the OS support tier, the core files, the shipped
known-issues register, optional packages in the host, tools/.venv and
tools/.venv-separate, and the system binaries ffmpeg and eSpeak NG. It installs
nothing and uses no network. The host decides whether the agent may run shell
commands at all; this script only reports what is present.

Support tier: Windows is official. Linux is best effort (experimental): core
CI runs there; optional tool installation is supported on Windows only. macOS
and other platforms are unsupported.

Exit 0 = core ready on a supported platform (Windows official, Linux best
effort), 1 = Python too old, core files missing or platform unsupported,
2 = bad usage.
"""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from setup_tools import espeak_portable_present, optional_python_supported, venv_python

CORE = (
    "SKILL.md",
    "references/known-issues.md",
    "scripts/check_song.py",
    "scripts/check_jobs.py",
    "scripts/check_update.py",
    "scripts/rhyme_lab.py",
    "scripts/flow_check.py",
    "scripts/pronunciation_sheet.py",
    "scripts/setup_tools.py",
    "scripts/validate_skill.py",
)
OPTIONAL = {
    "g2p": ("phonemizer", "epitran"),
    "audio": ("librosa", "soundfile", "numpy", "av", "faster_whisper"),
    "separation": ("demucs", "torch"),
}
SYSTEM = ("ffmpeg", "espeak-ng", "espeak-portable")
OPTIONAL_NAMES = tuple(name for group in OPTIONAL.values() for name in group)
KNOWN_ISSUES = "references/known-issues.md"
CHECKED_RE = re.compile(r"Last checked:\s*(\d{4}-\d{2}-\d{2})")


def root() -> Path:
    return Path(__file__).resolve().parent.parent


def metadata_version(text: str) -> str | None:
    """Direct metadata.version from YAML frontmatter, or None.

    Only a version at the metadata block's own child indent counts; a
    nested mapping's version or a sibling block's version is not it.
    """
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---"):
        return None
    end = normalized.find("\n---", 3)
    if end < 0:
        return None
    block = normalized[3:end]
    in_metadata = False
    child_indent: str | None = None
    for line in block.splitlines():
        stripped = line.lstrip(" \t")
        if not stripped:
            continue
        if stripped.startswith("#"):
            continue  # YAML comments may sit at any indentation
        indent = line[: len(line) - len(stripped)]
        if not in_metadata:
            if not indent and stripped.startswith("metadata:"):
                in_metadata = True
            continue
        if not indent:
            break
        if child_indent is None:
            child_indent = indent
        if len(indent) < len(child_indent):
            break
        if indent == child_indent and stripped.startswith("version:"):
            value = stripped[len("version:") :].strip()
            if not value or value.startswith("#"):
                return None
            if value[:1] in ('"', "'"):
                end = value.find(value[0], 1)
                token = value[1:end] if end > 0 else value[1:]
            else:
                # A plain scalar keeps its # (YAML comments need a space
                # before #): `1.2.3#x` is an invalid version token, not 1.2.3.
                token = value.split()[0]
            return token.strip("\"'") or None
    return None


def skill_version() -> str:
    try:
        text = (root() / "SKILL.md").read_text(encoding="utf-8")
    except OSError:
        return "?"
    return metadata_version(text) or "?"


def core_missing() -> list[str]:
    return [name for name in CORE if not (root() / name).is_file()]


def known_issues() -> dict:
    path = root() / KNOWN_ISSUES
    if not path.is_file():
        return {"path": KNOWN_ISSUES, "present": False, "checked": ""}
    match = CHECKED_RE.search(path.read_text(encoding="utf-8", errors="replace"))
    return {
        "path": KNOWN_ISSUES,
        "present": True,
        "checked": match.group(1) if match else "",
    }


def has_module(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


def optional_tools() -> dict[str, dict[str, bool]]:
    return {group: {name: has_module(name) for name in names} for group, names in OPTIONAL.items()}


def system_tools() -> dict[str, bool]:
    return {
        "ffmpeg": shutil.which("ffmpeg") is not None,
        "espeak-ng": shutil.which("espeak-ng") is not None,
        # Same pinned-hash rule as the wizard: an unknown DLL does not count.
        "espeak-portable": espeak_portable_present(),
    }


def venv_probe(venv: Path | None = None) -> dict:
    """Report venv packages from the filesystem only.

    Executing the venv interpreter to answer this would trust whatever
    binary happens to sit in the venv; presence of the package directory
    or dist-info in site-packages is enough for a report.
    """
    if venv is None:
        venv = root() / "tools" / ".venv"
    python = venv_python(venv)
    if not venv.is_dir():
        return {"path": str(venv), "exists": False, "packages": {}, "error": ""}
    # Only the site-packages for the venv's own Python version count; stale
    # python3.11/ trees from an older interpreter must not report as present.
    version = (sys.version_info.major, sys.version_info.minor)
    cfg = venv / "pyvenv.cfg"
    if cfg.is_file():
        match = re.search(
            r"version(?:_info)?\s*=\s*(\d+)\.(\d+)",
            cfg.read_text(encoding="utf-8", errors="replace"),
        )
        if match:
            version = (int(match.group(1)), int(match.group(2)))
    site_packages = [
        venv / "Lib" / "site-packages",
        venv / "lib" / f"python{version[0]}.{version[1]}" / "site-packages",
    ]
    packages: dict[str, bool] = {}
    for name in OPTIONAL_NAMES:
        found = False
        for base in site_packages:
            if (base / f"{name}.py").exists() or (base / name).is_dir():
                found = True
                break
            if list(base.glob(f"{name}-*.dist-info")):
                found = True
                break
            dashed = name.replace("_", "-")
            if list(base.glob(f"{dashed}-*.dist-info")):
                found = True
                break
        packages[name] = found
    return {
        "path": str(venv),
        "python": str(python),
        "exists": True,
        "packages": packages,
        "error": "",
    }


def python_ok(info: tuple[int, ...] = sys.version_info) -> bool:
    return info >= (3, 12)


def support_tier(platform_name: str = sys.platform) -> tuple[str, str]:
    """Return (tier, note) for a sys.platform value.

    Windows is the official tested platform. Linux runs the stdlib core in CI
    as best effort/experimental. macOS and anything else are unsupported;
    optional tool installation is only supported on Windows.
    """
    name = platform_name.lower()
    if name.startswith("win"):
        return "official", "Windows is the official tested platform."
    if name == "linux":
        return (
            "best effort (experimental)",
            "Linux runs the stdlib core in CI as best effort; optional tools "
            "are supported on Windows only.",
        )
    if name == "darwin":
        return (
            "unsupported",
            "macOS is not supported. Use Windows (official) or Linux (best effort, experimental).",
        )
    return ("unsupported", f"{platform_name} is not tested; treat results as unsupported.")


def help_commands(supported: bool) -> list[tuple[str, str]]:
    """Paths from the skill root to useful local commands for this host."""
    candidates = [
        ("check_song.py", "python scripts/check_song.py --self-test"),
        ("check_jobs.py", "python scripts/check_jobs.py --self-test"),
        ("rhyme_lab.py", "python scripts/rhyme_lab.py --self-test"),
        ("flow_check.py", "python scripts/flow_check.py --self-test"),
        ("pronunciation_sheet.py", "python scripts/pronunciation_sheet.py --self-test"),
    ]
    if supported:
        candidates.insert(0, ("setup_tools.py", "python scripts/setup_tools.py --all"))
    return [
        (script, command)
        for script, command in candidates
        if (root() / "scripts" / script).is_file()
    ]


def report() -> dict:
    missing = core_missing()
    tier, note = support_tier()
    supported = sys.platform == "win32"
    return {
        "skill": "taktwerk",
        "version": skill_version(),
        "python": sys.version.split()[0],
        "python_ok": python_ok(),
        "optional_python_ok": optional_python_supported(),
        "platform": sys.platform,
        "support_tier": tier,
        "support_note": note,
        "optional_tools_supported": supported,
        "core_ok": not missing,
        "core_missing": missing,
        "known_issues": known_issues(),
        "optional": optional_tools(),
        "system": system_tools(),
        "venv": venv_probe(),
        "venv_separate": venv_probe(root() / "tools" / ".venv-separate"),
        "host_note": "The host agent decides whether shell commands may run; "
        "the skill only reports what is installed.",
        "commands": [command for _, command in help_commands(supported)],
    }


def self_test() -> int:
    assert metadata_version('---\nmetadata:\n  version: "1.2.3"\n---\n') == "1.2.3"
    assert metadata_version('---\nmetadata:\n  nested:\n    version: "9.9.9"\n---\n') is None
    assert (
        metadata_version('---\nother:\n  version: "9.9.9"\nmetadata:\n  version: "1.2.3"\n---\n')
        == "1.2.3"
    )
    assert metadata_version('---\nmetadata:\n    # comment\n  version: "1.2.3"\n---\n') == "1.2.3"
    assert metadata_version("---\nmetadata:\n  version: # pinned\n---\n") is None
    assert metadata_version('---\nmetadata:\n  version: "1.2.3"#pinned\n---\n') == "1.2.3"
    assert metadata_version("---\nmetadata:\n  version: 1.2.3#x\n---\n") == "1.2.3#x"
    data = report()
    assert data["skill"] == "taktwerk"
    assert isinstance(data["version"], str) and data["version"]
    assert isinstance(data["python_ok"], bool)
    assert isinstance(data["optional_python_ok"], bool)
    assert python_ok((3, 11, 9)) is False
    assert python_ok((3, 12, 0)) is True
    assert python_ok((3, 13, 1)) is True
    assert support_tier("win32")[0] == "official"
    assert support_tier("linux")[0] == "best effort (experimental)"
    assert support_tier("darwin")[0] == "unsupported"
    assert "not supported" in support_tier("darwin")[1]
    assert support_tier("plan9")[0] == "unsupported"
    assert isinstance(data["core_missing"], list)
    assert data["platform"] == sys.platform
    assert data["support_tier"] == support_tier()[0]
    assert data["support_note"] == support_tier()[1]
    assert data["optional_tools_supported"] is (sys.platform == "win32")
    if sys.platform == "win32":
        assert any("setup_tools.py --all" in command for command in data["commands"])
    else:
        assert not any("setup_tools" in command for command in data["commands"])
    assert all(command for command in data["commands"])
    assert set(data["known_issues"]) == {"path", "present", "checked"}
    assert data["known_issues"]["path"] == "references/known-issues.md"
    assert data["known_issues"]["present"] is True
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", data["known_issues"]["checked"]), data
    assert set(data["optional"]) == set(OPTIONAL)
    assert "whisper" not in data["optional"]["audio"]
    assert set(data["optional"]["separation"]) == {"demucs", "torch"}
    assert all(isinstance(value, bool) for value in data["system"].values())
    assert set(data["venv"]) >= {"path", "exists", "packages"}
    assert set(data["venv_separate"]) >= {"path", "exists", "packages"}
    with tempfile.TemporaryDirectory() as tmp:
        fake = Path(tmp) / "venv"
        (fake / "Lib" / "site-packages" / "demucs").mkdir(parents=True)
        (fake / "Lib" / "site-packages" / "av-1.0.dist-info").mkdir()
        probed = venv_probe(fake)["packages"]
        assert probed["demucs"] and probed["av"] and not probed["torch"], probed
    assert json.dumps(data)
    print("self-test ok")
    return 0


def print_human(data: dict) -> None:
    print(f"{data['skill']} {data['version']}")
    print(f"  python {data['python']}  {'OK' if data['python_ok'] else 'needs 3.12+'}")
    if data["optional_tools_supported"]:
        print(
            "  optional tools python: "
            + ("OK (3.13+)" if data["optional_python_ok"] else "needs Python 3.13+")
        )
    print(f"  platform {data['platform']}  support: {data['support_tier']}")
    print(f"  {data['support_note']}")
    print(
        f"  core files: {'OK' if data['core_ok'] else 'missing ' + ', '.join(data['core_missing'])}"
    )
    known = data["known_issues"]
    if known["present"]:
        stamp = f" (checked {known['checked']})" if known["checked"] else ""
        print(
            f"  known issues{stamp}: {known['path']} - read before a paid render or quality claim"
        )
    else:
        print(f"  known issues: missing {known['path']}")
    for group, tools in data["optional"].items():
        rendered = ", ".join(
            f"{name} {'yes' if present else 'no'}" for name, present in tools.items()
        )
        print(f"  {group} (host): {rendered}")
    system = ", ".join(
        f"{name} {'yes' if present else 'no'}" for name, present in data["system"].items()
    )
    print(f"  system: {system}")
    if not data["optional_tools_supported"]:
        print("  optional tools: supported on Windows only")
    venv = data["venv"]
    if not venv["exists"]:
        if data["optional_tools_supported"]:
            hint = "none (run python scripts/setup_tools.py --all)"
        else:
            hint = "none (optional tools are Windows only)"
        print(f"  venv: {venv['path']}  {hint}")
    else:
        print(f"  venv: {venv['path']}  OK")
        packages = ", ".join(
            f"{name} {'yes' if present else 'no'}" for name, present in venv["packages"].items()
        )
        print(f"    {packages}" if packages else "    no package probe")
        if venv["error"]:
            print(f"    probe error: {venv['error']}")
    separate = data["venv_separate"]
    if separate["exists"]:
        found = ", ".join(
            f"{name} {'yes' if separate['packages'][name] else 'no'}"
            for name in OPTIONAL["separation"]
        )
        print(f"  separation venv: {separate['path']}  {found}")
    else:
        print(f"  separation venv: {separate['path']}  none")
    print(f"  {data['host_note']}")
    print("  next: " + (data["commands"][0] if data["commands"] else "none (core scripts missing)"))


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if any(arg in ("--help", "-h") for arg in argv):
        print(__doc__.strip())
        return 0
    if "--self-test" in argv:
        return self_test()
    if any(arg != "--json" for arg in argv):
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    data = report()
    if "--json" in argv:
        print(json.dumps(data, ensure_ascii=False))
    else:
        print_human(data)
    return (
        0 if data["python_ok"] and data["core_ok"] and data["support_tier"] != "unsupported" else 1
    )


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
