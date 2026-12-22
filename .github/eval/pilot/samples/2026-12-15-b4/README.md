# B4 W02 rhyme-claim experiment — 2026-12-15

Raw outputs, unedited, from `.github/eval/pilot/run_pilot.py` for the
pre-registered B4 follow-up in
`.github/eval/BLIND-TEST-PREREG-2026-12-B4.md` (amended 2026-12-15 for the
client timeout before any usable sample).

- **Design:** W02 fixed brief, 3 generations per arm (`W02-A1..A3`,
  `W02-B1..B3`), fresh empty temp directory and archived OpenCode session per
  sample.
- **Model:** `opencode-go/deepseek-v4.1-flash` for both arms.
- **Skill commit recorded by the runner:** `91300ff2702be3eebf07562a1611a9159eaa2456`.
- **Prompt wrappers:** arm A loads `taktwerk` and follows its QUICK route; arm B
  is the neutral rapper baseline. Exact prompts are in `*.prompt.txt`.
- **Session audit:** all six exported OpenCode sessions matched the saved `.md`
  text byte-for-byte; arm A sessions loaded the skill (A1 read `rap.md`; A2/A3
  read `rap.md` and `craft.md`); arm B sessions used no tools. Session IDs are in
  `run-meta.json`; read paths are stored as portable skill-relative labels
  (`skills/taktwerk/references/...`), not local user paths.

Every sample is kept; no sample was re-run for being weak. The timed-out
pre-amendment attempts are failed attempts and stay out of this sample set.
Scoring and counts: `rhyme-crosscheck-W02-b4.md`.
