#!/usr/bin/env python3
"""Build the tester package from an explicit allowlist.

Usage:
  python package.py [--output PATH]
  python package.py --self-test

The package is a zip with one top-level folder, taktwerk/. It contains the
skill, its references, the stdlib checkers, the optional tools and a generated
INSTALL.txt. Maintainer files (including CHANGELOG.md and HANDOVER.md),
examples, eval material, caches, git data and the repository README are
excluded. PACKAGE-README.md becomes the package README.md. The manifest is a
closed allowlist plus references/*.md; the self-test checks the archive
against that manifest.

Stdlib only; Python 3.12+. Exit 0 = built or self-test passed, 2 = bad usage.
"""

import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "taktwerk"
sys.path.insert(0, str(SKILL_DIR / "scripts"))

import validate_skill  # noqa: E402

ZIP_EPOCH = (2026, 1, 1, 0, 0, 0)
INSTALL = """TAKTWERK - INSTALL

1. Unzip. You get one folder named taktwerk.
2. Move the folder into the skills directory your agent reads.
   Common locations (examples; your client's own docs are authoritative):
   OpenCode:    ~/.config/opencode/skills/taktwerk
   Claude Code: ~/.claude/skills/taktwerk
   Codex:       ~/.agents/skills/taktwerk
   Cursor:      ~/.cursor/skills/taktwerk
   Gemini CLI:  ~/.gemini/skills/taktwerk
   Other Agent Skills clients work too; use the directory they scan.
3. Restart or reload the client and ask: Which skill did you use?
   If the answer is none, the folder is in the wrong place.
   Codex CLI 0.176.0+ omits skill descriptions from the initial list by
   default: invoke $taktwerk or set omit_skill_descriptions = false under
   [features] in ~/.codex/config.toml if it does not auto-trigger.
   Taktwerk requires no particular host; OpenCode is one supported install
   option among several. No host certification is claimed (see
   references/known-issues.md).
4. Read README.md, then TESTING.md for the 15-minute session and the report form.
5. To update: replace the whole folder with a newer package. Check first with
   python scripts/check_update.py.

Supported platforms: Windows is official; Linux is best effort (experimental)
for the core checkers; macOS is not supported. Python 3.12+ is needed for the
checkers. The core needs no
packages and is offline except the opt-in update check.
Optional G2P/audio/transcription tools need Windows and Python 3.13:
python scripts/setup_tools.py --all --dry-run to preview; installs use hash-locked
pip packages plus the SHA-256-pinned portable eSpeak NG MSI when needed, and
need your explicit yes.
Update check (read-only, one GET): python scripts/check_update.py
"""

FILES = (
    ("SKILL.md", "SKILL.md"),
    ("TESTING.md", "TESTING.md"),
    ("LICENSE", "LICENSE"),
    ("THIRD-PARTY.md", "THIRD-PARTY.md"),
    ("PACKAGE-README.md", "README.md"),
    ("tools/README.md", "tools/README.md"),
    ("tools/g2p/README.md", "tools/g2p/README.md"),
    ("tools/audio/README.md", "tools/audio/README.md"),
    ("tools/audio/take_check.py", "tools/audio/take_check.py"),
    ("tools/audio/requirements.txt", "tools/audio/requirements.txt"),
    ("tools/audio/requirements-transcribe.txt", "tools/audio/requirements-transcribe.txt"),
    ("tools/requirements-g2p.txt", "tools/requirements-g2p.txt"),
    ("tools/locks/phonemizer.lock", "tools/locks/phonemizer.lock"),
    ("tools/locks/epitran.lock", "tools/locks/epitran.lock"),
    ("tools/locks/audio.lock", "tools/locks/audio.lock"),
    ("tools/locks/transcribe.lock", "tools/locks/transcribe.lock"),
    ("tools/locks/demucs.lock", "tools/locks/demucs.lock"),
    ("tools/locks/demucs-cpu.lock", "tools/locks/demucs-cpu.lock"),
    ("tools/requirements-separate.txt", "tools/requirements-separate.txt"),
)
SCRIPT_FILES = (
    "check_song.py",
    "check_jobs.py",
    "check_update.py",
    "validate_skill.py",
    "rhyme_lab.py",
    "flow_check.py",
    "pronunciation_sheet.py",
    "setup_tools.py",
    "doctor.py",
)


def version(skill: Path) -> str:
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    found = validate_skill.metadata_version(text)
    if not found:
        raise SystemExit("no metadata.version in SKILL.md")
    return found


def entries(skill: Path) -> list[tuple[Path, str]]:
    files = [(skill / src, arc) for src, arc in FILES]
    files += [
        (skill / "references" / p.name, f"references/{p.name}")
        for p in sorted((skill / "references").glob("*.md"))
    ]
    files += [(skill / "scripts" / name, f"scripts/{name}") for name in SCRIPT_FILES]
    for src, _ in files:
        if not src.is_file():
            raise SystemExit(f"missing package file: {src}")
    return sorted(files, key=lambda item: item[1])


