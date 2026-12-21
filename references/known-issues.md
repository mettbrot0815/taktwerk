# Known issues and evidence limits

Last checked: 2026-12-19. This is the dated register behind the warning block
in `SKILL.md`. Facts trace to a row in `sources.md` or to the repository's own
records; practice is labelled practice; judgement is opinion. Suno changes
models, the picker and prices faster than a text file. If anything here decides
spending, recheck it on your own account.

## 1. Model picker and v6.1 vocal stacking

- **Check your picker; do not trust a fixed model list (fact, official and
  observed).** Suno's v6.1 FAQ (checked 2026-12-18) says v6 models remain in
  the model picker, but a live picker on 2026-12-18 showed no v6. The FAQ and
  the live rollout disagree, so the picker you see wins. Exact v6 access on
  Platinum is still unnamed in the v6 FAQ. See `sources.md`.
- **v6.1 can stack a dry sung hook into a stadium choir or hall (reported;
  low-medium confidence, single-tester runs, 2026-12-17).** `ad-libs`,
  `doubled`, `double-tracked`, `harmony stack`, `layered harmonies`,
  `wide`/`cathedral`/`hall` reverb in Style or hook cues produced stacked
  takes on v6.1. Removing them and widening Exclude moved one packaged test
  from 0/10 to 4/10 fully clean, while the same packages on v6 were 10/10
  clean. That is a combined-package result, not a per-word law. An independent
  v6.1 review (reported, 2026-12-16) also saw doubled single-singer lines and
  an unprompted crowd sound. No prompt trick guarantees a clean v6.1 take when
  the model adds unprompted voices.
- **The clean-lead protocol is a starting point, not a lock (practice).**
  Positive solo target, dry lead cues, stop after 2-4 failed batches, and
  repair one drifting section instead of rerolling the song where the plan
  allows. Several steps are community practice, not measured results; keep
  what your own takes confirm. A long stacked-vocal Exclude list was a test
  setting, not a rule: the 2026-12-18 controlled run still gave 0/6 clean with
  it and human-heard crowd in the first 12 takes. See `suno.md` and
  `suno-workflows.md`.

## 2. What the evidence does not show

- **No native-speaker certification (repository record, 2026-12-19).**
  Reviewer 1 (project owner, native German speaker) reviewed all eight
  repository review items aloud on 2026-12-15, but the protocol requires at
  least three independent native German reviewers per item. The owner is not
  independent on every item, and flagged lines await native recheck. No
  shipped lyric, example or fixture is a gold standard. Repository-only:
  `.github/eval/RESULTS.md`, `.github/eval/NATIVE-REVIEW.md`.
- **No measured superiority claim (judgement from data).** The first blind
  A/B finished 7/15, inside the pre-registered 0-8 stop-claim band; the
  pre-registered round 2 is not complete. A test that small can miss a
  moderate effect, so the result is "not shown", not "proved useless".
- **No performance verdict (evidence gap).** No rendered take has an
  ear-checked performance verdict for pocket, breath or delivery. Own Suno
  tests cover few takes on a handful of briefs and one model; take-dependent
  failures are normal.
- **LLM judges and automatic metrics are not human creative judgement
  (research finding).** A 2026 study compared human creativity ratings with
  LLM-as-a-judge and automatic metrics and found substantial misalignment:
  LLM judges systematically preferred AI-generated text, and widely used
  automatic metrics had near-zero alignment with human ratings (Tutone,
  Franceschelli & Musolesi, arXiv:2608.23705, https://arxiv.org/abs/2608.23705 ;
  see `sources.md`). Treat judge scores, model agreement, and vendor or
  community superlatives as not controlled evidence.
- **Repository evaluation slots still have gaps (repository snapshot,
  2026-12-19 morning).** W13 and W14 each had only two clean skill-loaded
  craft-suite samples across prompt versions (W14 only one clean v2 review),
  and behaviour case B14 (direct fragment request: no mode line or wizard,
  return only the requested text, no tool call) had no recorded run yet.
  Repository-only current ledger: `.github/eval/RESULTS.md`.
