# Research and tooling TODO

Queue for work that is not part of the German-rap lyric pass and not in any
release. Ordered by the owner's decision on 2026-12-14: **A → B → C**.

Status key: `[x]` done and recorded; `[~]` in progress; `[ ]` not started.
An item is done when its stated evidence exists, not when the idea is written
down.

## Track A - Render check tool

Goal: one command, audio file in, report out. Replaces the ad-hoc probe scripts
used for the 2026-12-14 render pair.

- [ ] Decide the interface: `render_check.py <audio> --lyric <file> [--bpm N]
      [--json]`. One file, one report, no config.
- [ ] Port the validated pipeline: Demucs `htdemucs --two-stems=vocals` →
      faster-whisper `large-v3-turbo` (German, beam 5, VAD) → word-level
      alignment against the lyric → per-line match and missing/extra words.
- [ ] Report duration, estimated tempo and beats, vocal-active share, mean
      word match, per-line misses, and a plain verdict line.
- [ ] Decide whether take comparison (`--compare other.mp3`) is in scope or a
      second call. Default: out, keep the first version single-file.
- [ ] Add a `tools/audio/README.md` with install, model download and the honest
      limit: ASR output is a heuristic, not a verdict on pronunciation, mix or
      pocket.
- [ ] Add `--self-test` that runs without models on a tiny synthetic fixture
      (alignment and report shape only) and states that ASR is skipped.
- [ ] Reproduce the recorded numbers on the `Zwei Mieter — Noir` pair within a
      stated tolerance, and record the run.

Constraints: optional tool under `tools/`, never required by the core, no
network, no CI job. Missing packages fail with the install line, not a traceback.

Open question: the Descript cross-check cannot be automated; the tool reports
one ASR pass and says so. A second pass is a manual step.

## Track B - Native reviewer

Longest lead time; start in parallel with A.

- [ ] Name one native German rapper or listener, with date, and record what they
      reviewed: which passages, read aloud or rapped, findings.
- [ ] Send the prepared packet `.github/eval/NATIVE-REVIEW.md` and agree terms
      (paid, credit, barter) before sending text.
- [ ] Record findings as one person's judgement, not as validation of the skill.
- [ ] Close the gate in `QUALITY-TODO.md` (line 222) only when the record exists.

Note: a 2026-12-14 claim that this had happened was not supplied with who,
which passages, read vs rapped, or findings. Nothing is recorded; the gate stays
open.

Unblocks: shipping any example passage again, and the native-review line in the
release evidence.

## Track C - Commercial

- [ ] Agensi: five packaging questions sent 2026-12-13, no reply. Set a
      follow-up date, then decide list / no list.
- [ ] DPMA and EUIPO search for `taktwerk` in classes 9, 16, 41, 42, plus the
      matching domain check. Blocks domain and brand spend.
- [ ] KYC and USt-IdNr.: deliberately unsent. Decide only when a paid listing is
      real.

Not started on purpose: no brand spend before the name search, no listing
before the packaging answers.

## Open ear check (not a track)

- [ ] Listen to `Zwei Mieter — Noir` take 2 at 0:49 and 1:44. Descript omits
      „und ich wohn dazwischen“ twice; Whisper hears it. One listen settles
      whether take 2 has a real omission. Until then the entry stays open.

## Decision log

- 2026-12-14: order A → B → C.
- 2026-12-14: no Suno downloader tooling; owner-supplied files only (ToS and
  §95a UrhG risk).
- 2026-12-14: ASR output is model output, never a verdict; the ear decides.
