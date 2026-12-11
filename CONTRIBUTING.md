# Contributing

Taktwerk is a public beta. For a bug, a wrong claim or a genre correction, open
an issue first. For a code or reference change, keep it small and one concern
per commit.

Read `AGENTS.md` for the repository map, the fact / practice / judgement rule,
the layout rules and the full verification list.

## Before a pull request

```sh
pre-commit run --all-files
python scripts/doctor.py
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
python scripts/rhyme_lab.py --self-test
python scripts/flow_check.py --self-test
python scripts/check_rap_examples.py
python scripts/check_rap_examples.py --self-test
python scripts/pronunciation_sheet.py --self-test
python scripts/setup_tools.py --self-test
python scripts/package_beta.py --self-test
python scripts/validate_skill.py . --project
```

Also run the examples:

```sh
python scripts/check_song.py examples/example-de.txt examples/example-en.txt examples/example-de-pop.txt
python scripts/check_song.py --verse-only examples/example-de-rap-16.txt
python scripts/check_rap_examples.py
python scripts/check_jobs.py --strict examples/jobs-example.json
```

## Rules

- No lyrics from existing songs. Short quotations follow `AGENTS.md` and
  `THIRD-PARTY.md`.
- No private paths, tester data or scraped artist catalogues.
- A factual claim needs a row in `references/sources.md` with a confidence label
  and the date checked.
- Keep `SKILL.md` under 500 lines; detail goes into `references/`.
- CI verifies example structure, not native German or artistic quality. See
  `examples/README.md`; do not call a lyric a gold standard without independent
  native rap review.
- Stage by path, not with `git add -A` while the tree holds unrelated work.

By contributing, you agree that text is licensed CC BY 4.0 and code is MIT,
matching `LICENSE`.