- **Repository fixtures have open defects awaiting native review (editorial
  record).** Fixture repairs in `.github/eval/fixtures/` wait for native
  readers of the changed lines. Fixtures are evaluation material, are not
  shipped, and are never normative examples.
- **Persona or direction headers are not a settled lever (unverified
  observation).** In one take, a section header naming a persona or direction
  coincided with an unexpected duet/second voice; whether the header or
  another part of the prompt caused it is unverified. Test the same lyric with
  plain `[Verse]` headers before writing guidance from it (pending repository
  decision, 2026-12-18).

## 3. Checker limits

- **The checker reports mechanics, not quality (fact).** `check_song.py`
  checks limits, structure, chorus consistency and text heuristics; it does
  not analyse rhyme. Syllable counts are spelling heuristics. Warnings are
  judgement calls, not rules; only hard limits and missing required sections
  are errors. Suspected-style-tag, risk-word, bare-header and breath-tag
  warnings are string heuristics, not a model test; they do not hear pocket,
  emotion or delivery. A clean run certifies neither naturalness nor
  flow.
- **`--facts` is token presence only (fact).** It checks whether detected
  number tokens occur in a supplied source file; it does not link a token to
  a claim, verify the source or check truth.
- **Other tools are candidates and estimates (fact).** `rhyme_lab.py` is a
  candidate finder (orthographic by default; IPA stress only when a backend
  marks it; never a verdict), `flow_check.py` compares against editorial
  density presets, `pronunciation_sheet.py` is a checklist, and
  `take_check.py` beat and transcript output is an estimate. `check_jobs.py`
  checks package consistency and lyric mechanics, not whether claims are true
  or the style renders as written.
- **A second reader is a witness, not a native ear (judgement).** A fresh
  context catches anchoring and over-explanation. It can share the writer's
  blind spots; two models agreeing is not pronunciation evidence.

## 4. Spending and platform

- **Every generation costs credits (fact, official).** One generation gives
  two takes and costs 10 credits; Max Mode and many image or video references
  cost more. Edit Lyrics also generates two new songs, so it costs a
  generation (10 credits). Check the balance and get an explicit user go
  before rendering; never render to test a lyric unasked.
- **Retries are the normal case on v6.1 (practice; own run record).** A
  controlled v6.1 clean-lead test (2026-12-18) spent 70 credits on 14 takes
  for 1/14 fully clean by Suno's `audio-listen`; a human listening pass heard
  stadium/crowd yelling in the first 12 takes, and a stripped diagnostic batch
  gave 1/2 clean. Budget 2-4 batches, stop early when the clean-lead protocol
  fails, and prefer section repair when only one part drifts. Free plan: 50
  credits/day, personal non-commercial use; paid plans and download allowances
  have plan-specific limits (see `sources.md`).
- **Windows only, Python 3.12+ (fact about this repo).** Core scripts are
  stdlib-only and tested on Windows; Linux and macOS are unsupported. Optional
  G2P and audio tools install into `tools/.venv` and may download packages or
  models; the core's only network call is the opt-in read-only update check.
- **`SKILL.md` size warning (fact about this repo, 2026-12-21).** The body is
  ~6,600 tokens estimated (chars/4), 454 lines, under the project cap (~8,000
  est.) and 500 lines; the Agent Skills recommendation is under ~5,000, so
  `validate_skill.py` warns by design. Hosts that truncate or re-attach only
  the first 5,000 tokens may drop later sections; always-needed rules stay
  early and detail lives in `references/`.
- **Running inside another project follows the host's call (fact).** The skill
  cannot grant itself shell access. If the host blocks Python or file reads,
  validation is skipped and must be reported as skipped, not faked. The
  project's instruction file comes first.

## 5. Maintainer note

- **Private mailbox protection is plan-limited (repository fact).** GitHub
  Free rejects branch protection and rulesets on private repositories. The
  private reports mailbox is therefore issue-only by convention: keep work in
  issues and comments, and never push or merge to that repository's `main`.
  The public repo's `main` stays protected and is the release line.
