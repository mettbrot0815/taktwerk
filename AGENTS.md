# Maintaining this repository

This repo is a standalone Agent Skill. It is **not** part of any single music
project: bands and projects consume it, they do not own it.

## Hard rules

- **Generic only.** No project paths, no private data, no lyrics from existing
  songs, no scraped artist catalogues.
- **Suno only.** The skill targets the Suno v6 family. Do not add other engines,
  portability claims, or generic "AI music" wording.
- **No invented facts.** A claim about a model, a limit or a tag needs a source
  in `references/sources.md` and a confidence label.
- **No silent behaviour change.** Edit levels (L0–L3) and "show the diff" are
  promises; do not break them.

## Layout rules

- `SKILL.md` stays under 500 lines and under ~5k tokens. Detail goes into
  `references/` and is loaded on demand.
- References stay one level deep, focused, and named for the question they
  answer.
- Scripts are stdlib-only, Python 3.12+, and every script has a `--self-test` or
  a fixture check.
- Examples are complete, original, and validated by the checker.

## Tooling

- `pre-commit install` once per clone. Hooks: trailing whitespace, EOF, YAML,
  large files, merge markers, line endings, ruff, ruff-format, gitleaks.
- Python lint/format config lives in `pyproject.toml` (py312, 100 cols).
- Secret scanning: `.gitleaks.toml` extends the default rules. Never add an
  allowlist entry to silence a finding; remove the secret and rotate it.
- CI (`.github/workflows/validate.yml`) runs ruff, the skill validator, the
  checker's self-test and all three examples on Windows. Secret scanning stays in
  pre-commit. No skipped steps.

## Update protocol — run on every change

1. Make the edit.
2. Bump `metadata.version` in `SKILL.md` (semver: breaking = major, new
   reference/genre = minor, wording = patch).
3. Add a line to `CHANGELOG.md` under the new version with today's date.
4. If a claim changed, update `references/sources.md`.
5. If the `description` in `SKILL.md` changed, run the trigger cases in
   `.github/eval/` before pushing.
6. Verify:

   ```sh
   pre-commit run --all-files
   python scripts/check_song.py --self-test
   python scripts/check_jobs.py --self-test
   python scripts/validate_skill.py .
   python scripts/check_song.py examples/example-de.txt examples/example-en.txt examples/example-de-pop.txt
   python scripts/check_jobs.py --strict examples/jobs-example.json
   ```

7. Commit in imperative mood, one concern per commit, e.g.
   `Add ska-punk card and tighten the prosody rules`.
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
- [ ] Are all numbers/limits labelled as reported or verified?
- [ ] Does `check_song.py` still exit 0 on all three examples and 1 on the self-test
      failure case?
- [ ] Does `check_jobs.py --self-test` still pass?
- [ ] Is `examples/jobs-example.json` regenerated after an example lyric or
      style change?
- [ ] If the description changed, did every should-load trigger case load and
      every should-not-load case stay out?
- [ ] Is `SKILL.md` still under 500 lines?
