# Handover

State of the project, decisions, and what to do next. Read this first when
picking the work back up; it is written to survive a fresh session with no
memory of the previous one.

## What this is

A standalone songwriting product, packaged as an Agent Skill: a method, genre
recipes, Suno v6 references and a text validator. Suno only, by design. It is not
a feature of any band, album, game or agency project. Projects consume it; they
do not own it.

- Repo (private): https://github.com/mettbrot0815/songwriting-skill
- Skill entry point: `SKILL.md` (folder name must stay `songwriting-skill`)
- Version: 4.11.0, private beta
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

- `SKILL.md`: two entry paths (new song, your own text), seven-question brief,
  workflow, the bar, edit levels, pointers.
- `references/craft.md`: voice, three gates, structure and bar budget, rhyme
  (German and English terms), prosody and melody-first, performance vs reader
  copy, revision protocol.
- `references/anti-slop.md`: the six tests (referent, cost, substitution,
  explanation, mouth, symmetry), eleven mechanisms with a test and a repair each,
  the repair ladder with a German worked rewrite, what is *not* slop, the Suno
  performance tells, and the source list.
- `references/review.md`: diagnosis order, L0–L3 worked examples in German and
  English, diff format, keep-list, translation and machine-text handling.
- `references/genres.md`: style-prompt formula, descriptor vocabulary, 30 genre
  cards, BPM map, exclude strategy, adaptation procedure.
- `references/suno.md`: v6 models and plans, Simple vs Custom, field limits,
  sliders, directed section headers, bracket/parenthesis rules, Exclude.
- `references/suno-workflows.md`: generate/judge loop, listening order, A/B
  rules and take log, repair without rerolling, Voices/Studio, troubleshooting,
  render packages and their validator, plans and rights.
- `references/sources.md`: evidence register, official vs reported vs data.
- `scripts/check_song.py`: stdlib validator with `--self-test` (limits,
  structure, chorus consistency, line length, metrically flat verses, number
  density, filler/slop, Style negations, repeat shorthand, long cues, duplicate
  verse numbers, sung parentheses, rhyme scheme, German language and register).
  German `[Strophe]`/`[Refrain]`/`[Brücke]` count as verse/chorus/bridge structure
  and keep the translation warning.
- `scripts/check_jobs.py`: stdlib `jobs.json` validator with `--self-test`
  (array shape, required and unknown keys, unique `id`/`order`, model set,
  settings ranges, relative source paths, missing or stale sources; every lyric
  runs through `check_song.py`).
- `scripts/validate_skill.py`: checks the folder against the Agent Skills spec,
  plus version and genre-count consistency across the docs.
- `examples/`: one German street-punk, one English indie-folk song, and a
  validated `jobs-example.json` package. All pass.
- `.github/eval/`: manual trigger and behaviour cases (8 should load, 7 should
  not, 12 behaviour checks) with a recording table. Full run on 4.9.4 in
  `RESULTS.md`: T1–T8 and B1–B12 load and pass, N1–N7 stay out. T6 (unrequested
  rewrite) and T7 (missing `--strict`) were fixed in this version and rerun.
- Tooling: `pyproject.toml` (ruff, py312, 100 cols), pre-commit (ruff,
  ruff-format, gitleaks, whitespace, YAML, line endings), `.gitattributes`,
  `.editorconfig`, Windows CI (ruff, skill validator, both self-tests, song and
  package examples), Dependabot (majors off). Secret scanning runs in
  pre-commit, not CI.
- Installed locally as a junction:
  `~/.config/opencode/skills/songwriting-skill` → this folder. Edits are live
  without reinstalling.

## Verified before handover

```sh
pre-commit run --all-files
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
python scripts/validate_skill.py .
python scripts/check_song.py examples/example-de.txt examples/example-en.txt
python scripts/check_jobs.py --strict examples/jobs-example.json
```

All pass. CI on `main` runs the same set on Windows. Secret scanning runs in
pre-commit, not CI.

## Decisions

- **Skill name `songwriting-skill`** so the folder, frontmatter and repo agree.
  It describes the format, not the product; a product rename is still open.
- **Suno only.** The v6 family is the target; there is no portability layer and
  no second engine. Other tools change; a v6 field guide stays useful.
- **German and English only, German first.** Other languages are out of scope
  until someone actually tests them; do not promise "any language". German
  terminology leads where it exists (`Tonbeugung`, `reiner Reim`, `Binnenreim`,
  `Takte`); English stays the working language for Suno's Style vocabulary.
