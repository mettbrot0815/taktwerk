# Maintaining this repository

This repo is a standalone Agent Skill. It is **not** part of any single music
project: bands and projects consume it, they do not own it.

## Map

- `SKILL.md` — the entry point an agent loads; keep it short.
- `references/` — loaded on demand; one question per file.
- `scripts/` — the only executable code; stdlib only.
- `examples/` — validated fixtures, not documentation.
- `.github/eval/` — manual trigger and behaviour cases; results in `RESULTS.md`.
- `BETA.md` — tester install, first session and report form.

## Hard rules

- **Generic only.** No project paths, no private data, no lyrics from existing
  songs, no scraped artist catalogues. Real lyrics may be read transiently for
  analysis; keep aggregate findings, never the text. Beta reports are private:
  quote at most one line, never a whole lyric.
- **Suno only, German first.** English is the second language; no third language
  without a native tester. No other engines, no portability claims, no generic
  "AI music" wording.
- **Know which claim you are making.**
  - **Fact** (model, plan, limit, tag behaviour): a source in
    `references/sources.md`, a confidence label and the date checked. Prefer the
    primary source; say when sources disagree.
  - **Practice** (craft that writers use): a reason and, where one exists, a
    practitioner source. Label it as practice.
  - **Judgement** (taste, genre conventions): marked as opinion, never dressed as
    a citation.
  - Never state a negative — "no X exists", "Y never works" — without saying how
    and when you checked.
- **No silent behaviour change.** Four promises: state an edit level (L0–L3);
  show the diff before replacing anything; a check is not a rewrite; never
  silently replace a whole lyric.
- **The checker reports mechanics, not quality.** Warnings are judgement calls;
  the checker does not analyse rhyme, and syllable counts are a spelling
  heuristic. Never present a warning as a rule without a reason, and never let
  the checker certify a rhyme.

## Layout rules

- `SKILL.md` stays under 500 lines and under ~5k tokens. Detail goes into
  `references/` and is loaded on demand.
- References stay one level deep, focused, and named for the question they
  answer.
- Scripts are stdlib-only, Python 3.12+. `check_song.py` and `check_jobs.py`
  carry `--self-test`; `validate_skill.py` is exercised by CI on this repo. A new
  script needs one of the two.
- Examples are complete, original, and validated by the checker. Adding one
  updates CI, `AGENTS.md` and `HANDOVER.md` in the same commit.

## Tooling

- `pre-commit install` once per clone. Hooks: trailing whitespace, EOF, YAML,
  large files, merge markers, line endings, ruff, ruff-format, gitleaks.
- Python lint/format config lives in `pyproject.toml` (py312, 100 cols).
- Secret scanning: `.gitleaks.toml` extends the default rules. Never add an
  allowlist entry to silence a finding; remove the secret and rotate it.
- CI (`.github/workflows/validate.yml`) runs ruff, the skill validator, both
  self-tests and every example file on Windows. Secret scanning stays in
  pre-commit. No skipped steps.

## Update protocol

1. Make the edit.
2. Bump `metadata.version` when the skill changes — `SKILL.md`, `references/`,
   `scripts/`, `examples/`, the description. Semver: breaking = major, new
   reference/genre = minor, wording = patch. A `HANDOVER.md`, eval record or
   changelog-only edit does not need a release; if it matters later, add a line
   under `Unreleased` at the top of `CHANGELOG.md`.
3. Add a line to `CHANGELOG.md` under the new version with today's date.
4. If a claim changed, update `references/sources.md`.
5. If the `description` in `SKILL.md` changed, run the trigger cases in
   `.github/eval/` before pushing.
6. Verify:

   ```sh
   pre-commit run --all-files
   python scripts/check_song.py --self-test
   python scripts/check_jobs.py --self-test
   python scripts/validate_skill.py . --project
   python scripts/check_song.py examples/example-de.txt examples/example-en.txt examples/example-de-pop.txt
   python scripts/check_song.py --verse-only examples/example-de-rap-16.txt
   python scripts/check_jobs.py --strict examples/jobs-example.json
   ```

7. Stage by path and commit in imperative mood, one concern per commit, e.g.
   `Add ska-punk card and tighten the prosody rules`. Never `git add -A` while
   the tree holds unrelated work.
8. Push to `origin main`. The repo is private; beta testers get access by
   invitation, not by a public link.
9. If the skill is installed elsewhere as a **copy** (not a junction), refresh
   that copy. A junction/symlink needs nothing.

## When adding a genre

- Add the card in `references/genres.md` under the right family.
- Give: proof-string, tempo, lead instrument, drums, vocal, production, one
  do/don't, and the exclude set.
- Prefer descriptors that appear in real prompts (see `sources.md` for the
  catalog evidence) over invented adjectives.
- Do not add a genre you cannot describe in six concrete production terms.

## Review checklist before pushing

- [ ] Would this help someone writing in a genre I did not think about?
- [ ] Does it still work if the user speaks no English?
- [ ] Is every new claim labelled fact, practice or judgement?
- [ ] Are all numbers/limits labelled as reported or verified?
- [ ] Does `check_song.py` still exit 0 on all three examples and 1 on the
      self-test failure case?
- [ ] Does `check_jobs.py --self-test` still pass?
- [ ] Is `examples/jobs-example.json` regenerated after an example lyric or
      style change?
- [ ] If the description changed, did every should-load trigger case load and
      every should-not-load case stay out?
- [ ] Is `SKILL.md` still under 500 lines?
- [ ] Was the tree staged by path, not with `git add -A`?
