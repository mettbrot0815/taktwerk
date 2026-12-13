# Taktwerk — beta

German lyrics that sound like a person. A checker is there for when you want a
mechanical pass; it is not run automatically and it does not certify quality.

This is the tester package. It contains the skill, its references, the checkers
and the optional tools; the maintainer handover and CI are not included.

Repository: <https://github.com/mettbrot0815/taktwerk>

## Install

From the public repo, one command:

```sh
npx skills add mettbrot0815/taktwerk --agent opencode --global
```

Or unzip this package. You get one folder named `taktwerk`.

1. Move it into the skills directory your agent reads:
   OpenCode:    `~/.config/opencode/skills/taktwerk`
   Claude Code: `~/.claude/skills/taktwerk`
   Codex:       `~/.agents/skills/taktwerk`
   Cursor:      `~/.cursor/skills/taktwerk`
   Gemini CLI:  `~/.gemini/skills/taktwerk`
2. Reload or restart the agent and ask: `Which skill did you use?`
   If the answer is `none`, the folder is in the wrong place.
3. Read `BETA.md` for the 15-minute session and the report form.

Python 3.12+ is needed only for the checker. The core needs no packages.
Optional G2P and audio tools install into `tools/.venv`:

```sh
python scripts/setup_tools.py --all
```

That never touches your system Python. The core checkers still run without it.

## Updating

Check what you have first:

```sh
python scripts/check_update.py
```

It is read-only. Exit 0 means current, 1 means an update exists, 2 means it
could not check (offline, timeout).

**From this zip.** Download the new package and replace the whole `taktwerk`
folder. Do not merge old and new files.

**With the Skills CLI.**

```sh
npx skills check -g --source mettbrot0815/taktwerk
npx skills update -g --source mettbrot0815/taktwerk
```

**From a git clone.** Adjust the path for your agent:

```sh
git -C ~/.config/opencode/skills/taktwerk pull
```

A symlink or junction to a git checkout should always use `git pull`. The
installer tracks a content hash and can report an update for a current dev copy.

## Ranking the examples (one-time)

`ranking.html` in this package is a one-time, optional ranking form for the
teaching examples. It is not part of writing a song and is not repeated per
track. Enter a code, sort the texts (strongest at the top), pick the weakest line
in each, and rate naturalness, craft, voice, memorability and topic interest.
Export JSON and send it back with your report.

## What is inside

```
taktwerk/
├── README.md             # this file
├── INSTALL.txt
├── SKILL.md              # the method, loaded on use
├── BETA.md               # first session and report form
├── ranking.html          # 20-minute ranking form for the examples
├── references/           # craft, rap, rap-examples, anti-slop, review, second reader, genres, Suno, sources
├── scripts/              # checkers, rhyme_lab, flow_check, pronunciation_sheet,
│                         # check_rap_examples, setup_tools, doctor, check_update,
│                         # ranking_form, validate_skill
├── tools/                # optional G2P and audio; install into tools/.venv
├── examples/             # render fixtures, teaching drafts and review-status README
├── CHANGELOG.md
├── THIRD-PARTY.md
└── LICENSE
```

## What it does not do

- No Suno API calls. It writes text; you paste it into Suno. The core's one
  opt-in network call is `python scripts/check_update.py`, a read-only version
  check.
- It does not promise that a tag will be obeyed.
- Syllable counts are approximate. `check_song.py` does not analyse rhyme;
  `rhyme_lab.py` finds spelling- or IPA-based candidates but cannot judge a
  performed rhyme. Its IPA parser is a candidate heuristic, not a phonological
  authority. `flow_check.py` estimates density against editorial
  syllables/second presets; it cannot hear pocket, syncopation or breath.
- Annotated rap examples are teaching drafts, not native-perfect reference
  lyrics. See `examples/README.md` for their role and review status.
- Bar adherence in a German rap render is take-dependent; one of two baseline
  takes dropped lines.

## Check it

```sh
python scripts/validate_skill.py .
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
python scripts/check_update.py --self-test
python scripts/rhyme_lab.py --self-test
python scripts/flow_check.py --self-test
python scripts/check_rap_examples.py
python scripts/check_rap_examples.py --self-test
python scripts/setup_tools.py --self-test
python tools/audio/take_check.py --self-test
```

Expected: valid, and every self-test passes. The audio self-test skips cleanly
if the optional tools are not installed.