- **No content restrictions.** The skill writes the brief as asked; it does not
  sanitise or refuse topics. Suno's moderation is the only gate.
- **Validator is a linter, not a judge.** Warnings are judgement calls; only
  hard limits and missing structure sections are errors.
- **Anti-slop is a method, not a word list.** Banned words are examples in
  `anti-slop.md`, never the rule: the rule is a referent, a cost, and no line
  explaining the image before it. The checker enforces only what can be counted —
  metrically flat verses — and points to the method instead of pretending to
  judge meaning.
- **Package validation shares the lyric checker.** `jobs.json` is not a second
  text format; every job lyric runs through the same `check_song.py` rules.
  Unknown keys are errors so a typo cannot silently drop a field.
- **No API calls from the skill.** It produces text; the caller sends it.
- **Private repo, beta by invitation.** No public link.

## Open questions

1. **Product name.** `songwriting-skill` is descriptive but not a product name.
   If it is renamed, the frontmatter `name`, the install folder and the repo
   must move together, and the band project's pointer must be updated.
2. **Depth vs maintenance.** More genre cards help writers; each card is also a
   maintenance and accuracy liability. Add only genres that can be described in
   six concrete production terms.
3. **Evaluation.** The validator checks text mechanics, not whether a take
   sounds good. A small blind-test protocol (same lyric, two style prompts,
   score hook/clarity/pronunciation) is the next real quality gain.
4. **Language expansion.** Spanish, French or Portuguese would widen the market,
   but each needs its own prosody, slop list and pronunciation notes. Only add
   one after a native speaker tests it.

## Next moves

1. **Ideation path (4.12.0).** The one situation the method cannot answer:
   "ich hab keine Idee". Add it as a case inside the new-song path, not a third
   entry path — two ways in stays the mental model. Three cheap moves only
   (`craft.md`): five objects within reach and the story in one of them; start
   the song 30 seconds before the obvious event; one sentence someone actually
   said, then who answers it. Then the normal brief. No list of ten prompts, no
   journaling exercise, no "write about your feelings". Eval: a should-load case
   for `Ich hab keine Idee`, checking it asks at most one question and offers
   three concrete starts. Do not ship it without that case run.
2. **German AI-hit check, no hunting.** Only when a tester or the user names a
   German-language AI track that actually landed: record genre, dialect or
   register, hook shape, what the vocal does, how it was distributed, and whether
   the AI claim is documented. One paragraph in `.github/research-de-ai-hits.md`
   or nothing. No session, no chart trawling — the population is novelty and
   unverified provenance, and popularity is not craft evidence.
3. Recruit 3–5 beta testers with different agents (OpenCode, Claude Code,
   Codex, Gemini). Ask for the issue-template fields, not "was it good". Their
   reports cover clients we do not install here.
4. Run one real render per genre card and fix the cards that drift. Do not burn
   credits on tests; use v6-mini, which still reports tags.
5. Turn the recurring beta complaints into reference edits, one commit each,
   bumping `metadata.version` and `CHANGELOG.md`.
6. Decide the product name before any public announcement.

## Known limits

- Suno ships fast; the UI wins over this repo. The help centre was checked on
  2026-12-09; recheck plans, gates and limits before trusting them.
- The 21k-track catalog evidence is engagement metadata, not a controlled
  study. Keep it labelled as a starting range.
- The parenthesis check is a keyword heuristic (`spoken`, `guitar solo`, `x2`).
  A direction phrased with words outside the list gets through; a backing
  vocal that contains one of them gets a false warning. Read the line aloud.
- The `jobs.json` validator checks package consistency and lyric mechanics. It
  cannot verify that a source file's claims are true or that a style prompt will
  render as written.
- The checker's syllable count is heuristic (German compounds, English
  contractions). Treat outliers as prompts to read the line aloud.
- Slider starting points and genre reliability are reported practice, not a
  controlled test. Do not present them as Suno guarantees.
- Trigger evals are manual and model-dependent. We verify on the host installed
  here; other clients are beta testers' reports, not a release gate. Record the
  agent and model with every result. A naked `format only` on a six-line draft
  is skipped as a micro-task; the phrase `format this lyric for Suno` loads
  reliably.

## Working commands

```sh
git clone git@github.com:mettbrot0815/songwriting-skill.git
pre-commit install
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
python scripts/check_jobs.py --strict examples/jobs-example.json
python scripts/validate_skill.py .
```

Update protocol and review checklist: `AGENTS.md`.
