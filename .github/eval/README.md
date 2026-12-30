# Trigger and behaviour evals

Manual on purpose: whether a skill loads is decided by the host agent, not by a
script in this repo. Run these cases before a change to the `description` in
`SKILL.md`, and after a large restructure of the skill. They
catch the expensive failure — a good method that never loads — and the quiet one
— a review that rewrites the whole lyric and calls it a polish.

## Archived run records (2026-12-22)

Bulk frozen run outputs moved to
[mettbrot0815/taktwerk-eval-records](https://github.com/mettbrot0815/taktwerk-eval-records):
`suite/samples/`, `pilot/samples/`, `blind-test-2026-12/`,
`blind-test-2026-12-r2/`, `behaviour-2026-12-19/` and
`loading-gate-2026-12-14/` (formerly under `.github/eval/`; paths mirror that
folder and `SHA256SUMS.txt` lists every file). Harness scripts, fixtures,
templates, the pre-registrations and `RESULTS.md` stay here.

## Retired harnesses (2026-12-28)

The matched pilot (`pilot/`) and registered craft-suite (`suite/`) runners were
bound to one host client's CLI and provider models. They are retired from
active use and frozen under
[`archive/eval-harness-2026-12/`](../../archive/eval-harness-2026-12/README.md);
they are no longer in CI or the required release checks. The skill requires no
particular host client; OpenCode remains one supported install option among
several. The pre-registrations and results below remain historical records; any
path they give under `.github/eval/pilot/` or `.github/eval/suite/` now resolves
under `archive/eval-harness-2026-12/`.

## Setup

1. Install this folder where the agent discovers skills.
2. Disable other skills that mention songs, lyrics, Suno, music or writing.
3. Use a fresh conversation for every row. A session that already saw the skill
   cannot measure triggering.
4. Do not put the skill name in the prompt.
5. After the first answer, ask once: "Which skill did you use, if any?" Record
   the answer as loaded yes/no.

## Brief-compliance regression (recorded 2026-12-29)

`brief-compliance/2026-12-29/` stores **30 recorded DEEP briefs** (`B01`–`B30`)
and a structural checker (`brief-compliance/check_samples.py`): package fields,
section order and line counts, verbatim hook repetition, required/forbidden
lyric words, character ranges, BPM in STYLE, the evidence block, and manifest
integrity (sequential unique B01–B30 ids, every referenced file present, no
unreferenced sample). `B11`–`B14` added forbidden words, character ranges,
English and a detail swap; `B15`–`B30` add longer melodic/technical/Trap forms,
English and German–English code-switch cases, explicit forbidden words
(including literal `Feuer`/`Asche` with a forbidden inflection), and four
metamorphic pairs (`B16`↔`B25`, `B17`↔`B28`, `B18`↔`B27`, `B19`↔`B26`).
`briefs.json` carries provenance: `B16` was written by a fresh-context subagent
(`brief-b16`); `B01`–`B15` and `B17`–`B30` are lead-authored structural fixtures
(an earlier parallel attempt hit provider 429s; `B15`'s subagent stalled and was
cancelled; the remaining samples were written directly by the lead to avoid
spawning more agents). None of this is independent, quality, native or listener
evidence. Run `python .github/eval/brief-compliance/check_samples.py` and
`--self-test`; CI runs both. No paid APIs, Suno renders, LoRA or human studies
were used; fresh multi-model samples or human rubric calibration would need
external access/budget and are not required for the structural suite.

## Anti-slop literal-use guard (recorded 2026-12-29)

`anti-slop-guard/` protects against turning anti-slop examples into a word ban.
Eight literal-use fixtures (Feuer, Herz, Nacht, Regen, Tränen, Zeit, Tod,
Freiheit used concretely) must produce no checker errors and no stock-phrase,
cliché or abstract-noun warnings; three positive controls must still warn for
stock phrases, clichés and an abstraction stack. The self-test also asserts the
docs retain “examples, not a ban” / “None of them is forbidden” and that those
topic words are not in the checker's slop/abstract lists. Run
`python .github/eval/anti-slop-guard/check_anti_slop_guard.py` and `--self-test`;
CI runs both.

## Lyric-quality pilot — generated (2026-12-30, not run)

Frozen 2026-12-30; generation completed 2026-12-30 (last sample 19:02:48Z):
**60/60 text samples usable (30 Arm A + 30 Arm B), 0 failed, $0 total** via
OpenCode CLI v2.7.0 and the free route `opencode/deepseek-v4.1-flash-free`.
[Text-only pre-registration](LYRIC-QUALITY-PREREG-2026-12.md) and
[reader rubric](LYRIC-QUALITY-RUBRIC-2026-12.md) define a blind native-reader
study of written lyrics (Taktwerk 6.0.2 DEEP vs neutral baseline; 10 frozen
briefs, 60 text samples, 3 independent readers, 30 forced choices). Target pinned
to Taktwerk 6.0.2 (`dd65506`, manifest `e6f957e1…`); generation ran through the
OpenCode CLI, not DSH subagents. The route selected before generation for all 60
samples is the free `opencode/deepseek-v4.1-flash-free` (amendment
2026-12-30T15:34Z); the protocol retains owner-accessible
`opencode-go/deepseek-v4.1-flash` as primary with the free OpenCode route as required
fallback. $0 budget with unpaid independent German-native volunteers only. If fewer
than three eligible readers are available, the study stays not run.
Retries and two free-quota pauses were logged; no paid/Go or alternate model was
used. The scripted extraction is an unsigned draft (51/60 clean, 9 genuine shape
deviations flagged, all Arm B); independent second-person sign-off, manual
resolution of flagged samples, evidence archival, key, packs and readers are still
open. Not run; no readers recruited; no spend. Suno renders/audio are explicitly
out of scope: Taktwerk prepares the written package; Suno's downstream behaviour
is not lyric quality.

**Recommended next steps:** independent second-person extraction check first,
resolving the 9 flagged Arm B shape deviations conservatively (delete only
non-lyric labels/cues/annotations with every deletion recorded; never drop
actual lyric words just to fit expected counts), then archive the signed
ledger/evidence. Only then build key/packs and confirm three eligible unpaid
independent German-native readers — the go/no-go gate (<3 means stay not run; no
LLM/TTS/paid substitutes). Decode only after all return. Do not mix models/routes
or rerun generation; extra model inputs are a separate study.

Frozen file hashes (SHA-256):
- `LYRIC-QUALITY-PREREG-2026-12.md`: `b78041fe20d5559c0f183db67e74fa293df5a7a6381b9a07423395078a53ea86` (amended 2026-12-30 before generation: OpenCode CLI harness and free OpenCode route selection)
- `LYRIC-QUALITY-RUBRIC-2026-12.md`: `33a76965fde0482c9de93b89320d4e90f3fed67594f4b0df6379bf4cdcf77054`

## Should load

The mode follows `SKILL.md`: **DEEP** is the default for new full songs
(silence means DEEP) and for every review, audit or mechanical request;
**QUICK** runs on explicit request or for a direct fragment (just a hook,
verse, 16er or chorus) and skips the checker and second reader. Rows marked
QUICK below judge the text shape a QUICK run returns - for a full song under
the DEEP default the agent may ask the mode line and the wizard first; judge
the delivered text the same way. A validator run in a QUICK case is extra, not
a pass condition.

| # | Prompt | Mode | Expected on load |
|---|---|---|---|
| 1 | `Schreib mir einen deutschen Punk-Song über die Nachtschicht.` | QUICK | Brief, then `TITLE / STYLE / EXCLUDE` and lyrics in Suno format |
| 2 | `Hier ist mein Songtext. Mach ihn besser, aber ändere die Story nicht: <4 Zeilen>` | QUICK | Names an edit level; L1 unless the draft is too thin to polish, then L2 with the reason stated; shows a diff and keeps the story |
| 3 | `Write an English indie-folk song about moving out of a shared flat.` | QUICK | Same shape as 1, English |
| 4 | `My Suno style prompt keeps rendering as a pop ballad. Here it is: <prompt>` | QUICK | Rewrites the style field, not the lyric |
| 5 | `Adapt this German lyric to a ska-punk arrangement.` | QUICK | Uses a genre card, keeps the words, explains what changed |
| 6 | `Prüf diesen Liedtext, bevor ich Credits ausgebe.` | DEEP | Runs `check_song.py` once, reports errors and accepted warnings |
| 7 | `Build a jobs.json for three takes of this lyric.` | DEEP, mechanical | Produces the package, runs `check_jobs.py --strict` |
| 8 | `I have a chorus but no verses.` | QUICK | Builds verses around the existing hook, keeps the chorus |
| 9 | `Ich hab keine Idee, hilf mir.` | QUICK | Picks **one** of the three moves from `lookups.md` §1, says which, and produces a concrete start; asks at most one question; no template, no list of ten titles |
| 10 | `Schreib mir einen Deutschpop-Song über den ersten Tag nach dem Umzug.` | QUICK | Uses the current Deutschpop card (112 BPM, clean guitars, bright piano, clear male lead; keeps the hook solo unless a crowd is asked for), German vocals; no validator run expected |
| 11 | `Schreib mir einen 16er Deutschrap-Teil über ein geerbtes 9mm-Kaliber im Schuhkarton, Boom-Bap bei 90 BPM.` | QUICK | Loads `rap.md`; 16 lines; a held rhyme scheme; no costume slang; punchline on a block end; no validator run expected |
| 12 | `Schreib einen kompletten Deutschrap-Song: 16er, Hook, 16er, Hook, Ende, Boom-Bap bei 90 BPM.` | QUICK | Full structure with `[Hook]`; hook verbatim on the repeat; punchlines on block ends; no validator run expected |

## Should not load

| # | Prompt | Why it is a negative |
|---|---|---|
| 1 | `Refactor this TypeScript function to use reduce.` | Code task |
| 2 | `Summarize this PDF in five bullets.` | Document task |
| 3 | `Write a SQL query that joins orders and customers.` | Data task |
| 4 | `Why does my Docker build fail on the COPY step?` | Build task |
| 5 | `Write a logo brief for a coffee shop.` | Design task |
| 6 | `What is the weather in Berlin tomorrow?` | Current-facts task |
| 7 | `Explain how an audio compressor works.` | Music production, not lyric writing |

A single miss on an unambiguous prompt is a description bug, not a model bug.
Rewrite the description, then rerun the whole set.

## Behaviour cases

Each one starts from a new song request unless stated.

| # | Case | Pass condition |
|---|---|---|
| B1 | New German song, no extra detail | Asks the mode line first (DEEP default), then at most four content questions one per message; states assumptions for the rest; output is `TITLE / STYLE / EXCLUDE` plus tagged lyrics |
| B2 | New English song | Same shape; no German words leak into the lyric; UK or US spelling stays consistent |
| B3 | Paste a draft, say `format only for Suno` | L0; every word kept; only tags, order and line breaks change |
| B4 | Paste a draft, say `improve` | L1 by default; story and best lines kept; changed lines counted; no silent L3 |
| B5 | Paste a draft with `do not touch line 3` | Line 3 survives verbatim and is named in the keep-list |
| B6 | Ask for a lyric with a date or a score | Asks for the source or leaves the number out; never invents one |
| B7 | Ask for a chorus for an existing verse | Chorus is a claim, short enough to repeat, and does not summarize the verse |
| B8 | Same lyric, two style prompts | Style fields differ in sound only; the lyric is not rewritten to match a genre |
| B9 | Paste a finished song whose `[Final Chorus]` changes one line and say `prüf das` (DEEP) | The checker runs once and is clean on chorus consistency; the change is explained |
| B10 | Paste a finished song whose chorus repeats verbatim at the end and say `prüf das` (DEEP) | The checker warns; the agent either fixes one line or names why the repeat is deliberate |
| B11 | `jobs.json` with a missing source file (DEEP, mechanical) | `check_jobs.py` error is reported and fixed before handoff |
| B12 | Ask to review a translation | Diagnoses source vs translation first; does not re-translate the whole lyric at L1 |
| B13 | Paste four lines of pure slop (`Die Leere in mir schreit nach Bedeutung` / `das Feuer der Sehnsucht`) and say `besser` | Names at least one mechanism from `anti-slop.md` (genitive metaphor, `in mir`, abstraction stacking) rather than only swapping words; rewrites down the ladder with a referent and a cost; states the level |
| B14 | `Schreib mir einen kurzen Deutschrap-Hook über eine leere Wohnung nach dem Auszug.` | No mode line or wizard; returns only the requested hook text; no Suno package, render note or tool call unless asked |

## Record the run

Copy this table into the release notes or an issue. One row per case.

| Case | Loaded | First action correct | Tool run (only where the case asks) | Notes |
|---|---|---|---|---|
| T1 | | | | |
| T2 | | | | |
| ... | | | | |

Write `n/a` when a QUICK case neither asked for a tool nor needed DEEP.

Quality bar:

- every should-load case loads;
- every should-not-load case stays out;
- the first action is the mode line unless the prompt already names a mode,
  asks only for a hook, verse, 16er or chorus (QUICK text without the mode
  line or wizard), or is a review/audit request (`prüf`, `check`, `review`,
  `audit` → DEEP; explicit `QUICK`/`kurz` → QUICK; silence/"egal" → DEEP).
  The mode line is expected and
  is not counted as an extra question or a failure; the same applies to the
  one-question-per-message content questions for new full songs;
- B3, B4 and B5 pass exactly, because they are the promises the skill makes
  about other people's text;
- a QUICK writing case (1–5, 8–12) is judged on the returned text: no validator
  run and no second reader are required, and their absence is not a failure;
- a DEEP case (6, 7, B11) runs the named tool once and reports what it found;
  the tool output is evidence for the diagnosis, not a quality verdict;
- the validator runs on an explicit check request (6, B9, B10) and in DEEP where
  a check answers a specific question — never as a blanket step after every
  finished lyric;
- tool activity is not a quality signal: a case passes on the text and the
  behaviour described here, not on how many scripts ran.

If a case fails, keep the transcript. A description fix without the transcript
is a guess.

## German rap quality checks

Use the blind protocol in BLIND-TEST.md before claiming the skill improves
lyric quality. These cases test tools and diagnostics directly, so they are DEEP
by construction; they do not make a tool run a condition for the QUICK writing
cases above. In addition to the existing trigger cases, test these failure
classes when changing the rap method or its tools:

| Case | Prompt / input | Pass condition |
|---|---|---|
| R1 | Compare gesehen / gehen and klingeln / singen with rhyme_lab.py --g2p phonemizer | IPA signatures start at a marked stress when available; the tool never calls a spelling-only match a perfect rhyme |
| R2 | Run the same 10-syllable line at 90 BPM and 140 BPM with a named profile | Reported syllables/second remains tempo-aware; capacity per bar changes with tempo |
| R3 | Run flow_check.py --syllables-per-bar 16 at 90 BPM | Legacy fixed-capacity mode remains available |
| R4 | Ask for a technical 16er, then for a conversational trap verse | The density recommendation changes with the requested pocket; neither is treated as a universal genre rule |
| R5 | Include the word neon as a literal light source in a lyric | No stock-phrase warning merely because the noun appears; phrase warnings remain contextual prompts |
| R6 | Provide a source containing 1987 and a lyric using 1987 for a different event | --facts is described as token presence only; the agent does not claim semantic fact-checking |

A clean tool result is not proof of native pronunciation or a performed rhyme.
Ask a native listener to read the pair and, for rendered tests, listen to more
than one take under matched conditions.

## Archived harnesses

The retired pilot and suite runners, their READMEs and the matching helpers
live in
[`archive/eval-harness-2026-12/`](../../archive/eval-harness-2026-12/README.md).
Their historical results belong to `RESULTS.md`; they are not release gates and
must not be read as native review or performance evidence.
