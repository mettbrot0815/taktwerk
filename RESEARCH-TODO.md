# Research and tooling TODO

Queue for work that is not part of the German-rap lyric pass. Order agreed on
2026-12-14: **A → B → C**. D and E were added the same day after a full sweep of
unchecked items, stale status files and the release artifacts.

Status key: `[x]` done and recorded; `[~]` in progress; `[ ]` not started.
An item is done when its stated evidence exists, not when the idea is written
down.

## Track A - Render check tool

- [ ] Extend `tools/audio/take_check.py` instead of adding a second script. It
      already reports duration, tempo, beat grid, lyric/bar arithmetic and an
      optional transcript. Missing: vocal separation, word-level alignment,
      vocal-active share, plain verdict.
- [ ] Decide the interface on top of the existing script, e.g.
      `take_check.py take.mp3 --lyric song.txt --separate --align [--json]`.
      One file, one report, no config.
- [ ] Port the validated pipeline: Demucs `htdemucs --two-stems=vocals` →
      faster-whisper `large-v3-turbo` (German, beam 5, VAD) → word-level
      alignment against the lyric → per-line match and missing/extra words.
- [ ] Report duration, estimated tempo and beats, vocal-active share, mean
      word match, per-line misses, and a verdict line that names the limit.
- [x] Fix the default `--model tiny` (`take_check.py`). `tiny` hallucinated in a
      loop on sung German over a beat; the default is now `base`, transcription
      uses beam 5 plus VAD, and docstring and README say why (2026-12-14).
- [ ] Decide whether take comparison (`--compare other.mp3`) is in scope or a
      second call. Default: out, keep the first version single-file.
- [ ] Add `tools/audio/README.md` notes for install, model download and the
      honest limit: ASR output is a heuristic, not a verdict on pronunciation,
      mix or pocket.
- [ ] Add a model-free `--self-test` path for alignment and report shape, and
      state that ASR is skipped.
- [ ] Reproduce the recorded numbers on the `Zwei Mieter — Noir` pair within a
      stated tolerance, and record the run.

Constraints: optional tool under `tools/`, never required by the core, no
network beyond the first model download, no CI job. Missing packages fail with
the install line, not a traceback.

Open question: the Descript cross-check cannot be automated; one ASR pass is
what the tool reports, and it says so.

## Track B - Evidence: native review and evaluation

- [ ] **B1 Native reviewer.** Name one native German rapper or listener, with
      date, and record what they reviewed: which passages, read aloud or rapped,
      findings. Send `.github/eval/NATIVE-REVIEW.md` and agree terms (paid,
      credit, barter) before sending text. Record findings as one person's
      judgement, not as validation of the skill. This closes the gate in
      `QUALITY-TODO.md` and the fixture release condition.
- [ ] **B2 Fixture repairs after B1.** `references/rap-fixture-audit.md` lists
      `Kaliber`'s `trotzdem` hook, the `kein Wort in seinem Leben` filler, the
      unrhymed sister-call stretch, and `Laufzettel`'s missing end rhyme. Each
      rewrite waits for a native reader of the changed lines.
- [ ] **B3 Evaluation ledger.** Twelve of the fourteen registered cases are
      unrun. For each writing case: three generations; for each review case:
      three independent passes. Record model/agent, prompt, output, notes and
      regressions; keep every sample, not the best one. `.github/eval/RESULTS.md`
      holds the blank rows.
- [ ] **B4 Rhyme-claim experiment.** Rewrite the rule as specified in
      `QUALITY-TODO.md` (primary-stress anchor for claimed spans, echo instead
      of multi for stem/suffix-only pairs), add stress level to `rhyme_lab.py`
      output, re-run W02 with the same harness, cross-check **both** arms with
      the same script, compare over-claim rate. Do not claim improvement on this
      sample alone.
- [ ] **B5 W02 loading gap.** Ten rap slots across two models, every
      `run-meta.json` lists `references/rap.md` under `reads`. Two of ten probes
      passed on 2026-12-13; that is not the gate.
- [ ] **B6 Human validation sessions.** Kit is ready in `.github/eval/human/`;
      nothing run. Three sessions, ~2 h total: ranking (4-6 people), rhyme
      labels (2 + adjudicator), blind A/B (3). Needs tester codes, consent and
      payment agreed, then results scored into `RESULTS.md`.
