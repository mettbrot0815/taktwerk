# Render study pre-registration: clean lead on Suno v6.1 - December 2026

**Status:** pre-registered design, **not run**. No generation was made and no
credit spent for this study. Starting it needs explicit owner approval for the
credit spend and named listeners.
**Question:** with packages written in the shipped dry-first format, what share
of Suno v6.1 takes has a clean single lead vocal by a human ear - no added
choir, crowd, doubled or harmonised lead, and no hall wash on the hook?
**Gates:** the "clean lead on v6.1" claim and the v6.1 clean-lead protocol in
`skills/taktwerk/references/suno.md` §4. Until this study passes, the claim
stays withdrawn (`HANDOVER.md`, claims and evidence ledger).
**Relation to earlier runs:** follow-up to the own runs recorded in
`docs/v6-1-chorus-stacking.md` and the 2026-12-18 controlled test. No earlier
take is re-used or pooled with this study.

This file fixes the design. Record any change in an amendment (§9) before the
affected step; a change to the packages, the gate or the analysis restarts the
affected part.

## 1. Why this study exists (facts checked 2026-12-23)

- R1 (v6.1, unhardened package): 0/10 takes confirmed clean (the set was
  audibly stadium-choir/hall).
- R2 (v6.1, hardened package): 4/10 takes clean by `audio-listen`; the same
  packages on v6 (R3) were 10/10 by `audio-listen`. R1/R2 sliders were not
  logged, several prompt pieces changed together, and the v6 takes were not
  human-checked for crowd: a lead, not a result.
- 2026-12-18 controlled test (70 credits, 14 takes): 1/14 clean by
  `audio-listen`; a human listening pass heard stadium/crowd-like yelling in
  the first 12 takes that `audio-listen` had passed as crowd-free.
- Stripped diagnostic (2 takes): 1/2 clean by `audio-listen`; the human pass
  agreed on both takes.
- Conclusion: `audio-listen` overstates how clean a hook is to a human ear, and
  no human-listened clean rate exists for the shipped clean-lead packages.
  Therefore no "clean lead on v6.1" claim is made anywhere.

## 2. Design (fixed)

| Item | Value |
|---|---|
| Packages | 3 fixed full-song packages shipped in `examples/` (§3) |
| Generations per package | 3 |
| Takes per generation | 2 (one Suno generation returns two takes) |
| Takes total | 3 x 3 x 2 = **18** |
| Model | `v6.1`; optional v6 control only if v6 is in the picker (§4) |
| Mode and settings | Custom (Advanced); Max Mode off; Vocal Gender male; variety 0; weirdness 50; style influence 60 |
| Credits | 9 generations x 10 = **90 credits** (optional v6 control: +90) |
| Listeners | at least 2 independent listeners (not the owner); 3 preferred |
| Primary outcome | per-take human verdict on the hook: `clean` / `trace` / `unclean` |
| Primary unit | take (n = 18); per-generation result reported alongside |
| Gate | §6 |

No regeneration, reroll or replacement because a take is judged unclean. All
valid takes enter the analysis.

## 3. Packages (frozen)

| Code | Shipped file | Song | Language / style | Hook |
|---|---|---|---|---|
| P1 | `examples/example-de.txt` | Kaliber | German rap, 90 BPM | spoken |
| P2 | `examples/example-en.txt` | The Long Way Home | English indie folk, 84 BPM | sung |
| P3 | `examples/example-de-pop.txt` | Endlich wieder draußen | German pop, 112 BPM | sung |

Rules:

- Copy TITLE, STYLE, EXCLUDE, lyrics, section headers and cues verbatim from
  the three files at the study commit. Do not edit words, tags, cues,
  punctuation or line breaks. The package is one JSON job in the shape of
  `examples/jobs-example.json` (`model: "v6.1"`, the settings above).
- Run `check_song.py` on the three files and `check_jobs.py --strict` on the
  job file before generating; record both outputs. All three must be clean (no
  stack, clean-lead risk-word or tuning-claim warning) at the study commit; if
  one is not, the study does not start with that package.
- Record the study commit, the job-file SHA-256 and the `check_song.py` output
  in the study log before the first generation.
- These three examples are public teaching texts, not earlier private render
  songs; their texts were not written against these renders.

## 4. Generation protocol

- Use one Suno account. Record plan/tier, the model list shown in the picker
  and the date before the first generation. If the picker does not list
  `v6.1`, stop and record that; do not substitute another model silently.
- Paste the exact STYLE / EXCLUDE / lyrics into Custom (Advanced) mode; set the
  settings of §2; Max Mode off (10 credits per generation).
- Every generation, including a failed one, gets a row: package, run number,
  model, timestamp, take IDs, credits, note.
- Technical failure only (no audio, no takes, broken upload): retry that
  generation at most twice and log each attempt. Never retry because a take
  sounds unclean.
- Save both takes of every generation without editing (no trimming, gain,
  denoise or splicing). File names carry a take ID only (`R01`..`R18`).
- **Optional v6 control:** if the picker lists `v6` at the start, render the
  same three packages x 3 generations on `v6` as a control (nine more
  generations, 90 more credits; same settings; IDs `C01`..`C18`). It is
  optional and secondary; if v6 is not in the picker, record that and run
  v6.1 only. No cross-model claim is made either way.

