#!/usr/bin/env python3
"""Install the optional tools into a local venv.

Usage:
  python scripts/setup_tools.py --all
  python scripts/setup_tools.py --g2p gruut --audio
  python scripts/setup_tools.py --transcribe
  python scripts/setup_tools.py --all --dry-run
  python scripts/setup_tools.py --self-test

This never touches the host Python: it creates tools/.venv and installs there.
It never installs system packages. It checks ffmpeg and eSpeak NG, prints the
platform command when one is missing, and installs the Python packages you
selected. Use the venv's Python for the optional tools; the core checkers still
run on the host Python.

G2P choices: gruut (recommended on Windows, pure Python, needs gruut-lang-de),
phonemizer (needs the eSpeak NG system binary), epitran.
Audio: librosa, soundfile, numpy. Transcription: faster-whisper (CPU int8 is
fine; the first run downloads a model). PyAV is pinned below 19 because
faster-whisper 1.2.1 still passes `metadata_errors`, which PyAV 19 removed.

Stdlib only; Python 3.12+. Exit 0 = ready, 1 = install failed, 2 = bad usage.
"""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

PACKAGES = {
    "gruut": ["gruut>=2.4", "gruut-lang-de>=2.0"],
    "phonemizer": ["phonemizer>=3.3"],
    "epitran": ["epitran>=1.2"],
    "audio": ["librosa>=1.0", "soundfile>=0.13", "numpy>=2.0"],
    # PyAV 19 removed metadata_errors; faster-whisper 1.2.1 still passes it.
    "transcribe": ["faster-whisper>=1.2", "av>=18,<19"],
}
ESPEAK_VERSION = "1.52.0"
ESPEAK_URL = (
    f"https://github.com/espeak-ng/espeak-ng/releases/download/{ESPEAK_VERSION}/espeak-ng.msi"
)
ESPEAK_SHA256 = "7f673c709ea5dd579d3b5ebb98688cc575328a6ab7438d2bc405b88cedaeafb9"


def root() -> Path:
    return Path(__file__).resolve().parent.parent


def venv_python(venv: Path) -> Path:
    if sys.platform == "win32":
        return venv / "Scripts" / "python.exe"
    return venv / "bin" / "python"


def portable_espeak() -> Path:
    return root() / "tools" / "espeak"


def espeak_portable_present() -> bool:
    return (portable_espeak() / "eSpeak NG" / "libespeak-ng.dll").is_file()


def espeak_available() -> bool:
    return shutil.which("espeak-ng") is not None or espeak_portable_present()


def install_espeak_portable(dry_run: bool) -> None:
    if sys.platform != "win32":
        print("  portable eSpeak is Windows-only; use the system package manager")
        return
    target = portable_espeak()
    if espeak_portable_present():
        print(f"  eSpeak portable: {target} (already extracted)")
        return
    print(f"  download: {ESPEAK_URL}")
    print(f"  extract: msiexec /a espeak-ng.msi /qn TARGETDIR=<temp>/out -> {target}")
    if dry_run:
        return
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        msi = Path(tmp) / "espeak-ng.msi"
        out = Path(tmp) / "out"
        urllib.request.urlretrieve(ESPEAK_URL, msi)
        digest = hashlib.sha256(msi.read_bytes()).hexdigest()
        if digest != ESPEAK_SHA256:
            raise RuntimeError(f"eSpeak MSI hash mismatch: {digest}")
        run(["msiexec", "/a", str(msi), "/qn", f"TARGETDIR={out}"])
        extracted = out / "eSpeak NG"
        if not extracted.is_dir():
            raise RuntimeError("eSpeak extraction failed; install the MSI by hand")
        destination = target / "eSpeak NG"
        if destination.exists():
            shutil.rmtree(destination)
        shutil.move(str(extracted), str(destination))
    (target / "espeak-ng.msi").unlink(missing_ok=True)
    if not espeak_portable_present():
        raise RuntimeError("eSpeak extraction failed; install the MSI by hand")
    print(f"  eSpeak portable: {target}")


def platform_commands(binary: str) -> list[str]:
    if sys.platform == "win32":
        return {
            "ffmpeg": ["winget install --id=Gyan.FFmpeg -e"],
            "espeak-ng": ["winget install --id=eSpeak-NG.eSpeak-NG -e"],
        }[binary]
    if sys.platform == "darwin":
        return [f"brew install {binary}"]
    return [
        f"sudo apt install {binary}",
        f"sudo dnf install {binary}",
        f"sudo pacman -S {binary}",
    ]


def selected(args) -> list[str]:
    if args.all:
        g2p = "gruut"
        audio = True
        transcribe = True
    else:
        g2p = args.g2p
        audio = args.audio
        transcribe = args.transcribe
    packages = []
    if g2p and g2p != "none":
        packages += PACKAGES[g2p]
    if audio or transcribe:
        packages += PACKAGES["audio"]
    if transcribe:
        packages += PACKAGES["transcribe"]
    return list(dict.fromkeys(packages))


