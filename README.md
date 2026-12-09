# Songwriting Skill

An **Agent Skill for coding agents**: OpenCode, Hermes Agent, Codex, Claude Code,
Cursor, Gemini CLI, GitHub Copilot, Cline, Windsurf and any other client that
reads the open [Agent Skills](https://agentskills.io) format.

Install it once, then ask your agent for a song. The agent loads the method,
writes the lyrics and the style prompt, runs the validator, and hands back text
you can paste into Suno v6 or a similar engine (Udio, Riffusion, ACE-Step).

**Independent by design.** It knows nothing about any band, album, game or
fandom. No project data, private paths or real people's names ship here. The
examples are written for this repo.

It is not a prompt-collection. It is a method plus a checker:

- **Seven-question brief** — voice, frame, genre, language, length, one number,
  one real detail. No interview, no blank page.
- **Three gates** every draft must pass: concrete detail, spoken language, hook.
- **Genre recipes** — 25 cards with tempo, instruments, vocals, production and
  what to exclude, plus the descriptor vocabulary.
- **v6 metatags** — directed section headers, bracket vs parenthesis, `[End]`,
  chorus locking, exclude strategy.
- **A validator** that measures limits, structure, chorus consistency, line
  length, number density, filler and slop, flags directions sung inside
  parentheses, and prints the rhyme scheme.
- **Render packages** — a `jobs.json` schema and a runbook for handing work to
  someone else's Suno account without burning their credits.

## How it works with your agent

You do not run a separate app. The skill is a folder your agent reads; the work
happens in the conversation.

1. **Ask.** "German street-punk song about a night shift, two verses, chorus,
   bridge."
2. **The agent loads `SKILL.md`** and answers the seven-question brief itself —
   voice, frame, genre, language, length, one number, one real detail.
3. **It drafts** `TITLE / STYLE / EXCLUDE / lyrics`, saves the text to a file,
   and runs `scripts/check_song.py` on it.
4. **It fixes what the checker calls an error** and says which warnings it
   accepted and why. It does not silently rewrite your lines; edits are stated
   at level L0–L3.
5. **You get paste-ready text**, plus an optional `jobs.json` if someone else
   will render it.

## Install

Requirements: an Agent Skills-compatible agent. Python 3.9+ only if the
validator should run. No network, API key or music account is used.

**One command** with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add mettbrot0815/songwriting-skill
```

It detects your agents and asks where to install. Skip the prompts with
`--agent opencode --global` (or `hermes-agent`, `codex`, `claude-code`,
`cursor`, `gemini-cli`, `github-copilot`, `cline`, `windsurf`). The repo is
private: your GitHub account needs access first. From a local checkout:

```sh
npx skills add . --agent opencode --global
```

**Manual install** — clone into the agent's skills folder. Project paths apply
to one repo; global paths apply everywhere.

| Agent | Project | Global |
|---|---|---|
| OpenCode | `.agents/skills/songwriting-skill` | `~/.config/opencode/skills/songwriting-skill` |
| Hermes Agent | `.hermes/skills/songwriting-skill` | `~/.hermes/skills/songwriting-skill` |
| Codex | `.agents/skills/songwriting-skill` | `~/.agents/skills/songwriting-skill` |
| Claude Code | `.claude/skills/songwriting-skill` | `~/.claude/skills/songwriting-skill` |
| Cursor | `.agents/skills/songwriting-skill` | `~/.cursor/skills/songwriting-skill` |
| Gemini CLI | `.agents/skills/songwriting-skill` | `~/.gemini/skills/songwriting-skill` |
| GitHub Copilot | `.agents/skills/songwriting-skill` | `~/.copilot/skills/songwriting-skill` |
| Cline | `.agents/skills/songwriting-skill` | `~/.agents/skills/songwriting-skill` |
| Windsurf | `.windsurf/skills/songwriting-skill` | `~/.codeium/windsurf/skills/songwriting-skill` |

```sh
git clone git@github.com:mettbrot0815/songwriting-skill.git ~/.hermes/skills/songwriting-skill
```

Full agent list: [vercel-labs/skills/docs/agents.md](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
ChatGPT Skills (beta): attach the folder in the workspace UI.

The format is the open [Agent Skills](https://agentskills.io) standard, so any
compatible client can read it. If your client does not auto-load skills, tell it
to read `SKILL.md` at the start of a songwriting session.

## Quick start

```
Write a German street-punk song about a night shift, 2 verses, chorus, bridge.
```

The agent loads the skill, writes `TITLE / STYLE / EXCLUDE / lyrics`, validates
it, and reports what it decided. To validate by hand:

```sh
python scripts/check_song.py examples/example-de.txt
python scripts/check_song.py --self-test
```

Expected: no errors; a few warnings are normal and are judgement calls.

## What is inside

```
songwriting-skill/
├── SKILL.md                 # the method, edit levels, the bar (loaded on use)
├── HANDOVER.md              # state, decisions, next moves
├── references/
│   ├── craft.md             # voice, gates, structure, rhyme, prosody, anti-slop
│   ├── genres.md            # style formula, vocabulary, 25 genre cards
│   ├── suno.md              # v6 models, limits, tags, exclude, render packages
│   └── sources.md           # what is verified, what is community knowledge
├── scripts/
│   ├── check_song.py        # stdlib validator, with --self-test
│   └── validate_skill.py    # checks the skill folder against the spec
├── examples/
│   ├── example-de.txt
│   └── example-en.txt
└── .github/                 # CI + beta feedback template
```

## What it will not do

- It does not call a music API. It produces text; you paste or your agent sends.
- It does not promise that a tag will be obeyed. v6 controls are probabilistic.
- It does not invent facts. Numbers in a lyric must trace to a source you gave
  it; the validator counts them so a stat sheet does not slip through.
- It does not overwrite your lyric silently. Edits are stated at level
  **L0–L3** (format only → new lyric) before anything changes.

## Beta testing

Useful feedback is specific:

1. Which agent and model loaded it (OpenCode, Claude Code, Codex, Gemini…).
2. The request you gave and the text it produced.
3. Which rule failed: hook, concreteness, prosody, tags, style prompt.
4. Which engine rendered it (v6, v6-mini, Udio, ACE-Step…) and what the take
   actually did — tags ignored, cues sung, chorus drift, pronunciation.

Open an issue with the template in `.github/ISSUE_TEMPLATE/`.

## Evidence and honesty

The v6 model names, credit math and field behaviour come from Suno's own FAQ.
Tag behaviour, exclude strategy and slider effects come from independent tests
and are labelled as such in `references/sources.md`. Style-prompt length guidance
is informed by a public catalog of 21k Suno tracks, not by a controlled study —
treat it as a starting range, not a law.

Suno ships fast. If the UI disagrees with this skill, the UI wins; open an issue
and the reference gets updated.

## License

Text: CC BY 4.0. Scripts: MIT. See `LICENSE`.
