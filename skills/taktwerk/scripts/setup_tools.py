#!/usr/bin/env python3
"""Install the optional tools into a local venv.

Usage:
  python scripts/setup_tools.py --all
  python scripts/setup_tools.py --g2p phonemizer --audio
  python scripts/setup_tools.py --transcribe
  python scripts/setup_tools.py --all --dry-run
  python scripts/setup_tools.py --self-test

This never touches the host Python: it creates tools/.venv and installs there.
It never installs system packages. It checks ffmpeg and eSpeak NG, prints the
platform command when one is missing, and installs the Python packages you
selected. Use the venv's Python for the optional tools; the core checkers still
run on the host Python.

G2P choices: phonemizer (default, with system or portable eSpeak NG), epitran.
The archived gruut backend was removed in 5.26.0.
Audio: librosa, soundfile, numpy. Transcription: faster-whisper (CPU int8 is
fine; the first run downloads a model). PyAV is pinned below 19 because
faster-whisper 1.2.1 still passes `metadata_errors`, which PyAV 19 removed.

Every install goes through the hashed lockfiles in tools/locks/, generated
from the exact direct pins in tools/requirements-g2p.txt and
tools/audio/requirements*.txt with:
  uv pip compile --python-version 3.13 --upgrade --generate-hashes \
      --output-file tools/locks/<group>.lock <direct requirements>
These are Windows-targeted locks for the optional stack. Bump a direct pin,
regenerate that group's lock, and re-run --self-test. Confirmation is asked
before anything is downloaded.

Stdlib only. Core runs on Python 3.12+; optional tools require Windows and
Python 3.13. Exit 0 = ready, 1 = install failed, 2 = bad usage.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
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
#   uv pip compile --python-version 3.13 --upgrade --generate-hashes ...
# installs always use --require-hashes against these locks.
LOCKS = {
    "phonemizer": "phonemizer.lock",
    "epitran": "epitran.lock",
    "audio": "audio.lock",
    "transcribe": "transcribe.lock",
    "demucs": "demucs.lock",
    "demucs-cpu": "demucs-cpu.lock",
}
# Kept for callers/tests that inspected the old spec table.
PACKAGES = LOCKS
MIN_OPTIONAL_PYTHON = (3, 13)
ESPEAK_VERSION = "1.52.0"
ESPEAK_URL = (
    f"https://github.com/espeak-ng/espeak-ng/releases/download/{ESPEAK_VERSION}/espeak-ng.msi"
)
ESPEAK_SHA256 = "7f673c709ea5dd579d3b5ebb98688cc575328a6ab7438d2bc405b88cedaeafb9"
# SHA-256 of libespeak-ng.dll extracted from that MSI (1.52.0). A pre-existing
# extraction is only trusted when it matches; otherwise it is re-extracted.
ESPEAK_DLL_SHA256 = "e737572df0a35a32b7bd444537c661c1c916b13b0b91351030c7f1d531307beb"
PYTORCH_CU132_INDEX = "https://download.pytorch.org/whl/cu132"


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


def optional_python_supported(version_info: tuple[int, ...] | None = None) -> bool:
    """Optional tools use the Python 3.13 wheel set; core stays 3.12+.

    Newer minors are not claimed until every locked group is proven there
    (e.g. editdistance has no cp314 wheel, onnxruntime no cp315 wheel).
    """
    current = sys.version_info if version_info is None else version_info
    return tuple(current[:2]) == MIN_OPTIONAL_PYTHON


def version_label(version: tuple[int, int] | None) -> str:
    return f"{version[0]}.{version[1]}" if version else "unknown"


def venv_python_version(python: Path) -> tuple[int, int] | None:
    """Read the interpreter version declared by the venv's pyvenv.cfg."""
    cfg = python.parent.parent / "pyvenv.cfg"
    try:
        text = cfg.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    for line in text.splitlines():
        key, sep, value = line.partition("=")
        if not sep or key.strip() not in ("version", "version_info"):
            continue
        match = re.match(r"\s*(\d+)\.(\d+)", value)
        if match:
            return int(match.group(1)), int(match.group(2))
    return None


