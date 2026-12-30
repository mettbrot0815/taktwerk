# Skill speed restructure — measurements

All token counts are `cl100k_base` via `tiktoken`; file sizes and timings were
measured on 2026-12-30 before the restructure. Operational metrics only: no
quality, native or better-songs claim follows from them.

## Baseline 2026-12-30

| Item | Baseline |
|---|---|
| `SKILL.md` (whole file) | 4,926 tokens (4,608 body tokens) |
| Default DEEP read pack (`SKILL.md` + `craft.md` + `delivery.md` + `rap.md`) | 18,038 tokens |
| 20 files in `references/` | 104,679 tokens |
| Shipped total (`SKILL.md` + 20 references) | 109,605 tokens |
| Audit fresh DEEP run: 11 references loaded (rap, delivery, craft, anti-slop, german-rap-quality, subagent-review, suno, genres, known-issues, stimmen, scripts) | 52,988 tokens at current sizes (audit estimated ~35–40k at the time) |
| `check_song.py` on `example-de-pop.txt` | ~86 ms |
| `check_song.py --self-test` | ~0.29 s |
| `doctor.py` | ~121 ms |
| `validate_skill.py --project --tokens` | ~0.6 s |
| Merged PRs | 87 in the last 7 days |
| Commits since 2026-12-24 | 123 total: 26 touched shipped skill, 46 docs/CI-only, 51 other |
| Commits on 2026-12-29 | 67 |
| `validate` workflow | ~68–79 s (5 recent runs) |
| PR merge latency | ~1.3–1.8 min (last 10 merged PRs; auto-merge) |
| `checks` job | 33 steps |
| Release history (audit) | 42 tags in 8 days; 7 releases in ~10 hours on 2026-12-28/29 |

Measurement commands:

- Tokens: `python -c "import pathlib,tiktoken; e=tiktoken.get_encoding('cl100k_base'); ..."` (whole-file counts; body count from `validate_skill.py --project --tokens`).
- History: `git log --since=2026-12-24 --oneline`, `git log --date=short`, `gh pr list --state merged`.
- CI: `gh run list --workflow validate.yml`, `gh pr list --state merged --json number,createdAt,mergedAt`.

## After Phase 1 — automated checks

To be recorded in Task 8.

## After Phase 1 — token facts

To be recorded in Task 8.

## Scenario measurements

To be recorded in Task 8.

## Maintainer loop after batching

To be recorded in Task 11.
