#!/usr/bin/env python3
"""Read a rendered take: duration, tempo, beat grid, optional transcript.

Usage:
  python tools/audio/take_check.py take.wav
  python tools/audio/take_check.py take.wav --bpm 90 --lyric song.txt
  python tools/audio/take_check.py take.wav --transcribe --model base
  python tools/audio/take_check.py take.wav --json
  python tools/audio/take_check.py --self-test

Install the optional audio tools first:
  python scripts/setup_tools.py --audio
  python scripts/setup_tools.py --transcribe

This is a measurement, not a verdict. Beat tracking is an estimate; the
transcript is a model output, not a native ear. Use it to find a take worth
listening to, then judge by ear. The default model is `base`; `tiny` is not
recommended for sung German because it can loop, and `large-v3-turbo` is the
reference when a line-level check matters.

Stdlib-only until it imports librosa; Python 3.12+.
"""

import argparse
import json
import math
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


def transcribe(path: Path, model: str, language: str) -> list[dict]:
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        try:
            import whisper
        except ImportError as exc:
            raise SystemExit(
                "transcription needs faster-whisper or openai-whisper; "
                "run python scripts/setup_tools.py --transcribe"
            ) from exc
        engine = whisper.load_model(model)
        result = engine.transcribe(str(path), language=language, beam_size=5)
        return [
            {
                "start": round(segment["start"], 2),
                "end": round(segment["end"], 2),
                "text": segment["text"].strip(),
            }
            for segment in result["segments"]
        ]
    engine = WhisperModel(model, device="cpu", compute_type="int8")
    segments, _ = engine.transcribe(str(path), language=language, beam_size=5, vad_filter=True)
    return [
        {
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip(),
        }
        for segment in segments
    ]


def report(path: Path, data: dict, transcript: list[dict] | None, as_json: bool) -> int:
    if as_json:
        print(json.dumps({"analysis": data, "transcript": transcript}, ensure_ascii=False))
        return 0
    print(f"{path}: {data['duration']:.2f} s, tempo {data['tempo']:.1f} BPM, {data['beats']} beats")
    if "expected_seconds" in data:
        print(
            f"  grid: {data['lines']} lines, expected {data['expected_seconds']:.2f} s; "
            f"overhead {data['overhead_seconds']:+.2f} s"
        )
        print(f"  beat ratio {data['beat_ratio']:.2f} of the written grid (approx.)")
    for warning in data["warnings"]:
        print(f"  warn  {warning}")
    if transcript is not None:
        print("  transcript (model output; the ear decides):")
        for segment in transcript:
            print(f"    [{segment['start']:6.2f} -> {segment['end']:6.2f}] {segment['text']}")
    print("  measurement only; judge the take by ear.")
    return 0


def self_test() -> int:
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
        "--model",
        default="base",
        help="Whisper model (base, small, medium, large-v3-turbo); 'tiny' loops on sung German",
    )
    parser.add_argument("--language", default="de")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()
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
    if args.transcribe:
        try:
            transcript = transcribe(path, args.model, args.language)
        except SystemExit:
            raise
        except Exception as exc:
            print(f"transcription failed: {exc}", file=sys.stderr)
            return 1
    return report(path, data, transcript, args.json)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