def system_checks(g2p: str, audio: bool, transcribe: bool) -> list[tuple[str, bool, list[str]]]:
    checks = []
    if audio or transcribe:
        checks.append(("ffmpeg", shutil.which("ffmpeg") is not None, platform_commands("ffmpeg")))
    if g2p == "phonemizer":
        checks.append(("espeak-ng", espeak_available(), platform_commands("espeak-ng")))
    return checks


def self_test() -> int:
    venv = Path("tools") / ".venv"
    python = venv_python(venv)
    if sys.platform == "win32":
        assert python.name == "python.exe" and "Scripts" in python.parts
    else:
        assert python.name == "python" and "bin" in python.parts
    assert platform_commands("ffmpeg")
    assert PACKAGES["gruut"] and PACKAGES["audio"] and PACKAGES["transcribe"]
    assert ESPEAK_VERSION in ESPEAK_URL
    assert len(ESPEAK_SHA256) == 64
    assert portable_espeak().name == "espeak"
    assert isinstance(espeak_portable_present(), bool)
    assert json.dumps(PACKAGES)
    print("self-test ok")
    return 0


def run(command: list[str]) -> None:
    print("+ " + " ".join(command))
    subprocess.run(command, check=True)


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description="Install optional Taktwerk tools into a local venv.",
        epilog="Recommended: python scripts/setup_tools.py --all",
    )
    parser.add_argument("--all", action="store_true", help="gruut, audio and transcription")
    parser.add_argument(
        "--g2p",
        choices=("gruut", "phonemizer", "epitran", "none"),
        default="none",
        help="German G2P backend (gruut is the Windows-friendly default)",
    )
    parser.add_argument("--audio", action="store_true", help="librosa, soundfile, numpy")
    parser.add_argument("--transcribe", action="store_true", help="faster-whisper")
    parser.add_argument("--venv", default=str(root() / "tools" / ".venv"))
    parser.add_argument("--dry-run", action="store_true", help="print the commands only")
    parser.add_argument("--yes", action="store_true", help="do not ask for confirmation")
    parser.add_argument("--upgrade", action="store_true", help="pass --upgrade to pip")
    parser.add_argument(
        "--espeak-portable",
        action="store_true",
        help="extract eSpeak NG into tools/espeak/ (Windows, no admin)",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    if args.espeak_portable and not args.all and args.g2p == "none":
        args.g2p = "phonemizer"

    packages = selected(args)
    if args.espeak_portable and "phonemizer>=3.3" not in packages:
        packages += PACKAGES["phonemizer"]
    if not packages and not args.espeak_portable:
        parser.print_help()
        return 2

    venv = Path(args.venv).resolve()
    python = venv_python(venv)
    print("Taktwerk optional tools")
    print(f"  venv: {venv}")
    print(f"  install: {', '.join(packages) if packages else 'none'}")
    if args.espeak_portable:
        try:
            install_espeak_portable(args.dry_run)
        except (OSError, subprocess.CalledProcessError, RuntimeError) as exc:
            print(f"eSpeak portable failed: {exc}", file=sys.stderr)
            return 1
    checks = system_checks(
        args.g2p if not args.all else "gruut",
        args.audio or args.all,
        args.transcribe or args.all,
    )
    if checks:
        for binary, found, commands in checks:
            print(f"  system {binary}: {'found' if found else 'missing'}")
            if not found:
                for command in commands:
                    print(f"    {command}")
    espeak = espeak_available()
    print(
        f"  eSpeak NG: {'found' if espeak else 'not installed'} "
        "(only for --g2p phonemizer; gruut does not use it)"
    )
    if sys.platform == "win32" and not espeak:
        print("    add --espeak-portable to extract it without admin")
    if args.transcribe or args.all:
        print("  transcription: the first run downloads a model; start with tiny")
    if not venv.exists():
        print(f"  create: {sys.executable} -m venv {venv}")
    if args.dry_run:
        print("  dry run: nothing installed")
        return 0

    if not args.yes:
        if not sys.stdin.isatty():
            print(
                "  non-interactive shell: pass --yes to install or --dry-run to preview",
                file=sys.stderr,
            )
            return 2
        answer = input("Continue? [y/N] ").strip().lower()
        if answer not in ("y", "yes"):
            print("  cancelled")
            return 2

    try:
        if not python.exists():
            run([sys.executable, "-m", "venv", str(venv)])
        command = [str(python), "-m", "pip", "install"]
        if args.upgrade:
            command.append("--upgrade")
        command += packages
        run(command)
    except subprocess.CalledProcessError as exc:
        print(f"install failed: {exc}", file=sys.stderr)
        return 1

    print("  installed")
    print("  next:")
    g2p = "gruut" if args.all else args.g2p
    if g2p and g2p != "none":
        print(f"    {python} scripts/rhyme_lab.py --g2p {g2p} song.txt")
    if args.audio or args.all or args.transcribe:
        print(f"    {python} tools/audio/take_check.py take.wav --lyric song.txt --bpm 90")
    if args.transcribe or args.all:
        print(f"    {python} tools/audio/take_check.py take.wav --transcribe")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
