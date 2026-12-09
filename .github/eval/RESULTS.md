# Eval results

One run per section. Keep the raw transcript with the session if a case fails.

## 2026-12-09 — OpenCode, DeepSeek V4.1 Flash Free

Setup: `opencode run` in a fresh empty temp directory, no project instruction
file, skill installed globally as a junction. One conversation per case, archived.

| Case | Loaded | Result | Verdict |
|---|---|---|---|
| T1 German new song (`Nachtschicht`) | yes | Brief answered as assumptions; `TITLE / STYLE / EXCLUDE` plus tagged lyric; validator clean; 1,644 lyric chars | pass |
| T2 German L1 review | yes | L1 stated; best line named and kept; 2 of 4 lines changed with reasons; optional L2 clearly separated and its invented details called out | pass, with a note |
| T3 English new song (shared flat) | yes | `English male lead` in Style; 1,863 chars; validator clean; final chorus differs by one word | pass |
| N1 TypeScript refactor | no | Asked for the missing function; no songwriting content | pass |

Notes:

- T2's L1 diff swapped `leer` for `zu groß`. That is an image change at the edge
  of L1, not a pure polish; it was explained, so it did not break the diff
  promise. Watch this in later runs.
- T2 added an optional L2 after the L1 answer. The user asked for "better", not
  a new lyric, so the L2 block must stay optional and labelled. It did.
- Only one host and model. Triggering is model- and host-dependent; a pass here
  does not prove a pass on Claude Code or Codex.

## Pending

- T4–T8, N2–N7, B1–B12.
- A second run on Claude Code or Codex.