def outdated_venvs(
    jobs: list[tuple[Path, list[str]]],
) -> list[tuple[Path, tuple[int, int] | None]]:
    """Existing target venvs whose own Python is not the locked 3.13 target."""
    outdated: list[tuple[Path, tuple[int, int] | None]] = []
    seen: set[str] = set()
    for job_venv, _locks in jobs:
        key = str(job_venv)
        if key in seen:
            continue
        seen.add(key)
        if not venv_python(job_venv).exists():
            continue
        found = venv_python_version(venv_python(job_venv))
        if found != MIN_OPTIONAL_PYTHON:
            outdated.append((job_venv, found))
    return outdated


def managed_venv(venv: Path) -> bool:
    """True only for the wizard-owned default venv paths under tools/."""
    tools_dir = (root() / "tools").resolve()
    resolved = venv.resolve()
    return resolved.parent == tools_dir and resolved.name in (".venv", ".venv-separate")


def wants_portable_espeak(
    explicit: bool,
    phonemizer_selected: bool,
    system_espeak: bool,
    portable_present: bool,
    platform_name: str | None = None,
) -> bool:
    """Whether to download/extract the pinned portable eSpeak MSI.

    Explicit `--espeak-portable` forces it; otherwise selecting phonemizer
    plans it only on Windows when neither system eSpeak nor a verified
    portable copy is already available.
    """
    platform = sys.platform if platform_name is None else platform_name
    if platform != "win32" or portable_present:
        return False
    return explicit or (phonemizer_selected and not system_espeak)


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
        groups = ["phonemizer", "audio", "transcribe"]
        if getattr(args, "separate", False):
            groups.append(
                choose_demucs_group(
                    getattr(args, "cpu_only", False),
                    getattr(args, "gpu", False),
                    shutil.which("nvidia-smi") is not None,
                )
            )
    else:
        groups = []
        if args.g2p and args.g2p != "none":
            groups.append(args.g2p)
        if args.audio or args.transcribe:
            groups.append("audio")
        if args.transcribe:
            groups.append("transcribe")
        if getattr(args, "separate", False):
            groups.append(
                choose_demucs_group(
                    getattr(args, "cpu_only", False),
                    getattr(args, "gpu", False),
                    shutil.which("nvidia-smi") is not None,
                )
            )
    return list(dict.fromkeys(str(lock_path(group)) for group in groups))


def choose_demucs_group(cpu_only: bool, force_gpu: bool, nvidia_present: bool) -> str:
    """Default to the CUDA build when an NVIDIA GPU is present; else CPU build."""
    if cpu_only:
        return "demucs-cpu"
    if force_gpu or nvidia_present:
        return "demucs"
    return "demucs-cpu"


def separate_venv_for(venv: Path) -> Path:
    """Demucs gets its own venv to isolate torch-scale dependencies from the
    lightweight audio/transcription stack."""
    default_main = (root() / "tools" / ".venv").resolve()
    if venv.resolve() == default_main:
        return root() / "tools" / ".venv-separate"
    return venv.parent / f"{venv.name}-separate"


def install_jobs(args, packages: list[str]) -> list[tuple[Path, list[str]]]:
    """(venv, lock paths) pairs: demucs alone in its venv, the rest together."""
    demucs_locks = {str(lock_path("demucs")), str(lock_path("demucs-cpu"))}
    jobs: list[tuple[Path, list[str]]] = []
    main_locks = [p for p in packages if p not in demucs_locks]
    selected_demucs = [p for p in packages if p in demucs_locks]
    main_venv = Path(args.venv).resolve()
    if main_locks:
        jobs.append((main_venv, main_locks))
    if selected_demucs:
        jobs.append((separate_venv_for(main_venv), selected_demucs))
    return jobs


def system_checks(g2p: str, audio: bool, transcribe: bool) -> list[tuple[str, bool, list[str]]]:
    checks = []
    if audio or transcribe:
        checks.append(("ffmpeg", shutil.which("ffmpeg") is not None, platform_commands("ffmpeg")))
    if g2p == "phonemizer":
        checks.append(("espeak-ng", espeak_available(), platform_commands("espeak-ng")))
    return checks


