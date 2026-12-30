# Release checklist

A reusable checklist for any release. `HANDOVER.md` holds the live one-page
status of the current release candidate; this file holds the steps that stay
the same.
Nothing here replaces evidence: a green checkbox is a completed step, not proof
of lyric quality.

Version policy, in one line: a bump in `metadata.version` and `pyproject.toml` is
required when `SKILL.md`, `references/`, `scripts/`, `examples/` or the skill
description change. Documentation outside the skill (`README.md`, `HANDOVER.md`,
`.github/`, `archive/`) needs a line under `## Unreleased` in
`CHANGELOG.md`, not a version bump. **Do not hold an old version on `main` over
skill-content changes:** `check_update.py` compares versions (and SKILL.md
content and `metadata.manifest_sha256` at equal versions), so a stale version
would tell a copy without the fixes that it is current. Doc-only commits may
sit after a tag under the same version because the skill pack is unchanged;
the next skill-content change bumps the version and ships in the next tag.

## 1. Evidence classes

Record each class separately. A pass in one never substitutes for another.

| Class | What it is | Who can sign it off |
|---|---|---|
| Automated | CI matrix, self-tests, validator, package self-test | The repository |
| Mechanical | `check_song.py` / `check_jobs.py` findings | The repository |
| Editorial | Maintainer read of idiom, rhyme and structure | A maintainer |
| Native | A named native German speaker reading the text aloud | A named human |
| Performance | A recorded read or Suno render at the stated tempo | A named human |

The project stays unfinished until Native and Performance evidence exist for the
examples a release claims. "Editorial candidate" is the honest label before
that.

## 2. Before opening the release PR

- [ ] `git fetch origin --prune`; confirm the working tree holds only intended
      changes and no uncommitted user work.
- [ ] `CHANGELOG.md` has the new `## X.Y.Z - YYYY-MM-DD` section first, then
      `python scripts/release_prep.py --version X.Y.Z` updates all active
      version pins (`SKILL.md`, `pyproject.toml`, README/PACKAGE-README/
      TESTING install and release pointers, `HANDOVER.md`) and recomputes
      `metadata.manifest_sha256` in one pass; a failed post-check rolls the
      files back. `python scripts/release_prep.py --check` verifies all pins
      and the manifest; for a doc-only change without a bump use
      `check_update.py --manifest` when a shipped file changed.
- [ ] `CHANGELOG.md` describes what shipped, not what was attempted.
- [ ] No new claim in a reference lacks a row in `references/sources.md`, or a
      fact/practice/judgement label.
- [ ] `SKILL.md` is under 500 lines.
- [ ] Genre count still matches the number stated in the validator and docs.

## 3. Required automated checks

Run all of them; a partial run is reported as partial. Shortcut: `python scripts/check_all.py` runs the checks-job commands plus pre-commit and reports the first failing command. This list stays the single source of truth.

```sh
pre-commit run --all-files
python skills/taktwerk/scripts/doctor.py --self-test
python skills/taktwerk/scripts/doctor.py
python skills/taktwerk/scripts/validate_skill.py skills/taktwerk --project --tokens
python skills/taktwerk/scripts/validate_skill.py --self-test
python skills/taktwerk/scripts/check_song.py --self-test
python skills/taktwerk/scripts/check_jobs.py --self-test
python skills/taktwerk/scripts/check_update.py --self-test
python scripts/ranking_form.py --self-test
python skills/taktwerk/scripts/rhyme_lab.py --self-test
python skills/taktwerk/scripts/flow_check.py --self-test
python scripts/check_rap_examples.py --self-test
python scripts/check_rap_examples.py
python skills/taktwerk/scripts/pronunciation_sheet.py --self-test
python skills/taktwerk/scripts/setup_tools.py --self-test
python scripts/package.py --self-test
python scripts/release_notes.py --self-test
python scripts/release_prep.py --self-test
python scripts/release_prep.py --check
python scripts/release_evidence.py --self-test
python .github/eval/brief-compliance/check_samples.py --self-test
python .github/eval/brief-compliance/check_samples.py
python .github/eval/anti-slop-guard/check_anti_slop_guard.py --self-test
python .github/eval/anti-slop-guard/check_anti_slop_guard.py
python skills/taktwerk/scripts/check_song.py examples/example-de.txt examples/example-en.txt examples/example-de-pop.txt
python skills/taktwerk/scripts/check_song.py --verse-only examples/example-de-rap-16.txt
python skills/taktwerk/scripts/check_jobs.py --strict examples/jobs-example.json
python .github/eval/ranking/make_pack.py --self-test
python .github/eval/ranking/make_pairs_pack.py --self-test
python .github/eval/ranking/score_rankings.py --self-test
python .github/eval/human/rhyme-gold/check_rhyme_set.py --self-test
python .github/eval/human/rhyme-gold/score_rhyme_gold.py --self-test
python .github/eval/human/rhyme-gold/score_rhyme_tool.py --self-test
python .github/eval/human/make_session_page.py --self-test
python .github/eval/human/make_session_page.py --check
node .github/eval/human/smoke_session_page.mjs
python .github/eval/human/make_native_review.py --self-test
python .github/eval/human/make_native_review.py --check
python archive/suno-v6-1-research/scripts/check_docs.py
# Optional tools job (Windows; install from skills/taktwerk/tools/locks/*.lock):
python skills/taktwerk/scripts/rhyme_lab.py --g2p phonemizer examples/example-de.txt
python -c "import av, faster_whisper; print(av.__version__, faster_whisper.__version__)"
python skills/taktwerk/tools/audio/take_check.py --self-test
python skills/taktwerk/tools/audio/take_check.py --self-test-align
```

