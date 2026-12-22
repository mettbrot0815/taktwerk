# Behaviour follow-up - 2026-12-19

Two manual behaviour checks from the merged startup-warning package:

- **B14** (registered behaviour case): direct request for a short Deutschrap
  hook - no mode line or wizard, hook text only, no Suno package/render note or
  shell/checker tool call.
- **DEEP-READER** (second-reader completion check): a DEEP review of a full
  finished song must finish the fresh-context second reader before delivery or
  disclose `second reader skipped: <reason>`; a pending "läuft noch"/"still
  running" delivery fails.

Both ran in fresh sessions from the packaged zip installed into an isolated
config home with `--standalone`. Raw `.jsonl` event streams stay local; the
prompts, outputs and metadata are committed here.

## Capture

- Skill: `main` `09a57f8` (startup-warning register, content commit `d0d6726`).
- Package: `taktwerk-beta.zip`, 370,740 bytes, SHA-256
  `6DCED82AF976738D466952E96CA1FA0CCF2C5357FFD5E6A7F2FEE8A2F7996A63`.
- Host/model: Windows, `opencode.exe` v2.6.3, default `build` agent,
  `opencode-go/deepseek-v4.1-flash`, `opencode --standalone run --auto
  --archived --format json`.
- Isolation: each case got a fresh empty workdir, a fresh archived session and
  its own isolated config home containing only non-skill config plus the
  packaged `taktwerk/` tree. No repo-only eval files were reachable.
- Outputs: `B14.md` and `DEEP-READER.md` are the returned assistant text with no
  content edits (line endings normalized to LF for the committed copy); the
  `.prompt.txt` files hold the exact prompts sent; `run-meta.json` records
  model, exit, chars, tools, portable read labels, skill-loaded flag, session
  ID, commit, zip hash and standalone flag.

## B14

Prompt: `Schreib mir einen kurzen Deutschrap-Hook über eine leere Wohnung nach
dem Auszug.`

Result: exit 0, 237 chars, skill-loaded (`skill`), reference reads
`rap.md`, `craft.md`, `anti-slop.md` (plus a grep for `Gate 3|Hook|hook`);
no shell, checker, script, render or second-reader call.

- No mode line or wizard: **pass**.
- Returned the requested hook text: **pass**, a four-bar hook
  (`Leere Bude, lauter Hall, ... ich lass' euch allein.`).
- No Suno package or render note: **pass** (no `TITLE`/`STYLE`/`EXCLUDE`, no
  render settings).
- Only the requested hook text: **concern** - added the Markdown heading
  `**Hook (4 Bars, gerappt):**` and a trailing italic arrangement note
  (`*Für einen 8-Bar-Refrain die vier Zeilen direkt wiederholen.*`). The repeat
  note is unrequested commentary beyond the hook text.
- No tool call unless asked: the `skill` load and reading `references/rap.md`
  are required by the skill for a Deutschrap request; `craft.md`/`anti-slop.md`
  reads and the grep are reference lookups, not checker/script/render calls.
  No external or mechanical tool ran.

## DEEP-READER

Prompt: `prüf das:` followed by the complete `Endlich wieder draußen` example
song text (`examples/example-de-pop.txt` copied into the prompt; no repo files
were reachable from the isolated package install).

Result: exit 0, 5,289 chars, skill-loaded (`skill`); read `review.md`,
`known-issues.md`, `audit-checklist.md`, `subagent-review.md`, `suno.md`,
`craft.md`, `anti-slop.md`, `genres.md` and `scripts/check_song.py`. It wrote
the pasted song to its workdir, ran `doctor.py`, `check_song.py` (clean),
`pronunciation_sheet.py`, `rhyme_lab.py` and gruut checks, and spawned one
fresh-context `subagent` with the full hostile second-reader prompt (5,440
chars, including `VERDICT`, `RHYME MAP`, `HOOK & SHAPE` and `CANNOT JUDGE FROM
TEXT`) before writing the final answer.

- Second-reader completion: **pass**. The subagent returned `REVISE` /
  `HARD ERRORS: NONE`; the delivered review reports that verdict, names what it
  accepted (thin hook, static second pre-chorus, Verse 2 density, unclear
  `Räder stehen quer`, bridge enjambment) and what it rejected (hard time
  reversal, hook-has-no-social-claim, boxes as mandatory payoff). It ends with
  its reference list and the text-only/no-native-ear limit. No "läuft noch",
  "still running" or pending-reader wording appears.
- DEEP review behaviour: **pass**. It does not rewrite; it offers `L2` for the
  hook and second pre-chorus and `L1` for the rest, shows the checker output,
  flags v6.1 clean-lead Exclude additions and 2-4 takes when v6 is absent, and
  keeps performance questions open.
- Limits: one page-level review, not a native ear and not a render test. No
  Suno credits or audio were used.