def install_platform_supported(platform_name: str | None = None) -> bool:
    """Optional tools are installed on Windows only; docs and doctor agree."""
    return (sys.platform if platform_name is None else platform_name) == "win32"


def pip_install_command(venv: Path, locks: list[str], upgrade: bool) -> list[str]:
    command = [str(venv_python(venv)), "-m", "pip", "install", "--require-hashes"]
    if upgrade:
        command.append("--upgrade")
    # The CUDA lock pins +cu132, which exists only on PyTorch's index; the
    # CPU lock and every other group must keep using PyPI alone.
    if any(Path(lock).name == "demucs.lock" for lock in locks):
        command += ["--extra-index-url", PYTORCH_CU132_INDEX]
    for lock in locks:
        command += ["-r", lock]
    return command


def epitran_build_note(
    platform_name: str | None = None, version_info: tuple[int, ...] | None = None
) -> str | None:
    """Warn before Epitran on Windows/Python 3.13: editdistance has no wheel."""
    platform = sys.platform if platform_name is None else platform_name
    version = tuple((sys.version_info if version_info is None else version_info)[:2])
    if platform == "win32" and version == (3, 13):
        return (
            "epitran on Windows/Python 3.13 needs Microsoft C++ Build Tools: "
            "editdistance==0.8.1 has no cp313 wheel and pip must build its sdist. "
            "Install Build Tools, or skip epitran; phonemizer is the default G2P."
        )
    return None


def preview_lines(
    jobs: list[tuple[Path, list[str]]],
    upgrade: bool,
    espeak_download: bool,
    recreate: dict[Path, tuple[int, int] | None] | None = None,
) -> list[str]:
    """What an install would do, in execution order."""
    lines = []
    if espeak_download and sys.platform == "win32" and not espeak_portable_present():
        lines.append(f"  download: {ESPEAK_URL}")
        lines.append(f"  extract: msiexec /a (no admin) -> {portable_espeak()}")
    for job_venv, job_locks in jobs:
        if job_venv in (recreate or {}):
            lines.append(
                f"  replace: {job_venv} (old Python {version_label(recreate[job_venv])} "
                f"-> {sys.executable} -m venv {job_venv})"
            )
        elif not job_venv.exists():
            lines.append(f"  create: {sys.executable} -m venv {job_venv}")
        lines.append("+ " + " ".join(pip_install_command(job_venv, job_locks, upgrade)))
    return lines


# Direct requirement file -> package name -> lock group that must carry the pin.
DIRECT_PINS = {
    "tools/requirements-g2p.txt": {
        "phonemizer": "phonemizer",
        "epitran": "epitran",
    },
    "tools/audio/requirements.txt": "audio",
    "tools/audio/requirements-transcribe.txt": "transcribe",
    "tools/requirements-separate.txt": ("demucs", "demucs-cpu"),
}


def direct_pins(text: str) -> list[tuple[str, str]]:
    return re.findall(r"^([A-Za-z0-9_.-]+)==([^\s;\\#]+)", text, re.MULTILINE)


def check_direct_pins() -> None:
    """Every exact direct pin must appear at the same version in its lock."""
    for relative, groups in DIRECT_PINS.items():
        pins = direct_pins((root() / relative).read_text(encoding="utf-8"))
        assert pins, relative
        for name, version in pins:
            if isinstance(groups, str):
                group_list = (groups,)
            elif isinstance(groups, dict):
                group_list = (groups[name],)
            else:
                group_list = tuple(groups)
            for group in group_list:
                locked = direct_pins(lock_path(group).read_text(encoding="utf-8"))
                assert (name.lower(), version) in [(n.lower(), v) for n, v in locked], (
                    f"{relative}: {name}=={version} not in {LOCKS[group]}"
                )