- [ ] **B7 Ranking data consistency.** T01 has `nicht-rangehen` ranked #1 while
      rated 1/1/1/1, with `rho=+0.62`. Resolve the inconsistency or mark the run
      unusable before citing it as evidence.
- [ ] **B8 Persona labels and voice assignment.** `Zwei Mieter - Noir` take 2
      renders as a two-voice duet while the lyric uses `[Verse 1: Animus, hard]`
      style headers. One case, cause unverified: the Style prompt may have asked
      for it. Test the same lyric with plain `[Verse]` headers before writing any
      guidance about persona names assigning voices.

## Track C - Commercial

- [ ] Agensi: five packaging questions sent 2026-12-13, no reply. Set a
      follow-up date, then decide list / no list.
- [ ] DPMA and EUIPO search for `taktwerk` in classes 9, 16, 41, 42, plus the
      matching domain check. Blocks domain and brand spend.
- [ ] KYC and USt-IdNr.: deliberately unsent. Decide only when a paid listing is
      real.
- [ ] Gmail read-only tool is built and self-tested but idle: needs the app
      password to read the Agensi thread without copy-paste.

## Track D - Release and docs debt

- [x] **D1 No tags, no releases - done 2026-12-14.** `v5.23.0` is an annotated
      tag on `5b10b8f`; the GitHub Release is marked pre-release and carries
      `taktwerk-beta-5.23.0.zip` (194,552 bytes, SHA-256
      `CFD298C255B8A1DAB61CF5AB1C2BFA5961EC7F2F68FA30E39DD766B273EB8AC9`).
      `RELEASE.md` option 2 (verified beta maintenance release, beta label
      intact) was chosen. `dist/` still holds one current zip plus 21 archived
      zips; the release asset is the public copy. The `npx skills add`
      re-install from `RELEASE.md` §8 was not run.
- [ ] **D2 `RELEASE-READINESS.md` is stuck at 5.11.9** and its header says later
      versions must re-collect evidence. Either run the gate on the current line
      or mark the file historical and point to `RELEASE.md`.
- [x] **D3 `HANDOVER.md` was stale.** Refreshed 2026-12-14 for 5.23.0: release
      line, git state, `RESEARCH-TODO.md` pointer, the measured Noir pair in the
      open evidence and in the Suno section, and the resolved `tiny` default in
      the decisions.
- [x] **D5 Package scope contradiction.** 5.23.0 (PR #44) removed `examples/`,
      `ranking.html`, `ranking_form.py` and `check_rap_examples.py` from the
      package, put `tools/` Python under MIT, fixed the examples link and named
      the update GET in the privacy section. The fixtures stay in the repository.
      A rebuild from `5b10b8f` is byte-identical; zip SHA-256
      `CFD298C255B8A1DAB61CF5AB1C2BFA5961EC7F2F68FA30E39DD766B273EB8AC9`.
- [ ] **D4 Beta status decision.** Maintenance release, broader public beta
      announcement, or stay beta. Evidence decides; no label change on vibes.

## Blocked on you

- [ ] Native-review details: who, when, which passages, read or rapped,
      findings. Without them B1 stays open.
- [ ] Gmail app password for the read-only tool.
- [ ] Agensi reply (waiting on them), and the go/no-go on commercial spend.

## Parked, not queued

- Language expansion (Spanish, French, Portuguese): each needs a native tester,
  prosody notes and its own slop list. No start before one exists.
- New genre cards: only if describable in six concrete production terms; each
  card is a maintenance liability.

## Decision log

- 2026-12-14: order A → B → C.
- 2026-12-14: no Suno downloader tooling; owner-supplied files only (ToS and
  §95a UrhG risk).
- 2026-12-14: ASR output is model output, never a verdict; the ear decides.
- 2026-12-14: hear check passed on `Zwei Mieter - Noir` take 2. „und ich wohn
  dazwischen“ is audible at both hook ends; the Descript omission was
  segmentation. Owner confirms two distinct voices in take 2.
- 2026-12-14: extend `take_check.py` rather than ship a parallel audio script.