This is the canonical list. `AGENTS.md`, `CONTRIBUTING.md`, and `HANDOVER.md`
link here instead of repeating it. `validate_skill.py --tokens` is the only line
that needs `tiktoken`; CI installs the pins in `.github/ci-requirements.txt`
(`ruff==0.17.8`, `tiktoken==0.14.0`) in the Windows `checks` job with a pip
cache keyed on that file. A bare machine without it reports the format check
passed and token check unavailable (exit 2), never a pass.

`pre-commit` runs `gitleaks`; a secret finding is removed and rotated, never
allowlisted. CI also runs a dedicated secret-scan job.

## 4. Package

- [ ] `python scripts/package.py` produces `dist/taktwerk-<version>.zip` from `skills/taktwerk/`.
- [ ] Inspect the archive: no `.git`, no `__pycache__`, no `tools/.venv`, no
      `study/`, no `out/`, no `dist/`.
- [ ] Extract into an empty directory and re-run
      `python skills/taktwerk/scripts/validate_skill.py skills/taktwerk --project`
      from the checkout plus the shipped core self-tests from *inside* the
      extracted folder. This is the clean-install test; it
      catches a file that is imported but not packaged. The example lyrics
      are not in the zip (since 5.23.0) - run those from the repo checkout
      using section 3.
- [ ] Confirm `INSTALL.txt` and the packaged `README.md` name the supported
      agents, the Python requirement and the support tier (Windows official;
      Linux best effort / experimental; macOS not supported).
- [ ] Package contents match the manifest test (`package.py --self-test`):
      skill core, references, scripts, tools and docs needed by the skill only;
      no `examples/`, `.github/`, `CHANGELOG.md`, `HANDOVER.md` or caches.
- [ ] Record the local zip size and SHA-256 for reference. The release
      workflow rebuilds from the tag on Ubuntu; byte hashes can differ from a
      Windows local build even with the same contents (observed on 5.25.12), so
      the CI-built asset hash in `SHA256SUMS` is the canonical release hash.
      Do not hand-upload an un-attested asset; verify the attestation and then
      record the published hash in `HANDOVER.md`.

## 5. CI

- [ ] Every job on the release commit finished `success`: `checks` (Windows
      core, official), `portability` (Ubuntu only; best effort / experimental),
      `optional-tools` (Windows) and `secret-scan`. macOS is not supported and
      does not run in CI. The ruleset `Protect main` should require
      `checks (windows-latest)`, `optional-tools`, `portability (ubuntu-latest)`
      and `secret-scan`; changing the ruleset is an owner action outside this
      repository.
- [ ] Read the failing job, not only the badge. A skipped step is not a pass.
- [ ] Note the exact commit SHA that was green; later documentation commits do
      not inherit that run.

## 6. Release decision

Choose one, and write down why:

**Cadence:** batch fixes into a release when a user-visible set is complete.
Do not cut a tag for every wording change; keep the release PR, tag and
evidence update together. Version bumps still land per shipped change; tags
and releases target at most one per week (hotfixes exempt). `check_update.py`
compares against `main` and is advisory. Keep `HANDOVER.md` to one page and
move history to `CHANGELOG.md` or `archive/`.

