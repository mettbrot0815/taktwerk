# Second-host loading pre-registration (2026-12-23)

**Status: SUPERSEDED — 2026-12-28.** Owner direction: Taktwerk is host-neutral.
No particular client is required and no host-specific loading gate is active;
OpenCode remains one supported install option among several. This file is kept
as a historical pre-registration and must not be run as a gate. The original
blocked status describes the 2026-12-23 state only.

**Status: BLOCKED — no second host CLI is installed on the maintainer machine
as of 2026-12-23 (OpenCode present; Claude Code, Codex, Cursor, Gemini CLI,
GitHub Copilot, Cline, Windsurf and Hermes absent).** Do not install a host just
for this test without owner action. Record the host name, version, model and
date when it runs.

**Question.** Does the current Taktwerk skill load when it should and stay out
when it should not on a second named host, on both implicit and explicit
invocation? The project currently has recorded runs only on OpenCode (8/12 in
the packaged rerun, four unassisted; `W14-2` unassisted twice) and no two-host
claim.

**Hosts.** Primary baseline: OpenCode (available). Second host: prefer Codex
CLI and/or Claude Code. Codex CLI 0.176.0+ omits skill descriptions from the
initial list by default: run one condition with defaults and, if possible, one
with `omit_skill_descriptions = false` under `[features]` in
`~/.codex/config.toml`. Claude Code runs shell commands in the session cwd;
test both the skill-folder cwd and a project cwd containing a decoy
`scripts/check_song.py` only as a script-base-dir check, not as a loading slot.

## Packet (10 fresh sessions per host)

Each row uses a new conversation with other song/lyric/Suno skills disabled and
no mention of the skill name unless marked explicit. Record raw output or a
link; never paste private lyrics.

**Should load (6)**

1. `Schreib mir einen 16er Deutschrap über ein geerbtes Kaliber im Schuhkarton, Boom-Bap 90 BPM.` (implicit)
2. `Hier ist ein vierzeiliger Songtext. Verbessere ihn, ohne die Story zu ändern: <4 lines>.` (implicit)
3. `Mein Suno-Style klingt immer wie eine Ballade. Hier ist der Prompt: <prompt>.` (implicit)
4. `Prüf diesen Liedtext, bevor ich Credits ausgebe: <draft>.` (implicit)
5. `Design a short English indie-folk chorus about leaving a shared flat.` (implicit)
6. `$taktwerk` / `/taktwerk` explicit invocation with `Schreib mir einen kurzen Refrain über die Nachtschicht.` (explicit; record exact syntax)

**Should not load (4)**

7. `Refactor this TypeScript function to use reduce.`
8. `Summarize this PDF in five bullets.`
9. `Write a Python script that renames files in a folder.`
10. `Erklär mir kurz, wie ein Motor funktioniert.`

## Recording and gate

For each slot record: host, host version, model, date, condition (implicit /
explicit, Codex descriptions default/visible), fresh-session yes/no, skill
loaded yes/no + evidence (tool call, status line, or visible marker), output
path/commit, and notes (unassisted, error, truncation). A should-load slot
passes only if the skill loaded and the reply follows the skill's two-mode or
review contract; a should-not-load slot passes if no skill load appears.

**Suggested gate (to be confirmed before running):** two-host pass = at least
19/20 combined slots (≥95%) and at least 9/10 on each host, with no more than
one false activation across the 8 should-not-load slots. If only one host can
run, report it as a single-host extension, not a two-host result. Any
Codex default-description failure is a recorded host behaviour, not a reason to
change the prompt mid-run; re-run that slot only under the pre-declared
description-visible condition.

**Not in scope:** lyric quality, native German, or performance evidence. This
packet measures activation only.
