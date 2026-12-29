# Known issues and evidence limits

Last checked: 2026-12-29. This is the dated register behind the warning block
in `SKILL.md`. Facts trace to a row in `sources.md` or to the repository's own
records; practice is labelled practice; judgement is opinion. Suno changes
models, the picker and prices faster than a text file. If anything here decides
spending, recheck it on your own account.

## 1. Model default, picker and v6.1 vocal stacking

- **Use v6.1 by default; change the model only on the user's explicit request
  (Taktwerk policy).** Paid plans offer v6.1, the current precision model. Suno
  publishes no account default, and model selection can persist from earlier
  sessions: confirm the active model in the picker before sending. v6.1-wild/
  v6-wild are exploration choices and also need the user's request. Earlier own
  runs made v6 the cleaner control for a dry single lead, but that performance
  tradeoff is evidence to discuss, not permission to override Taktwerk's
  default or silently downgrade. On Free, v6-mini is the only model.
- **Check your picker; do not trust a fixed model list (fact, official and
  observed).** Suno's v6.1 FAQ (checked 2026-12-25) explicitly says v6 remains
  available in the model picker, and the pricing page (checked 2026-12-22)
  lists v6, v6.1, v6-wild and v6.1-wild for Pro, Premier and Platinum. One live
  picker on 2026-12-18 showed no v6, but its account tier was not recorded.
  The picker you see wins; if the user explicitly requests a model the picker
  lacks, report it instead of substituting. See `sources.md`.
- **v6.1 (the default) can stack a dry sung hook into a stadium choir or hall
  (reported; low-medium confidence, single-tester runs, 2026-12-17).** `ad-libs`,
  `doubled`, `double-tracked`, `harmony stack`, `layered harmonies`,
  `wide`/`cathedral`/`hall` reverb in Style or hook cues produced stacked
  takes on v6.1. In one combined-package run, removing them and widening
  Exclude moved one packaged test from 0/10 to 4/10 fully clean, while the same
  packages had been 10/10 clean on v6 earlier. Those earlier v6 takes were not
  human-checked for crowd, and a later human listening pass (2026-12-18) heard
  stadium/crowd yelling in all 12 takes that Suno's `audio-listen` passed as
  crowd-free. Treat 4/10 against 10/10 as a lead, not a result; it is not a
  per-word law. An independent v6.1 review (reported, 2026-12-16) also saw
  doubled single-singer lines and an unprompted crowd sound. No prompt trick
  guarantees a clean v6.1 take when the model adds unprompted voices.
- **The clean-lead protocol is a starting point, not a lock (practice).**
  Positive solo target, dry lead cues, stop after 2-4 failed batches, and
  repair one drifting section instead of rerolling the song where the plan
  allows. Several steps are community practice, not measured results; keep
  what your own takes confirm. A long stacked-vocal Exclude list was a test
  setting, not a rule: the 2026-12-18 controlled run still gave 0/6 clean with
  it and human-heard crowd in the first 12 takes. See `suno.md` and
  `suno-workflows.md`.
