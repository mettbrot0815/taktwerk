# Pilot samples, 2026-12-11

Raw model output, unedited, from `../../run_pilot.py`. These files exist so the
scores in `../../RESULTS.md` can be re-checked line by line. Nothing here has
been selected, cleaned or re-generated because it read badly.

| File | What it is |
|---|---|
| `W01-A1.md` … `W01-B3.md` | W01 storytelling, arm A (Taktwerk) and arm B (neutral), three generations each |
| `W02-A1.md` … `W02-B3.md` | W02 technical boom-bap, same design |
| `*.prompt.txt` | the exact prompt string passed to the CLI for that sample |
| `run-meta.json` | exit code, character count, tool list, session id and attempt count per sample |
| `key.json` | the blind ID → tag mapping, published after scoring |
| `judgement-W01-forward.md`, `judgement-W01-reverse.md` | the two blind reads in full, as returned |
| `judgement-W02-forward.md`, `judgement-W02-reverse.md` | same, for W02 |
| `rhyme-crosscheck-W02.md` | non-blind fact-check of the disputed rhyme spans against standard German IPA |

## Provenance

- Model: `opencode/deepseek-v4.1-flash-free` for both arms.
- Skill tree: `647908c`; the last commit that changed skill content is `076ba9f`.
- The skill was installed as a live junction, so arm A read the same files a user
  would.
- Each sample ran in a fresh empty temporary directory with a fresh archived
  session and one CLI call.
- `arm A` was instructed to load the skill and follow QUICK; `arm B` was a
  neutral "experienced German rapper" persona forbidden to use tools or skills.

## What was thrown away, and why

An earlier batch was captured through PowerShell/`cmd` and came back with
double-encoded umlauts (`FÃ¼nf`). Every sample in it was discarded as a harness
defect, not as a bad result, and the runner was rewritten to call the real
executable and decode stdout as UTF-8. That batch is not in this folder because
the text was corrupted before it reached disk.

No sample was re-run because it read badly. Samples that needed several
attempts to get any answer at all kept their attempt count in `run-meta.json`.

## Non-claims

- These are language-model outputs, not native-speaker texts.
- No sample was rapped, recorded or rendered.
- Scores attached to these files are page reads by the same model family, not
  human judgements.
