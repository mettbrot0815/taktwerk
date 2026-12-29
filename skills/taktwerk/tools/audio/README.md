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

Windows is the only supported platform and optional tools require Python 3.13
(the core stays Python 3.12+); Linux and macOS are not supported. `--all`
installs the audio and transcription stacks together with phonemizer. Demucs
4.1.0 is installed only with `--separate`, into `tools/.venv-separate`, with
numpy 2.5.5 and either CUDA torch 2.16.0+cu132 (default when an NVIDIA GPU is
present) or CPU-only torch 2.16.0 (fallback, or `--separate --cpu-only`).
`take_check.py --device auto` (default) tries CUDA first and falls back to CPU
when that path is unusable. Demucs picks CUDA when the separate venv's torch
reports it usable (RTX 3060 CUDA proof, 2026-12-29). faster-whisper tries CUDA
float16 when CTranslate2 reports a CUDA device and retries CPU int8 only when
the CUDA attempt fails with a recognised CUDA/library error (for example
missing cuBLAS/cuDNN, a CUDA driver error or a CUDA decode assertion), with a
stderr note. Missing/corrupt models, bad audio and unrelated errors surface
immediately; if both attempts fail, the CPU error keeps the CUDA error as its
cause. On the 2026-12-29 proof CTranslate2 CUDA needed `cublas64_12.dll`
(absent in the current torch cu132/CPU-only main venv), so auto
transcription/alignment fell back to CPU and succeeded.
`--device cpu` or `--device cuda` forces one; explicit `cuda` surfaces the real
error without fallback. Model downloads follow `--allow-model-download`. ffmpeg is optional: WAV and MP3 work through
libsndfile in the pinned audio stack without it (the pinned optional-tools job
runs an MP3 round-trip in
`take_check.py --self-test`). `faster-whisper` bundles its own FFmpeg via PyAV,
so transcription does not need a system ffmpeg either. Install ffmpeg if you
need formats libsndfile cannot decode, such as M4A.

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

faster-whisper 1.2.1 is still the latest PyPI release (2025-10-31) and calls
`av.open(..., metadata_errors="ignore")`. PyAV 19 removed that keyword. Pin
`av==18.1.1` with faster-whisper 1.2.1; the lock does. Upstream fix:
SYSTRAN/faster-whisper#1495 (merged 2026-09-30), issues #1589/#1738; no PyPI
release contains it yet (rechecked 2026-12-28). When a fixed faster-whisper
release ships, the pin can be relaxed.
