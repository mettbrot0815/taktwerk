#!/usr/bin/env python3
"""Build the tester package from an explicit allowlist.

Usage:
  python package_beta.py [--output PATH]
  python package_beta.py --self-test

The package is a zip with one top-level folder, taktwerk/. It contains the
skill, its references, the stdlib checkers and the examples, plus a generated
INSTALL.txt. Maintainer files, caches, git data and the repository README are
excluded. BETA-README.md becomes the package README.md.

Stdlib only; Python 3.12+. Exit 0 = built or self-test passed, 2 = bad usage.
"""

import re
import sys
import tempfile
import zipfile
from pathlib import Path

import validate_skill

RANKING = Path(__file__).resolve().parent.parent / ".github" / "eval" / "ranking"
ZIP_EPOCH = (2026, 1, 1, 0, 0, 0)
INSTALL = """TAKTWERK - BETA INSTALL

1. Unzip. You get one folder named taktwerk.
2. Move the folder into the skills directory your agent reads.
   OpenCode:    ~/.config/opencode/skills/taktwerk
   Claude Code: ~/.claude/skills/taktwerk
   Codex:       ~/.agents/skills/taktwerk
   Cursor:      ~/.cursor/skills/taktwerk
   Gemini CLI:  ~/.gemini/skills/taktwerk
3. Restart the agent and ask: Which skill did you use?
   If the answer is none, the folder is in the wrong place.
4. Read README.md, then BETA.md for the 15-minute session and the report form.
5. To update: replace the whole folder with a newer package. Check first with
   python scripts/check_update.py.
6. Optional, one-time: open ranking.html, or ask the agent to start the ranking,
   to rank the teaching examples. Not part of writing a song.

Python 3.12+ is needed for the checkers. The core needs no packages.
Optional G2P/audio: python scripts/setup_tools.py --all (into tools/.venv).
Update check (read-only, one GET): python scripts/check_update.py
"""

FILES = (
    ("SKILL.md", "SKILL.md"),
    ("BETA.md", "BETA.md"),
    ("CHANGELOG.md", "CHANGELOG.md"),
    ("LICENSE", "LICENSE"),
    ("THIRD-PARTY.md", "THIRD-PARTY.md"),
    ("BETA-README.md", "README.md"),
    ("tools/README.md", "tools/README.md"),
    ("tools/g2p/README.md", "tools/g2p/README.md"),
    ("tools/audio/README.md", "tools/audio/README.md"),
    ("tools/audio/take_check.py", "tools/audio/take_check.py"),
    ("tools/audio/requirements.txt", "tools/audio/requirements.txt"),
    ("tools/audio/requirements-transcribe.txt", "tools/audio/requirements-transcribe.txt"),
)
SCRIPT_FILES = (
    "check_song.py",
    "check_jobs.py",
    "check_update.py",
    "ranking_form.py",
    "check_rap_examples.py",
    "validate_skill.py",
    "rhyme_lab.py",
    "flow_check.py",
    "pronunciation_sheet.py",
    "setup_tools.py",
    "doctor.py",
)


def version(root: Path) -> str:
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    match = re.search(r'^\s+version:\s*"?([^\s"]+)', text, re.M)
    if not match:
        raise SystemExit("no metadata.version in SKILL.md")
    return match.group(1)


def entries(root: Path) -> list[tuple[Path, str]]:
    files = [(root / src, arc) for src, arc in FILES]
    files += [
        (root / "references" / p.name, f"references/{p.name}")
        for p in sorted((root / "references").glob("*.md"))
    ]
    files += [(root / "scripts" / name, f"scripts/{name}") for name in SCRIPT_FILES]
    files += [
        (p, f"examples/{p.name}") for p in sorted((root / "examples").iterdir()) if p.is_file()
    ]
    for src, _ in files:
        if not src.is_file():
            raise SystemExit(f"missing package file: {src}")
    return sorted(files, key=lambda item: item[1])


def add_bytes(zf: zipfile.ZipFile, arc: str, data: bytes) -> None:
    info = zipfile.ZipInfo(arc, date_time=ZIP_EPOCH)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def ranking_html() -> bytes:
    """Build the tester ranking form from the current examples."""
    builder = RANKING / "make_pack.py"
    if not builder.is_file():
        raise SystemExit(f"missing ranking builder: {builder}")
    if str(RANKING) not in sys.path:
        sys.path.insert(0, str(RANKING))
    import make_pack

    return make_pack.render(make_pack.examples_pack(with_kaliber=False)).encode("utf-8")


def build(output: Path) -> Path:
    root = Path(__file__).resolve().parent.parent
    output.parent.mkdir(parents=True, exist_ok=True)
    items = [(arc, src.read_bytes()) for src, arc in entries(root)]
    items.append(("ranking.html", ranking_html()))
    items.append(("INSTALL.txt", INSTALL.encode("utf-8")))
    items.sort(key=lambda item: item[0])
    with zipfile.ZipFile(output, "w") as zf:
        for arc, data in items:
            add_bytes(zf, f"taktwerk/{arc}", data)
    return output


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        out = build(Path(tmp) / "taktwerk-beta.zip")
        with zipfile.ZipFile(out) as zf:
            names = zf.namelist()
            assert names == sorted(names), names
            assert all(name.startswith("taktwerk/") for name in names), names
            assert "taktwerk/SKILL.md" in names
            assert "taktwerk/README.md" in names
            assert "taktwerk/INSTALL.txt" in names
            assert "taktwerk/scripts/check_song.py" in names
            assert "taktwerk/scripts/check_rap_examples.py" in names
            assert "taktwerk/scripts/check_update.py" in names
            assert "taktwerk/ranking.html" in names
            assert "taktwerk/examples/README.md" in names
            assert not any("__pycache__" in name or ".ruff_cache" in name for name in names)
            assert not any(name.endswith("/") for name in names)
            zf.extractall(Path(tmp) / "x")
        package = Path(tmp) / "x" / "taktwerk"
        errors, _ = validate_skill.check_skill(package)
        assert not errors, errors
        assert "Python 3.12" in (package / "INSTALL.txt").read_text(encoding="utf-8")
        assert (package / "README.md").read_text(encoding="utf-8").startswith("# Taktwerk")
        ranking = (package / "ranking.html").read_text(encoding="utf-8")
        assert "taktwerk-rank" in ranking
        assert "__PACK_JSON__" not in ranking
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
    root = Path(__file__).resolve().parent.parent
    target = output or root / "dist" / f"taktwerk-beta-{version(root)}.zip"
    path = build(target)
    print(f"{path} ({path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
