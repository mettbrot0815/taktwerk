#!/usr/bin/env python3
"""Read a rendered take: duration, tempo, beat grid, optional transcript.

Usage:
  python tools/audio/take_check.py take.wav
  python tools/audio/take_check.py take.wav --bpm 90 --lyric song.txt
  python tools/audio/take_check.py take.wav --transcribe --model base --allow-model-download
  python tools/audio/take_check.py take.wav --lyric song.txt --align --allow-model-download
  python tools/audio/take_check.py take.wav --json
  python tools/audio/take_check.py --self-test
  python tools/audio/take_check.py --self-test-align

Install the optional audio tools first:
  python scripts/setup_tools.py --audio
  python scripts/setup_tools.py --transcribe

Device policy: `--device auto` (default) tries CUDA first and falls back to CPU
when the runtime does not provide a usable path. Demucs selects cuda/cpu from
the separate venv's torch. faster-whisper tries CUDA/float16 when CTranslate2
reports a CUDA device and retries CPU/int8 only when the CUDA attempt fails
with a recognised CUDA/library error (for example missing cuBLAS/cuDNN
libraries, a CUDA driver error or a CUDA decode assertion), printing a note on
stderr. Missing/corrupt models, bad audio and unrelated errors surface
immediately; if both CUDA and CPU fail, the CPU error is raised with the CUDA
error chained as its cause. `--device cpu` or `--device cuda` forces one;
explicit `cuda` never silently falls back.

This is a measurement, not a verdict. Beat tracking is an estimate; the
transcript is a model output, not a native ear. Use it to find a take worth
listening to, then judge by ear. The default model is `base`; `tiny` is not
recommended for sung German because it can loop, and `large-v3-turbo` is the
reference when a line-level check matters. Transcription uses only an
already-cached model unless `--allow-model-download` is passed; pass
`--model-revision <commit>` to pin the faster-whisper download.

`--align` additionally transcribes with word timestamps (large-v3-turbo
unless --model is given) and sequence-aligns the heard words against the
lyric lines: overall and per-line match shares, missing tokens, and extra
heard words. Sung-vocal ASR is unreliable - treat alignment as a finding
aid ("listen at this line"), never as a pronunciation verdict. Vocal
separation (Demucs) is deliberately not bundled: it pulls in torch-scale
dependencies for a heuristic gain; align on the full mix first.

Stdlib-only until it imports librosa; Python 3.12+.
"""

import argparse
import difflib
import json
import math
import os
import re
import shutil
import struct
import sys
import tempfile
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check_song  # noqa: E402
import flow_check  # noqa: E402


def write_click(path: Path, bpm: float = 90.0, seconds: float = 8.0, sr: int = 22050) -> None:
    period = 60.0 / bpm
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(sr)
        frames = bytearray()
        for index in range(int(sr * seconds)):
            moment = index / sr
            value = 0.0
            if (moment % period) < 0.02:
                value = 0.6 * math.sin(2 * math.pi * 1000 * moment)
            frames += struct.pack("<h", int(value * 32767))
        handle.writeframes(bytes(frames))


def analyze(
    path: Path,
    bpm: float | None = None,
    meter: tuple[int, int] = (4, 4),
    lyric: Path | None = None,
    per_bar: int = 16,
    per_line: float = 1.0,
) -> dict:
    import librosa
    import numpy as np

    if path.stat().st_size > 250 * 1024 * 1024:
        raise ValueError(f"audio file too large ({path.stat().st_size} bytes > 250 MiB)")
    samples, sr = librosa.load(str(path), sr=22050, mono=True)
    duration = float(len(samples) / sr)
    tempo, beat_times = librosa.beat.beat_track(
        y=samples, sr=sr, units="time", start_bpm=bpm or 120.0
    )
    tempo = float(np.asarray(tempo).reshape(-1)[0])
    data = {
        "path": str(path),
        "duration": round(duration, 2),
        "tempo": round(tempo, 1),
        "beats": len(beat_times),
        "first_beat": round(float(beat_times[0]), 2) if len(beat_times) else None,
        "last_beat": round(float(beat_times[-1]), 2) if len(beat_times) else None,
        "warnings": [],
    }
    if bpm:
        drift = abs(tempo - bpm)
        if drift > max(4.0, bpm * 0.05):
            data["warnings"].append(f"detected tempo {tempo:.1f} BPM against requested {bpm:g} BPM")
    if lyric and bpm:
        text, note = check_song.read_text(lyric)
        if text is None:
            data["lyric_error"] = note
        else:
            # Preserve the take-checker's legacy fixed syllables-per-bar setting
            # while the standalone flow checker now works in syllables/second.
            target_sps = per_bar / flow_check.bar_seconds(bpm, meter)
            sections, bar_seconds = flow_check.estimate(text, bpm, meter, target_sps, per_line)
            lines = [item for section in sections for item in section["lines"]]
            expected = len(lines) * bar_seconds * per_line
            expected_beats = len(lines) * meter[0] * per_line
            data.update(
                {
                    "lines": len(lines),
                    "expected_seconds": round(expected, 2),
                    "overhead_seconds": round(duration - expected, 2),
                    "expected_beats": round(expected_beats, 1),
                    "beat_ratio": round(len(beat_times) / expected_beats, 2)
                    if expected_beats
                    else None,
                }
            )
            if duration - expected > 5:
                data["warnings"].append(
                    f"{duration - expected:.1f} s longer than the written grid; "
                    "intro, outro or extra bars"
                )
            elif expected - duration > 2:
                data["warnings"].append(
                    f"{expected - duration:.1f} s shorter than the written grid; "
                    "a bar may be missing"
                )
            if data["beat_ratio"] is not None and not 0.8 <= data["beat_ratio"] <= 1.2:
                data["warnings"].append(
                    f"beat count is {data['beat_ratio']:.2f} of the written grid; "
                    "check with the ear"
                )
    return data


def whisper_device_settings(requested: str, cuda_count: int) -> tuple[str, str]:
    """Return (device, compute_type); auto prefers CUDA, CPU int8 fallback."""
    if requested == "cpu":
        return "cpu", "int8"
    if requested == "cuda":
        return "cuda", "float16"
    return ("cuda", "float16") if cuda_count > 0 else ("cpu", "int8")


def _whisper_cuda_count() -> int:
    try:
        import ctranslate2

        return int(ctranslate2.get_cuda_device_count())
    except Exception:
        return 0


def whisper_attempts(requested: str, cuda_count: int) -> list[tuple[str, str]]:
    """Possible attempts in order; auto may retry CPU on a CUDA failure."""
    first = whisper_device_settings(requested, cuda_count)
    attempts = [first]
    if requested == "auto" and first[0] == "cuda":
        attempts.append(("cpu", "int8"))
    return attempts


