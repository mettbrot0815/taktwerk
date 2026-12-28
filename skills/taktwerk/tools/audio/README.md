# Audio take check

Optional. Reads a rendered take and reports duration, tempo, beat count and the
difference from the written bar grid. With `--transcribe`, it uses
faster-whisper (CPU int8) to produce a timestamped transcript. With
`--align --lyric`, it word-timestamp-transcribes (large-v3-turbo by default)
and sequence-aligns the heard words against the lyric: overall and per-line
match shares, missing tokens, low-confidence (uncertain) tokens, and extra
heard words. Add `--separate` to isolate vocals with Demucs first
(`python scripts/setup_tools.py --transcribe --separate`; torch-scale install, CPU render
takes roughly 1.5x track length).

This is a measurement, not a verdict. Beat tracking is an estimate; the
transcript is a model output, not a native ear. Use it to find the take worth
listening to, then judge by ear.

## Install

The wizard creates `tools/.venv`:

```sh
python scripts/setup_tools.py --audio
python scripts/setup_tools.py --transcribe
python scripts/setup_tools.py --transcribe --separate  # adds Demucs
```

`--separate` on its own installs only Demucs, into `tools/.venv-separate`; pair
it with `--audio` or `--transcribe` on a fresh setup.

Or install manually into that venv:

```sh
tools/.venv/Scripts/python.exe -m pip install -r tools/audio/requirements.txt
tools/.venv/Scripts/python.exe -m pip install -r tools/audio/requirements-transcribe.txt
```

Windows is the only supported platform; Linux and macOS are not supported.
ffmpeg is recommended for MP3/M4A; WAV works without it. `faster-whisper`
bundles its own FFmpeg via PyAV, so transcription does not need a system ffmpeg.

## Use

```sh
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --bpm 90 --lyric song.txt
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --transcribe --allow-model-download
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --lyric song.txt --align --allow-model-download
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --lyric song.txt --align --separate --allow-model-download
tools/.venv/Scripts/python.exe tools/audio/take_check.py take.wav --json
```

The transcription default is `base`. `tiny` can loop on sung German over a
beat (observed 2026-12-14); `base` and `small` are slower and download larger
models. Use `--model large-v3-turbo` when a line-level check matters. A model
is loaded only from the local cache unless `--allow-model-download` is passed;
`--model-revision <commit>` pins the faster-whisper download.

## What it reports

- `duration` — the file length.
- `tempo` and `beats` — librosa's estimate, not a measurement of the written BPM.
- `expected_seconds`, `overhead_seconds`, `beat_ratio` — only when `--bpm` and
  `--lyric` are given; the comparison is approximate. The lyric grid retains
  the legacy `--syllables-per-bar` capacity and does not rate delivery density.
- `transcript` - timestamped segments when `--transcribe` is used.
- `alignment` - when `--align` is used: token match share overall and per
  line, missing and low-confidence tokens, extra heard words. Sung-vocal ASR
  is a heuristic: a low share means "listen at this line", not proof a word
  was not sung. Separation with `--separate` improves the input; it does not
  turn ASR into a pronunciation verdict.
- `verdict` - one line naming the limit: it points at lines below full word
  match or says the report is measurement only. It is never a take-quality
  winner; judge by ear.

## Dependency note

faster-whisper 1.2.1 calls `av.open(..., metadata_errors="ignore")`. PyAV 19
removed that keyword. Pin `av>=18,<19` with faster-whisper 1.2.1; the wizard
does. Upstream fix: SYSTRAN/faster-whisper#1495, issue #1589. When a fixed
faster-whisper release ships, the pin can be relaxed.
