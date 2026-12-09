# Changelog

All notable changes to this skill. Version follows semver.

## 2.0.0 — 2026-12-09

First private beta.

- Rewritten as a standalone, genre-agnostic Agent Skill. It was previously
  bound to a single project and is now a separate product.
- Removed the last project branding from frontmatter, license attribution and
  docs; added `HANDOVER.md`.
- `SKILL.md`: seven-question brief, workflow, the bar, edit levels L0–L3,
  pointer-based progressive disclosure.
- `references/craft.md`: voice, three gates, structure arc, rhyme, prosody,
  anti-slop in German and English, revision protocol, diagnostics.
- `references/genres.md`: style-prompt formula, descriptor vocabulary, 25 genre
  cards, BPM map, exclude sets, genre adaptation procedure.
- `references/suno.md`: v6 model landscape, field limits, directed section
  headers, bracket/parenthesis rules, `[End]`, exclude strategy, iteration loop,
  render packages and runbook.
- `references/sources.md`: evidence register with confidence labels.
- `scripts/check_song.py`: stdlib validator — limits, structure, chorus
  consistency, line length, number density, filler/slop, rhyme scheme;
  `--self-test`.
- `scripts/validate_skill.py`: validates the skill folder against the Agent
  Skills spec.
- `examples/`: one German street-punk song, one English indie-folk song.
- CI and a beta feedback issue template.
- Repo hygiene: ruff (config in `pyproject.toml`), pre-commit (ruff, gitleaks,
  whitespace, YAML, line endings), `.gitattributes`, `.editorconfig`,
  full-history secret scan in CI, Dependabot for actions.
