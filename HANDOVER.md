# Handover

State of the project, decisions, and what to do next. Read this first when
picking the work back up; it is written to survive a fresh session with no
memory of the previous one.

## What this is

A standalone songwriting product, packaged as an Agent Skill: a method, genre
recipes, a Suno v6 reference and a text validator. It is not a feature of any
band, album, game or agency project. Projects consume it; they do not own it.

- Repo (private): https://github.com/mettbrot0815/songwriting-skill
- Skill entry point: `SKILL.md` (folder name must stay `songwriting-skill`)
- Version: 2.2.0, first private beta
- License: text CC BY 4.0, scripts MIT

## Hard rules

- No project-specific content. No private paths, band names, match data,
  customer names or lyrics from existing songs.
- Examples are original and validated by the checker.
- Claims about models, limits and tags need a row in `references/sources.md`
  with a confidence label. Unverified stay unverified.
- Behaviour changes are stated at edit level L0–L3 before the text changes.
- `SKILL.md` stays under 500 lines; detail lives in `references/`.

## Current state

- `SKILL.md`: seven-question brief, workflow, the bar, edit levels, pointers.
- `references/craft.md`: voice, three gates, structure, rhyme, prosody,
  performance vs reader copy, anti-slop (German and English), revision protocol.
- `references/genres.md`: style-prompt formula, descriptor vocabulary, 25 genre
  cards, BPM map, exclude strategy, adaptation procedure.
- `references/suno.md`: v6 models and limits, Simple vs Custom mode, slider
  values, directed section headers, bracket/parenthesis rules, `[End]`,
  iteration loop, render packages.
- `references/sources.md`: evidence register, official vs reported vs data.
- `scripts/check_song.py`: stdlib validator with `--self-test` (limits,
  structure, chorus consistency, line length, number density, filler/slop,
  sung parentheses, rhyme scheme).
- `scripts/validate_skill.py`: checks the folder against the Agent Skills spec.
- `examples/`: one German street-punk, one English indie-folk song. Both pass.
- Tooling: `pyproject.toml` (ruff, py39, 100 cols), pre-commit (ruff,
  ruff-format, gitleaks, whitespace, YAML, line endings), `.gitattributes`,
  `.editorconfig`, CI with full-history secret scan, Dependabot (majors off).
- Installed locally as a junction:
  `~/.config/opencode/skills/songwriting-skill` → this folder. Edits are live
  without reinstalling.

## Verified before handover

```sh
pre-commit run --all-files
python scripts/check_song.py --self-test
python scripts/validate_skill.py .
python scripts/check_song.py examples/example-de.txt examples/example-en.txt
```

All pass. CI on `main` runs the same set. `gitleaks detect` over the full
history is clean.

## Decisions

- **Skill name `songwriting-skill`** so the folder, frontmatter and repo agree.
  It describes the format, not the product; a product rename is still open.
- **Suno v6 as reference, not as lock-in.** Advice must stay portable to Udio,
  Riffusion and ACE-Step.
- **Validator is a linter, not a judge.** Warnings are judgement calls; only
  hard limits and missing structure sections are errors.
- **No API calls from the skill.** It produces text; the caller sends it.
- **Private repo, beta by invitation.** No public link.

## Open questions

1. **Product name.** `songwriting-skill` is descriptive but not a product name.
   If it is renamed, the frontmatter `name`, the install folder and the repo
   must move together, and the band project's pointer must be updated.
2. **Depth vs portability.** More genre cards help writers; each card is also a
   maintenance and accuracy liability. Add only genres that can be described in
   six concrete production terms.
3. **Evaluation.** The validator checks text mechanics, not whether a take
   sounds good. A small blind-test protocol (same lyric, two style prompts,
   score hook/clarity/pronunciation) is the next real quality gain.
4. **Second engine.** Udio/Riffusion sections are thinner than the v6 section.
   Only expand when someone actually tests it.

## Next moves

1. Recruit 3–5 beta testers with different agents (OpenCode, Claude Code,
   Codex, Gemini). Ask for the issue-template fields, not "was it good".
2. Run one real render per genre card and fix the cards that drift. Do not burn
   credits on tests; use the cheapest model that still obeys tags.
3. Turn the recurring beta complaints into reference edits, one commit each,
   bumping `metadata.version` and `CHANGELOG.md`.
4. Decide the product name before any public announcement.

## Known limits

- Suno ships fast; the UI wins over this repo. Recheck the FAQ before trusting
  a limit.
- The 21k-track catalog evidence is engagement metadata, not a controlled
  study. Keep it labelled as a starting range.
- The parenthesis check is a keyword heuristic (`spoken`, `guitar solo`, `x2`).
  A direction phrased with words outside the list gets through; a backing
  vocal that contains one of them gets a false warning. Read the line aloud.
- The checker's syllable count is heuristic (German compounds, English
  contractions). Treat outliers as prompts to read the line aloud.

## Working commands

```sh
git clone git@github.com:mettbrot0815/songwriting-skill.git
pre-commit install
python scripts/check_song.py --self-test
python scripts/validate_skill.py .
```

Update protocol and review checklist: `AGENTS.md`.
