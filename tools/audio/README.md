# Audio take check

Optional. Reads a rendered take and reports duration, tempo, beat count and the
difference from the written bar grid. With `--transcribe`, it uses
faster-whisper (CPU int8) to produce a timestamped transcript.

This is a measurement, not a verdict. Beat tracking is an estimate; the
transcript is a model output, not a native ear. Use it to find the take worth
listening to, then judge by ear.

## Install

The wizard creates `tools/.venv`:

```sh
python scripts/setup_tools.py --audio
python scripts/setup_tools.py --transcribe
```

Or install manually into that venv:

```sh
tools/.venv/Scripts/python.exe -m pip install -r tools/audio/requirements.txt
tools/.venv/Scripts/python.exe -m pip install -r tools/audio/requirements-transcribe.txt
```

On macOS/Linux the interpreter is `tools/.venv/bin/python`. ffmpeg is recommended
for MP3/M4A; WAV works without it. `faster-whisper` bundles its own FFmpeg via
PyAV, so transcription does not need a system ffmpeg.

## Use

```sh
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --bpm 90 --lyric song.txt
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --transcribe
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --json
```

The transcription default is `base`. `tiny` can loop on sung German over a
beat (observed 2026-12-14); `base` and `small` are slower and download larger
models. Use `--model large-v3-turbo` when a line-level check matters. The first
run downloads the model.

## What it reports

- `duration` — the file length.
- `tempo` and `beats` — librosa's estimate, not a measurement of the written BPM.
- `expected_seconds`, `overhead_seconds`, `beat_ratio` — only when `--bpm` and
  `--lyric` are given; the comparison is approximate. The lyric grid retains
  the legacy `--syllables-per-bar` capacity and does not rate delivery density.
- `transcript` — timestamped segments when `--transcribe` is used.

## Dependency note

faster-whisper 1.2.1 calls `av.open(..., metadata_errors="ignore")`. PyAV 19
removed that keyword. Pin `av>=18,<19` with faster-whisper 1.2.1; the wizard
does. Upstream fix: SYSTRAN/faster-whisper#1495, issue #1589. When a fixed
faster-whisper release ships, the pin can be relaxed.
