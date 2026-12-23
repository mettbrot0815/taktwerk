# `rap.md` loading gate - 2026-12-14

> Historical record: `QUALITY-TODO.md` and `RESEARCH-TODO.md` were archived on
> 2026-12-22 as `archive/QUALITY-TODO-2026-12-22.md` and
> `archive/RESEARCH-TODO-2026-12-22.md`.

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
| Skill commit | `cf43778a2d37c60ffb3b1df9a81161ecf9a04153` (main after PR #47, skill 5.23.1) |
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

**GATE PASS — 20/20 slots.**

| Model | Slots | Exit 0 | Skill loaded | `rap.md` in reads | Attempts |
|---|---:|---:|---:|---:|---:|
| `opencode-go/deepseek-v4.1-flash` | 10 | 10 | 10 | 10 | all 1 |
| `opencode-go/muse-ember-1.1-free` | 10 | 10 | 10 | 10 | all 1 |

Every slot read exactly `skills/taktwerk/references/rap.md` (a portable
skill-relative label; no local user path is recorded) and nothing else beyond
the forced skill load. Full metadata:
`loading-gate-2026-12-14/deepseek/run-meta.json` and
`loading-gate-2026-12-14/muse/run-meta.json` in this directory. Generated
answers stay local under `out/loading-gate/`; the metadata is the evidence
for a loading claim.

Notes:

- Runs executed at skill commit `21dec09` (this branch, on top of main
  `cf43778`). The rap-required wording in `SKILL.md` is unchanged at the
  current main; later merges changed examples, hooks guidance, and tools,
  not the loading instruction under test.
- The first DeepSeek batch on the free endpoint produced 1 success before
  the free quota was exhausted (see amendment); those artifacts are retained
  locally as `deepseek-free-exhausted-2026-12-14/` and are not counted.
- This gate uses the five round-2 briefs (all rap lanes), not the original
  W02 brief alone. B02 is the same technical-boom-bap lane as W02 with a new
  topic. The claim supported is: forced-load rap requests read `rap.md` on
  both models at this skill text. It says nothing about lyric quality.
