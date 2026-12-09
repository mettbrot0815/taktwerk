# Handover

State of the project, decisions, and what to do next. Read this first when
picking the work back up; it is written to survive a fresh session with no
memory of the previous one.

## What this is

A standalone songwriting product, packaged as an Agent Skill: a method, genre
recipes, Suno v6 references and a text validator. Suno only, by design. It is not
a feature of any band, album, game or agency project. Projects consume it; they
do not own it.

- Repo (private): https://github.com/mettbrot0815/taktwerk
- Skill entry point: `SKILL.md` (folder name must stay `taktwerk`)
- Version: 5.7.2, private beta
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
- `references/craft.md`: voice (with the three no-idea moves), three gates,
  structure and bar budget, rhyme (German and English terms), prosody and
  melody-first, phonetics (held notes, vowels, `-en`), German varieties, registers,
  performance vs reader copy, revision protocol.
- `references/anti-slop.md`: the six tests (referent, cost, substitution,
  explanation, mouth, symmetry), eleven mechanisms with a test and a repair each,
  the repair ladder with a German worked rewrite, what is *not* slop, the Suno
  performance tells, and the source list.
- `references/rap.md`: the bar and syllables per style, the rhyme ladder with
  `Doppelreim`/`Dreifachreim` and the near-rhyme verdicts, Binnenreim density,
  flow and stress, the 16, the German rap costumes, regional markers and three
  calibration tracks. Claims are labelled established / convention / judgement.
- `references/review.md`: diagnosis order, L0–L3 worked examples in German and
  English, diff format, keep-list, translation and machine-text handling.
- `references/genres.md`: style-prompt formula, descriptor vocabulary, 36 genre
  cards (including Deutschpop, Deutschrock, Partyschlager, Karneval, Hamburger
  Schule and Mittelalter-Rock), BPM map, exclude strategy, adaptation procedure.
- `references/suno.md`: v6 models and plans, Simple vs Custom, field limits,
  sliders, directed section headers, bracket/parenthesis rules, Exclude.
- `references/suno-workflows.md`: generate/judge loop, listening order, A/B
  rules and take log, repair without rerolling, Voices/Studio, troubleshooting,
  render packages and their validator, plans and rights.
- `references/sources.md`: evidence register, official vs reported vs data.
- `BETA.md`: install check, a 15-minute first session, the paste-back report and
  a forwardable invitation, so recruitment does not depend on a setup call.
- `scripts/check_song.py`: stdlib lyric linter with `--self-test` (limits,
  structure, chorus consistency, line length, approximate syllable counts,
  metrically flat verses, number density, filler/slop, Style negations, repeat
  shorthand, long cues, duplicate verse numbers, sung parentheses, German
  language and register). It does not analyse rhyme. `--lyrics-only` and
  `--verse-only` relax the structural requirements. German
  `[Strophe]`/`[Refrain]`/`[Brücke]` count as verse/chorus/bridge structure and
  keep the translation warning.
- `scripts/check_jobs.py`: stdlib `jobs.json` validator with `--self-test`
  (array shape, required and unknown keys, unique `id`/`order`, model set,
  settings ranges, relative source paths, missing or stale sources; every lyric
  runs through `check_song.py`).
- `scripts/validate_skill.py`: checks the folder against the Agent Skills spec,
  plus version and genre-count consistency across the docs.
- `examples/`: a German street-punk song, a German Deutschpop song, a 16-bar
  German rap verse (checked with `--verse-only`), an English indie-folk song, and
  a validated `jobs-example.json` package. All pass.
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
  `~/.config/opencode/skills/taktwerk` → this folder. Edits are live
  without reinstalling.

## Verified before handover

```sh
pre-commit run --all-files
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
python scripts/validate_skill.py .
python scripts/check_song.py examples/example-de.txt examples/example-en.txt examples/example-de-pop.txt
python scripts/check_jobs.py --strict examples/jobs-example.json
```

All pass. CI on `main` runs the same set on Windows. Secret scanning runs in
pre-commit, not CI.

## Decisions

- **Name `Taktwerk`** (id `taktwerk`, 2026-12-09). `Takt` is the bar you count and
  the tact you review with; `Werk` is the work. It replaces the descriptive
  `songwriting-skill`, which read like a file name. Folder, frontmatter, repo and
  junction move together; old GitHub URLs redirect.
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
- **Ideation is a case, not a third entry path.** "Ich hab keine Idee" runs one
  of three moves inside the new-song route. Two ways in stays the mental model;
  a menu of ten titles is the interrogation in disguise.
