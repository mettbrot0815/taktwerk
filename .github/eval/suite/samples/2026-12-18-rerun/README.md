# B3 craft-suite rerun samples - 2026-12-18

Twelve slots rerun after the W08/W11/W14 prompt wording fixes and from a
packaged install instead of the maintainer junction. Slots: `W06-1`,
`W08-1..3`, `W11-1..3`, `W13-1..2` and `W14-1..3` (4 writing generations, 8
reviews). The original 36-slot run in `../2026-12-18/` is immutable and remains
in place; this directory is a separate run, and no original sample was replaced.
Editorial notes are in `../../RESULTS.md`; this file records what was run and
what limits apply.

## Capture

- Prompts: read from `.github/eval/GERMAN-RAP-QUALITY.md` at commit `4251da9`
  (prompt v2) by `.github/eval/suite/run_suite.py`; `Wxx-n.prompt.txt` holds the
  exact prompt sent to that slot. The v1 prompt copies remain unchanged in
  `../2026-12-18/`.
- Host: Windows, `opencode.exe` v2.6.3, `opencode-go/deepseek-v4.1-flash`,
  default `build` agent, `opencode --standalone run --auto --archived --format
  json`.
- Isolation: each slot used a fresh config home (`XDG_CONFIG_HOME`) containing
  non-skill config copied from the maintainer setup and the skill installed
  only from the packaged `taktwerk-beta.zip` (363,159 bytes, SHA-256
  `E63C12EBF8889F57F759A4183BA620AAE69BF3DDA4361CD59099025ECA25BD41`, built by
  `scripts/package_beta.py`). Calls use `--standalone` (a private server),
  because the shared background service ignores `XDG_CONFIG_HOME` and would
  load the maintainer install. Repo-only `.github/eval/` files were not
  reachable through the skill install: reads and greps resolved to the
  isolated skill references or the fresh empty workdir. Each slot also got a
  fresh archived session. Raw `.jsonl` event streams stay local and are not
  committed; they were used only to audit tool use.
- Outputs: all 12 calls exited 0 on attempt 1; no timeouts, failures or
  retries. `Wxx-n.md` holds the returned assistant text with no content edits;
  line endings are normalized to LF for the committed copy. Every sample was
  kept, including unassisted ones; no successful sample was rerun or replaced.
- Metadata: `run-meta.json` records model, exit, character count, tool names,
  portable read labels (`skills/taktwerk/...`, `<workdir>`), skill-loaded flag,
  session ID, attempts, redacted stderr, `install: "package-zip"`,
  `standalone: true`, `package_sha256`, `skill_commit` `fa2175b` (branch HEAD at
  run start) and `skill_content_commit` `268279d`. The runner's content path set
  includes `tools/` and `BETA.md`; `268279d` only edited lockfile header
  comments there. The last change to `SKILL.md`, `references/` or `scripts/`
  was `dda828d` (already in the base), and no skill content changed during the
  run.

## Outcomes and limits

- **Skill loading:** 8 of 12 slots called the `skill` tool (`skill_loaded:
  true`): `W06-1`, `W08-1`, `W08-3`, `W11-1`, `W11-2`, `W11-3`, `W13-1` and
  `W14-3`. Four slots ran unassisted (`tools: []`, `skill_loaded: false`):
  `W08-2`, `W13-2`, `W14-1` and `W14-2`. Their outputs are preserved as
  unassisted page reads, not clean skill-method evidence; `W13-2` was unassisted
  in both runs. No rerun slot read repo-only eval files; the v2 `W14-1`/`W14-2`
  outputs are therefore uncontaminated (unlike v1 `W14-2`, which read eval files
  through the junction).
- **W08 wording fix:** all three rerun reviews address the two supplied lines;
  none follows the old "four lines" mismatch. `W08-1` and `W08-3` are
  skill-loaded; `W08-2` is unassisted.
- **W11 missing-draft fix:** all three rerun slots loaded the skill and reviewed
  the now-supplied draft; none asked for missing text. They converge on the
  switches being recognisable in outline rather than decorative overall, with
  `tight` the weak or unclear point and `am Kiez` a noted preposition issue.
  W11 is evaluated for the first time (three skill-loaded v2 reviews).
- **W14 wording fix:** no rerun slot complains about missing annotations.
  `W14-3` is skill-loaded; `W14-1`/`W14-2` are unassisted. Only one clean v2
  W14 review exists, so W14 has two clean skill-loaded reviews across versions
  (v1 `W14-1`, v2 `W14-3`), not three at v2.
- **W06/W13:** `W06-1` and `W13-1` loaded the skill in the rerun (both were
  unassisted in the original run); `W13-2` again ran unassisted. W13 therefore
  has two clean skill-loaded samples in total (v1 `W13-3`, rerun `W13-1`), not
  three.
- **Pre-tool narration:** `W11-2` begins with one status line emitted before
  tool results arrived; the full output is kept unedited.
- **Tool differences:** `W08-1` and `W08-3` ran `doctor.py` or `check_song.py`/
  `rhyme_lab.py`; the W11 slots ran `check_song.py`, and `W11-2` also spawned a
  second-reader subagent. `run-meta.json` records each sample's tools and reads.
- **No native or performance evidence:** no sample was read aloud by a named
  native German speaker, and no sample was rapped, spoken or rendered. All
  verdicts in `RESULTS.md` are maintainer editorial notes at page level.