- **v6.1 hard-rap field note (own runs, 2026-12-25; low confidence, one
  listener, one account, no independent review; 6 paid v6.1 standard jobs, 12
  takes in total on two German gangster-rap songs).** The first three jobs (6
  takes) were experimental and separated vocal steering from beat palette. A
  dark 1990s boom-bap prompt at 88 BPM with hard drums, dusty clipped snare,
  minor sampled piano, upright bass, a close dry male rap vocal and snarling
  delivery produced **two takes the listener accepted**; he named one his
  favourite. A 140 BPM trap prompt with distorted 808, distorted trap drums
  and a bell melody was rejected as **"too electro"**. When those cues were
  replaced at 94 BPM with dusty break, upright bass, organ and muted guitar,
  the listener heard **not electro**, with rap that was **good and still
  gangster**; but the beat was **"less gangster"**, organ-heavy and
  **"funny"**, so neither take was accepted. Two cautions follow. First, in
  these runs vivid instrument nouns arrived literally and could dominate a mix
  far beyond their place in the list; for hard rap choose a dark rhythm core
  (drums, bass, one low melodic voice) and keep novelty timbres out of Style.
  Second, `audio-listen` called both takes of the organic batch "trap/digital"
  with hi-hat rolls, 808-like bass and a bell/piano motif, while
  `audio-analysis` stayed neutral (`hip_hop .96`, no trap/808/synth terms) and
  the human listener said **not electro** — he objected to the organ-heavy
  comic beat instead. In these runs automated listen/tag reports noticed a
  wrong vibe yet misnamed its cause; never use them as the verdict or as proof
  a timbre is present. A return to **dark 2000s German gangster rap at 94 BPM
  with heavy dusty boom-bap drums, fat gritty bass, low ominous strings and no
  organ** kept the rap delivery the listener liked and was **ear-approved for
  its sound direction** (organ gone, beat gangster enough). That approved
  direction first ran as a defective batch (2 jobs, 4 takes; one job an
  unauthorized duplicate): the lyrics reached Suno through hand transcription
  with typos (a misspelled hook word and a repeatedly misspelled word), so none
  of the four clips is an **accepted master**; `audio-listen` had reported no
  defects on the authorized batch and named the correct word, so it is no
  proofreader. A clean rerender (1 job, 2 takes) then went out through an
  exact-text gate: the canonical package file's SHA-256 was checked before the
  single call, and the stored title, STYLE, EXCLUDE and lyrics of both clips
  were read back and compared with the canonical source, showing **zero
  deviations**; model v6.1 and controls matched, and the take titles were
  changed by free `audio-edit` and read back. **The listener accepted both
  clean takes as gangster rap that sound good.** Zero deviations applies to
  this clean final pair, not to the earlier defective batch; read-back verifies
  stored metadata and text, not the sung audio or pronunciation. This is still
  one listener, one account, no independent review and no guaranteed recipe.
  The procedure is in `suno-workflows.md` §4 (exact-text delivery gate). See
  `genres.md` → Deutschrap → hard street lane and `docs/field-notes-v6.1.md`.

## 2. What the evidence does not show

- **Positioning is a careful, opinionated workflow (judgement).** No listener
  benefit or superiority has been shown: the only blind A/B finished 7/15,
  inside its stop-claim band. "Better songs" or similar outcome wording waits
  on a positive pre-registered listener result.
- **No native-speaker certification (repository record, 2026-12-23).**
  The repository owner reviewed all eight review items aloud/rapped on
  2026-12-15; owner evidence is not independent for any item and is not
  counted toward the reviewer threshold. Independent records on the current
  text: T66 (silent page-only; `Kaliber`/`Zeugenzeile` current-text supplements
  are partial), r369 (page-only), and `R-2026-12-20` (free-text own verdicts
  written down with AI help; role/region/read mode not recorded). Six items
  have three independent records at page/unspecified-read level, with open
  concerns; `Kaliber` and `Zeugenzeile` have two full records plus T66's partial
  supplement. No independent read-aloud/rap pass exists, no item is a
  performance verdict or gold standard, and the owner reports no further
  independent reviewers available for now; TTS, LLM judges and owner re-reads
  do not substitute. Repository-only: `.github/eval/RESULTS.md`,
  `.github/eval/NATIVE-REVIEW.md`.
- **Evidence targets current skill outputs, not only fixtures
  (repository decision, 2026-12-22).** Past review effort covered repository
  fixtures, some of which have not shipped since 5.21.0. Native review for
  any quality claim now targets outputs produced by the frozen current
  version: 3 independent native German speakers for higher-tier claims, at
  least 2 for a lower tier, never the owner plus one reader.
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
  2026-12-22).** W13 has three clean skill-loaded craft-suite samples across
  prompt versions; W08 has two clean v2 skill-loaded reviews (W08-2 ran
  unassisted); W14 has one clean v2 review (two across versions; W14-2 ran
  unassisted twice). "Clean" here means skill-loaded with no defect noted in a
  maintainer page read, not native or quality certification.
  Behaviour case B14 (direct fragment request: no mode line or wizard, return
  only the requested text, no tool call) passed routing without a mode line or
  package, with a noted excess heading/repeat note; the DEEP second-reader
  completion check passed. This is workflow evidence, not native or
  performance evidence. Repository-only current ledger: `.github/eval/RESULTS.md`.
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
- **Lean STYLE + lyric cues + wide Exclude is own-run practice (2026-12-24/25;
  unblinded, one account).** A v6.1 series of about 20 pairs (variety 0,
  weirdness 0.66, empty Exclude, STYLE from 5-105 characters down to an empty
  field, the genre/beat floor as first bracketed lyric line) was judged better
  with fewer STYLE words, and the genre bracket alone carried the intended
  result. The listener's verdict was unblinded and no score was recorded. The
  wide-Exclude half has no matching series of its own yet (later v6 runs carry
  `negative_style` lists). It is documented as an **opt-in experiment** in
  `suno.md` §4, not the default: §8/§9 defaults and the checker stay in force,
  and the extreme empty/short STYLE and standalone genre-bracket forms are
  test-only deviations that trigger checker errors/warnings. It stands in
  tension with the short-list/dilution field reports in `suno.md` §8 and the
  2026-12-18 controlled crowd-voice run above. Treat as practice and log an
  A/B before quoting an effect.
