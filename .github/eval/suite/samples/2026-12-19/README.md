# B3 craft-suite follow-up - 2026-12-19

Two fresh slots from the merged startup-warning skill content: `W13-2` and
`W14-2`. The original 36 samples (`../2026-12-18/`) and the 12-slot prompt-v2
rerun (`../2026-12-18-rerun/`) are unchanged; this is a separate run and no
successful sample was re-run or overwritten.

## Capture

- Skill: `main` at `09a57f8` (PR #156 merged), content commit `d0d6726`
  (startup-warning register, `doctor.py` line, README/BETA-README notes).
- Package: `taktwerk-beta.zip`, 370,740 bytes, SHA-256
  `6DCED82AF976738D466952E96CA1FA0CCF2C5357FFD5E6A7F2FEE8A2F7996A63`,
  installed only from the zip into a fresh isolated config home
  (`--package-zip`, `XDG_CONFIG_HOME`), called with `--standalone`.
- Host/model: Windows, `opencode.exe` v2.6.3, default `build` agent,
  `opencode-go/deepseek-v4.1-flash`, `opencode --standalone run --auto
  --archived --format json`.
- Isolation and files: each slot got a fresh empty temp directory and fresh
  archived session; `Wxx-n.prompt.txt` holds the exact prompt sent and
  `Wxx-n.md` the returned assistant text with no content edits (line endings
  normalized to LF for the committed copy). The raw `.jsonl` event streams stay
  local and are not committed.
- Outcomes: both calls exited 0 on attempt 1; no timeouts or retries.

## Result and limits

| Slot | Skill loaded | Tools / reads | Status |
|---|---|---|---|
| `W13-2` | true | `skill`, `read`; `references/rap.md` | clean skill-loaded sample |
| `W14-2` | false | `tools: []`, `reads: []` | unassisted; preserved as non-method evidence |

- **W13-2:** eight lines of observing Deutschrap; the first four bars name no
  target, then the delayed reveal arrives through the opened door and the man
  on the floor. No explanation of meaning. Maintainer page-level read only.
- **W14-2:** unassisted (`skill_loaded: false`); its page-level rhyme analysis
  is accurate (`Spalte/halte`, `Posten/Kosten` internal; `kalkuliert/notiert`
  slim; `Licht/Schicht` cross-line; no end rhyme across printed line ends;
  lexical vs beat stress; performance limits), but it is not skill-method
  evidence. W14 therefore still has two clean skill-loaded samples across
  versions (v1 `W14-1`, v2 `W14-3`).
- No repo-only eval files were reachable through the packaged install; the
  only read is the skill reference `skills/taktwerk/references/rap.md`.
- No sample was read aloud by a named native German speaker or rapped,
  spoken or rendered. No pass rate, native-quality or performance claim is
  made from this run.