# Only a CUDA/library-looking failure earns a CPU retry. Bad audio, a missing
# or corrupt model, a permission problem or another unrelated error must keep
# its own message instead of being retried on CPU and reported as a CPU error.
_CUDA_FAILURE_RE = re.compile(
    r"\b(?:cuda\w*|cublas\w*|cudnn\w*|cufft\w*|curand\w*|cusparse\w*|cudart\w*|"
    r"nccl\w*|libcuda\w*|nvcuda\w*|gpu\w*|device[- ]side assert|no kernel image)\b",
    re.I,
)


def cuda_fallback_allowed(exc: BaseException) -> bool:
    """Whether an exception looks like a CUDA/library fault worth retrying."""
    return bool(_CUDA_FAILURE_RE.search(str(exc)))


def _whisper_runtime(requested: str) -> tuple[str, str]:
    if requested in ("cpu", "cuda"):
        return whisper_device_settings(requested, 0)
    return whisper_device_settings("auto", _whisper_cuda_count())


def _whisper_segments(
    path: Path,
    model: str,
    language: str,
    allow_download: bool,
    revision: str | None,
    device: str,
    word_timestamps: bool = False,
    model_cls: object | None = None,
):
    """Run faster-whisper and materialize segments.

    `auto` tries CUDA first and retries CPU/int8 only when the CUDA attempt
    fails with a recognised CUDA/library error (for example a missing
    cublas/cuDNN library, a CUDA driver error or a CUDA decode assertion).
    Missing/corrupt models, bad audio and unrelated errors surface immediately.
    Explicit `cuda` never falls back; it surfaces the real error. If both
    attempts fail, the CPU error is raised with the CUDA error chained. A note
    goes to stderr only when the CPU fallback succeeds.
    """
    if model_cls is None:
        from faster_whisper import WhisperModel

        model_cls = WhisperModel
    attempts = whisper_attempts(device, _whisper_cuda_count())
    first_exc: Exception | None = None
    for index, (device_name, compute_type) in enumerate(attempts):
        try:
            engine = model_cls(
                model,
                device=device_name,
                compute_type=compute_type,
                local_files_only=not allow_download,
                revision=revision,
            )
            segments, _info = engine.transcribe(
                str(path),
                language=language,
                beam_size=5,
                vad_filter=True,
                word_timestamps=word_timestamps,
            )
            materialized = list(segments)
        except Exception as exc:
            if index + 1 < len(attempts) and cuda_fallback_allowed(exc):
                first_exc = exc
                continue
            if first_exc is not None:
                raise exc from first_exc
            raise
        if index > 0 and first_exc is not None:
            print(
                f"note: faster-whisper CUDA unavailable ({first_exc}); using CPU int8 fallback",
                file=sys.stderr,
            )
        return materialized
    raise AssertionError("no faster-whisper attempt ran")


def select_demucs_device(requested: str, cuda_available: bool) -> str:
    """auto -> cuda when available else cpu; explicit values always win."""
    if requested in ("cpu", "cuda"):
        return requested
    return "cuda" if cuda_available else "cpu"


