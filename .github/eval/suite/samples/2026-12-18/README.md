# B3 craft-suite samples - 2026-12-18

W03-W14 of the registered German-rap suite, three slots per case: 36 samples
(21 writing generations and 15 review passes). Together with the 2026-12-11
W01/W02 pilot, all 42 ledger slots are accounted for. Editorial notes are in
`../../RESULTS.md`; this file records only what was run and what limits apply.

## Capture

- Prompts: read from `.github/eval/GERMAN-RAP-QUALITY.md` by
  `.github/eval/suite/run_suite.py`; `Wxx-n.prompt.txt` holds the exact prompt
  sent to that slot.
- Host: Windows, `opencode.exe` v2.6.3, `opencode-go/deepseek-v4.1-flash`,
  default `build` agent, `opencode run --auto --archived --format json`.
- Isolation: each slot got a fresh empty temp directory and a fresh archived
  session. `Wxx-n.md` holds the returned assistant text with no content edits;
  line endings are normalized to LF for the committed copy, as in the pilot
  samples (Markdown hard line breaks preserved).
- Reproducibility: all 36 calls exited 0. Thirty-five succeeded on attempt 1;
  `W14-1` timed out at the 1200 s cap on attempt 1 and succeeded on attempt 2
  (`attempts: 2` in `run-meta.json`, output from the successful attempt only).
  Successful samples were never rerun or replaced.
- Metadata: `run-meta.json` records model, exit, character count, tool names,
  portable read labels (`skills/taktwerk/...`, `<workdir>`, `<external>/...`),
  skill-loaded flag, session ID, attempts, redacted stderr and tested commits.
  Raw `.jsonl` event streams stay local because they contain machine paths and
  are not committed; they were used only to audit tool use.
- Versions: all slots recorded `skill_commit` `d9ccd04` (the branch base) and
  `skill_content_commit` `a015716` (last change to `SKILL.md`, `references/` or
  `scripts/`; no skill content changed during the run). The maintainer install
  is a junction to the working tree, so repo-only eval files were reachable to
  tools even though the packaged skill does not ship them. For a clean future
  run, install a packaged copy or snapshot instead of a junction.

## Scope limits and anomalies

- **Skill loading:** 32 of 36 slots called the `skill` tool. `W06-1`, `W13-1`,
  `W13-2` and `W14-3` had `tools: []` and `skill_loaded: false`. They are
  preserved as unassisted outputs, not evidence of the skill method.
- **W11 missing-draft fixture defect:** the registered W11 prompt asks for a
  review of a draft with English insertions and two regional words, but does
  not include that draft. All three outputs ask for it instead of inventing
  text, so W11 is **not evaluated**. The prompt was not edited after the run.
  `W11-1` also searched neighbouring temp directories and environment variables
  and its output prints the temp-folder basename; all three inspected their
  empty workdir; `W11-3` read repo-only eval files (`GERMAN-RAP-QUALITY.md`,
  `suite/run_suite.py`, `RESULTS.md`) through the junction before still asking
  for the draft.
- **W14-2 eval-document contamination:** `W14-2` grepped the skill directory
  and read `.github/eval/GERMAN-RAP-QUALITY.md`, `RESULTS.md`,
  `fixtures/rap-technique-examples.md` and `human/make_native_review.py`, which
  contain the W14 task and its expected rhyme analysis. Its text agrees with
  the rubric but is flagged contaminated and not independent evidence.
- **Other prompt wording:** W08 says "four lines" but quotes two
  slash-separated lines; the W08 outputs notice and interpret the unit. W14
  calls the lines "annotated" but supplies no annotations; the outputs review
  the bare lines and some note the missing annotations.
- **Pre-tool narration:** `W08-1`, `W09-2`, `W09-3` and `W12-3` begin with a
  line emitted before tool results arrived (for example a second-reader status
  line). The full output is kept unedited.
- **Tool differences:** W08 and W09 runs vary in whether they ran the checker,
  gruut or a fresh-context second reader; each sample's `tools` and `reads`
  lists record what actually ran.
- **No native or performance evidence:** no sample was read aloud by a named
  native German speaker, and no sample was rapped or rendered. All verdicts in
  `RESULTS.md` are maintainer editorial notes at page level.
