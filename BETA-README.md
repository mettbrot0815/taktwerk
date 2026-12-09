# Taktwerk — beta

German lyrics that sound like a person, checked before you spend credits.

This is the tester package. It contains the skill and its checker, not the
maintainer files. The repository README is not included; this one is.

## Install

1. Unzip. You get one folder named `taktwerk`.
2. Move it into the skills directory your agent reads.
   OpenCode:    `~/.config/opencode/skills/taktwerk`
   Claude Code: `~/.claude/skills/taktwerk`
   Codex:       `~/.agents/skills/taktwerk`
   Cursor:      `~/.cursor/skills/taktwerk`
   Gemini CLI:  `~/.gemini/skills/taktwerk`
3. Restart the agent and ask: `Which skill did you use?`
   If the answer is `none`, the folder is in the wrong place.
4. Read `BETA.md` for the 15-minute session and the report form.

Python 3.12+ is optional; it is needed only for the checker. No packages.

## What is inside

```
taktwerk/
├── SKILL.md              # the method, loaded on use
├── BETA.md               # first session and report form
├── INSTALL.txt
├── references/           # craft, rap, anti-slop, review, genres, Suno, sources
├── scripts/              # check_song, check_jobs, validate_skill
├── examples/             # punk, Deutschpop, 16-bar rap, English folk, jobs
├── CHANGELOG.md
└── LICENSE
```

## What it does not do

- No API calls. It writes text; you paste it into Suno.
- It does not promise that a tag will be obeyed.
- Syllable counts are approximate, and it does not analyse rhyme.
- Bar adherence in a German rap render is take-dependent; one of two baseline
  takes dropped lines.

## Check it

```sh
python scripts/validate_skill.py .
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
```

Expected: valid, and both self-tests pass.