- **Package validation shares the lyric checker.** `jobs.json` is not a second
  text format; every job lyric runs through the same `check_song.py` rules.
  Unknown keys are errors so a typo cannot silently drop a field.
- **No API calls from the skill.** It produces text; the caller sends it.
- **German rap is the lead wedge.** The skill stays broad, but the beta promise
  leads with rap and rhyme technique: highest request volume, and rhyme is the
  one craft marker a listener can judge without hearing the track. `rap.md`
  labels every claim established / convention / judgement so scene advice does
  not turn into fake fact.
- **No lyric-corpus pipeline.** The German corpus (Songkorpus, 15k+,
  copyright-protected) and the hit-lyric studies exist; both describe the
  average, which is what anti-slop resists. Cite them, do not calibrate to them.
  A scraper would add copyright risk and optimise for the mean. Revisit only if a
  German-specific question cannot be answered from the literature.
- **Private repo, beta by invitation.** No public link.

## Open questions

1. **Depth vs maintenance.** More genre cards help writers; each card is also a
   maintenance and accuracy liability. Add only genres that can be described in
   six concrete production terms.
2. **Evaluation.** The validator checks text mechanics, not whether a take
   sounds good. A small blind-test protocol (same lyric, two style prompts,
   score hook/clarity/pronunciation) is the next real quality gain.
3. **Language expansion.** Spanish, French or Portuguese would widen the market,
   but each needs its own prosody, slop list and pronunciation notes. Only add
   one after a native speaker tests it.

## Next moves

1. Recruit 3–5 beta testers with different agents (OpenCode, Claude Code,
   Codex, Gemini). Send `BETA.md`, ask for the filled report, not "was it good".
   Their reports cover clients we do not install here.
2. Run the 16-bar Suno baseline in "Pending Suno tests" when credits exist.
   Do not turn the thirteen questions into claims before then.
3. Run one real render per genre card and fix the cards that drift. Do not burn
   credits on tests; use v6-mini, which still reports tags.
4. Turn the recurring beta complaints into reference edits, one commit each,
   bumping `metadata.version` and `CHANGELOG.md`.
5. German AI-hit check, no hunting: one documented case (Butterbro, Udio, #48,
   August 2024). Record the next named case the same way; no chart trawling.

## Suno evidence

First baseline, 2026-12-09, Free plan, `v6-mini`, 90 BPM, the 16-line German rap
verse in `examples/example-de-rap-16.txt`, two takes from one generation
(10 credits). Judged by Suno's own listening agent, not a native ear.

| Take | Duration | Lines | Rushing | German | BPM | Ad-libs |
|---|---|---|---|---|---|---|
| A | 53.6 s | 16 delivered but lines 5–8 missing | 9, 10, 12 | native | 92.4 | no |
| B | 65.6 s | all 16 | none | native | 91.9 | yes |

**Verdict: bar adherence is take-dependent.** One take held all 16, the other
dropped four and rushed three. Judge two takes and never promise 16/16.

Keeper links (stream only; the Free plan has 0 download credits):
`https://suno.com/song/d6e1d063-621f-4540-90ea-19cb9ca51562` (rap B) and
`https://suno.com/song/09382aeb-48bc-480c-b273-f94daf3e1108` (Deutschpop A).
30 credits left after both generations.

**Deutschpop cross-check,** same day, 112 BPM, full song, two takes (143 s /
139 s). Take A, by the listening agent: hook 5/5, verse scene 5/5, chorus lift
5/5, native German, structure followed, final chorus lands around 2:00. Take B
not listened to.

**Free-plan finding:** the MCP rejects `negative_style` with
`feature_not_on_plan` on the Free plan. Retry without it; the style prompt has
to carry the exclusions.

**Still pending:** compound rushing under stress; `ch`, `r` and final devoicing;
parenthetical ad-libs; `[Verse]` vs `[Strophe]`; dialect tags; three verses at
90 BPM; era names in Style; `[End]` and `[Final Chorus]`; 8-bar hook repetition;
the length at which German rushes; v6-wild vs v6; numbers and years.

**Pronunciation sheet:** stress inside compounds, short/long vowels, ich- vs
ach-Laut, German `r`, final devoicing, endings not swallowed, ad-libs not
covering the lead. Score intelligibility, phonetics and prosody separately; do
not reduce them to "sounds native".

**Rule:** same lyrics and beat conditions for any model comparison. Different
conditions produce an anecdote, not a result.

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
git clone git@github.com:mettbrot0815/taktwerk.git
pre-commit install
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
python scripts/check_jobs.py --strict examples/jobs-example.json
python scripts/validate_skill.py .
```

Update protocol and review checklist: `AGENTS.md`.
