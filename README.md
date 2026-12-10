# Taktwerk

**German songwriting for Suno, with a checker.** `Takt` is the bar you count and
the tact you review with; `Werk` is the work.

An **Agent Skill for coding agents**: OpenCode, Hermes Agent, Codex, Claude Code,
Cursor, Gemini CLI, GitHub Copilot, Cline, Windsurf and any other client that
reads the open [Agent Skills](https://agentskills.io) format.

Install it once, then ask your agent for a German or English song. German is the
first language; English is supported. The agent loads the method, writes the
lyrics and the style prompt, runs the validator, and hands back text you can
paste into Suno.

**Independent by design.** It knows nothing about any band, album, game or
fandom. No project data or private paths ship here. The examples are written for
this repo.

It is not a prompt-collection. It is a method plus a checker:

- **Seven-question brief** — voice, frame, genre, language, length, one number,
  one real detail. Answered from the request, or asked in one short round — never
  a blank page and never an interrogation. With no idea at all, three one-minute
  moves instead of a questionnaire.
- **Bring your own text** — paste a draft, existing lyric or translation; it is
  reviewed and reworked at a stated level **L0–L3**, with the changes shown
  before anything is replaced.
- **Three gates** every draft must pass: concrete detail, spoken language, hook.
- **German craft** — word and compound stress, sentence stress, cadence, rhyme
  traps, and the pronunciation failures Suno actually makes.
- **Anti-slop as a method** — six tests and a repair ladder, not a banned-word
  list: the genitive metaphor, the `in mir` reflex, personified abstraction,
  machine symmetry and the line that explains the image it follows. With a
  worked German rewrite.
- **Genre recipes** — 36 experimental recipes with tempo, instruments, vocals,
  production and what to exclude, plus the descriptor vocabulary. A recipe is a
  starting point, not a validated genre competency.
- **Suno v6 field guide** — model choice, Simple vs Custom, sliders, field
  limits, directed section headers, bracket vs parenthesis, `[End]`, chorus
  locking, Exclude.
- **A validator** that measures limits, structure, chorus consistency, line
  length, metrically flat verses, number density, filler and slop, flags
  negations in Style, repeat shorthand, overlong section cues and directions sung
  inside parentheses. It also reports title mentions, the hook, chorus shape and
  section order. Syllable counts are approximate; it does not analyse rhyme. For
  German it warns on transliterated umlauts, mixed German/English lines, a STYLE
  that never says `German vocals`, German section tags, `du`/`Sie` mixing,
  calques and years as digits.
  `--lyrics-only` reviews a bare draft without `TITLE` / `STYLE` / `EXCLUDE`;
  `--verse-only` accepts a verse without a chorus; `--rap` forces the rap
  profile; `--facts source.txt` traces every number to a source; `--json` is for
  agents.
- **Optional power tools** — `scripts/setup_tools.py --all` creates
  `tools/.venv` with German IPA (`gruut`), take analysis (`librosa`) and
  transcription (`faster-whisper`). The core needs no packages; the wizard never
  touches the host Python, and system installers are printed, not run.
- **Take judging** — a fixed listening order, one change per generation, and a
  take log, so a session ends with a keeper instead of forty maybes.
- **Render packages** — a `jobs.json` schema, a runbook and a validator for
  handing work to someone else's Suno account without burning their credits.
- **Direct handoff** — the same fields can go to Suno MCP (beta) when your agent
  has it; otherwise you paste.

## How it works with your agent

You do not run a separate app. The skill is a folder your agent reads; the work
happens in the conversation.

1. **Ask.** "German street-punk song about a night shift, two verses, chorus,
   bridge."
2. **The agent loads `SKILL.md`** and fills the seven-question brief — from your
   request, or by asking a short round of questions.
3. **It drafts** `TITLE / STYLE / EXCLUDE / lyrics`, saves the text to a file,
   and runs `scripts/check_song.py` on it.
4. **It fixes what the checker calls an error** and says which warnings it
   accepted and why. It does not silently rewrite your lines; edits are stated
   at level L0–L3.
5. **You get paste-ready text**, plus an optional `jobs.json` if someone else
   will render it. Validate it with
   `python scripts/check_jobs.py --strict jobs.json`. If your agent has Suno MCP
   (beta), it can create from the same fields directly.

Paste your own lyrics instead and the loop starts at review: the agent names the
edit level, keeps what works, and shows the changes before replacing anything.

## Install

Requirements: an Agent Skills-compatible agent. Python 3.12+ for the checkers;
the core uses no network, API key or music account. Windows is the only tested
platform for the scripts. Optional G2P and audio tools install into
`tools/.venv` with `python scripts/setup_tools.py --all`; the core still runs
without them.

**One command** with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add mettbrot0815/taktwerk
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
| OpenCode | `.agents/skills/taktwerk` | `~/.config/opencode/skills/taktwerk` |
| Hermes Agent | `.hermes/skills/taktwerk` | `~/.hermes/skills/taktwerk` |
| Codex | `.agents/skills/taktwerk` | `~/.agents/skills/taktwerk` |
| Claude Code | `.claude/skills/taktwerk` | `~/.claude/skills/taktwerk` |
| Cursor | `.agents/skills/taktwerk` | `~/.cursor/skills/taktwerk` |
| Gemini CLI | `.agents/skills/taktwerk` | `~/.gemini/skills/taktwerk` |
| GitHub Copilot | `.agents/skills/taktwerk` | `~/.copilot/skills/taktwerk` |
| Cline | `.agents/skills/taktwerk` | `~/.agents/skills/taktwerk` |
| Windsurf | `.windsurf/skills/taktwerk` | `~/.codeium/windsurf/skills/taktwerk` |

```sh
git clone git@github.com:mettbrot0815/taktwerk.git ~/.hermes/skills/taktwerk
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

Or hand it your own words:

```
Tighten these lyrics without changing the story:
<paste your draft>
```

The agent loads the skill, writes `TITLE / STYLE / EXCLUDE / lyrics`, validates
it, and reports what it decided. To validate by hand:

```sh
python scripts/check_song.py examples/example-de.txt
python scripts/check_song.py --self-test
python scripts/check_jobs.py --strict examples/jobs-example.json
```

Expected: no errors; a few warnings are normal and are judgement calls.

## What is inside

```
taktwerk/
├── SKILL.md                 # the method, edit levels, the bar (loaded on use)
├── HANDOVER.md              # state, decisions, next moves
├── BETA.md                  # tester session and report form
├── BETA-README.md           # the package README
├── THIRD-PARTY.md           # quoted works and the quotation policy
├── references/
│   ├── craft.md             # voice, gates, structure, rhyme, prosody
│   ├── anti-slop.md         # six tests, mechanisms, repair ladder
│   ├── review.md            # L0-L3 review, diagnosis, worked diffs
│   ├── rap.md               # bar, rhyme ladder, mode diagnosis, scene map
│   ├── rap-examples.md      # four original annotated passages
│   ├── genres.md            # style formula, vocabulary, 36 genre cards
│   ├── suno.md              # models, modes, limits, sliders, tags, exclude
│   ├── suno-workflows.md    # generate/fix loop, Voices, package validator
│   └── sources.md           # what is verified, what is community knowledge
├── scripts/
│   ├── check_song.py        # stdlib validator, with --self-test
│   ├── check_jobs.py        # jobs.json package validator, with --self-test
│   ├── rhyme_lab.py         # candidate rhymes, optional IPA backend
│   ├── flow_check.py        # BPM/bar grid and syllables per line
│   ├── pronunciation_sheet.py # hard words for a take
│   ├── setup_tools.py       # optional G2P/audio installer into tools/.venv
│   ├── doctor.py            # what the host and the venv can run
│   ├── package_beta.py      # reproducible tester zip
│   └── validate_skill.py    # checks the skill folder against the spec
├── tools/
│   ├── g2p/README.md        # gruut, phonemizer/eSpeak, epitran
│   ├── audio/README.md      # take check and transcription
│   └── audio/take_check.py  # duration, tempo, beat grid, transcript
├── examples/
│   ├── example-de.txt       # street punk
│   ├── example-de-pop.txt   # Deutschpop
│   ├── example-de-rap-16.txt # 16-bar rap verse (verse-only check)
│   ├── example-en.txt       # indie folk
│   └── jobs-example.json   # validated render package
└── .github/                 # CI, beta feedback template, trigger evals
```

## What it will not do

- It does not ship an API client. It produces text; you paste, your agent sends,
  or Suno MCP (beta) creates from the same fields.
- It does not promise that a tag will be obeyed. v6 controls are probabilistic.
- It does not invent facts. Numbers in a lyric must trace to a source you gave
  it; `--facts` flags a number that is not in that source.
- It does not grade a verse out of ten. The tools report mechanics and
  candidates; the ear and the native listener decide.
- It does not overwrite your lyric silently. Edits are stated at level
  **L0–L3** (format only → new lyric) before anything changes.

## Beta testing

Useful feedback is specific:

1. Which agent and model loaded it (OpenCode, Claude Code, Codex, Gemini…).
2. The request you gave and the text it produced.
3. Which rule failed: hook, concreteness, prosody, tags, style prompt.
4. Which Suno model and mode rendered it (v6, v6-wild, v6-mini, Voice; Simple
   or Custom) and what the take actually did — tags ignored, cues sung, chorus
   drift, pronunciation.

Open an issue with the template in `.github/ISSUE_TEMPLATE/`.

**Beta testers:** `BETA.md` has the install check, a 15-minute first session and
the paste-back report. Forward it instead of explaining the setup.

## Evidence and honesty

Model names, credit math, plans, sliders and editing features come from Suno's
help centre, checked 2026-12-09 and key rows rechecked 2026-12-10. Tag behaviour,
exclude strategy and slider starting points come from independent tests and are
labelled in `references/sources.md`. Character limits are reported from the live
form by a third-party guide, not published by Suno. Style-prompt length guidance
comes from a public catalog of 21k Suno tracks, not a controlled study — a
starting range, not a law.

Suno ships fast. If the UI disagrees with this skill, the UI wins; open an issue
and the reference gets updated.

## License

Text: CC BY 4.0. Scripts: MIT. See `LICENSE`.
