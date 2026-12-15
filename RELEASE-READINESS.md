# Release readiness report

> **Historical - superseded.** This report covers the 5.11.9 candidate only.
> It is not a current readiness claim and not a release gate. The tagged
> release line is 5.23.2 (see `CHANGELOG.md`); later candidates are tracked
> in `RELEASE.md` (checklist) and `QUALITY-TODO.md` (evidence), not here.
> Kept for the 5.11.9 record; do not act on its conclusions.

Dated evidence for the current release candidate. `RELEASE.md` is the reusable
checklist; this file is the filled-in result for one candidate. Update it in
place when a candidate changes, and keep the date.

- **Report date:** 2026-12-11
- **Version:** 5.11.9 (public beta)
- **Code baseline:** `076ba9f` (PR #7) — the last commit that changed skill
  behaviour
- **Docs head at time of writing:** `main` after the release-checklist PR
- **Beta label:** kept

## 1. Repository state

| Check | Result |
|---|---|
| Working tree clean before work | yes |
| Local `main` fast-forwarded to `origin/main` | yes |
| Open PRs before work | none |
| Merged PRs inspected | #7, #8, #9 |
| Stale branches removed after confirming no unique work | `docs/quick-deep-contract`, `release/5.11.9-readiness`, `docs/fix-release-baseline-reference` |
| Version consistent in `SKILL.md`, `pyproject.toml`, `CHANGELOG.md` | yes, 5.11.9 |
| `pre-commit run --all-files` on `main` before work | **failed** (two files); fixed in PR #10 |
| `pre-commit run --all-files` after the fix | all hooks pass |

The pre-commit failure was invisible because CI does not run the hooks. It was
two whitespace-level defects, not a content problem, but it meant the documented
verification command did not pass on the release line.

## 2. Automated checks

Run locally on Windows, Python 3.12.10, 2026-12-11.

| Command | Result |
|---|---|
| `pre-commit run --all-files` | pass (all hooks) |
| `python scripts/doctor.py` | 5.11.9, core files OK, optional packages present |
| `check_song.py --self-test` | ok |
| `check_jobs.py --self-test` | ok |
| `rhyme_lab.py --self-test` | ok |
| `flow_check.py --self-test` | ok |
| `check_rap_examples.py --self-test` | ok |
| `check_rap_examples.py` | 4 annotated 8-bar examples valid, 0 warnings |
| `pronunciation_sheet.py --self-test` | ok |
| `setup_tools.py --self-test` | ok |
| `package_beta.py --self-test` | ok |
| `validate_skill.py . --project` | valid, 358 lines |
| `check_song.py` on the three full packages | all clean |
| `check_song.py --verse-only` on the 16er | clean |
| `check_jobs.py --strict` on the example package | clean |
| `tools/audio/take_check.py --self-test` | ok |

CI on `main` at `ef59669`: `checks (windows-latest)`,
`checks (ubuntu-latest)`, `checks (macos-latest)` and `optional-tools` all
completed `success`. Job-level status was read, not only the badge.

## 3. Package and installation

- `python scripts/package_beta.py` produced `dist/taktwerk-beta-5.11.9.zip`,
  42 entries.
- Archive inspection: no `.git`, no `__pycache__`, no `tools/.venv`, no
  `tools/espeak`, no `study/`, no `out/`, no `dist/`.
- Clean-install test: the archive was extracted into an empty directory and
  `validate_skill.py`, all eight core self-tests, the three full example
  packages, the 16-bar example and `check_jobs.py --strict` were run **from
  inside the extracted folder**. All passed. `package_beta.py` is intentionally
  not packaged; it is a maintainer tool.
- Documented install path tested with
  `npx skills add mettbrot0815/taktwerk --agent opencode --global`: the CLI
  cloned the repo, found exactly one skill, and installed `taktwerk`. It targets
  `~/.agents/skills/taktwerk`, which OpenCode V2 reads as a *global compatibility*
  source. The native OpenCode path `~/.config/opencode/skills/taktwerk` has
  higher precedence, so a developer copy there wins over the CLI copy. Both
  paths are documented; no manual step is missing.
- The skills CLI security scan (Snyk) reports **MEDIUM, one issue, W012**:
  "unverifiable external dependency — runtime URL that controls agent". The
  finding is that the *documentation* says to install the skill from its own
  GitHub repository. There is no network call, no postinstall script and no
  external runtime dependency in the package. It is a self-referential
  install-path finding, not a code defect. It is recorded here because it is
  visible to anyone browsing skills.sh.

## 4. Evaluation status

The matched W01/W02 pilot ran on 2026-12-11: twelve samples (three per arm per
case), one pinned model (`opencode/deepseek-v4.1-flash-free`), two blind model
reads per sample, plus one non-blind IPA check of the disputed rhyme spans.
Samples, prompts, key, both judge sheets and the cross-check are committed under
`.github/eval/pilot/samples/2026-12-11/`; the per-dimension counts are in
`RESULTS.md`.

Result, stated plainly: **the pilot does not show a quality advantage for the
skill.** On W01 the skill arm had fewer naturalness and prosody concerns and a
cleaner ending; on W02 the arms tied on naturalness, and the rhyme dimension
separated only in the judges' reading. Only arm A was crosschecked against IPA,
so neither arm is verified more accurate on rhyme, and W02 measured `SKILL.md`
alone because the rap runs opened no reference file. Across both cases there is
no consistent win, and the one consistent pattern is a skill-arm tendency to
over-claim rhyme spans — the behaviour the skill's own reference warns about.

That is a useful result, not a failed run. It kills the superiority claim and it
names the next experiment. It does not replace native review: both judges are
language models, and a page read is not a performance test.

No craft edit was made on the 2026-12-11 evidence. Version 5.12.0 ships the
rhyme rules as guidance, not as a measured improvement; the repeat experiment
that would test them is still open.

## 5. Native review

`.github/eval/NATIVE-REVIEW.md` is the prepared packet: reviewer roles,
materials, procedure, per-example questions, recording form and reporting rules.
No reviewer has been recruited and no verdict is recorded. Every passage in
`.github/eval/fixtures/` therefore stays an **editorial candidate**, and none is
shipped as teaching material.

## 6. Performance / Suno

The account available to this project is Suno **Free**, `v6-mini` only, 100
credits, **0 download credits**. Streaming-only access means a take can be
generated and analysed but not downloaded, and no human listened to a new take
as part of this report. The historical take notes in `HANDOVER.md` remain the
only render evidence, and they are anecdotal.

Text quality and rendered quality stay separate. No audio claim is made here.

## 7. Known limitations

- No independent native German review of any teaching example.
- No completed blind Taktwerk-vs-baseline comparison with human reviewers.
- No performance-verified flow, pocket or breath claim.
- The checker reports mechanics only; syllable counts are a heuristic and it
  does not analyse rhyme.
- Genre cards and slider starting points are reported practice, not measured
  results.
- Free-plan renders are a sketch; paid-plan behaviour is untested here.

## 8. Decision

**Continue the public beta at 5.11.9.** No new tag is created by this report.

Rationale: the automated and packaging evidence is complete and reproducible,
but the two evidence classes the beta promise actually rests on — native German
review and a blinded comparison against a plain prompt — are still open. The
one blinded comparison that now exists came back even, with the neutrality
baseline ahead on rhyme accuracy, so a release that removed the beta label or
claimed better lyrics would be worse than overstatement: it would be false. A
patch release would add a version number without adding evidence.

## 9. What would change the decision

1. Three independent native reviewers return verdicts on the eight passages in
   `.github/eval/NATIVE-REVIEW.md`, and the passages are corrected where they
   fail.
2. The W01/W02 pilot is repeated after the rhyme-claim rule change, with the
   over-claim rate measured against the committed baseline and no regression in
   naturalness. Human listeners are still needed for the claim itself; the repeat
   only shows whether the behaviour changed.
3. At least one matched render pair is generated and listened to by a human, with
   written observations on pronunciation, omissions and bar adherence.

Any one of these closes a gap. None is closed by a green CI run.