def _torch_cuda_available(python: Path) -> bool:
    """Ask the separate venv's torch read-only whether CUDA is usable."""
    import subprocess

    try:
        probe = subprocess.run(
            [
                str(python),
                "-c",
                "import torch; print('1' if torch.cuda.is_available() else '0')",
            ],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return probe.returncode == 0 and probe.stdout.strip().endswith("1")


def transcribe(
    path: Path,
    model: str,
    language: str,
    allow_download: bool = False,
    revision: str | None = None,
    device: str = "auto",
) -> list[dict]:
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise SystemExit(
            "transcription needs faster-whisper; run python scripts/setup_tools.py --transcribe"
        ) from exc
    try:
        segments = _whisper_segments(
            path,
            model,
            language,
            allow_download,
            revision,
            device,
            model_cls=WhisperModel,
        )
    except Exception as exc:
        if not allow_download:
            raise SystemExit(
                f"Whisper model {model!r} is not cached locally; "
                "pass --allow-model-download to allow the first-use download"
            ) from exc
        raise
    return [
        {
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip(),
        }
        for segment in segments
    ]


def normalize_token(word: str) -> str:
    """Fold case, punctuation and German spelling variants for matching."""
    folded = word.casefold().replace("ß", "ss")
    for source, target in (("ä", "ae"), ("ö", "oe"), ("ü", "ue")):
        folded = folded.replace(source, target)
    return re.sub(r"[^a-z0-9]+", "", folded)


def tokenize(text: str) -> list[str]:
    return [
        token
        for token in (normalize_token(w) for w in re.findall(r"[A-Za-zÄÖÜäöüß0-9]+", text))
        if token
    ]


def lyric_lines(text: str) -> list[str]:
    song = check_song.parse(text)
    lines = []
    for _name, section_lines in check_song.sections(song["lyrics"]):
        for line in section_lines:
            stripped = line.strip()
            if stripped and not stripped.startswith(("(", "[")):
                lines.append(stripped)
    return lines


def align_lyric(lyric_text: str, heard_words: list[dict]) -> dict:
    """Sequence-align heard word tokens against lyric lines.

    Returns per-line match shares and missing tokens. This is an ASR
    heuristic on sung input: a low share means "listen here", not "wrong".
    """
    lines = lyric_lines(lyric_text)
    lyric_tokens: list[str] = []
    token_line: list[int] = []
    for index, line in enumerate(lines):
        for token in tokenize(line):
            lyric_tokens.append(token)
            token_line.append(index)
    heard_tokens = [
        token for token in (normalize_token(str(w.get("word", ""))) for w in heard_words) if token
    ]
    heard_probs = [
        w.get("probability") if isinstance(w.get("probability"), (int, float)) else None
        for w in heard_words
        if normalize_token(str(w.get("word", "")))
    ]
    matcher = difflib.SequenceMatcher(a=lyric_tokens, b=heard_tokens, autojunk=False)
    matched_lyric: set[int] = set()
    matched_heard: set[int] = set()
    uncertain_lyric: set[int] = set()
    for a_start, b_start, size in matcher.get_matching_blocks():
        for offset in range(size):
            a_index, b_index = a_start + offset, b_start + offset
            matched_heard.add(b_index)
            prob = heard_probs[b_index] if b_index < len(heard_probs) else None
            if prob is not None and prob < 0.5:
                uncertain_lyric.add(a_index)
            else:
                matched_lyric.add(a_index)
    per_line = []
    for index, line in enumerate(lines):
        positions = [i for i, owner in enumerate(token_line) if owner == index]
        missing = [
            lyric_tokens[i]
            for i in positions
            if i not in matched_lyric and i not in uncertain_lyric
        ]
        uncertain = [lyric_tokens[i] for i in positions if i in uncertain_lyric]
        matched = sum(1 for i in positions if i in matched_lyric)
        per_line.append(
            {
                "line": index + 1,
                "text": line,
                "tokens": len(positions),
                "matched": matched,
                "share": round(matched / len(positions), 3) if positions else 1.0,
                "missing": missing,
                "uncertain": uncertain,
            }
        )
    total = len(lyric_tokens)
    matched_total = len(matched_lyric)
    return {
        "lyric_tokens": total,
        "heard_tokens": len(heard_tokens),
        "matched": matched_total,
        "uncertain": len(uncertain_lyric),
        "share": round(matched_total / total, 3) if total else 0.0,
        "extra_heard_words": len(heard_tokens) - len(matched_heard),
        "lines": per_line,
    }


def _sibling_separate_venv(executable: Path) -> Path | None:
    """The Demucs venv paired with a venv interpreter (setup_tools rule).

    <venv>/Scripts/python.exe or <venv>/bin/python -> <venv>-separate next
    to it. A bare interpreter path (no Scripts/bin parent) has no sibling.
    """
    exe = Path(executable)
    if exe.parent.name.casefold() not in ("scripts", "bin"):
        return None
    # Resolve the venv directory (never the interpreter file: POSIX venv
    # bin/python symlinks to the base interpreter, setup_tools resolves
    # the directory too, so install and lookup agree under aliases).
    venv = exe.parent.parent.resolve()
    return venv.parent / f"{venv.name}-separate"


def _venv_pythons(venv: Path) -> list[Path]:
    return [venv / "Scripts" / "python.exe", venv / "bin" / "python"]


def _canonical_exe(path: Path) -> Path:
    """Absolute resolved spelling; bare names resolve through PATH first."""
    candidate = path
    if str(path) == path.name:
        found = shutil.which(str(path))
        if found:
            candidate = Path(found)
    try:
        return candidate.resolve()
    except OSError:
        return candidate


def _lexical_abs(path: Path) -> Path:
    """Absolute spelling without following the final-component symlink.

    Bare names resolve through PATH first; `os.path.abspath` then only
    normalizes `..` lexically, so a POSIX venv's bin/python keeps its own
    venv directory instead of collapsing to the base install.
    """
    candidate = path
    if str(path) == path.name:
        found = shutil.which(str(path))
        if found:
            candidate = Path(found)
    return Path(os.path.abspath(candidate))


def _resolved_dir(path: Path, levels: int) -> str:
    """Resolved ancestor directory `levels` above the lexical path.

    Ancestors are resolved (directory junctions/symlinks followed) but
    the final file component never is, so POSIX venv bin/python links
    keep their own venv while aliased spellings of the same directory
    still compare equal.
    """
    ancestor = _lexical_abs(path)
    for _ in range(levels):
        ancestor = ancestor.parent
    try:
        return os.path.normcase(str(ancestor.resolve()))
    except OSError:
        return os.path.normcase(str(ancestor))


def _parent_dir(path: Path) -> str:
    return _resolved_dir(path, 1)


def _grandparent_dir(path: Path) -> str:
    return _resolved_dir(path, 2)


def _same_interpreter(python: Path) -> bool:
    """True when `python` is the interpreter running this process.

    Plain equality, or: same canonical file *and* same parent directory
    (plus same grandparent/venv-root for Scripts/bin layouts).
    Canonicalising both sides first
    would make the directory comparisons vacuous (equal files trivially
    share parents); comparing only the parent would conflate distinct
    venvs sharing one resolved Scripts dir. A bare running name
    (`python.exe` from a PATH launcher) carries no launch-time record,
    so identity is only claimed for the identical bare spelling;
    everything else falls back to the filesystem probe in `_has_demucs`.
    """
    running = Path(sys.executable)
    if python == running:
        return True
    if str(running) == running.name:
        return False
    if _canonical_exe(python) != _canonical_exe(running):
        return False
    if _parent_dir(python) != _parent_dir(running):
        return False

    # Grandparent (venv root) discrimination applies when both sides are
    # lexically Scripts/bin layouts, when the candidate claims a venv
    # root (pyvenv.cfg marker) from a Scripts/bin-shaped parent (lexical
    # or resolved name), or when the *running* side makes the same claim
    # through a renamed segment. A renamed running-side segment with no
    # marker must not discriminate: the candidate may be the same venv
    # reached through a Scripts-level alias, whose lexical grandparent
    # is meaningless. (Directional by design; the install-root mirror
    # layouts are isomorphic and cannot both be satisfied.)
    def _lexical_in_scripts_bin(path: Path) -> bool:
        return _lexical_abs(path).parent.name.casefold() in ("scripts", "bin")

    def _in_scripts_bin(path: Path) -> bool:
        names = {_lexical_abs(path).parent.name, Path(_parent_dir(path)).name}
        return any(name.casefold() in ("scripts", "bin") for name in names)

    def _has_venv_marker(path: Path) -> bool:
        # A genuine pyvenv.cfg is a regular file (or a valid symlink to
        # one); dangling links and directories do not claim a venv root.
        return (Path(_grandparent_dir(path)) / "pyvenv.cfg").is_file()

    both_lexical = _lexical_in_scripts_bin(python) and _lexical_in_scripts_bin(running)
    candidate_claims_venv = _has_venv_marker(python) and _in_scripts_bin(python)
    # The running-side term only discriminates when the candidate's
    # grandparent is meaningful (lexical Scripts/bin or itself marked):
    # a renamed alias candidate's lexical grandparent is just wherever
    # the alias sits, and comparing it would falsely split one venv.
    running_claims_renamed = (
        _has_venv_marker(running)
        and _in_scripts_bin(running)
        and not _lexical_in_scripts_bin(running)
        and (_lexical_in_scripts_bin(python) or _has_venv_marker(python))
    )
    if both_lexical or candidate_claims_venv or running_claims_renamed:
        return _grandparent_dir(python) == _grandparent_dir(running)
    return True


def _has_demucs(python: Path) -> bool:
    """Filesystem probe only; importing demucs would pull in torch."""
    if _same_interpreter(python):
        import importlib.util

        try:
            return importlib.util.find_spec("demucs") is not None
        except (ImportError, ValueError):
            return False
    venv = python.parent.parent
    if (venv / "Lib" / "site-packages" / "demucs").is_dir():
        return True
    return any(p.is_dir() for p in (venv / "lib").glob("python*/site-packages/demucs"))


def _demucs_python() -> Path:
    """Pick the interpreter that can run Demucs.

    Order: the sibling separate venv of the running interpreter (where
    setup_tools.py --venv <custom> --separate installs it), then the
    default tools/.venv-separate, then this interpreter. A skeleton venv
    without Demucs installed does not shadow an interpreter that has it.
    """
    candidates: list[Path] = []
    sibling = _sibling_separate_venv(Path(sys.executable))
    if sibling is not None:
        candidates += _venv_pythons(sibling)
    candidates += _venv_pythons(ROOT / "tools" / ".venv-separate")
    candidates.append(Path(sys.executable))
    existing = [c for c in dict.fromkeys(candidates) if c.is_file()]
    if not existing:
        if not sys.executable:
            raise RuntimeError("no Python interpreter available to run Demucs")
        return Path(sys.executable)
    for candidate in existing:
        if _has_demucs(candidate):
            return candidate
    return existing[0]


def separate_vocals(path: Path, device: str = "auto") -> Path:
    """Isolate vocals with Demucs (--two-stems vocals) into a temp folder.

    Returns the vocals.wav path. The temp folder is left for the caller to
    inspect or delete; separation on CPU takes roughly 1.5x track length.
    `--device auto` (default) selects CUDA when the separate venv's torch
    reports it usable, otherwise CPU; `cpu`/`cuda` force one.
    """
    import subprocess

    # Demucs lives in its own venv to isolate torch-scale dependencies; prefer
    # it over the interpreter running this script, which may not have Demucs.
    demucs_python = _demucs_python()
    resolved_device = (
        device
        if device in ("cpu", "cuda")
        else select_demucs_device(device, _torch_cuda_available(demucs_python))
    )
    out_dir = Path(tempfile.mkdtemp(prefix="taktwerk-stems-"))
    try:
        subprocess.run(
            [
                str(demucs_python),
                "-m",
                "demucs",
                "--device",
                resolved_device,
                "--two-stems",
                "vocals",
                "-o",
                str(out_dir),
                str(path),
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=3600,
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("vocal separation timed out after 3600 s") from exc
    except (OSError, subprocess.CalledProcessError) as exc:
        raise RuntimeError(
            "vocal separation failed (install with: python scripts/setup_tools.py --separate): "
            f"{exc}"
        ) from exc
    stems = sorted(out_dir.rglob("vocals.wav"))
    if not stems:
        raise RuntimeError("Demucs produced no vocals.wav")
    return stems[0]


def vocal_active_share(path: Path, window_s: float = 0.5, threshold_db: float = -40.0) -> float:
    """Share of fixed windows whose RMS is within threshold_db of the peak.

    Computed on a separated vocals stem: a rough "how much of the take has
    audible voice" measure. Silence or near-silence returns 0.0. This is a
    level heuristic, not vocal-activity detection.
    """
    import librosa
    import numpy as np

    samples, sr = librosa.load(str(path), sr=22050, mono=True)
    window = max(1, int(sr * window_s))
    if len(samples) == 0:
        return 0.0
    frames = [
        float(np.sqrt(np.mean(samples[i : i + window] ** 2)))
        for i in range(0, len(samples), window)
    ]
    peak = max(frames) if frames else 0.0
    if peak <= 0:
        return 0.0
    active = sum(1 for rms in frames if rms > 0 and 20 * math.log10(rms / peak) > threshold_db)
    return round(active / len(frames), 3) if frames else 0.0


def transcribe_words(
    path: Path,
    model: str,
    language: str,
    allow_download: bool = False,
    revision: str | None = None,
    device: str = "auto",
) -> list[dict]:
    """Word-timestamped transcript via faster-whisper."""
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise SystemExit(
            "alignment needs faster-whisper; run python scripts/setup_tools.py --transcribe"
        ) from exc
    try:
        segments = _whisper_segments(
            path,
            model,
            language,
            allow_download,
            revision,
            device,
            word_timestamps=True,
            model_cls=WhisperModel,
        )
    except Exception as exc:
        if not allow_download:
            raise SystemExit(
                f"Whisper model {model!r} is not cached locally; "
                "pass --allow-model-download to allow the first-use download"
            ) from exc
        raise
    return [
        {
            "word": w.word.strip(),
            "start": round(w.start, 2),
            "end": round(w.end, 2),
            "probability": round(w.probability, 3) if w.probability is not None else None,
        }
        for segment in segments
        for w in (segment.words or [])
        if w.word.strip()
    ]


def verdict_text(alignment: dict | None) -> str:
    """One line naming the limit; never a take-quality verdict."""
    if alignment is not None:
        weak = sum(1 for row in alignment["lines"] if row["share"] < 0.999)
        if weak:
            return (
                f"verdict: listen at {weak} line(s) below full word match; "
                "ASR alignment is a finding aid, not a pronunciation or take-quality verdict."
            )
        return (
            "verdict: ASR matched every lyric line; that is not a pronunciation "
            "or take-quality verdict - judge the take by ear."
        )
    return (
        "verdict: measurement only - beat tracking and transcript are estimates, "
        "not a quality verdict; judge the take by ear."
    )


def report(
    path: Path,
    data: dict,
    transcript: list[dict] | None,
    as_json: bool,
    alignment: dict | None = None,
) -> int:
    verdict = verdict_text(alignment)
    if as_json:
        print(
            json.dumps(
                {
                    "analysis": data,
                    "transcript": transcript,
                    "alignment": alignment,
                    "verdict": verdict,
                },
                ensure_ascii=False,
            )
        )
        return 0
    print(f"{path}: {data['duration']:.2f} s, tempo {data['tempo']:.1f} BPM, {data['beats']} beats")
    if "expected_seconds" in data:
        print(
            f"  grid: {data['lines']} lines, expected {data['expected_seconds']:.2f} s; "
            f"overhead {data['overhead_seconds']:+.2f} s"
        )
        ratio = data.get("beat_ratio")
        print(
            "  beat ratio "
            + (
                f"{ratio:.2f} of the written grid (approx.)"
                if ratio is not None
                else "n/a (no countable lyric lines)"
            )
        )
    if data.get("separated_vocals"):
        print(f"  separated vocals: {data['separated_vocals']}")
    if data.get("vocal_active_share") is not None:
        print(f"  vocal-active share: {data['vocal_active_share']:.0%} of 0.5 s windows")
    for warning in data["warnings"]:
        print(f"  warn  {warning}")
    if transcript is not None:
        print("  transcript (model output; the ear decides):")
        for segment in transcript:
            print(f"    [{segment['start']:6.2f} -> {segment['end']:6.2f}] {segment['text']}")
    if alignment is not None:
        print(
            f"  alignment: {alignment['matched']}/{alignment['lyric_tokens']} lyric tokens "
            f"heard ({alignment['share']:.0%}), {alignment.get('uncertain', 0)} uncertain, "
            f"{alignment['extra_heard_words']} extra heard words"
        )
        weak = [row for row in alignment["lines"] if row["share"] < 0.999]
        for row in weak[:10]:
            missing = ", ".join(row["missing"][:8]) or "-"
            uncertain = ", ".join(row.get("uncertain", [])[:8])
            suffix = f" uncertain: {uncertain};" if uncertain else ""
            print(
                f"    line {row['line']}: {row['share']:.0%} "
                f"(missing: {missing};{suffix}) {row['text']}"
            )
        if len(weak) > 10:
            print(f"    ... and {len(weak) - 10} more lines below full match")
    print(f"  {verdict}")
    return 0


def self_test(lite: bool = False) -> int:
    # Human report must survive a lyric with zero countable lines
    # (beat_ratio is None in that case).
    import contextlib
    import io

    empty_grid = {
        "duration": 1.0,
        "tempo": 90.0,
        "beats": 0,
        "lines": 0,
        "expected_seconds": 0.0,
        "overhead_seconds": 1.0,
        "beat_ratio": None,
        "warnings": [],
    }
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        assert report(Path("x.wav"), empty_grid, None, False) == 0
    assert "beat ratio n/a" in buffer.getvalue(), buffer.getvalue()
    # Alignment logic is pure stdlib and runs without any model download.
    lyric = "[Verse 1]\nIch zähl die Stunden bis der Morgen kommt\nWir gehen nach Haus\n[End]\n"
    heard = [
        {"word": w, "start": 0.0, "end": 0.1}
        for w in "Ich zähl die Stunden bis der Morgen kommt wir gehen nach Haus".split()
    ]
    perfect = align_lyric(lyric, heard)
    assert perfect["share"] == 1.0 and perfect["extra_heard_words"] == 0, perfect
    partial = align_lyric(lyric, heard[:-3])
    assert partial["lines"][1]["matched"] == 1, partial
    assert partial["lines"][1]["missing"] == ["gehen", "nach", "haus"], partial
    # Text and JSON reports both carry the limit-naming verdict line.
    text_report = io.StringIO()
    with contextlib.redirect_stdout(text_report):
        assert report(Path("x.wav"), empty_grid, None, False, partial) == 0
    assert "verdict: listen at 1 line(s) below full word match" in text_report.getvalue()
    json_report = io.StringIO()
    with contextlib.redirect_stdout(json_report):
        assert report(Path("x.wav"), empty_grid, None, True, perfect) == 0
    payload = json.loads(json_report.getvalue())
    assert "matched every lyric line" in payload["verdict"], payload["verdict"]
    assert "not a pronunciation" in payload["verdict"], payload["verdict"]
    folded = align_lyric(
        "[Verse 1]\nSchön und heiß\n[End]\n",
        [
            {"word": "schoen", "start": 0.0, "end": 0.1},
            {"word": "und", "start": 0.0, "end": 0.1},
            {"word": "heiss", "start": 0.0, "end": 0.1},
            {"word": "extra", "start": 0.0, "end": 0.1},
        ],
    )
    assert folded["share"] == 1.0 and folded["extra_heard_words"] == 1, folded
    # Low-probability heard words count as uncertain, not matched.
    uncertain = align_lyric(
        "[Verse 1]\nIch gehe nach Haus\n[End]\n",
        [
            {"word": "ich", "start": 0.0, "end": 0.1, "probability": 0.9},
            {"word": "gehe", "start": 0.0, "end": 0.1, "probability": 0.2},
            {"word": "nach", "start": 0.0, "end": 0.1, "probability": 0.9},
            {"word": "haus", "start": 0.0, "end": 0.1, "probability": 0.9},
        ],
    )
    assert uncertain["matched"] == 3 and uncertain["uncertain"] == 1, uncertain
    assert uncertain["lines"][0]["uncertain"] == ["gehe"], uncertain
    # Per-line matched must agree with the top level: uncertain tokens are
    # not matched, so this line is weak (0.75), not perfect.
    assert uncertain["lines"][0]["matched"] == 3, uncertain
    assert uncertain["lines"][0]["share"] == 0.75, uncertain
    assert uncertain["lines"][0]["missing"] == [], uncertain
    # Demucs sibling-venv derivation mirrors setup_tools.separate_venv_for
    # (venv directory resolved, Scripts/bin matched case-insensitively).
    import sys as _sys
    from contextlib import redirect_stderr
    from io import StringIO
    from types import SimpleNamespace
    from unittest import mock

    for fn, label in ((transcribe, "transcription"), (transcribe_words, "alignment")):
        with mock.patch.dict(_sys.modules, {"faster_whisper": None}):
            try:
                fn(Path("missing.wav"), "base", "de")
            except SystemExit as exc:
                assert label in str(exc) and "faster-whisper" in str(exc), str(exc)
            else:
                raise AssertionError("missing faster-whisper did not fail")
    assert (
        _sibling_separate_venv(Path("tools/.venv/Scripts/python.exe"))
        == Path("tools/.venv-separate").resolve()
    )
    assert (
        _sibling_separate_venv(Path("somewhere/myvenv/bin/python"))
        == Path("somewhere/myvenv-separate").resolve()
    )
    assert _sibling_separate_venv(Path("x/scripts/python.exe")) == Path("x-separate").resolve()
    assert _sibling_separate_venv(Path("python3")) is None
    with tempfile.TemporaryDirectory() as fake_tmp:
        fake_venv = Path(fake_tmp) / "fakevenv"
        fake_python = fake_venv / "Scripts" / "python.exe"
        assert _has_demucs(fake_python) is False
        (fake_venv / "Lib" / "site-packages" / "demucs").mkdir(parents=True)
        assert _has_demucs(fake_python) is True
        # An aliased spelling of the running interpreter is still the same
        # interpreter; a different venv path is not.
        original_exe = sys.executable
        original_path = os.environ.get("PATH", "")
        try:
            sys.executable = str(fake_venv / "Scripts" / ".." / "Scripts" / "python.exe")
            assert _same_interpreter(fake_python)
            assert not _same_interpreter(Path(fake_tmp) / "other" / "Scripts" / "python.exe")
            # A separator-less running name claims identity only for the
            # identical bare spelling, never via a call-time PATH lookup.
            real_exe = Path(original_exe)
            sys.executable = real_exe.name
            assert _same_interpreter(Path(real_exe.name))
            assert not _same_interpreter(Path(original_exe))
        finally:
            sys.executable = original_exe
            os.environ["PATH"] = original_path
        # The same venv spelled through a directory junction is the same
        # interpreter; the parent-directory comparison must follow the
        # junction without resolving the final file component.
        import subprocess

        fake_python.parent.mkdir(parents=True, exist_ok=True)
        fake_python.write_bytes(b"")
        alias = Path(fake_tmp) / "alias-venv"

        def _link(src: Path, dst: Path) -> bool:
            try:
                if sys.platform == "win32":
                    linked = subprocess.run(
                        ["cmd", "/c", "mklink", "/J", str(dst), str(src)],
                        capture_output=True,
                    )
                    return linked.returncode == 0 and dst.is_dir()
                os.symlink(src, dst, target_is_directory=True)
                return dst.is_dir()
            except OSError:
                return False

        if _link(fake_venv, alias):
            original_exe = sys.executable
            try:
                sys.executable = str(fake_python)
                assert _same_interpreter(alias / "Scripts" / "python.exe")
            finally:
                sys.executable = original_exe
        # An exe directly in an install root (no Scripts/bin parent) also
        # matches its directory-aliased spelling, by parent comparison.
        install_root = Path(fake_tmp) / "install"
        install_root.mkdir(parents=True, exist_ok=True)
        root_exe = install_root / "python.exe"
        root_exe.write_bytes(b"")
        root_alias = Path(fake_tmp) / "alias-install"
        if _link(install_root, root_alias):
            original_exe = sys.executable
            try:
                sys.executable = str(root_exe)
                assert _same_interpreter(root_alias / "python.exe")
            finally:
                sys.executable = original_exe
        # The alias in a DIFFERENT parent directory still matches (the
        # grandparent check must not fire for install-root layouts), while
        # distinct marked venvs sharing one Scripts dir stay distinct.
        elsewhere = Path(fake_tmp) / "elsewhere"
        elsewhere.mkdir(parents=True, exist_ok=True)
        moved_alias = elsewhere / "alias2"
        if _link(install_root, moved_alias):
            original_exe = sys.executable
            try:
                sys.executable = str(root_exe)
                assert _same_interpreter(moved_alias / "python.exe")
            finally:
                sys.executable = original_exe
        venv_b = Path(fake_tmp) / "venvB"
        (venv_b / "Scripts").mkdir(parents=True, exist_ok=True)
        (venv_b / "pyvenv.cfg").write_text("", encoding="utf-8")
        (fake_venv / "pyvenv.cfg").write_text("", encoding="utf-8")
        shared_scripts = Path(fake_tmp) / "shared" / "Scripts"
        shared_scripts.mkdir(parents=True, exist_ok=True)
        (shared_scripts / "python.exe").write_bytes(b"")
        original_exe = sys.executable
        try:
            sys.executable = str(shared_scripts / "python.exe")
            # venvB/foo junctions to the shared Scripts dir: resolved
            # parent matches, but the venv roots differ and both carry
            # markers, so the grandchildren must discriminate.
            if _link(shared_scripts, venv_b / "foo"):
                assert not _same_interpreter(venv_b / "foo" / "python.exe")
                # Swapped direction: the renamed running side claims its
                # marked venv through the resolved Scripts name, so the
                # discrimination must fire there too.
                sys.executable = str(venv_b / "foo" / "python.exe")
                assert not _same_interpreter(shared_scripts / "python.exe")
                sys.executable = str(shared_scripts / "python.exe")
        finally:
            sys.executable = original_exe
        # Two unmarked roots both lexically named Scripts still
        # discriminate by grandparent; a renamed Scripts-level alias of
        # a marked venv still matches (candidate claims no venv root).
        venv_d = Path(fake_tmp) / "venvD"
        venv_d.mkdir(parents=True, exist_ok=True)
        venv_m = Path(fake_tmp) / "venvM"
        (venv_m / "Scripts").mkdir(parents=True, exist_ok=True)
        (venv_m / "pyvenv.cfg").write_text("", encoding="utf-8")
        (venv_m / "Scripts" / "python.exe").write_bytes(b"")
        original_exe = sys.executable
        try:
            sys.executable = str(shared_scripts / "python.exe")
            if _link(shared_scripts, venv_d / "Scripts"):
                assert not _same_interpreter(venv_d / "Scripts" / "python.exe")
            sys.executable = str(venv_m / "Scripts" / "python.exe")
            if _link(venv_m / "Scripts", elsewhere / "link"):
                assert _same_interpreter(elsewhere / "link" / "python.exe")
            # Renamed+marked running side vs renamed-unmarked alias
            # candidate sharing the same Scripts dir: still one venv.
            if (venv_b / "foo").is_dir() and _link(shared_scripts, elsewhere / "linkS"):
                sys.executable = str(venv_b / "foo" / "python.exe")
                assert _same_interpreter(elsewhere / "linkS" / "python.exe")
            # A dangling pyvenv.cfg entry claims no venv root.
            venv_fake = Path(fake_tmp) / "venvFake"
            venv_fake.mkdir(parents=True, exist_ok=True)
            cfg_target = Path(fake_tmp) / "cfg-target"
            cfg_target.mkdir(parents=True, exist_ok=True)
            if _link(cfg_target, venv_fake / "pyvenv.cfg") and _link(
                shared_scripts, venv_fake / "foo"
            ):
                import shutil as _shutil

                _shutil.rmtree(cfg_target)
                sys.executable = str(venv_fake / "foo" / "python.exe")
                assert _same_interpreter(shared_scripts / "python.exe")
        finally:
            sys.executable = original_exe
    # Vocal separation must stay on CPU even when a CUDA GPU is present: this
    # tool runs locally beside the user's own GPU work and must never claim it.
    import subprocess as _subprocess

    captured: list[list[str]] = []
    created_dirs: list[Path] = []

    def fake_demucs_run(command, **kwargs):
        captured.append([str(part) for part in command])
        out_dir = Path(command[command.index("-o") + 1])
        vocal = out_dir / "htdemucs" / "speech" / "vocals.wav"
        vocal.parent.mkdir(parents=True, exist_ok=True)
        vocal.write_bytes(b"")
        created_dirs.append(out_dir)
        return _subprocess.CompletedProcess(command, 0)

    try:
        with (
            mock.patch.object(
                sys.modules[__name__], "_demucs_python", return_value=Path("sep-python")
            ),
            mock.patch.object(_subprocess, "run", side_effect=fake_demucs_run),
        ):
            produced = separate_vocals(Path("fake.wav"), device="cuda")
        assert produced.is_file(), produced
        command = captured[0]
        assert "--device" in command, command
        assert command[command.index("--device") + 1] == "cuda", command
    finally:
        for directory in created_dirs:
            shutil.rmtree(directory, ignore_errors=True)
    assert whisper_device_settings("auto", 0) == ("cpu", "int8")
    assert whisper_device_settings("auto", 1) == ("cuda", "float16")
    assert whisper_device_settings("cpu", 1) == ("cpu", "int8")
    assert whisper_device_settings("cuda", 0) == ("cuda", "float16")
    assert select_demucs_device("auto", True) == "cuda"
    assert select_demucs_device("auto", False) == "cpu"
    assert select_demucs_device("cpu", True) == "cpu"
    assert select_demucs_device("cuda", False) == "cuda"
    # CTranslate2 may report a CUDA device while its CUDA runtime libraries are
    # missing. `auto` must then retry CPU/int8; explicit `cuda` must surface the
    # real error instead of silently falling back.
    assert whisper_attempts("auto", 1) == [("cuda", "float16"), ("cpu", "int8")]
    assert whisper_attempts("auto", 0) == [("cpu", "int8")]
    assert whisper_attempts("cpu", 1) == [("cpu", "int8")]
    assert whisper_attempts("cuda", 0) == [("cuda", "float16")]
    calls = []

    class _FakeWhisper:
        def __init__(self, model, device, compute_type, local_files_only, revision):
            calls.append((model, device, compute_type, local_files_only, revision))
            if device == "cuda":
                raise RuntimeError("Library cublas64_12.dll is not found or cannot be loaded")
            self.device = device

        def transcribe(self, path, language, beam_size, vad_filter, word_timestamps=False):
            segment = SimpleNamespace(
                start=0.0,
                end=1.0,
                text=" ok ",
                words=[SimpleNamespace(word=" ok ", start=0.0, end=1.0, probability=0.9)],
            )
            return [segment], None

    stderr_capture = StringIO()
    with (
        redirect_stderr(stderr_capture),
        mock.patch.object(sys.modules[__name__], "_whisper_cuda_count", return_value=1),
    ):
        segments = _whisper_segments(
            Path("fake.wav"), "base", "en", False, None, "auto", model_cls=_FakeWhisper
        )
    assert segments and segments[0].text == " ok "
    assert "CUDA unavailable" in stderr_capture.getvalue(), stderr_capture.getvalue()
    assert "using CPU int8 fallback" in stderr_capture.getvalue(), stderr_capture.getvalue()
    assert [(call[1], call[2]) for call in calls] == [
        ("cuda", "float16"),
        ("cpu", "int8"),
    ], calls
    calls.clear()
    try:
        with mock.patch.object(sys.modules[__name__], "_whisper_cuda_count", return_value=1):
            _whisper_segments(
                Path("fake.wav"), "base", "en", False, None, "cuda", model_cls=_FakeWhisper
            )
    except RuntimeError as exc:
        assert "cublas64_12" in str(exc), str(exc)
    else:
        raise AssertionError("explicit cuda must not silently fall back")
    assert [(call[1], call[2]) for call in calls] == [("cuda", "float16")], calls
    calls.clear()
    with mock.patch.object(sys.modules[__name__], "_whisper_cuda_count", return_value=0):
        _whisper_segments(
            Path("fake.wav"), "base", "en", False, None, "auto", model_cls=_FakeWhisper
        )
    assert [(call[1], call[2]) for call in calls] == [("cpu", "int8")], calls

    # Audit 2026-12-29: only a CUDA/library-looking error earns a CPU retry;
    # a missing model or bad audio surfaces immediately; both-fail keeps the
    # CPU error and chains the original CUDA error as its cause.
    assert cuda_fallback_allowed(
        RuntimeError("Library cublas64_12.dll is not found or cannot be loaded")
    )
    assert cuda_fallback_allowed(RuntimeError("CUDA error: device-side assert triggered"))
    assert not cuda_fallback_allowed(
        RuntimeError("Unable to open file 'model.bin' in model directory")
    )
    assert not cuda_fallback_allowed(RuntimeError("InvalidDataError: Could not open audio file"))

    def _fake_segment():
        return SimpleNamespace(start=0.0, end=1.0, text=" ok ", words=[])

    class _DecodeFailWhisper:
        def __init__(self, model, device, compute_type, local_files_only, revision):
            calls.append((model, device, compute_type, local_files_only, revision))
            self.device = device

        def transcribe(self, path, language, beam_size, vad_filter, word_timestamps=False):
            if self.device == "cuda":

                def fail():
                    raise RuntimeError("CUDA error: device-side assert triggered")
                    yield  # pragma: no cover

                return fail(), None
            return [_fake_segment()], None

    calls.clear()
    decode_err = StringIO()
    with (
        redirect_stderr(decode_err),
        mock.patch.object(sys.modules[__name__], "_whisper_cuda_count", return_value=1),
    ):
        decoded = _whisper_segments(
            Path("fake.wav"), "base", "en", False, None, "auto", model_cls=_DecodeFailWhisper
        )
    assert decoded and decoded[0].text == " ok "
    assert "CUDA unavailable" in decode_err.getvalue(), decode_err.getvalue()
    assert "device-side assert" in decode_err.getvalue(), decode_err.getvalue()
    assert [(call[1], call[2]) for call in calls] == [
        ("cuda", "float16"),
        ("cpu", "int8"),
    ], calls

    class _MissingModelWhisper:
        def __init__(self, model, device, compute_type, local_files_only, revision):
            calls.append((model, device, compute_type, local_files_only, revision))
            raise RuntimeError("Unable to open file 'model.bin' in model directory")

    calls.clear()
    try:
        with mock.patch.object(sys.modules[__name__], "_whisper_cuda_count", return_value=1):
            _whisper_segments(
                Path("fake.wav"),
                "base",
                "en",
                False,
                None,
                "auto",
                model_cls=_MissingModelWhisper,
            )
    except RuntimeError as exc:
        assert "Unable to open file" in str(exc), str(exc)
    else:
        raise AssertionError("missing model must surface, not fall back")
    assert [(call[1], call[2]) for call in calls] == [("cuda", "float16")], calls

    class _BadAudioWhisper:
        def __init__(self, model, device, compute_type, local_files_only, revision):
            calls.append((model, device, compute_type, local_files_only, revision))
            self.device = device

        def transcribe(self, path, language, beam_size, vad_filter, word_timestamps=False):
            raise RuntimeError("InvalidDataError: Could not open audio file")

    calls.clear()
    try:
        with mock.patch.object(sys.modules[__name__], "_whisper_cuda_count", return_value=1):
            _whisper_segments(
                Path("fake.wav"), "base", "en", False, None, "auto", model_cls=_BadAudioWhisper
            )
    except RuntimeError as exc:
        assert "Could not open audio" in str(exc), str(exc)
    else:
        raise AssertionError("bad audio must surface, not fall back")
    assert [(call[1], call[2]) for call in calls] == [("cuda", "float16")], calls

    class _BothFailWhisper:
        def __init__(self, model, device, compute_type, local_files_only, revision):
            calls.append((model, device, compute_type, local_files_only, revision))
            if device == "cuda":
                raise RuntimeError("Library cublas64_12.dll is not found or cannot be loaded")
            self.device = device

        def transcribe(self, path, language, beam_size, vad_filter, word_timestamps=False):
            raise RuntimeError("CPU decode failed")

    calls.clear()
    try:
        with mock.patch.object(sys.modules[__name__], "_whisper_cuda_count", return_value=1):
            _whisper_segments(
                Path("fake.wav"), "base", "en", False, None, "auto", model_cls=_BothFailWhisper
            )
    except RuntimeError as exc:
        assert "CPU decode failed" in str(exc), str(exc)
        assert exc.__cause__ is not None and "cublas64_12" in str(exc.__cause__), repr(
            exc.__cause__
        )
    else:
        raise AssertionError("both-fail must raise")
    assert [(call[1], call[2]) for call in calls] == [
        ("cuda", "float16"),
        ("cpu", "int8"),
    ], calls
    if lite:
        print("alignment self-test ok (model-free; librosa/ASR skipped)")
        return 0
    try:
        import librosa  # noqa: F401
    except ImportError:
        print(
            "self-test FAILED: librosa not installed; run python scripts/setup_tools.py --audio",
            file=sys.stderr,
        )
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        click = Path(tmp) / "click.wav"
        write_click(click, bpm=90, seconds=8.0)
        data = analyze(click, bpm=90, meter=(4, 4))
        assert 7.5 <= data["duration"] <= 8.5, data
        assert abs(data["tempo"] - 90) <= 8 or abs(data["tempo"] - 180) <= 8, data["tempo"]
        assert data["beats"] >= 8, data
        assert data["first_beat"] is not None
        # MP3 round-trip: the pinned audio stack must decode an MP3 take without
        # a system ffmpeg. Write the same click track as MP3 via libsndfile.
        import soundfile as sf

        samples, sample_rate = sf.read(str(click), dtype="float32")
        mp3 = Path(tmp) / "click.mp3"
        sf.write(str(mp3), samples, sample_rate, format="MP3")
        mp3_data = analyze(mp3, bpm=90, meter=(4, 4))
        assert 7.5 <= mp3_data["duration"] <= 8.5, mp3_data
        assert abs(mp3_data["tempo"] - 90) <= 8 or abs(mp3_data["tempo"] - 180) <= 8, mp3_data[
            "tempo"
        ]
        assert mp3_data["beats"] >= 8, mp3_data
        assert mp3_data["first_beat"] is not None
        tone = Path(tmp) / "tone.wav"
        silence = Path(tmp) / "silence.wav"
        for target, amplitude in ((tone, 16000), (silence, 0)):
            with wave.open(str(target), "wb") as handle:
                handle.setnchannels(1)
                handle.setsampwidth(2)
                handle.setframerate(22050)
                frames = b"".join(struct.pack("<h", amplitude) for _ in range(22050 * 2))
                handle.writeframes(frames)
        assert vocal_active_share(tone) == 1.0
        assert vocal_active_share(silence) == 0.0
        # Mixed loud/silent stem: silent windows must not divide by zero.
        mixed = Path(tmp) / "mixed.wav"
        with wave.open(str(mixed), "wb") as handle:
            handle.setnchannels(1)
            handle.setsampwidth(2)
            handle.setframerate(22050)
            half = b"".join(struct.pack("<h", 16000) for _ in range(22050))
            handle.writeframes(half + b"\x00\x00" * 22050)
        assert vocal_active_share(mixed) == 0.5
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description="Read a rendered take: duration, tempo, beat grid, optional transcript."
    )
    parser.add_argument("audio", nargs="?", help="audio file (wav, mp3, m4a, ...)")
    parser.add_argument("--bpm", type=float, default=90.0)
    parser.add_argument("--meter", default="4/4")
    parser.add_argument("--lyric", help="lyric file with TITLE/STYLE/EXCLUDE or a bare lyric")
    parser.add_argument("--syllables-per-bar", type=int, default=16)
    parser.add_argument("--bars-per-line", type=float, default=1.0)
    parser.add_argument("--transcribe", action="store_true")
    parser.add_argument(
        "--separate",
        action="store_true",
        help="isolate vocals with Demucs before transcribing/aligning "
        "(needs --transcribe or --align)",
    )
    parser.add_argument(
        "--align",
        action="store_true",
        help="word-timestamp transcript aligned against --lyric (needs --lyric)",
    )
    parser.add_argument(
        "--model",
        default=None,
        help="Whisper model (default: base; large-v3-turbo with --align); "
        "'tiny' loops on sung German",
    )
    parser.add_argument(
        "--allow-model-download",
        action="store_true",
        help="allow Whisper to download the model on first use (otherwise cached only)",
    )
    parser.add_argument(
        "--model-revision",
        default=None,
        help="pin the faster-whisper model revision (commit hash) for reproducibility",
    )
    parser.add_argument(
        "--device",
        choices=("auto", "cpu", "cuda"),
        default="auto",
        help="compute device: auto tries CUDA then falls back to CPU; "
        "explicit cpu/cuda forces one (default: auto)",
    )
    parser.add_argument("--language", default="de")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument(
        "--self-test-align",
        action="store_true",
        help="model-free alignment/report self-test only (no librosa, no ASR)",
    )
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
    if args.self_test_align:
        return self_test(lite=True)
    if args.align and not args.lyric:
        parser.error("--align needs --lyric")
    if args.separate and not (args.transcribe or args.align):
        parser.error("--separate needs --transcribe or --align")
    if not args.audio:
        parser.print_help()
        return 2
    try:
        meter = flow_check.parse_meter(args.meter)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 2
    path = Path(args.audio)
    if not path.is_file():
        print(f"not found: {path}", file=sys.stderr)
        return 2
    try:
        data = analyze(
            path,
            bpm=args.bpm,
            meter=meter,
            lyric=Path(args.lyric) if args.lyric else None,
            per_bar=args.syllables_per_bar,
            per_line=args.bars_per_line,
        )
    except ImportError:
        print(
            "audio tools not installed; run python scripts/setup_tools.py --audio",
            file=sys.stderr,
        )
        return 1
    except Exception as exc:  # soundfile/librosa errors on corrupt input
        print(f"audio analysis failed: {exc}", file=sys.stderr)
        return 1
    transcript = None
    alignment = None
    model = args.model or ("large-v3-turbo" if args.align else "base")
    heard_path = path
    if args.separate:
        try:
            heard_path = separate_vocals(path, device=args.device)
            data["separated_vocals"] = str(heard_path)
            data["vocal_active_share"] = vocal_active_share(heard_path)
        except RuntimeError as exc:
            print(f"separation failed: {exc}", file=sys.stderr)
            return 1
    if args.transcribe:
        try:
            transcript = transcribe(
                heard_path,
                model,
                args.language,
                args.allow_model_download,
                args.model_revision,
                args.device,
            )
        except SystemExit:
            raise
        except Exception as exc:
            print(f"transcription failed: {exc}", file=sys.stderr)
            return 1
    if args.align:
        try:
            heard = transcribe_words(
                heard_path,
                model,
                args.language,
                args.allow_model_download,
                args.model_revision,
                args.device,
            )
            lyric_text, lyric_note = check_song.read_text(Path(args.lyric))
            if lyric_text is None:
                print(f"lyric unreadable: {lyric_note}", file=sys.stderr)
                return 1
            alignment = align_lyric(lyric_text, heard)
        except SystemExit:
            raise
        except Exception as exc:
            print(f"alignment failed: {exc}", file=sys.stderr)
            return 1
    return report(path, data, transcript, args.json, alignment)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
