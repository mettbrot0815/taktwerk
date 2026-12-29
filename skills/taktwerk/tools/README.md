# Optional tools

The core is `scripts/` and is stdlib-only: a host with Python 3.12+ needs no
install. The optional G2P and audio tools are the best path when you want IPA
and take analysis; the wizard puts them in `tools/.venv` so the host Python
stays clean.

Supported platform: Windows only. Optional tools require **Python 3.13**
(the core stays Python 3.12+). Linux and macOS are not supported.

## Setup

```sh
python scripts/setup_tools.py --all
python scripts/setup_tools.py --dry-run --all
python scripts/setup_tools.py --g2p phonemizer --audio
python scripts/setup_tools.py --separate     # optional Demucs only
python scripts/doctor.py
```

`--all` installs phonemizer, the audio stack and transcription. If neither
system eSpeak NG nor a verified portable copy is present, it also downloads the
SHA-256-pinned official eSpeak NG 1.52.0 MSI and extracts it into
`tools/espeak/` without admin; `--dry-run` lists that plan, and `--yes` skips
the confirmation prompt. `--g2p phonemizer` plans the same portable extraction
when needed; `--g2p epitran` is a separate backend. Interpreter:
`tools/.venv/Scripts/python.exe`.

## What gets installed

| Need | Packages | Notes |
|---|---|---|
| G2P (default) | `phonemizer` + eSpeak NG | Maintained default. `phonemizer` 3.6.0; needs the eSpeak NG binary: system install or the pinned portable MSI extracted by the wizard. GPL-3.0+; installs into `tools/.venv`. The archived `gruut` backend was removed in 5.26.0 |
| G2P (alternative) | `epitran` | German `deu-Latn`; MIT-style; no stress marks. On Windows + Python 3.13 requires Microsoft C++ Build Tools: `editdistance==0.8.1` has no cp313 wheel, so pip builds the sdist; the wizard prints a preflight note. Skip Epitran if Build Tools are missing; phonemizer is the default |
| Audio | `librosa`, `soundfile`, `numpy` | `librosa` 1.1.0, `soundfile` 0.14.0, `numpy` 2.5.5. WAV and MP3 work through libsndfile without system ffmpeg (MP3 covered by the pinned audio self-test); ffmpeg optional for other formats such as M4A |
| Transcription | `faster-whisper`, `av` | `faster-whisper` 1.2.1 (latest published), `av` 18.1.1, CTranslate2 4.9.5. `take_check.py --device auto` tries CUDA float16 when CTranslate2 reports a CUDA device and retries CPU int8 only on a recognised CUDA/library failure (stderr note); missing/corrupt model or bad audio surfaces immediately and both-fail chains the CUDA cause; explicit `--device cuda` surfaces the error. On the 2026-12-29 RTX 3060 proof CUDA lacked `cublas64_12.dll`, so auto fell back to CPU. Model downloads only with `--allow-model-download`; `--model-revision` pins a faster-whisper commit (no built-in model hash) |
| Vocal separation | `demucs` | `demucs` 4.1.0 in its own `tools/.venv-separate`; `--separate` only, **not** part of `--all`. Defaults to the CUDA lock (`torch 2.16.0+cu132`, `numpy 2.5.5`) when an NVIDIA GPU is detected, CPU-only lock (`torch 2.16.0`, `numpy 2.5.5`) otherwise; `--gpu`/`--cpu-only` force the choice. `take_check.py --device auto` selects CUDA when the separate venv's torch reports it usable, else CPU; explicit `--device cpu|cuda` overrides. CUDA verified on RTX 3060 (2026-12-29). Downloads its model on first use |

Locks are Windows-targeted for Python 3.13, regenerated with
`uv pip compile --python-version 3.13 --upgrade --generate-hashes` from the
direct pins in `tools/requirements-g2p.txt`, `tools/audio/requirements*.txt` and
`tools/requirements-separate.txt`.

## eSpeak NG

**eSpeak NG is a system speech synthesizer**, not a Python package.
`phonemizer` uses it as its eSpeak backend and is the default G2P path.
`--all` and `--g2p phonemizer` use system eSpeak when available; otherwise the
wizard extracts the pinned portable MSI automatically. `--espeak-portable`
forces the portable extraction.

| Platform | Command |
|---|---|
| Windows | `winget install --id=eSpeak-NG.eSpeak-NG -e` |
| Windows, no admin | `python scripts/setup_tools.py --g2p phonemizer --espeak-portable` |

Other platforms are not supported.

The wizard prints the winget command but does not run it. The Windows MSI needs
an interactive elevation prompt; a silent install returns exit 1602 when Windows
cannot show it. The portable option downloads the official MSI (version 1.52.0,
SHA-256 verified), extracts it with `msiexec /a`, so no admin is needed;
`rhyme_lab.py` finds the DLL and data path automatically.

## ffmpeg

Optional. WAV and MP3 work through libsndfile in the pinned audio stack without
a system ffmpeg; the pinned optional-tools job runs an MP3 round-trip in
`take_check.py --self-test`. `faster-whisper` bundles its own FFmpeg through
PyAV, so transcription does not need one either. Install ffmpeg only if you
need formats libsndfile cannot decode, such as M4A.

| Platform | Command |
|---|---|
| Windows | `winget install --id=Gyan.FFmpeg -e` |

Other platforms are not supported.

## Dependency note

faster-whisper 1.2.1 calls `av.open(..., metadata_errors="ignore")`. PyAV 19
removed that keyword. `av==18.1.1` is pinned in
`tools/audio/requirements-transcribe.txt`; the PyAV-19 fix is merged upstream
(PR #1495) but no PyPI release contains it yet (issue #1738). Do not unpin `av`
until a newer faster-whisper release ships with that fix.

## Rules

- Never import an optional package from `scripts/`.
- Fail with a clear message when an optional package is missing.
- Do not add network calls to the core.
- An optional tool must not change the checker's verdict; it can add a
  candidate, a measurement or a report.
- The host agent decides whether shell commands may run; the skill cannot grant
  itself access. If Python is blocked, the method still works as text, and
  validation is reported as skipped.
