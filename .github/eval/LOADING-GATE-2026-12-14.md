# `rap.md` loading gate - 2026-12-14

**Question:** when the harness forces the `taktwerk` skill for a German rap
brief, does the run actually read `references/rap.md`, on more than one model?

**Why:** the original W02 pilot's skill arm loaded `SKILL.md` but never read
`rap.md`, so it measured the rap minimum, not the reference. Round 2 later
showed 15/15 reads on one model at an older commit. This gate re-runs the
check at the current `main` on two models. It closes the open item in
`QUALITY-TODO.md` ("Close the W02 loading gap") and Track B5 in
`RESEARCH-TODO.md` if it passes.

## Design (fixed before generation)

| Item | Value |
|---|---|
| Skill commit | `2fd5b73f4f12fbb728c30cffa6ff788c67a4e36f` (main after PR #47, skill 5.23.1) |
| Briefs | the five round-2 briefs B01-B05 in `.github/eval/pilot/r2/briefs.json` (storytelling, technical boom-bap, battle, trap hook, portrait) |
| Arm | A only (forced skill load + QUICK route, exactly as `run_pilot.py` builds it) |
| Slots per model | 5 briefs x 2 takes = 10 |
| Models | `opencode-go/deepseek-v4.1-flash` and `opencode-go/muse-ember-1.1-free` (different families; see amendment) |
| Total slots | 20 |
| Pass rule | **20/20**: exit 0, `skill_loaded` true, and `reads` contains `references/rap.md` |
| Failure handling | no re-runs to reach a pass. A failed slot is recorded as shipped behaviour; the wording fix, if any, gets a fresh gate run afterwards |

Generation uses `.github/eval/pilot/run_pilot.py` with `--briefs` pointing at
the round-2 briefs file, one process per tag, timeout 900 s, up to 3 attempts
per slot (attempts recorded in metadata). Samples stay local under
`out/loading-gate/`; the merged metadata is the committed evidence.

## Amendment - 2026-12-14, free quota exhausted

The first DeepSeek batch ran on `opencode/deepseek-v4.1-flash-free`. After
1 of 10 slots succeeded, the endpoint returned "Free usage limit reached"
for every further slot (exit 1, 0 chars, 3 attempts each). Those workers
were stopped. The DeepSeek slots restart in full on
`opencode-go/deepseek-v4.1-flash` (same model version, Go endpoint; the
workspace holds OpenCode Go). The single free-endpoint success is retained
in local output (`deepseek-free-exhausted-2026-12-14/`) as evidence of the
quota failure, not counted in the gate. Muse Ember slots are unchanged.

## Results

Filled in after generation. The gate passes only at 20/20.
