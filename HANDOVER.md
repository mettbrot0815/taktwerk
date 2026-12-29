# Handover

Current state, decisions and next steps; read this first. Last rewritten
2026-12-29. Full pre-remediation history is frozen in
[`archive/HANDOVER-2026-12-29.md`](archive/HANDOVER-2026-12-29.md);
`CHANGELOG.md` is release history, `RELEASE.md` the checklist, `AGENTS.md` the
maintenance rules. Keep this file to one page: status, limits, freeze, owner actions.

## 1. What Taktwerk is

A standalone songwriting product packaged as an Agent Skill: a method, German
rap craft references, Suno v6-family prompts and a stdlib text checker. Suno
only, German first. **Is:** early-access craft workflow (`TITLE / STYLE /
EXCLUDE / lyrics`, delivery map, mechanics checks), linter, dated own-run field
notes. **Is not:** a hit generator, better-songs claim, native certification,
proofreader, audio judge, Suno API client or cross-engine tool. The ear
decides; a check is not a rewrite. Text CC BY 4.0, code MIT (`LICENSE`).

## 2. Version and release (2026-12-29)

- **Current:** Version: 5.28.3, merged on `main` 2026-12-29 as `41d81d2`
  (PR #303); annotated tag `v5.28.3` (tag object `4d5a3a7` -> `41d81d2`);
  release workflow `52478939315` passed; published 2026-12-29T08:09:49Z.
  Audit remediation: checker fixes/regressions; Suno default/pricing/source
  corrections; README/install; narrowed audio fallback; research-pack scope,
  licensing and manifest allowlist; narrow DEEP reader-contradiction fix;
  one-page handover and release validation. Asset 434,742 B, SHA-256
  `fea25689cf10cbd60fe753dc7dbf5f52d487dc31993e7b3917e63933c1579155`; 46
  entries; SHA256SUMS, attestation, extracted self-tests and clean throwaway
  install (45 files, 17 references) verified; post-merge validate
  `52478912856` passed; Pages `52478910736` succeeded. Release notes carry
  changelog, hash and limits. No Suno render, credits or GPU compute.
- **Previous:** `v5.28.2` (2026-12-29; tag -> `8cda3e2`); hashes/attestation
  verified; full record in `CHANGELOG.md`.

## 3. Evidence status and limits

- **No better-songs claim.** The only blind A/B is 7/15 on skill 5.23.0 QUICK
  (three page-only listeners, one model), inside the 0-8 stop band. R2 has 30
  generated samples, 0/15 choices. The DEEP default has never been compared
  with a baseline. No superiority claim.
- **Repeatability BORDERLINE:** one listener, one song, one v6.1 job (10
  credits), Q3 maybe; Take 2 unrated. **No native certification/performance
  verdict:** independent review is silent page-only on fixtures; no native
  read-aloud/rap or human render study; checker precision/recall unmeasured.
  Own-run field notes only (six paid jobs / 12 takes, one listener; clean pair
  from hash-checked package, zero read-back deviations).
- **Checker is mechanics only:** no rhyme analysis, approximate syllables,
  short-list spot checks; `clean` is not quality. Core stdlib Python 3.12+;
  optional tools Windows + Python 3.13; Windows official, Linux experimental,
  macOS unsupported; no host certification.

## 4. Development freeze — reconciled 2026-12-29

**The freeze since 2026-12-22 stands:** no new methodology, features, scorers,
dashboards or eval tooling beyond regression tests, pre-registration and
minimal round-2 analysis; no new genre-rule collections, evaluation machinery
or large audits. **Record gap:** the previous handover recorded only the
5.25.33 field-note exception; the post-freeze releases 5.26.0/5.26.1,
5.27.0/5.27.1, 5.28.0/5.28.1/5.28.2 shipped without section-6 entries. 5.27.0
(GPU default) and 5.28.0 (two references, lean STYLE) added scope; 5.28.1 was
a validator guard and the rest were bug fixes/docs. That is a record gap, not
retroactive approval. The 5.28.3 branch is bug fixes
and documentation only, under the allowed maintenance exception. **A6 DEEP
simplification was narrowed by the owner's 2026-12-29 delegation: the
contradictory mandatory three fixes and the three internal rule/arithmetic
conflicts are fixed in 5.28.3; the broader rewrite (optional reader/checklist,
reference trimming) is declined for now because the human evidence that could
justify it was declined. The freeze otherwise stands; future exceptions must be
recorded before work begins and do not relax silently.**

## 5. Open work and evidence gaps

- **Audit remediation:** `TAKTWERK-AUDIT-TODO.md` (A0-A12). A0, A5, A7, A9,
  A10, A11 completed and verified; A6 narrowed as above; A8 closed on lead
  self-check only (no independent non-coder was available); A2-A4 human
  studies declined by the owner; A12 closed by this release/evidence pass.
- **Privacy (still open):** 52 commits reachable from `main` at `7ca12a1`
  (43 author, 9 committer; incl. release merge `41d81d2` and rebase-merged
  docs commit `7ca12a1`) carry a personal-domain address. Local remediation
  commits and the tag use no-reply; GitHub merges add at least one record
  each while private email is off, including this note's own merge. Owner
  must enable GitHub private email, rewrite/purge with support, then verify
  zero records.
- **Declined / not run:** R2 collection, native read-aloud/rap, human render
  study and the native-labelled checker study were declined by the owner
  (2026-12-29); optional `beat_this` not added. No better-songs, native or
  performance claim is made.

## 6. Owner actions requiring explicit approval

1. **Privacy:** enable private email, rewrite/purge personal-domain history,
   correct disclosure, verify zero records on all refs. Use rebase merges or
   the private-email setting so API merges do not add more records.
2. **Non-blocking housekeeping:** decide optional audio/G2P upkeep and whether
   to archive old genre-expansion research; no further release is required.
3. **Registry/branch-protection/purge:** unchanged; see `SECURITY.md`, `RELEASE.md`.

## 7. Commands and authoritative documents

```sh
git clone https://github.com/mettbrot0815/taktwerk.git
pre-commit install
python skills/taktwerk/scripts/doctor.py
python skills/taktwerk/scripts/check_update.py --manifest   # after shipped edits
python scripts/package.py
```

Authoritative: [`RELEASE.md`](RELEASE.md), [`AGENTS.md`](AGENTS.md),
[`CHANGELOG.md`](CHANGELOG.md), [`README.md`](README.md),
[`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md),
[`TAKTWERK-AUDIT-TODO.md`](TAKTWERK-AUDIT-TODO.md),
[`TAKTWERK-AUDIT-2026-12-29.md`](TAKTWERK-AUDIT-2026-12-29.md). Shipped:
[`SKILL.md`](skills/taktwerk/SKILL.md), [`known-issues.md`](skills/taktwerk/references/known-issues.md),
[`sources.md`](skills/taktwerk/references/sources.md), [`scripts.md`](skills/taktwerk/references/scripts.md),
[`TESTING.md`](skills/taktwerk/TESTING.md), [`THIRD-PARTY.md`](skills/taktwerk/THIRD-PARTY.md).
Evidence: [`docs/field-notes-v6.1.md`](docs/field-notes-v6.1.md),
[`.github/eval/RESULTS.md`](.github/eval/RESULTS.md),
[`.github/eval/NATIVE-REVIEW.md`](.github/eval/NATIVE-REVIEW.md).

Live status is this file. `archive/` is frozen history and must not be edited;
add a new dated archive file instead.