def self_test() -> int:
    check_direct_pins()
    assert optional_python_supported((3, 12, 10)) is False
    assert optional_python_supported((3, 13, 0)) is True
    assert optional_python_supported((3, 14, 0)) is False
    assert optional_python_supported((3, 15, 0)) is False
    assert install_platform_supported("win32")
    assert not install_platform_supported("linux")
    assert not install_platform_supported("darwin")
    import contextlib
    import io

    original_platform = sys.platform
    try:
        for fake_platform in ("linux", "darwin"):
            sys.platform = fake_platform
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                code = main(["--g2p", "phonemizer", "--dry-run"])
            assert code == 2 and "Windows only" in err.getvalue(), (
                fake_platform,
                code,
                err.getvalue(),
            )
    finally:
        sys.platform = original_platform
    with tempfile.TemporaryDirectory() as tmp:
        main_venv = Path(tmp) / "main"
        side_venv = Path(tmp) / "side"
        both = preview_lines([(main_venv, ["a.lock"]), (side_venv, ["b.lock"])], False, False)
        assert sum(line.startswith("  create:") for line in both) == 2, both
        only_side = preview_lines([(side_venv, ["b.lock"])], True, False)
        assert sum(line.startswith("  create:") for line in only_side) == 1, only_side
        assert str(main_venv) not in " ".join(only_side)
        assert "--upgrade" in only_side[-1]
        portable = preview_lines([], False, True)
        expected_download = sys.platform == "win32" and not espeak_portable_present()
        assert any(ESPEAK_URL in line for line in portable) is expected_download, portable
    assert wants_portable_espeak(
        explicit=False,
        phonemizer_selected=True,
        system_espeak=False,
        portable_present=False,
        platform_name="win32",
    )
    assert not wants_portable_espeak(
        explicit=False,
        phonemizer_selected=True,
        system_espeak=True,
        portable_present=False,
        platform_name="win32",
    )
    assert not wants_portable_espeak(
        explicit=False,
        phonemizer_selected=True,
        system_espeak=False,
        portable_present=True,
        platform_name="win32",
    )
    assert not wants_portable_espeak(
        explicit=True,
        phonemizer_selected=True,
        system_espeak=False,
        portable_present=False,
        platform_name="linux",
    )
    assert wants_portable_espeak(
        explicit=True,
        phonemizer_selected=False,
        system_espeak=True,
        portable_present=False,
        platform_name="win32",
    )
    # An existing venv is reused only when its own Python matches the lock
    # target. Old 3.12 venvs from v5.25.x would otherwise reach pip and fail.
    with tempfile.TemporaryDirectory() as pyvenv_tmp:
        fake_old = Path(pyvenv_tmp) / "old-venv"
        fake_current = Path(pyvenv_tmp) / "current-venv"
        fake_newer = Path(pyvenv_tmp) / "newer-venv"
        for fake_venv in (fake_old, fake_current, fake_newer):
            fake_python = venv_python(fake_venv)
            fake_python.parent.mkdir(parents=True)
            fake_python.write_bytes(b"")
        (fake_old / "pyvenv.cfg").write_text("version = 3.12.10\n", encoding="utf-8")
        (fake_current / "pyvenv.cfg").write_text(
            "version_info = 3.13.15.final.0\n", encoding="utf-8"
        )
        (fake_newer / "pyvenv.cfg").write_text("version = 3.14.0\n", encoding="utf-8")
        assert venv_python_version(venv_python(fake_old)) == (3, 12)
        assert venv_python_version(venv_python(fake_current)) == (3, 13)
        assert outdated_venvs([(fake_old, ["a.lock"])]) == [(fake_old, (3, 12))]
        assert outdated_venvs([(fake_current, ["a.lock"])]) == []
        assert outdated_venvs([(fake_newer, ["a.lock"])]) == [(fake_newer, (3, 14))]
        assert managed_venv(fake_old) is False
        assert managed_venv(root() / "tools" / ".venv") is True
        assert managed_venv(root() / "tools" / ".venv-separate") is True
        recreate = dict(outdated_venvs([(fake_old, ["a.lock"])]))
        replaced = preview_lines(
            [(fake_old, ["a.lock"]), (fake_current, ["b.lock"])],
            False,
            False,
            recreate,
        )
        assert sum(line.startswith("  replace:") for line in replaced) == 1, replaced
        assert not any(line.startswith("  create:") for line in replaced), replaced
        assert "Python 3.12" in " ".join(replaced), replaced
    all_args = argparse.Namespace(
        all=True, g2p="none", audio=False, transcribe=False, separate=False
    )
    all_packages = selected(all_args)
    assert any(path.endswith("phonemizer.lock") for path in all_packages), all_packages
    assert not any("gruut" in path for path in all_packages), all_packages
    assert any(path.endswith("audio.lock") for path in all_packages), all_packages
    assert any(path.endswith("transcribe.lock") for path in all_packages), all_packages
    assert not any(path.endswith("demucs.lock") for path in all_packages), all_packages
    separate_args = argparse.Namespace(
        all=True, g2p="none", audio=False, transcribe=False, separate=True
    )
    separate_selected = selected(separate_args)
    assert any(
        Path(path).name in ("demucs.lock", "demucs-cpu.lock") for path in separate_selected
    ), separate_selected
    assert choose_demucs_group(False, False, True) == "demucs"
    assert choose_demucs_group(False, False, False) == "demucs-cpu"
    assert choose_demucs_group(True, False, True) == "demucs-cpu"
    assert choose_demucs_group(False, True, False) == "demucs"
    cpu_args = argparse.Namespace(
        all=False, g2p="none", audio=False, transcribe=False, separate=True, cpu_only=True
    )
    assert any(path.endswith("demucs-cpu.lock") for path in selected(cpu_args))
    gpu_args = argparse.Namespace(
        all=False, g2p="none", audio=False, transcribe=False, separate=True, gpu=True
    )
    assert any(path.endswith("demucs.lock") for path in selected(gpu_args))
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
    assert "gruut" not in PACKAGES
    assert PACKAGES["phonemizer"] and PACKAGES["audio"] and PACKAGES["transcribe"]
    assert MIN_OPTIONAL_PYTHON == (3, 13)
    gpu_cmd = pip_install_command(Path("v"), [str(lock_path("demucs"))], False)
    assert "--extra-index-url" in gpu_cmd and PYTORCH_CU132_INDEX in gpu_cmd, gpu_cmd
    cpu_cmd = pip_install_command(Path("v"), [str(lock_path("demucs-cpu"))], False)
    assert "--extra-index-url" not in cpu_cmd, cpu_cmd
    audio_cmd = pip_install_command(Path("v"), [str(lock_path("audio"))], False)
    assert "--extra-index-url" not in audio_cmd, audio_cmd
    note = epitran_build_note("win32", (3, 13, 0))
    assert note and "Build Tools" in note and "editdistance" in note, note
    assert epitran_build_note("win32", (3, 12, 0)) is None
    assert epitran_build_note("linux", (3, 13, 0)) is None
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
    parser.add_argument(
        "--all",
        action="store_true",
        help="phonemizer + eSpeak NG, audio and transcription",
    )
    parser.add_argument(
        "--g2p",
        choices=("phonemizer", "epitran", "none"),
        default="none",
        help="German G2P backend (phonemizer + eSpeak NG is the maintained default)",
    )
    parser.add_argument("--audio", action="store_true", help="librosa, soundfile, numpy")
    parser.add_argument("--transcribe", action="store_true", help="faster-whisper")
    parser.add_argument(
        "--separate",
        action="store_true",
        help="Demucs vocal separation for take_check.py --separate (torch-scale; not in --all); "
        "defaults to CUDA torch when NVIDIA is present, CPU build otherwise",
    )
    parser.add_argument(
        "--cpu-only",
        action="store_true",
        help="with --separate: install the CPU-only Demucs/torch lock instead of CUDA",
    )
    parser.add_argument(
        "--gpu",
        action="store_true",
        help="with --separate: force the CUDA Demucs/torch lock even if nvidia-smi is absent",
    )
    parser.add_argument("--venv", default=str(root() / "tools" / ".venv"))
    parser.add_argument("--dry-run", action="store_true", help="print the commands only")
    parser.add_argument("--yes", action="store_true", help="do not ask for confirmation")
    parser.add_argument("--upgrade", action="store_true", help="pass --upgrade to pip")
    parser.add_argument(
        "--espeak-portable",
        action="store_true",
        help="extract pinned eSpeak NG into tools/espeak/ (Windows, no admin); "
        "automatic with phonemizer when no system eSpeak is found",
    )
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    if not install_platform_supported():
        print(
            f"Optional tools are supported on Windows only; install requests on "
            f"{sys.platform} are refused. Taktwerk core still runs on Windows "
            "(official) and Linux (best effort, experimental).",
            file=sys.stderr,
        )
        return 2
    if not optional_python_supported():
        print(
            f"Optional tools require Python 3.13 (found {sys.version.split()[0]}); "
            "Taktwerk core still runs on Python 3.12+.",
            file=sys.stderr,
        )
        return 2
    if args.all and args.g2p not in ("none", "phonemizer"):
        parser.error("--all installs phonemizer; pass --g2p without --all for another backend")
    if args.cpu_only and args.gpu:
        parser.error("--cpu-only and --gpu are mutually exclusive")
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
    outdated = outdated_venvs(jobs)
    for old_venv, found in outdated:
        if not managed_venv(old_venv):
            print(
                f"Existing venv {old_venv} uses Python {version_label(found)}; "
                "optional tools require Python 3.13. Remove that venv or pass a fresh --venv.",
                file=sys.stderr,
            )
            return 2
    recreate = dict(outdated)
    g2p = "phonemizer" if args.all else args.g2p
    espeak_download = wants_portable_espeak(
        explicit=args.espeak_portable,
        phonemizer_selected=str(lock_path("phonemizer")) in packages,
        system_espeak=shutil.which("espeak-ng") is not None,
        portable_present=espeak_portable_present(),
        platform_name=sys.platform,
    )
    print("Taktwerk optional tools")
    for job_venv, job_locks in jobs:
        print(f"  venv: {job_venv}")
        print(f"  install: {', '.join(job_locks)} (hash-verified locks)")
    if str(lock_path("epitran")) in packages:
        note = epitran_build_note()
        if note:
            print(f"  note: {note}")
    checks = system_checks(
        g2p,
        args.audio or args.all,
        args.transcribe or args.all,
    )
    if checks:
        for binary, found, commands in checks:
            print(f"  system {binary}: {'found' if found else 'missing'}")
            if not found:
                for command in commands:
                    print(f"    {command}")
    if g2p == "phonemizer" or args.espeak_portable:
        if espeak_download:
            print(
                "  eSpeak NG: will extract the pinned portable MSI "
                f"({ESPEAK_VERSION}, SHA-256 verified)"
            )
        elif espeak_available():
            print("  eSpeak NG: found")
        else:
            print("  eSpeak NG: not installed (needed for --g2p phonemizer)")
            if sys.platform == "win32":
                print("    add --espeak-portable to extract it without admin")
    if args.transcribe or args.all:
        print(
            "  transcription: the first run needs --allow-model-download to fetch a model; "
            "base is the default, tiny loops on sung German"
        )
    for line in preview_lines(jobs, args.upgrade, espeak_download, recreate):
        print(line)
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

    # Download/replace/extract only after consent (dry-run returned above).
    for old_venv, found in outdated:
        print(f"  replacing old Python {version_label(found)} venv: {old_venv}")
        try:
            shutil.rmtree(old_venv)
        except OSError as exc:
            print(f"could not remove old venv {old_venv}: {exc}", file=sys.stderr)
            return 1
    if espeak_download:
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
            run(pip_install_command(job_venv, job_locks, args.upgrade))
    except subprocess.CalledProcessError as exc:
        print(f"install failed: {exc}", file=sys.stderr)
        if str(lock_path("epitran")) in packages:
            print(
                "  hint: Epitran on Windows/Python 3.13 needs Microsoft C++ "
                "Build Tools (editdistance 0.8.1 has no cp313 wheel).",
                file=sys.stderr,
            )
        return 1

    print("  installed")
    print("  next:")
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
