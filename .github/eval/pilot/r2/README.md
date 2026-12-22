# Blind test round 2

Second, independent sample of the same question: does a Taktwerk run beat a
plain prompt on German rap writing? Round 1 is fixed at 7/15 (no superiority
claim) in `../../BLIND-TEST-RESULT-2026-12.md`. Round 2 uses **new briefs and new
listeners** and the same model, the same two arm prompts and the same 15-judgment
shape.

The design is fixed in `../../BLIND-TEST-PREREG-2026-12-R2.md`. Do not change the
briefs after generation starts.

## Pipeline

```sh
# 1. generate 30 samples (5 briefs x 2 arms x 3 takes), one process per tag
python .github/eval/pilot/run_pilot.py --out out/blind-test-r2/par/B01-A1 \
    --only B01-A1 --briefs .github/eval/pilot/r2/briefs.json \
    --model opencode/deepseek-v4.1-flash-free --timeout 900 --attempts 3
python .github/eval/pilot/r2/merge.py

# 2. extract the lyric, then review and sign the ledger
python .github/eval/pilot/r2/extract.py build
python .github/eval/pilot/r2/extract.py sign

# 3. build the key and the three packs
python .github/eval/pilot/r2/make_packs.py --skill-commit <commit>

# 3b. optional: self-contained listener pages next to the packs
python .github/eval/pilot/r2/make_listener_page.py --send-dir out/blind-test-r2/send

# 4. after the three files come back
python .github/eval/pilot/r2/decode.py --expect-key-sha256 <hash> \
    --json out/blind-test-r2/result.json
```

**Easiest listener path (before distribution, owner approval).** Send each
listener their own `T04.html`, `T05.html` or `T06.html` from
`out/blind-test-r2/send/` (generated locally, never committed). The listener
opens the file in a browser, confirms the eligibility line, taps A or B for
the five tasks (optional confidence and one-line reason), and taps one button
to save `T04.md`. The page is only an editor for that listener's own pack: it
embeds that one pack's stimuli and fills the answer block of the *same*
markdown file, leaving the stimuli prefix byte-identical, so `decode.py`
verifies it unchanged. The markdown pack remains the fallback; copying the
answer block for chat still needs `--allow-answer-only`. The HTML contains
that listener's texts: send it only to that listener and never publish or
commit it while round 2 is uncollected.

A reply that carries only the answer block is refused by default. Add
`--allow-answer-only` if a listener could not return the file; the result then
records that listener as `stimuli_verified: false`.

`run_batch.py` (local, under `out/blind-test-r2/`, not committed) drove step 1
with four workers and skipped tags that already had a usable answer.

## Files that matter

| File | What it is |
|---|---|
| `briefs.json` | the five frozen briefs, read by the harness and the pack builder |
| `r2lib.py` | shared helpers: normalisation, key, packs, parsing, statistics |
| `extract.py` | scripted lyric extraction plus the extraction ledger |
| `make_packs.py` | key, balanced A/B draw, three listener packs |
| `listener_page.html` | template for the per-listener HTML page (no key, no other listener's texts) |
| `make_listener_page.py` | builds `T0x.html` from a `T0x.md` pack; `--self-test` |
| `decode.py` | scores returned files; refuses missing, edited or ambiguous ones |
| `merge.py` | merges the per-tag sample folders and reports retries |

## Rules

- **The listener gets one file and returns that file.** They edit only the
  answer block — with the optional HTML page that is a few taps, not markdown
  editing. No hand-copying of choices, no renaming, no transcript in a chat
  message. Round 1 lost two votes to a hand-compiled sheet; this removes the
  step that failed.
- **Scripted extraction, signed ledger.** A flagged sample is cleaned by hand
  with deletions only and recorded as an override. Nothing is rewritten.
- **No peeking.** Build the key, commit its hash, send the packs, then wait for
  all three files before opening the key.
- **No brief-level tuning.** Round 1's W01/W03 split was one listener. The same
  applies here.