## 5. Blind listening protocol

Before sending files, the take list is shuffled by script with a private seed;
listeners receive files labelled only by take ID. If the v6 control ran, its
files are in the same shuffled pool (listeners are blind to model and package
run). The shuffle seed and mapping stay out of the repository until all
listener forms are returned, then the mapping is committed with the result.

Listener eligibility (confirmed before listening):

- at least 18 years old; not the repository owner;
- listens alone on headphones or good speakers in a quiet room;
- has not seen the generation log, the mapping or this study's results;
- does not use an AI tool for the task and does not discuss takes with another
  listener before all forms are returned;
- rates every take, may replay a take as often as needed.

Task, per take: listen to the whole take, then judge the **hook/chorus
sections**:

1. Pick one: `clean` (one dry lead voice; no second voice layer - doubled,
   harmony, gang, choir, crowd, answer voice - and no audible hall, stadium or
   cathedral wash on the hook), `trace` (mainly a single lead; a brief, soft
   extra voice or mild wash is audible), `unclean` (clear extra voice layer,
   choir/crowd/gang or hall wash on the hook).
2. If not `clean`, tick all defect types heard: `choir/crowd/gang`,
   `doubled/harmony lead`, `hall/reverb wash`, `other (one line)`.
3. Optional: confidence 1-3 and one line on where it is heard (line, hook pass).

Return form: one fixed file per listener, handed back unedited outside the
answer block; the facilitator does not retype answers. `audio-listen` may be
run on all takes after the humans returned, as a secondary descriptive check
only; it is never a listener and never decides a verdict.

Primary binary outcome: **human-clean** = `clean`. `trace` and `unclean` both
count as not clean.

## 6. Analysis and gate

- Primary estimate: unanimous human-clean takes / valid takes, over all
  listeners and the 18 takes (a take is human-clean only when **every**
  listener marked it `clean`). Report the count as x/18, the rate, a 95% Wilson
  interval, and per package (x/6) and per generation (a generation is clean
  only when both its takes are human-clean).
- The two takes of one generation share a prompt and a generation; the take
  counts are therefore clustered. Report the per-generation clean rate next to
  the take-level estimate; do not compute a p-value.
- **Gate - the claim may be made only if all three hold:**
  1. at least 15 of 18 valid takes are human-clean (>= 83%);
  2. the 95% Wilson lower bound for the take-level rate is >= 60%;
  3. every package has at least 4 of its 6 takes human-clean.
- Otherwise the claim stays withdrawn: no clean-lead claim, keep the v6.1
  warning in `SKILL.md` and `references/known-issues.md`, and publish the
  numbers as the result.
- If the gate passes, the permitted statement is limited to: "In a 3-package,
  18-take human-listened test (v6.1, <date>, listed settings), x/18 takes had a
  clean single lead on the hook by <n> listeners; all takes are published."
  No guarantee, no "clean lead solved", no general model claim.
- Secondary, descriptive only: defects by type; per package; listener
  agreement (how many of the 18 verdicts match) and every disagreement listed;
  `audio-listen` agreement with the human verdicts; v6 control if run.

## 7. Defect attribution

Every not-clean take gets one attribution:

- **package-caused**: the listener note (or an annotator reading the package)
  names a concrete STYLE, EXCLUDE or section-header passage that invites the
  defect (e.g. a cue asking for layered voices or reverb);
- **model-added**: the package has no such cue; the extra voice or wash is the
  model's addition.

Two annotators classify independently (owner plus one other person, not a
listener); disagreements are listed, no majority hiding. For the three frozen
packages `check_song.py` reports no stack or risk warning, so any defect is
expected to be model-added; a package-caused finding would be recorded as a
finding against the shipped examples.

## 8. What this cannot show

- nothing about lyric naturalness, quality, flow, rhyme, pocket or listener
  preference; the native review and the blind A/B test are separate studies;
- only 3 teaching examples, one account and tier, one model snapshot at one
  date: Suno can change model behaviour without notice, and results do not
  transfer to other styles or languages;
- 18 takes do not exclude a rare failure rate; the Wilson lower bound is
  reported for that reason;
- 2-3 listeners are a small, non-random panel; agreement is reported, not
  treated as a population estimate;
- no v6 superiority claim: the v6 control, if run, is descriptive only.

## 9. Amendments

Record every change here with date and reason. Freeze the packages, job hash
and shuffle commitment in an amendment before the first generation or
listener.

- Pre-registered 2026-12-23, not run.

## 10. Checklist

- [ ] Owner approved the credit spend (90 / 180 credits) and named listeners.
- [ ] Study commit, job file, `check_song.py` / `check_jobs.py` output and
      picker state recorded.
- [ ] 9 generations (plus optional 9 v6 control) run; all takes saved
      unedited; technical retries logged.
- [ ] Take list shuffled with a private seed; mapping committed after returns.
- [ ] Both (or three) listeners confirmed eligibility and returned their forms.
- [ ] All verdicts, disagreements, defect types and attribution recorded.
- [ ] Gate applied exactly; result published whichever way it goes.
