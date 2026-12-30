# Contributing

Taktwerk is an unfinished public project. For a bug, a wrong claim or a genre correction, open
an issue first. For a code or reference change, one PR per coherent change or work
session; commits stay one concern each. Bundle docs, CHANGELOG/HANDOVER and
evidence updates in the same PR - no record-only PRs. Releases are batched:
version bumps land per shipped change, tags/releases at batch boundaries
(target at most one per week; hotfixes exempt).

Read `AGENTS.md` for the repository map, the fact / practice / judgement rule,
the layout rules and the full verification list.

## Before a pull request

Run `python scripts/check_all.py` (the checks-job commands plus pre-commit) or the canonical verification list in `RELEASE.md` section 3 (Required
automated checks), starting with `pre-commit run --all-files`. That list is
the single source - do not copy it here, where it would drift.

## Rules

- No lyrics from existing songs. Short quotations follow `AGENTS.md` and
  `THIRD-PARTY.md`.
- No private paths, tester data, scraped artist catalogues, third-party names,
  handles, email addresses or private repository names without recorded consent.
- A factual claim needs a row in `references/sources.md` with a confidence label
  and the date checked.
- Keep `SKILL.md` under 500 lines and under 5,000 cl100k_base body tokens
  (CI runs `validate_skill.py . --project --tokens`); detail goes into
  `references/`.
-- Core scripts are stdlib-only and run on Windows (official) and Linux (best
  effort / experimental); macOS is not supported. Optional tool installs
  require explicit user consent.
- CI verifies example structure, not native German or artistic quality. See
  `examples/README.md`; do not call a lyric a gold standard without independent
  native rap review.
- Stage by path, not with `git add -A` while the tree holds unrelated work.

By contributing, you agree that text is licensed CC BY 4.0 and code is MIT,
matching `LICENSE`.
