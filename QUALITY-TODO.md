# German Rap Quality Audit — TODO

Scope: improve Taktwerk's ability to write and review excellent, natural German rap.
This work is about the lyric on the page and in the mouth. Suno prompt tuning,
render settings, take comparison and audio-specific behaviour are a separate
follow-up phase.

Status key: `[x]` complete in the repository; `[~]` in progress;
`[ ]` not started. A checked item means the change and its stated verification
are actually recorded — not that the whole quality problem is solved.

Milestone status: the German-rap implementation baseline was merged in PR #6
(version 5.11.7); version 5.12.0 closes the Phase 0 findings of the 2026-12-13
audit (the checker sees text after `[End]`, `SKILL.md` carries a rap minimum,
and the pilot harness records which files a run reads). The implementation is
shipped; CI runs the core on Windows (official) and Linux/macOS (best effort /
experimental, added in 5.25.0); optional tools run on Windows only.
Versions 5.13–5.17 added the opt-in update check, the one-time ranking form and
the rating battery; none of them changes the quality evidence. Quality evidence
remains open: native German listener review, clean skill-loaded evaluation
samples (the 42 ledger slots are captured; see B3 limits) and
rendered-performance checks. The first matched pilot (W01/W02) ran on
2026-12-11 and did **not** show a quality advantage over a neutral baseline;
its judges reported a skill-arm tendency to over-claim rhyme spans. Only arm A
was rhyme-crosschecked, so that comparison is unverified in both directions.
The rhyme rule ships as craft guidance; the 2026-12-15 six-sample W02
experiment gave a pre-registered signal, not a measured quality result (see P2
below).

5.25.0 target and freeze (2026-12-22): native review now targets 10–12 fixed
real outputs from the frozen current skill, read aloud or rapped by 3
independent native German speakers (minimum lower tier: 2 independent natives,
never owner + one; page-only reviews labelled separately). Fixture-review
counts below remain history and no longer count toward a quality claim. Method
and features are frozen while the gates in `HANDOVER.md` run; non-beta
promotion requires all P0 audit items, measured two-host load rates and a
completed blind round.

## Baseline

- [x] Re-read the current skill entry point, craft guide, rap guide, anti-slop
  guide, review protocol, examples, validator and maintainer rules.
- [x] Record the core gap: the writing method is stronger than its evidence for
  judging the quality of its own German rap output.
- [x] Separate lyric-writing quality work from the later Suno/render audit.
- [x] Review the four published 8-bar rap examples; identified several lines
  that were not strong enough to teach as clean German phrasing. Complete
  replacement candidates are now written under P0; human review remains open.
- [x] Add `references/german-rap-quality.md` with a German mouth test, rap-specific
  review order, rhyme/flow diagnostics, mode-specific questions and honest
  performance-status labels.
- [x] Wire the new reference into the rap entry path and update version metadata
  to 5.11.7, changelog, README and handover.
- [x] Keep Suno render tests explicitly separate from this lyric-quality pass.

## P0 — Make the examples trustworthy

Second milestone: the four superseded passages were audited and replaced by
complete editorial candidates. Fourteen fixed craft-evaluation cases and a run
ledger are authored. Native review, spoken performance and actual evaluation
runs remain open. Since 5.21.0 the candidates are evaluation fixtures in
`.github/eval/fixtures/`, not shipped teaching material: certification now gates
shipping an example, not the release.