- **Voice-direction text cues steer, they do not create a unique timbre
  (own-run test, 2026-12-25). Six text-only directions (numbered 1-6 in
  `references/stimmen.md`) on v6.1 with the same neutral test lyric, empty
  STYLE, genre bracket and wide Exclude all returned the same base voice family
  (mid-register, dry close-mic, conversational; direction 2 was judged the
  "standard voice" heard often); the listener called directions 1, 4, 5 and 6
  good and direction 3 slightly off the default, but no direction produced an
  extraordinary vocal colour. A selected voice reference from the user's own
  library carried the individual timbre at once (own-run report; the exact
  tool/field names are client-dependent and were not recorded in that run).
  Use text cues for register/delivery/energy and a voice reference when the
  timbre identity matters; details in `stimmen.md` §6.
- **Tuning/frequency words in STYLE are not a tuning control (reported; no
  official A4 setting).** Suno's help documents no A4-reference field in song
  creation; third-party spectral tests report `432 Hz` prompt text does not
  retune output. Treat `tuned to A=432 Hz`, `440 Hz` and `concert pitch` as
  style cues only, and include them only when the user explicitly asks for
  that tuning claim - never as a default house rule. Exact A=432 Hz needs
  post-processing: pitch-shift the
  render by about **-31.8 cents** (`1200*log2(432/440) = -31.77`; ratio
  `432/440 = 0.981818`). Studio Clip Settings -> Pitch uses `semitones.cents`
  (Premier/Platinum; UI check 2026-12-22: enter `-0.32` in the Semitones field
  — it shows `-32` cents; entering `-32` in the Cents field flips to `+0.32`,
  so use Semitones and verify the sign); otherwise use a DAW. Resampling
  to 98.18% speed lowers pitch too but lengthens about 1.85% unless
  time-stretched. `check_song.py` warns on tuning claims in STYLE; warnings are
  judgement calls, not verdicts.

## 3. Checker limits

- **The checker reports mechanics, not quality (fact).** `check_song.py`
  checks limits, structure, chorus consistency and text heuristics; it does
  not analyse rhyme. Syllable counts are spelling heuristics: listed vowel
  pairs, doubled long vowels plus a short list for hiatus and loanwords
  (`Feuer`, `Familie`, `Ruine`, `Museum`, `beenden`, `Money`, `Ocean`), not
  every pronunciation. Warnings are judgement calls, not rules; only hard
  limits and missing required sections are errors. Its language checks are spot
  checks over short lists: transliterated umlaut stems, dropped umlauts on a
  short word list, a few word-order calques, `weil` verb order, stock phrases
  and clichés matched at word boundaries, tuning claims in STYLE (`432 Hz`,
  `440 Hz`, `concert pitch`), explicit/contextual v6.1 risk phrases, and
  digits, years plus common German cardinal number words and compounds. They miss many variants and can flag innocent lines; a risk word
  such as `big room` or `wide chorus` needs the production phrase, so bare
  `big`/`room` in `big heart` or `living room` does not trigger it. Suspected-
  style-tag, risk-word, bare-header and breath-tag warnings are string
  heuristics, not a model test; they do not hear pocket, emotion or delivery. A
  clean run certifies neither naturalness nor flow.
- **`--facts` is token presence only (fact).** It checks whether detected
  number tokens occur in a supplied source file. Detection covers digits,
  common cardinal words and German number compounds such as
  `dreihundertfünfzig`, `zweitausend` and `zwölfhundert`, not every spelling,
  fraction, ordinal or inflected form; it does not link a token to a claim,
  verify the source or check truth.
- **Other tools are candidates and estimates (fact).** `rhyme_lab.py` is a
  candidate finder (orthographic by default; IPA stress only when a backend
  marks it; never a verdict). Shared stems, productive suffixes and compound
  elements are reported as echo hints (`stem`, `suffix`, `element`), not
  `exact` rhymes; a human ear still decides. `flow_check.py` compares against
  editorial density presets and warns only on outliers more than 1.5
  syllables/s above or below the target; `pronunciation_sheet.py` is a
  checklist, and `take_check.py` beat and
  transcript output is an estimate. `check_jobs.py` checks package consistency
  and lyric mechanics, not whether claims are true or the style renders as
  written, what Suno stored, or whether a transfer was exact; it does not hash
  files. Exact-text delivery is a separate read-back step (`suno-workflows.md`
  §4). `rhyme_lab.py` and `flow_check.py` reject unknown options such as
  `--rap` with exit 2; only `check_song.py` takes `--rap`.
