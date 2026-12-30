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

The full `validate.yml` checks-job list was run locally on the final tree:
pre-commit, skill validator (`--project --tokens`), doctor, check_song,
check_jobs, check_update, ranking_form, rhyme_lab, flow_check,
pronunciation_sheet, setup_tools, strict jobs example, examples,
annotated rap examples, package, release notes/prep/evidence, brief-compliance
30 cases, anti-slop guard, eval/ranking/human self-tests, session/native page
checks, research-pack docs check and take-check alignment self-test.
Result: all passed; pre-commit `--all-files` is clean after a line-ending/EOF
normalization commit (fixture EOF + sources line endings).

## After Phase 1 — token facts

| File | cl100k_base tokens | Budget |
|---|---|---|
| `SKILL.md` (whole file) | 2,995 | 3,000 |
| `core-craft.md` | 2,799 | 2,800 |
| `rap.md` | 1,500 | 1,500 |
| `song.md` | 1,160 | 1,200 |
| `review.md` | 2,998 | 3,000 |
| `suno.md` | 6,477 | 6,500 |
| `anti-slop.md` | 2,490 | 2,500 |
| `genres.md` | 3,993 | 4,000 |
| `lookups.md` | 11,964 | 12,000 |
| `limits.md` | 1,796 | 1,800 |
| `sources.md` | 16,316 | 16,500 |

Default rap pack = SKILL + `core-craft.md` + `rap.md` = **7,294** (limit 7,500).
Default song pack = SKILL + `core-craft.md` + `song.md` = **6,954** (limit 7,500).
Shipped total = SKILL + 10 references = **54,488** (ceiling 54,800; from 109,605).
Final review removed three stale in-text file names from `lookups.md` and refreshed
the manifest; counts above are the final tree.
The project validator enforces all of these in `--project --tokens` mode.

## Scenario measurements

Not run in this session: the provider returned HTTP 429 rate limits for the
fresh-context helper calls (two audit helpers and the attempted benchmark
contexts), so no fresh-context turns/tool-call/wall-clock figures exist yet.
Do not infer them from the deterministic token facts above. The pre-change
baseline remains the audit's fresh DEEP run; re-run the fixed scenarios
(a)–(e) in fresh contexts when quota is available and append results here.

Reader regression on Hektor v5 + one broken sample: not run (same provider
rate-limit condition); recorded as a gap, not as a pass.

## Maintainer loop after batching

Baseline (2026-12-30): 87 PRs merged in 7 days; 123 commits since 2026-12-24;
67 commits on 2026-12-29; 42 tags in 8 days; validate workflow ~68-79 s. Rules
landed 2026-12-30 (maintainer-only, no shipped change): one PR per coherent
change/work session, docs/CHANGELOG/HANDOVER/evidence bundled; batched release
tags (target <= 1/week, hotfixes exempt); version bumps still land per shipped
change; `scripts/check_all.py` plus its CI self-test; HANDOVER updated once per
batch. Required checks/ruleset unchanged; optional docs-only `optional-tools`
skip not enabled.

7-day follow-up commands (record observations to date only; do not claim targets
until the window has elapsed): `gh pr list --repo mettbrot0815/taktwerk --state
merged -L 200 --json mergedAt`, `git log --since=<date> --oneline`,
`gh release list --repo mettbrot0815/taktwerk -L 20`,
`gh run list --repo mettbrot0815/taktwerk --workflow validate.yml -L 10`.
Status on 2026-12-30: 7-day target window not yet elapsed; baseline recorded,
targets pending measurement.
