# G2P baseline — 2026-12-14

> **Frozen history — superseded as a baseline (2026-12-29).** This run used
> **gruut 2.4.0**, removed from the shipped optional tools in 5.26.0. The label
> sheets (`labels-A.csv`, `labels-B.csv`) are blank and `adjudication.csv` has
> no labels; 38/50 is agreement with the pair author's `stratum`, **not**
> human accuracy. Do not quote it as performance of the shipped phonemizer
> backend. A new baseline needs human-labelled pairs, adjudication and a run
> against the current backend; none exists in this repository.

**Command:** `python .github/eval/human/rhyme-gold/score_rhyme_tool.py --g2p gruut`

**Environment:** Python 3.12.10, gruut 2.4.0.

**Ground truth:** the `stratum` column — the pair author's expected category, not
native labels. The label sheets are still blank.

**Result:** **38/50 (76 %) agreement with the expected category.**

This is not accuracy and not validation. It is a calibration run before any
native labels exist.

## Raw counts

Rows are the expected category; columns are the prediction.

| expected \ pred | perfect | near | assonance | stem | suffix | not | unknown |
|---|---:|---:|---:|---:|---:|---:|---:|
| perfect | 11 | 1 | 0 | 0 | 0 | 1 | 0 |
| near | 1 | 10 | 0 | 0 | 0 | 1 | 0 |
| assonance | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| stem | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| suffix | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| not | 6 | 0 | 0 | 0 | 0 | 13 | 0 |

The 6 `not -> perfect` cells are the important cluster. They are not random
errors; they are four homophones and two loanword/backend failures.

## Errors

| ID | Pair | Expected | Predicted | Likely cause |
|---|---|---|---|---|
| p009 | obendrauf / auf | near | perfect | secondary stress vs unknown; task 8 is not applied |
| p018 | hin / drin | perfect | not | gruut gives `drin` a long `iː`; backend vowel length |
| p021 | Hase / Straße | assonance | not | assonance unsupported; vowel length differs in gruut |
| p022 | Berge / Werke | assonance | near | assonance unsupported; predicted as near |
| p030 | Bit / Lied | not | perfect | loanword: gruut gives `Bit` a long `iː` |
| p037 | Rat / Rad | not | perfect | homophone: identical IPA, different spelling |
| p038 | Lied / Lid | not | perfect | homophone |
| p039 | wieder / wider | not | perfect | homophone |
| p040 | Stadt / Statt | not | perfect | homophone |
| p045 | Spray / Tag | not | perfect | loanword/backend: gruut gives `Spray` a final `k` |
| p047 | Flow / so | perfect | near | loanword/backend: gruut gives `Flow` a final `f` |
| p049 | Stammtisch / nicht | near | not | different vowel; the expected `near` is the author's judgement |

## What this does not show

- It does not show native agreement. T01–T03 have not labelled the pairs.
- It does not show that the checker is validated.
- It does not use task 8 (stress-aware compare), loanword overrides, homophone
  handling or assonance detection. Those are not approved yet.
- It is a development set. No tuning on these 50 pairs. Any later change must be
  tested on new, held-out pairs.

## What the errors suggest

- **Homophones** (`Rat/Rad`, `Lied/Lid`, `wieder/wider`, `Stadt/Statt`) are
  phonetically identical. A phonetic tool cannot call them `not` without a
  spelling or homophone rule. The rubric currently folds them into `not`; that
  conflates sound with spelling. This is a design question for the labels, not
  a quick patch.
- **Loanwords** (`Bit`, `Spray`, `Flow`) need checked German-rap pronunciations,
  not the backend's guess. Do not add overrides until a native labeller confirms
  the intended pronunciation.
- **Assonance** remains unsupported. Two pairs are not enough to tune a
  classifier; the honest report is `unsupported`.
- **Stress** matters: `obendrauf / auf` is the one error that task 8 would
  directly address.

## Next

1. T01–T03 label the 50 pairs independently. No names in the repo.
2. Task 8 only after approval.
3. Any tool change gets a held-out set before it is called an improvement.
