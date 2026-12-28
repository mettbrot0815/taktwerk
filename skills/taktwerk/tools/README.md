# Optional tools

The core is `scripts/` and is stdlib-only: a host with Python 3.12+ needs no
install. The optional G2P and audio tools are the best path when you want IPA
and take analysis; the wizard puts them in `tools/.venv` so the host Python
stays clean.

## Setup

```sh
python scripts/setup_tools.py --all
python scripts/setup_tools.py --dry-run --all
python scripts/setup_tools.py --g2p gruut --audio
python scripts/doctor.py
```

Supported platform: Windows only. Linux and macOS are not supported.
Interpreter: `tools/.venv/Scripts/python.exe`.

## What gets installed

| Need | Packages | Notes |
|---|---|---|
| G2P (default, legacy) | `gruut`, `gruut-lang-de` | German lexicon and G2P model; no eSpeak binary; pulls Python deps (`python-crfsuite`/NumPy). Upstream GitHub repo archived 2025-10-06 (last push 2024-11-15); long-term default at risk; `phonemizer` + eSpeak NG is the maintained alternative |
| G2P (alternative) | `phonemizer` | Needs the eSpeak NG system binary; GPL-3.0+; installs into `tools/.venv` |
| G2P (alternative) | `epitran` | German `deu-Latn`; MIT-style; no stress marks |
| Audio | `librosa`, `soundfile`, `numpy` | WAV works; ffmpeg for MP3/M4A |
| Transcription | `faster-whisper`, `av>=18,<19` | CPU int8; model downloads only with `--allow-model-download`; `--model-revision` pins a faster-whisper commit (no built-in model hash) |
| Vocal separation | `demucs` | Torch-scale; `--separate` only, **not** part of `--all`; installs into its own `tools/.venv-separate`; downloads its model on first use |

## eSpeak NG

**eSpeak NG is a system speech synthesizer**, not a Python package.
`phonemizer` uses it as a G2P backend. It is only needed for
`--g2p phonemizer`; the default `gruut` path does not use it.

| Platform | Command |
|---|---|
| Windows | `winget install --id=eSpeak-NG.eSpeak-NG -e` |
| Windows, no admin | `python scripts/setup_tools.py --g2p phonemizer --espeak-portable` |

Other platforms are not supported.

The wizard prints these commands but does not run them. The Windows MSI needs an
interactive elevation prompt; a silent install returns exit 1602 when Windows
cannot show it. The portable option downloads the official MSI, verifies its
SHA-256, and extracts it with `msiexec /a` instead, so no admin is needed;
`rhyme_lab.py` finds the DLL and data path automatically.

## ffmpeg

Recommended for MP3/M4A. WAV works without it. `faster-whisper` bundles its own
FFmpeg through PyAV, so transcription does not need a system ffmpeg.

| Platform | Command |
|---|---|
| Windows | `winget install --id=Gyan.FFmpeg -e` |

Other platforms are not supported.

## Dependency note

faster-whisper 1.2.1 calls `av.open(..., metadata_errors="ignore")`. PyAV 19
removed that keyword. Pin `av>=18,<19`; the wizard and
`tools/audio/requirements-transcribe.txt` do. Upstream fix:
SYSTRAN/faster-whisper#1495, issue #1589.

## Rules

- Never import an optional package from `scripts/`.
- Fail with a clear message when an optional package is missing.
- Do not add network calls to the core.
- An optional tool must not change the checker's verdict; it can add a
  candidate, a measurement or a report.
- The host agent decides whether shell commands may run; the skill cannot grant
  itself access. If Python is blocked, the method still works as text, and
  validation is reported as skipped.