def add_bytes(zf: zipfile.ZipFile, arc: str, data: bytes) -> None:
    info = zipfile.ZipInfo(arc, date_time=ZIP_EPOCH)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def build(output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    items = [(arc, src.read_bytes()) for src, arc in entries(SKILL_DIR)]
    items.append(("INSTALL.txt", INSTALL.encode("utf-8")))
    items.sort(key=lambda item: item[0])
    with zipfile.ZipFile(output, "w") as zf:
        for arc, data in items:
            add_bytes(zf, f"taktwerk/{arc}", data)
    return output


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        # Version naming must use the scoped metadata.version, never a
        # sibling block's version that happens to come first.
        vroot = Path(tmp) / "vroot"
        vroot.mkdir()
        (vroot / "SKILL.md").write_text(
            '---\nother:\n  version: "9.9.9"\nmetadata:\n  version: "1.2.3"\n---\nBody\n',
            encoding="utf-8",
        )
        assert version(vroot) == "1.2.3"
        out = build(Path(tmp) / "taktwerk.zip")
        expected = {f"taktwerk/{arc}" for _, arc in entries(SKILL_DIR)}
        expected.add("taktwerk/INSTALL.txt")
        with zipfile.ZipFile(out) as zf:
            names = zf.namelist()
            assert names == sorted(names), names
            assert all(name.startswith("taktwerk/") for name in names), names
            # Closed manifest: every file is on the allowlist and nothing else.
            assert set(names) == expected, sorted(set(names) ^ expected)
            assert "taktwerk/SKILL.md" in names
            assert "taktwerk/README.md" in names
            assert "taktwerk/INSTALL.txt" in names
            assert "taktwerk/TESTING.md" in names
            assert "taktwerk/scripts/check_song.py" in names
            assert "taktwerk/scripts/check_update.py" in names
            assert "taktwerk/tools/locks/phonemizer.lock" in names
            assert "taktwerk/tools/locks/demucs-cpu.lock" in names
            assert "taktwerk/tools/requirements-g2p.txt" in names
            assert "taktwerk/scripts/validate_skill.py" in names
            assert not any(name.startswith("taktwerk/examples/") for name in names)
            assert "taktwerk/CHANGELOG.md" not in names
            assert "taktwerk/HANDOVER.md" not in names
            assert not any(
                name.startswith(("taktwerk/.github/", "taktwerk/eval/")) for name in names
            )
            assert "taktwerk/ranking.html" not in names
            assert not any(name.startswith("taktwerk/scripts/ranking_form") for name in names)
            assert not any(name.startswith("taktwerk/scripts/check_rap_examples") for name in names)
            assert not any("__pycache__" in name or ".ruff_cache" in name for name in names)
            assert not any(name.endswith("/") for name in names)
            zf.extractall(Path(tmp) / "x")
        package = Path(tmp) / "x" / "taktwerk"
        extracted = {
            f"taktwerk/{p.relative_to(package).as_posix()}"
            for p in package.rglob("*")
            if p.is_file()
        }
        assert extracted == expected, sorted(extracted ^ expected)
        errors, _ = validate_skill.check_skill(package)
        assert not errors, errors
        install = (package / "INSTALL.txt").read_text(encoding="utf-8")
        readme = (package / "README.md").read_text(encoding="utf-8")
        testing = (package / "TESTING.md").read_text(encoding="utf-8")
        ver = version(SKILL_DIR)
        assert "Python 3.12" in install
        assert "Windows is official" in install
        assert "Linux is best effort (experimental)" in install
        assert "macOS is not supported" in install
        assert "Windows only" not in install
        assert "explicit yes" in install
        assert "ranking" not in install.lower()
        assert readme.startswith("# Taktwerk")
        # Host-neutral install: the primary command must not hardcode one client,
        # while OpenCode stays available as one option among several.
        assert "npx skills add mettbrot0815/taktwerk --global" in readme
        assert f"npx skills add mettbrot0815/taktwerk@v{ver} --global" in readme
        assert f"npx skills add mettbrot0815/taktwerk@v{ver} --global" in testing
        assert "OpenCode:    ~/.config/opencode/skills/taktwerk" in install
        assert "Claude Code: ~/.claude/skills/taktwerk" in install
        for name, text in (("INSTALL.txt", install), ("README", readme), ("TESTING", testing)):
            assert "only opencode" not in text.lower(), name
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
    output = None
    args: list[str] = []
    i = 0
    while i < len(argv):
        if argv[i] == "--output":
            if i + 1 >= len(argv):
                print("--output needs a path", file=sys.stderr)
                return 2
            output = Path(argv[i + 1])
            i += 2
            continue
        args.append(argv[i])
        i += 1
    if args:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    target = output or ROOT / "dist" / f"taktwerk-{version(SKILL_DIR)}.zip"
    path = build(target)
    print(f"{path} ({path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