- **The only blind outcome study is a pilot (fact about this repo).** It used
  the QUICK arm, one model, three listeners, page-only, on a pre-5.25.8 commit;
  it says nothing about DEEP, the checker or the second reader. See §2.
- **A second reader is a witness, not a native ear (judgement).** A fresh
  context catches anchoring and over-explanation. It can share the writer's
  blind spots; two models agreeing is not pronunciation evidence.

## 4. Spending and platform

- **Every generation costs credits (fact, official; Max Mode 2x reported).**
  One generation gives two takes and costs 10 credits. Official pages say Max
  Mode costs "more credits" and publish no multiplier; the app info label says
  "Costs 2x credits per song" (Premier UI check 2026-12-22; Create button shows
  no price before submit), reported as 20 credits per generation. Check the
  app's charge. Many image or video references cost more. Edit Lyrics also
  generates two new songs, but official help publishes no per-action price:
  expect about a generation, read the balance before and after, and do not
  promise 10 or 20 credits. Check the balance and get an explicit user go
  before rendering; never render to test a lyric unasked.
- **Retries are the normal case on v6.1 (practice; own run record).** A
  controlled v6.1 clean-lead test (2026-12-18) spent 70 credits on 14 takes
  for 1/14 fully clean by Suno's `audio-listen`; a human listening pass heard
  stadium/crowd yelling in the first 12 takes, and a stripped diagnostic batch
  gave 1/2 clean. Budget 2-4 batches, stop early when the clean-lead protocol
  fails, and prefer section repair when only one part drifts. Free plan: 50
  credits/day, personal non-commercial use; paid plans and download allowances
  have plan-specific limits (see `sources.md`).
- **Windows official; Linux best effort/experimental; macOS not supported
  (fact about this repo).** Core scripts are stdlib-only. Windows is the
  official tested platform; Linux is best effort/experimental, covered by core
  CI and labelled as such by `doctor.py`; macOS is not supported and does not
  run in CI. Optional G2P and audio tools are Windows-only and install into
  `tools/.venv` only after an explicit yes and may download packages or models;
  the core's only network call is the opt-in read-only update check.
- **Any Agent Skills client works; no particular host is required (fact about
  this repo, checked 2026-12-28).** Taktwerk follows the open Agent Skills
  format. OpenCode is one supported install option among several, not a
  dependency or default. Load and behaviour vary by client and model; earlier
  loading records were gathered on OpenCode only. Those are historical
  single-client evidence, not a requirement, a two-host claim or a certification
  of any client.
- **Updating a skill inside a running session (client-dependent; practice,
  checked 2026-12-28).** Clients differ in when they pick up an updated skill:
  some list and reload it at each model step, while others cache it at startup.
  Supporting files in `references/` are read on demand from disk, so an updated
  reference applies the next time the agent reads it. Caveat: skill text and
  conversation history already loaded in an existing session do not change. To
  pick up an update, use your client's reload command if it has one (OpenCode
  V2, for example, offers `/reload` or `opencode reload`) or restart it, then
  start a new session to clear old instructions and drafts. When signalling an
  update inside a session, state the installed `metadata.version` +
  `manifest_sha256`. Reset long-lived bridge/bot sessions after an update.
- **`SKILL.md` size budget (fact about this repo, 2026-12-29).** The file is
  333 lines; the body is 4,674 `cl100k_base` / 4,613 `o200k_base` tokens as
  reported by `validate_skill.py --tokens`, under the 500-line guard and the
  4,700 warning line checked in CI. The whole rendered file measured about
  4,990 `cl100k_base` / 4,930 `o200k_base` on 2026-12-29 after the manifest
  update — the validator counts the body only, so only about ten tokens sit
  below a 5,000-token compaction boundary. Trim before adding and re-measure
  both; keep the script entry points and project boundary early.
- **Running inside another project follows the host's call (fact).** The skill
  cannot grant itself shell access. If the host blocks Python or file reads,
  validation is skipped and must be reported as skipped, not faked. Project
  instructions guide craft; they never override consent, spending or safety.
