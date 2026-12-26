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

G2P choices: gruut (default on Windows, needs gruut-lang-de and Python deps;
upstream archived 2024-11-15),
phonemizer (needs the eSpeak NG system binary), epitran.
Audio: librosa, soundfile, numpy. Transcription: faster-whisper (CPU int8 is
fine; the first run downloads a model). PyAV is pinned below 19 because
faster-whisper 1.2.1 still passes `metadata_errors`, which PyAV 19 removed.

Every install goes through the hashed lockfiles in tools/locks/, generated
from the exact direct pins in tools/requirements-g2p.txt and
tools/audio/requirements*.txt with:
  uv pip compile --python-version 3.12 --universal --generate-hashes \
      --output-file tools/locks/<group>.lock <direct requirements>
Bump a direct pin, regenerate that group's lock, and re-run --self-test.
Confirmation is asked before anything is downloaded.

Stdlib only; Python 3.12+. Exit 0 = ready, 1 = install failed, 2 = bad usage.
"""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

# Direct dependencies are pinned exactly in tools/requirements-g2p.txt and
# tools/audio/requirements*.txt (the single source). Full transitive closures
# with hashes live in tools/locks/<group>.lock, generated from those files:
#   uv pip compile --python-version 3.12 --universal --generate-hashes ...
# installs always use --require-hashes against these locks.
LOCKS = {
    "gruut": "gruut.lock",
    "phonemizer": "phonemizer.lock",
    "epitran": "epitran.lock",
    "audio": "audio.lock",
    "transcribe": "transcribe.lock",
    "demucs": "demucs.lock",
}
# Kept for callers/tests that inspected the old spec table.
PACKAGES = LOCKS
ESPEAK_VERSION = "1.52.0"
ESPEAK_URL = (
    f"https://github.com/espeak-ng/espeak-ng/releases/download/{ESPEAK_VERSION}/espeak-ng.msi"
)
ESPEAK_SHA256 = "7f673c709ea5dd579d3b5ebb98688cc575328a6ab7438d2bc405b88cedaeafb9"
# SHA-256 of libespeak-ng.dll extracted from that MSI (1.52.0). A pre-existing
# extraction is only trusted when it matches; otherwise it is re-extracted.
ESPEAK_DLL_SHA256 = "e737572df0a35a32b7bd444537c661c1c916b13b0b91351030c7f1d531307beb"


def root() -> Path:
    return Path(__file__).resolve().parent.parent


def venv_python(venv: Path) -> Path:
    if sys.platform == "win32":
        return venv / "Scripts" / "python.exe"
    return venv / "bin" / "python"


def portable_espeak() -> Path:
    return root() / "tools" / "espeak"


def espeak_portable_present() -> bool:
    dll = portable_espeak() / "eSpeak NG" / "libespeak-ng.dll"
    if not dll.is_file():
        return False
    try:
        return hashlib.sha256(dll.read_bytes()).hexdigest() == ESPEAK_DLL_SHA256
    except OSError:
        return False


def espeak_available() -> bool:
    return shutil.which("espeak-ng") is not None or espeak_portable_present()


class _HttpsOnlyRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse redirects away from HTTPS (mirrors check_update.py)."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001 - stdlib signature
        joined = urllib.parse.urljoin(req.full_url, newurl)
        if urllib.parse.urlparse(joined).scheme.lower() != "https":
            return None
        return super().redirect_request(req, fp, code, msg, headers, joined)


def install_espeak_portable() -> None:
    if sys.platform != "win32":
        print("  portable eSpeak is Windows-only; use the system package manager")
        return
    target = portable_espeak()
    if espeak_portable_present():
        print(f"  eSpeak portable: {target} (already extracted)")
        return
    print(f"  download: {ESPEAK_URL}")
    print(f"  extract: msiexec /a espeak-ng.msi /qn TARGETDIR=<temp>/out -> {target}")
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        msi = Path(tmp) / "espeak-ng.msi"
        out = Path(tmp) / "out"
        # Timed, streamed download with a hard size cap: a hung or ballooned
        # asset fails here instead of hanging the installer forever.
        request = urllib.request.Request(ESPEAK_URL, headers={"User-Agent": "taktwerk-setup"})
        opener = urllib.request.build_opener(_HttpsOnlyRedirect())
        downloaded = 0
        with opener.open(request, timeout=60) as response, msi.open("wb") as handle:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                downloaded += len(chunk)
                if downloaded > 30 * 1024 * 1024:
                    raise RuntimeError("eSpeak MSI download exceeded 30 MiB cap")
                handle.write(chunk)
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


def platform_commands(binary: str, platform_name: str | None = None) -> list[str]:
    name = sys.platform if platform_name is None else platform_name
    if name == "win32":
        return {
            "ffmpeg": ["winget install --id=Gyan.FFmpeg -e"],
            "espeak-ng": ["winget install --id=eSpeak-NG.eSpeak-NG -e"],
        }[binary]
    if name == "linux":
        return [
            f"sudo apt install {binary}",
            f"sudo dnf install {binary}",
            f"sudo pacman -S {binary}",
        ]
    return []


def lock_path(group: str) -> Path:
    return root() / "tools" / "locks" / LOCKS[group]


def selected(args) -> list[str]:
    """Lock file paths for the requested groups, deduplicated."""
    if args.all:
        groups = ["gruut", "audio", "transcribe"]
        if getattr(args, "separate", False):
            groups.append("demucs")
    else:
        groups = []
        if args.g2p and args.g2p != "none":
            groups.append(args.g2p)
        if args.audio or args.transcribe:
            groups.append("audio")
        if args.transcribe:
            groups.append("transcribe")
        if getattr(args, "separate", False):
            groups.append("demucs")
    return list(dict.fromkeys(str(lock_path(group)) for group in groups))


def separate_venv_for(venv: Path) -> Path:
    """Demucs gets its own venv: torch 2.2.2 needs NumPy 1.x, the main venv
    keeps NumPy 2.x for librosa. One venv cannot satisfy both locks."""
    default_main = (root() / "tools" / ".venv").resolve()
    if venv.resolve() == default_main:
        return root() / "tools" / ".venv-separate"
    return venv.parent / f"{venv.name}-separate"


def install_jobs(args, packages: list[str]) -> list[tuple[Path, list[str]]]:
    """(venv, lock paths) pairs: demucs alone in its venv, the rest together."""
    demucs_lock = str(lock_path("demucs"))
    jobs: list[tuple[Path, list[str]]] = []
    main_locks = [p for p in packages if p != demucs_lock]
    main_venv = Path(args.venv).resolve()
    if main_locks:
        jobs.append((main_venv, main_locks))
    if demucs_lock in packages:
        jobs.append((separate_venv_for(main_venv), [demucs_lock]))
    return jobs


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
    assert platform_commands("ffmpeg", "win32")[0].startswith("winget install")
    assert platform_commands("ffmpeg", "linux")
    assert platform_commands("ffmpeg", "darwin") == []
    assert PACKAGES["gruut"] and PACKAGES["audio"] and PACKAGES["transcribe"]
    for group in LOCKS:
        lock = lock_path(group)
        assert lock.is_file(), lock
        assert "--hash=sha256:" in lock.read_text(encoding="utf-8"), lock
    transcribe_req = (root() / "tools/audio/requirements-transcribe.txt").read_text(
        encoding="utf-8"
    )
    assert "av==18.1.1" in transcribe_req
    assert separate_venv_for(root() / "tools" / ".venv") == root() / "tools" / ".venv-separate"
    custom = separate_venv_for(Path("somewhere") / "myvenv")
    assert custom.name == "myvenv-separate", custom
    assert ESPEAK_VERSION in ESPEAK_URL
    assert len(ESPEAK_SHA256) == 64
    assert len(ESPEAK_DLL_SHA256) == 64
    assert portable_espeak().name == "espeak"
    assert isinstance(espeak_portable_present(), bool)
    handler = _HttpsOnlyRedirect()
    req = urllib.request.Request("https://example.com/a.msi")
    assert handler.redirect_request(req, None, 302, "Found", {}, "http://127.0.0.1/x") is None
    relative = handler.redirect_request(req, None, 302, "Found", {}, "/b.msi")
    assert relative is not None and relative.full_url == "https://example.com/b.msi"
    assert json.dumps(PACKAGES)
    print("self-test ok")
    return 0


def run(command: list[str]) -> None:
    print("+ " + " ".join(command))
    subprocess.run(command, check=True)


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
    parser.add_argument(
        "--separate",
        action="store_true",
        help="Demucs vocal separation for take_check.py --separate (torch-scale; not in --all)",
    )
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
    if sys.platform == "darwin":
        print(
            "macOS is not supported: Taktwerk core targets Windows (official) "
            "and Linux (best effort, experimental); optional tools are Windows-only.",
            file=sys.stderr,
        )
        return 2
    if args.all and args.g2p not in ("none", "gruut"):
        parser.error("--all installs gruut; pass --g2p without --all for another backend")
    if args.espeak_portable and not args.all and args.g2p == "none":
        args.g2p = "phonemizer"

    packages = selected(args)
    if args.espeak_portable and str(lock_path("phonemizer")) not in packages:
        packages.append(str(lock_path("phonemizer")))
    if not packages and not args.espeak_portable:
        parser.print_help()
        return 2

    venv = Path(args.venv).resolve()
    python = venv_python(venv)
    jobs = install_jobs(args, packages)
    print("Taktwerk optional tools")
    for job_venv, job_locks in jobs:
        print(f"  venv: {job_venv}")
        print(f"  install: {', '.join(job_locks)} (hash-verified locks)")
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
        print(
            "  transcription: the first run needs --allow-model-download to fetch a model; "
            "base is the default, tiny loops on sung German"
        )
    if not venv.exists():
        print(f"  create: {sys.executable} -m venv {venv}")
    for job_venv, job_locks in jobs:
        if not job_venv.exists():
            print(f"  create: {sys.executable} -m venv {job_venv}")
        pip_command = [str(venv_python(job_venv)), "-m", "pip", "install", "--require-hashes"]
        if args.upgrade:
            pip_command.append("--upgrade")
        for lock in job_locks:
            pip_command += ["-r", lock]
        print("+ " + " ".join(pip_command))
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

    # Download/extract only after consent (dry-run returned above).
    if args.espeak_portable:
        try:
            install_espeak_portable()
        except (OSError, subprocess.CalledProcessError, RuntimeError) as exc:
            print(f"eSpeak portable failed: {exc}", file=sys.stderr)
            return 1

    try:
        for job_venv, job_locks in jobs:
            job_python = venv_python(job_venv)
            if not job_python.exists():
                run([sys.executable, "-m", "venv", str(job_venv)])
            command = [str(job_python), "-m", "pip", "install", "--require-hashes"]
            if args.upgrade:
                command.append("--upgrade")
            for lock in job_locks:
                command += ["-r", lock]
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
    if getattr(args, "separate", False):
        sep_python = venv_python(separate_venv_for(venv))
        print(f"  separation venv: {sep_python} (take_check.py --separate finds it automatically)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