Implementation is consolidated on `main`. PR [#6](https://github.com/mettbrot0815/taktwerk/pull/6)
merged on 2026-12-11 as `9992e2e` (`Taktwerk 5.11.7: unified German rap quality
and tooling`); the former parallel PRs #4 and #5 are closed and the draft-PR
phase is over. The shipped state is the release line, not a preview branch. Four
full-block replacement candidates are written but not certified; their
annotations were re-audited and corrected. Continue with native review, spoken
performance checks and repeated evaluation runs.

- [x] Audit every bar in `.github/eval/fixtures/rap-examples.md` (formerly
  `references/rap-examples.md`) for spoken German,
  meaning, rhyme, stress, register and mode fit; record findings in
  `.github/eval/fixtures/rap-examples-audit.md`. This is an editorial audit, not native-speaker certification.
- [x] Replace all four weak teaching passages as complete 8-bar blocks in
  `.github/eval/fixtures/rap-examples.md`; retain the old line-level audit as historical
  diagnosis. The new passages are editorial candidates, not certified examples,
  and they are not shipped with the skill.
- [x] Complete a second editorial pass: remove a clear German idiom error in
  the battle draft, make the storytelling exit causally legible, repair an
  awkward trap closing line, and clarify the street-scene action. This remains
  an internal editorial pass, not independent native-speaker review.
- [ ] Native German listener review and read-aloud/rap performance check for
  each candidate passage; revise any line that fails either test. Required before
  any passage is shipped as teaching material again, not before the next release.
  Progress 2026-12-15: reviewer 1 (native German speaker; independent except
  Kaliber) completed all eight items; findings in `.github/eval/RESULTS.md`.
  Minimum three independent reviewers per item still open (the other seven
  items need two more; `Kaliber` needs three independent non-owner reviewers;
  recruiting three independent native speakers covers all eight); no passage
  is native-reviewed yet. Reviewer-1 flagged lines were revised the same day
  (`Laufzettel` 1/8, `Spätschicht` 8, `Kaliber` 21/30, `Zeugenzeile` 21) and
  await native recheck. Online handout: `docs/native-review.html`.
  Progress 2026-12-22: T66 (Hörer, Standarddeutsch; review dated 2026-12-20)
  returned a silent page-only review of all eight items; findings in
  `.github/eval/RESULTS.md`. Six items now have two reviewers (R1 + T66; one
  more independent reviewer each); T66 confirmed (2026-12-22) that `Kaliber`
  and `Zeugenzeile` were reviewed on the pre-2026-12-15 lines, so the revised
  lines there still need a native recheck. Later 2026-12-22: T66 returned
  current-text supplements (three detailed questions each, partial). `Kaliber`
  now has 1/3 non-owner current-text reviewers (ending prepared, hook and
  changed last line pay in; needs two more); `Zeugenzeile` has 2/3 independent
  on current text (revised final line read without concern, R1 L21 recheck
  unrecorded; needs one more). `Laufzettel` L1 still reads written. No passage
  is native-reviewed yet.
- [x] Page-only native edit of the `Kaliber` verse and hook by the owner,
  2026-12-14. Not independent and not read aloud; the gate above remains open.
- [x] Mark the four old drafts as provisional diagnostics and withdraw their
  overconfident annotations; replace them with complete editorial candidates.
  Mechanical validation is not a native-ear verdict.
- [x] Re-read the full German rap fixtures in `examples/`, including
  `Kaliber` and the 16-bar example; record findings in
  `.github/eval/fixtures/rap-fixture-audit.md`. Keep storytelling benchmarks separate
  from technical-rhyme benchmarks.
- [ ] Repair the fixture defects recorded in `.github/eval/fixtures/rap-fixture-audit.md`
  and `.github/eval/fixtures/rap-examples.md`: `Kaliber`'s `trotzdem` hook, the
  `kein Wort in seinem Leben` filler and the unrhymed sister-call stretch; and
  `Laufzettel`'s lack of a working end rhyme. Each rewrite waits for a native
  reader of the changed lines. A battle example without a rhyme is a
  repositioning problem as much as a line problem.
- [x] Preserve deliberately flawed lines as diagnostic negatives with
  line-level findings and repair direction in `.github/eval/fixtures/rap-examples-audit.md`
  and `.github/eval/fixtures/rap-fixture-audit.md`; curated positive/negative teaching
  pairs remain a later task.

Acceptance: no example is called a gold standard solely because it is original,
annotated or passes the mechanical checker. Any claim of native naturalness is
labelled as requiring a human/native read unless one has actually happened.

## P1 — German authenticity and rap-specific review

- [x] Add a German mouth test: natural syntax, spoken word order, register,
  colloquial contractions, compounds, stress, dialect consistency and
  code-switching with a reason.
- [x] Distinguish errors from deliberate artistic departures: unusual syntax,
  abstraction, repetition, symmetry, cliché, dialect and surreal imagery are
  evaluated by their function, not banned.
- [x] Create a rap-specific review order that checks voice and natural German
  before polishing images or rhyme density.
- [x] Expand mode-relative checks for battle, storytelling, street and
  trap/melodic writing; add technical boom-bap/multis as an explicit craft axis
  without making density a universal requirement.
- [x] Add annotated bars for internal sound, rhyme tails, end-rhyme chains,
  pauses, pickups, lexical stress and density contrast in
  `.github/eval/fixtures/rap-technique-examples.md`. Syncopation/doubletime remain sketches,
  not verified performance examples. Not shipped since 5.21.0.
- [x] Add an 8-bar technical boom-bap candidate with a genuine `Kunden/Stunden` two-syllable internal rhyme, a `Bericht/Gesicht` end rhyme, and a clearly rejected unstressed `-gerechnet` suffix echo. Keep it explicitly unperformed and pending native review.
- [x] Demonstrate the difference between a complex rhyme and a strong line:
  technique must improve the thought, sound or payoff. The new example labels
  one-syllable rhymes honestly and keeps a plain narrative release.

Acceptance: a reviewer can explain why a line is natural or unnatural, where its
stress falls, what the rhyme contributes and which mode-specific promise it
serves — without pretending a syllable count proves flow.

## P1 — Evaluation, not just linting

- [x] Design fourteen fixed German rap evaluation tasks across the four modes,
  technical boom-bap, regional/register constraints, continuation and review
  of intentionally difficult drafts in `.github/eval/GERMAN-RAP-QUALITY.md`; record runs in
  `.github/eval/RESULTS.md`.
- [x] Include positive cases and adversarial negatives: natural repetition,
  abstract hooks, deliberate symmetry, valid dialect, forced syntax, fake slang,
  rhyme-first inversions and generic stock imagery.
- [x] Add a German-rap section to `.github/eval/RESULTS.md` with 42 explicit blank
  sample/review slots; historical non-rap runs above it are preserved.
- [~] Record model/agent, prompt, output, reviewer notes and regressions. Run
  at least three generations for each writing case and three independent review
  passes for each review case; retain every sample, not only the best.
  2026-12-18: all 36 W03-W14 slots captured in
  `.github/eval/suite/samples/2026-12-18/` with prompts, metadata and
  maintainer page-level notes in `RESULTS.md`; all 42 ledger slots accounted
  for. Original run limits remain recorded (four unassisted slots, three W11
  slots blocked by the missing draft, `W14-2` contaminated through the
  maintainer junction). A separate 12-slot prompt-v2 rerun (`W06-1`, `W08-1..3`,
  `W11-1..3`, `W13-1..2`, `W14-1..3`) from a packaged zip with isolated config
  and `--standalone` is preserved in
  `.github/eval/suite/samples/2026-12-18-rerun/` (merged PR #148): all 12
  exited 0 on attempt 1; 8 loaded the skill (including all W11 slots plus
  `W06-1` and `W13-1`), while `W08-2`, `W13-2`, `W14-1` and `W14-2` ran
  unassisted. At the rerun, W13 and W14 still lacked three clean skill-loaded
  samples and W08 had two clean v2 reviews. Follow-up 2026-12-19 on merged
  startup-warning content (`09a57f8`): `W13-2` loaded the skill
  (`.github/eval/suite/samples/2026-12-19/`), giving W13 three clean
  skill-loaded samples across versions; `W14-2` ran unassisted again and is
  preserved as non-method evidence, so W14 still has two clean skill-loaded
  samples. Manual checks in `.github/eval/behaviour-2026-12-19/`: B14 passed
  routing/no mode line/no package (added a heading and unrequested repeat note;
  noted excess); the DEEP second-reader check passed (`subagent` returned
  `REVISE`/`HARD ERRORS: NONE` before delivery; no pending reader). No native
  German review or performance test.
- [x] Define a human review rubric for native naturalness, meaning, voice,
  prosody, rhyme, flow, structure and originality. Use words and evidence, not
  an unexplained composite score.
- [x] Add a 109-item audit checklist with per-item tests and a two-text
  calibration: a 5,467-character lyric produced 11 FAILs including the length
  blocker; the 4,057-character lyric approved by ear produced 3, one of them a
  true missing `[End]`. Findings, not a score.
- [x] Separate text-only speakability / lexical-stress scoring from performed
  rap pocket and beat-fit scoring in BLIND-TEST.md; ordinary read-aloud review
  must not be reported as a rap performance test.
- [x] Keep the automatic checker explicitly scoped to mechanical findings.
  A clean exit status must never be reported as proof of lyric quality; this is
  explicit in `SKILL.md` and `references/german-rap-quality.md`.
- [x] Make the 8-bar example validator suppress only irrelevant full-song
  warnings (short total length and absent title) while preserving real editorial
  warnings; cover the filter with a self-test in `scripts/check_rap_examples.py`.

Acceptance: evaluation results identify which model/agent and sample were read,
what failed, what passed, and whether a native German listener actually checked
the work.

## P2 — Integrate and release carefully

- [x] Update `SKILL.md` so German rap requests load the refined review method
  without making the brief or drafting workflow bureaucratic.
- [x] Update `README.md`, `HANDOVER.md` and `CHANGELOG.md` to match what
  actually shipped.
- [x] Update version metadata to 5.11.7 after correcting the technical boom-bap stress/rhyme analysis and aligning W02.
- [x] CI on the merged `main` commit
  `9992e2e678b25f09ef28f8a7de77faeec954c8f3`: `checks (windows-latest)`,
  `checks (ubuntu-latest)`, `checks (macos-latest)` and `optional-tools` all
  completed successfully on 2026-12-11. The Ubuntu log confirms all four
  annotated 8-bar examples pass with zero warnings and the validator self-test
  passes. This is CI evidence for the merged tree, not a local full-suite run or
  a lyric-quality verdict.
- [x] Review the merged diff for scope creep and unsupported claims: PR #6
  carries the rap-quality references, the annotated-example validator, the
  script updates and the matching documentation; no unrelated feature work.
- [x] Protect the default branch with active ruleset `Protect main`: PR required,
  deletion and force-push blocked, and the CI checks required (three platforms
  at the time of 5.11.9; 2026-12-15 to 5.24.0 required only
  `checks (windows-latest)`). 5.25.0 restores a Linux/macOS best-effort core CI
  job and documents `optional-tools` and `secret-scan` as required; adding
  those two checks to the ruleset is an owner action. The ruleset targets
  `~DEFAULT_BRANCH`; no approval requirement is imposed.

## Separate follow-up — Suno performance (not part of this pass)

The render-check tool, the native/eval evidence, the release debt and the
commercial follow-ups are queued in `RESEARCH-TODO.md`, not here.

- [ ] Use the next user-supplied render to test the exact Style prompt, model and
  plan, pronunciation, actual tempo, flow, doubletime interpretation, section
  adherence and take-to-take variation.
- [ ] In the next Kaliber take, listen for the `hier` rhyme (line 7) and the
  `im Flur` / `Am Haken` list effect (lines 18-19). Both are page-level
  concerns, not confirmed defects.
- [ ] Keep lyric defects separate from performance/render defects.
- [ ] Record observations as one-off evidence unless repeated tests support a
  broader claim.

## Working rules

1. Do not silently rewrite user-owned lyrics. Keep the L0–L3 edit contract.
2. Do not use artist imitation as a substitute for describing craft.
3. Do not turn anti-slop into a blacklist or natural German into one narrow
   storytelling aesthetic.
4. Do not label examples "validated" without saying what was validated.
5. Update this file as work progresses; leave unfinished items visibly open.


## Release readiness — 5.11.9

The 5.11.9 code baseline is `4a8daf428fca6665859e8e5243645315055dc59c`
(PR #7). The GitHub Actions validation run for this exact commit completed
successfully on 2026-12-11. This confirms the configured automated validation
jobs only; it does not fill the human-evaluation or performance evidence gaps.
Later documentation-only commits do not change this code baseline.

- [x] Align the release record with the 5.11.9 code baseline and version.
- [x] Complete the W01/W02 pilot as a matched, blinded Taktwerk-vs-baseline test.
  Twelve samples (six per case, three per arm), two blind reads per sample, one
  pinned model. Recorded in `.github/eval/RESULTS.md`; raw samples, prompts and
  both judge sheets in `.github/eval/pilot/samples/2026-12-11/`. One W02 slot
  needed a second, longer timeout after four timeouts at 300 s; that is recorded
  with the sample rather than hidden.
- [x] Record all pilot generations and reviewer decisions; retain failures. No
  sample was re-run for being weak; the only re-runs replaced calls that produced
  no answer at all.
- [x] Close the W02 loading gap: run ten rap slots across two models and confirm
  every `run-meta.json` entry lists `references/rap.md` under `reads`. The 5.12.0
  wording is the fix under test; one probe is not the gate, and until it passes,
  W02 is a test of `SKILL.md` plus the rap minimum, not of the reference. A
  2026-12-13 probe read `rap.md` on the first attempt on two models
  (`deepseek-v4.1-flash-free`, which also read `rap-technique-examples.md`, and
  `deepseek-v4-pro`). Two of ten slots are not the gate.
  Done 2026-12-14: 20/20 across `opencode-go/deepseek-v4.1-flash` and
  `opencode-go/muse-ember-1.1-free` (5 round-2 briefs × 2 takes each, all first
  attempts). See `.github/eval/LOADING-GATE-2026-12-14.md`.
- [ ] Obtain independent native German review before any example passage is
  shipped again. `.github/eval/NATIVE-REVIEW.md` is the prepared packet and
  P0 above holds the current progress: reviewer 1 (owner) completed all eight
  items; minimum three independent reviewers per item is still open, and the
  skill ships no example until certification.
- [x] Test at least one matched Suno render pair. Done 2026-12-14 on `Zwei
  Mieter — Noir` take 1 and take 2 (v6, 86 BPM, premium account, owner-supplied
  files). Method: Demucs `htdemucs` vocal separation, then Whisper
  `large-v3-turbo` (German, beam 5, VAD), cross-checked against a Descript
  transcript. Word match 94.4/95.5 % (Whisper) and 98.6/96.1 % (Descript); take 2
  is 7 s longer with 2 s more vocal and 5 s more instrumental. Both takes sing
  the text in order. The one open line is **resolved by the owner's ear**:
  „und ich wohn dazwischen“ is present at the end of both hooks in take 2, so the
  Descript omission was segmentation, not a Suno cut. Restoring those 16 words
  puts take 2 at about 98.7 % by the same count, level with take 1. The owner
  also confirms two distinct voices in take 2; Descript's „Stimme 2“ labels were
  real. Whether the duet comes from the Style prompt or from the persona names in
  the section headers is unverified. ASR stays model output, not a verdict on
  pronunciation or pocket.
- [x] Re-run the release checks on the final candidate and inspect the packaged
  install artifact. Done for the 5.23.0 tag (2026-12-14, see Track D1 in
  `RESEARCH-TODO.md`); the reusable gate is `RELEASE.md` sections 3-4.
  Re-run on the 5.23.1 candidate (2026-12-14): full canonical list green
  locally (pre-commit, all core and eval self-tests, `--project` validation,
  example and jobs checks), package inspected (41 entries, no caches, venvs
  or repo-only folders), and the clean-install test passed inside the
  extracted zip. This 5.11.9 section is historical.
- [x] Rhyme-claim rule experiment: guidance shipped in 5.12.0. Pre-registered
  2026-12-15 in `.github/eval/BLIND-TEST-PREREG-2026-12-B4.md`; six fresh W02
  samples scored with the same IPA/rhyme-minimum rubric both arms: arm A 0
  over-claims/17 claims vs arm B 2/14 (2/3 samples had ≥1), pre-registered band
  **signal** (exploratory n=3, one brief/model; not a quality claim; ambiguous
  cases listed in `RESULTS.md`). Side finding: `Posten / Kosten` is a valid
  rhyme, not a non-rhyme; fixture/W14/reviewer question corrected in PR #131.
  The
  2026-12-11 pilot's judges reported that the skill arm over-claimed rhyme spans
  (prefix echo labelled a rhyme, a three-syllable span whose third syllable
  differs, a multi resting on a compound's secondary stress). Only arm A was
  re-checked against IPA (`pilot/samples/2026-12-11/rhyme-crosscheck-W02.md`); the
  baseline was not, and a first read finds same-stem and suffix-only pairs there
  too. Proposed change, to be tested in both arms: (a) a claimed span starts at
  the primary lexical stress; (b) an identical stem under a different prefix, or
  a match held together only by a shared suffix, is labelled an echo and is not
  counted as the required multi; (c) `rhyme_lab.py` must show the stress level of
  each candidate and the guidance must not treat a secondary-stress match as the
  required multi. Do not "fix" the tool by forcing a primary-stress anchor:
  compound endings such as `Arbeitszeit / Zahltagsstreit` rhyme on the final
  element's secondary stress, and a primary-only anchor would miss them. Then
  re-run W02 with the same harness,
  check both arms with the same script, and compare the over-claim rate. Do not
  claim the rule improves outcomes on this sample alone, and do not reword an
  annotation to match a weak line.
- [ ] Decide explicitly whether evidence supports a beta maintenance release,
  a broader public beta announcement, or continued beta status. Do not remove
  the beta label or claim general superiority without evidence.
  (Still open; tracked once as D4 in `RESEARCH-TODO.md` - decide there.)

Release policy: automated validation, editorial review, native-speaker review,
blind text evaluation and rendered performance are separate evidence classes.
A pass in one class never substitutes for another.
