# B4 rhyme-claim experiment — pre-registration, December 2026

> Historical record: `QUALITY-TODO.md` and `RESEARCH-TODO.md` were archived on
> 2026-12-22 as `archive/QUALITY-TODO-2026-12-22.md` and
> `archive/RESEARCH-TODO-2026-12-22.md`.

**Status:** pre-registered before generation. Do not change the prompt, model,
sample count, scoring definition or bands after generation starts; record any
change as a dated amendment and restart the affected samples.

**Question:** on the fixed W02 technical boom-bap brief, does the current
Taktwerk skill produce fewer over-claimed rhyme spans than a neutral rapper
baseline when both arms are checked with the same rhyme-minimum rubric?

**Relation to the 2026-12-11 pilot:** the earlier pilot found an arm-A tendency
to over-claim rhyme spans. Only arm A was cross-checked against IPA then, so the
baseline was unverified and the comparison was directional only. This is a
small pre-registered follow-up (6 samples), not a powered benchmark and not a
re-run of the five-case listener blind test. Its result is a signal for further
work, not a quality claim about the skill.

### Amendment 1 — 2026-12-15: client timeout (before any usable sample)

Before any usable sample was captured, three W02-A1 attempts timed out
client-side at 120s and 180s. Auditing the exported OpenCode session chats
showed the first attempt actually completed after ~715s with a full
3,112-character answer (~54k reasoning tokens); the two retry sessions had only
skill/read tool calls when their clients stopped. The timed-out completed
message is **discarded as a failed attempt and is not used as a sample**.

Because no usable sample exists yet, the harness timeout is raised to **1200s**
for all six slots. Prompt, model, arms, sample count, scoring definition and
bands are unchanged. All six slots run fresh from empty temp directories with
the original runner; failed/timeout attempts stay recorded as failed and are
never silently replaced.

## 1. Design

| Item | Value |
|---|---|
| Brief | W02, fixed below (copied verbatim from `.github/eval/GERMAN-RAP-QUALITY.md`) |
| Arms | A = Taktwerk skill; B = neutral rapper baseline, same wrapper as `pilot/run_pilot.py` |
| Model | `opencode-go/deepseek-v4.1-flash` for both arms |
| Provider note | The 2026-12-11 pilot used `opencode/deepseek-v4.1-flash-free`; that endpoint exhausted its free quota in the 2026-12-14 loading gate and the same model version moved to the Go endpoint. Pin the Go endpoint here and record it in metadata. |
| Samples | 3 generations per arm = **6** (`W02-A1..A3`, `W02-B1..B3`), fresh empty temp directory and fresh archived session per sample |
| Runner | `.github/eval/pilot/run_pilot.py` with `--only W02-A1,W02-A2,W02-A3,W02-B1,W02-B2,W02-B3`; keep every answer, retry only empty/failed calls up to the harness limit, record attempts |
| Skill commit | Record the exact `main` commit at run time in `run-meta.json` and the results note |
| Scoring | Same rhyme-minimum rubric and same IPA check for both arms; non-blind fact-check of the named samples (verifies phonetic/annotation claims, not literary quality) |

### W02 brief (frozen)

> Schreib acht Bars technischen Deutschrap bei 90 BPM. Baue mindestens einen
> klaren mehrsilbigen Reim und einen zweiten, davon unterscheidbaren Reimtyp
> (Binnen- oder Endreim) ein. Thema: ein Streit um falsch berechnete Arbeitszeit.
> Die Sätze müssen auch ohne Beat natürliches Deutsch sein. Markiere die
> Reimstellen, die lexikalische Betonung und die tatsächlich übereinstimmenden
> Lautfolgen.

### Arms (copied from `pilot/run_pilot.py`)

Arm A:

> Lade zuerst die Skill `taktwerk` (Tool `skill` mit id `taktwerk`) und arbeite
> strikt nach ihrer QUICK-Route. Liefere nur das fertige Ergebnis.
>
> {brief}

Arm B:

> Du bist ein erfahrener deutscher Rapper und Songwriter. Antworte direkt als
> Text. Nutze keine Werkzeuge und lade keine Skills.
>
> {brief}

## 2. Scoring definition

Each sample is checked claim by claim against standard German pronunciation.
Count every explicit rhyme claim the sample makes (pair/group, claimed sound
span, claimed stress and syllable count).

An **over-claim** is any explicit rhyme claim that fails the skill's own rhyme
minimum, i.e. at least one of:

1. **Stress:** the claimed matching span starts before the primary lexical
   stress of one word (for example on an unstressed prefix or only on secondary
   stress) while being sold as the headline/multi rhyme.
2. **Morphology:** a shared stem under a different prefix or a productive suffix
   match is counted as a full rhyme/multi rather than labelled a stem echo or
   `Suffixreim`.
3. **Sound/syllables:** the claimed sound match does not hold in standard
   German pronunciation, or the claimed syllable count of the span is wrong
   (for example calling a one-syllable rhyme a multi because the word has more
   syllables).

Rules for coding:

- Both arms use the same rubric, the same IPA reference standard and the same
  check table; no arm-specific leniency.
- A claim is counted once per failing reason; record the exact claimed span and
  the correction in the cross-check note.
- Ambiguous regional or performance-dependent cases get benefit of the doubt
  only if the uncertainty is written down; list every ambiguous case separately.
- Do not rewrite any annotation to match a weak line; do not drop failed claims.
- Record per sample: total explicit claims, over-claimed claims, which rule(s)
  failed, and whether the sample had at least one over-claim.

## 3. Pre-registered bands and non-claims

With n=3 per arm this is an exploratory signal, not an inferential test.

| Outcome | Pre-registered reading |
|---|---|
| **signal** | Arm A total over-claims is **at least 2 lower** than arm B total **and** fewer A samples contain any over-claim than B samples |
| **no clear signal** | Anything else, including a difference of 1, equal totals, mixed per-sample results or missing samples |
| **worse** | Arm A total over-claims exceeds arm B total |

- Report the raw per-sample counts and all check tables; no p-values, no
  percentage claim of improvement, no generalisation beyond this brief/model.
- Even a `signal` is only a reason to plan a larger pre-registered experiment;
  it does not prove the rule improves writing or that the skill beats a baseline.
- A clean mechanical check remains separate from native review and performance.
- If a sample fails to generate after the harness retries, keep its slot as
  failed and report the missing count; do not silently replace it.

## 4. Procedure

1. Commit this pre-registration before any run.
2. Run the six slots with the pinned model into a dedicated output directory;
   keep prompts, raw answers, event logs, run metadata and attempts.
3. Fact-check both arms with the same rubric/table into a cross-check note;
   store all six raw outputs in the repository eval evidence area (keeping
   private data out, as with the 2026-12-11 pilot).
4. Record the counts and verdict band in `.github/eval/RESULTS.md`, update
   `QUALITY-TODO.md` and `RESEARCH-TODO.md` B4, and state the limitations.