**CI:** required checks remain `checks (windows-latest)`, `optional-tools`,
`portability (ubuntu-latest)` and `secret-scan`. The optional docs-only skip of
`optional-tools` is **not enabled**: it is a required status check, and any
path filter needs a test PR proving the check still reports green first.

1. Continue public work-in-progress, no tag.
2. Verified maintenance release: tag and GitHub Release as an ordinary release;
   the project stays unfinished.
3. Broader stable release: only when Native and Performance evidence exist.

Blockers for option 3, until explicitly closed:

- No independent native German review of the published 8-bar examples.
- No completed blind Taktwerk-vs-baseline pilot with independent reviewers.
- No listened render checked against the written performance labels.

## 7. Publish

- [ ] Merge the release PR; `main` stays the tested line.
- [ ] `git tag -a v<version> -m "Taktwerk <version>"` on the exact verified
      commit; push the tag.
- [ ] The tag push runs `.github/workflows/release.yml`: it checks the tag
      matches `metadata.version`, builds the allowlist zip, writes
      `SHA256SUMS`, attests build provenance (`actions/attest-build-provenance`),
      and creates/updates the GitHub Release with the zip and `SHA256SUMS`.
      It also re-runs canonical core validation, the docs check and the token
      check before upload, and checks required package entries via the package
      self-test instead of a hard-coded entry count. Release notes are extracted
      from the matching `CHANGELOG.md` section by `scripts/release_notes.py`;
      the workflow creates/updates the release with those notes. After upload
      it re-downloads the published assets, verifies `SHA256SUMS` and the build
      attestation, runs extracted validator/update/check_song self-tests, does
      a clean Skills CLI install from the tag, writes `release-evidence.json`
      via `scripts/release_evidence.py`, uploads that asset, and appends a
      verification block (run link, package hash, install counts) to the
      release notes and job summary.
      Wait for that workflow to pass; do not create a competing un-attested
      release asset by hand. If the notes need an edit, fix `CHANGELOG.md` and
      re-run the workflow or edit the release with the corrected text.
- [ ] The automatic verification in `release.yml` is the primary release
      evidence (`release-evidence.json` plus the release-notes block). For an
      independent re-check of an older release or a suspect asset, run the
      manual workflow `gh workflow run verify-release.yml -f tag=v<version>`:
      it downloads the published assets, verifies `SHA256SUMS` and the build
      attestation, runs the extracted validator/update/check_song self-tests
      and performs a clean Skills CLI install from the tag in a throwaway
      profile, writing a job summary. Record that run ID if a manual re-check
      was used.
- [ ] Never move or re-create a published tag; ship a new patch version instead.
      **Recorded exception:** on 2026-12-29 an owner-authorized privacy rewrite
      moved 34 tags (including v5.28.3, v5.28.4 and v5.29.0) to rewritten
      commits with identical trees/assets. Do not treat tag moves as routine;
      record any future exception in `CHANGELOG.md` and `HANDOVER.md`.

## 8. After publishing

- [ ] The release workflow's clean-install check covers the `claude-code`
      client with pinned `skills@1.12.2`; the evidence block records its file
      and reference counts. If another client or the unpinned command is
      tested, run `npx skills add mettbrot0815/taktwerk@v<version> --agent
      <client> --global -y` in a clean throwaway profile, confirm only
      `skills/taktwerk/` is installed (no `.github/`, `HANDOVER.md`,
      `AGENTS.md`, examples or maintainer scripts), and record the client(s)
      tested and whether the install was re-verified. State any client not
      tested.
- [ ] Confirm the release notes and `SKILL.md` version agree, and that the
      release has the zip, `SHA256SUMS`, `release-evidence.json` and a
      verifying attestation.
- [ ] Update `HANDOVER.md` with what shipped and what is still evidence, not
      assumption; archive closed history instead of growing it.
- [ ] If the description changed, run the trigger cases in `.github/eval/`
      before announcing.

## 9. What a release does not prove

A tag is a statement about the repository, not about the writing. Unless the
evidence table in `HANDOVER.md` says otherwise, a release still has:

- no native-speaker certification of the teaching examples;
- no measured head-to-head win against a plain prompt;
- no audio-verified flow or pocket claim.

Keep those sentences in the release notes while they are true.
