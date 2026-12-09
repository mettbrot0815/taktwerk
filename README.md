# Songwriting Skill

The standalone songwriting project: a portable Agent Skill that turns any
coding agent into a songwriting partner for **lyrics and style prompts**, in
any genre and any language, for Suno v6 and similar engines (Udio, Riffusion,
ACE-Step).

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

## Install

The skill is a folder with a `SKILL.md`. Install it with the open Skills CLI, or
copy it into your agent's skills directory.

```sh
npx skills add mettbrot0815/songwriting-skill --skill songwriting-skill
```

The repo is private: the CLI needs a GitHub account that already has access, and
a local checkout works too with `npx skills add . --skill songwriting-skill`.

**OpenCode**

```sh
git clone git@github.com:mettbrot0815/songwriting-skill.git ~/.config/opencode/skills/songwriting-skill
```

**Claude Code / Claude Agent SDK**

```sh
git clone git@github.com:mettbrot0815/songwriting-skill.git ~/.claude/skills/songwriting-skill
```

**Codex CLI** (project-scoped)

```sh
git clone git@github.com:mettbrot0815/songwriting-skill.git .codex/skills/songwriting-skill
```

**Gemini CLI**

```sh
git clone git@github.com:mettbrot0815/songwriting-skill.git ~/.gemini/skills/songwriting-skill
```

**ChatGPT Skills (beta)** — attach the unzipped folder in the workspace UI.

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
