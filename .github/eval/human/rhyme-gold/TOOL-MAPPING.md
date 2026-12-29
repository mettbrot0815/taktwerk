# Rhyme tool category mapping

> **Historical record — 2026-12-29.** This mapping was recorded for the removed
> gruut backend; today's `score_rhyme_tool.py` accepts only phonemizer/epitran.
> Labels remain blank and the mapping is not a validated category scheme; see
> the frozen-history notice in `G2P-BASELINE.md`.

Recorded 2026-12-14 before the first gruut run. This is the mapping the scorer
uses; it is not a claim that the categories are correct.

## Environment

| Item | Value |
|---|---|
| Python | 3.12.10 |
| gruut | 2.4.0 |
| Tool | `score_rhyme_tool.py` on `feat/rhyme-g2p` |
| Gold set | 50 pairs, `labels-A/B.csv` blank |
| Ground truth | `stratum` column: the pair author's expected category, **not** native labels |

## Prediction order

1. `echo(a, b) == "stem"` -> `stem` (spelling heuristic)
2. `echo(a, b) == "suffix"` -> `suffix` (spelling heuristic)
3. `echo(a, b) == "element"` -> `near` (spelling heuristic; accepted false positives)
4. Otherwise compare signatures:
   - `exact` -> `perfect`
   - `near` -> `near`
   - `quantity` -> `not`
   - `None` (different vowel) -> `not`
   - `uncertain` -> `unknown`

`assonance` is unsupported. The tool has no perceptual coda model, so an
assonance pair is usually predicted as `near`.

## Support table

| Category | Supported? | How |
|---|---|---|
| `perfect` | yes | phonetic compare when stress and length are known |
| `near` | yes | phonetic compare, or spelling `element` |
| `assonance` | **no** | not detected; reported as `near` |
| `stem` | spelling only | `echo` prefix heuristic, not from IPA |
| `suffix` | spelling only | `echo` ending heuristic, not from IPA |
| `not` | yes | different vowel or quantity |
| `unknown` | fallback | stress/length/source mismatch, or no signature |

If the `echo` heuristic is removed or disabled, `stem` and `suffix` become
unsupported. The scorer must then report them as unsupported, not guess.

## Known limits before task 7

- `compare()` is not yet stress-aware. Task 8 is not approved, so a match on
  secondary stress can still be predicted `perfect` in this run.
- The orthographic fallback cannot determine vowel length for many one-syllable
  words. `--g2p gruut` is the run of record.
- English loanwords (`Spray`, `Display`, `Flow`, `Bit`, `fit`) may be
  mispronounced by gruut. No overrides are applied in this run.
- The 50 pairs are a development set. No tuning on them. Any later change must
  be tested on new, held-out pairs.

## Run command

```sh
python .github/eval/human/rhyme-gold/score_rhyme_tool.py --g2p gruut
```
