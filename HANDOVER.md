# Handover

Current state, decisions and next steps; read this first. Last rewritten
2026-12-29. Full pre-remediation history is frozen in
[`archive/HANDOVER-2026-12-29.md`](archive/HANDOVER-2026-12-29.md);
[`CHANGELOG.md`](CHANGELOG.md) is release history, [`RELEASE.md`](RELEASE.md)
the checklist, [`AGENTS.md`](AGENTS.md) the maintenance rules. Keep this file
to one page: status, limits, freeze, owner actions.

## 1. What Taktwerk is

A standalone songwriting product packaged as an Agent Skill: method, German
rap craft references, Suno v6-family prompts and a stdlib text checker. Suno
only, German first. **Is:** early-access craft workflow (`TITLE / STYLE /
EXCLUDE / lyrics`, delivery map, mechanics checks), linter, dated own-run
field notes. **Is not:** a hit generator, better-songs claim, native
certification, proofreader, audio judge, Suno API client or cross-engine tool.
The ear decides; a check is not a rewrite. Text CC BY 4.0, code MIT (`LICENSE`).

## 2. Version and release (2026-12-29)

- **Current:** Version: 5.28.4, merged on `main` `3968c2e` (PR #308 by
  `github-actions[bot]`); annotated tag `v5.28.4` (tag object `f3fa033` ->
  `3968c2e`); release workflow `52489655841` passed; published
  2026-12-29T09:18:45Z. Asset 435,349 B, SHA-256
  `15a2c7b106f7e236b3214875cd13fda4d6ef3795930c9395e5d0ed0d5a65e8f6`; SHA256SUMS,
  attestation, extracted self-tests and clean throwaway install (45 files,
  17 references) verified; Pages `52489610778` passed and old research URLs
  return 404. Adds archived GPU proof, release checks/auto notes and bot
  auto-merge. No Suno render/credits/GPU compute. Full record: `CHANGELOG.md`.
- **Previous:** `v5.28.3` (tag -> `41d81d2`; release workflow `52478939315`);
  verified; full record in `CHANGELOG.md`.

## 3. Evidence status and limits

- **No better-songs claim.** Only blind A/B is 7/15 on 5.23.0 QUICK (three
  page-only listeners), inside the 0-8 stop band. R2 has 30 samples, 0/15
  choices; DEEP was never compared with a baseline. No superiority claim.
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
or large audits. **Record gap:** earlier releases 5.26.0-5.28.2 shipped
without section-6 entries; 5.27.0 (GPU default) and 5.28.0 (two references,
lean STYLE) added scope, the rest were fixes/docs. That is a record gap, not
retroactive approval; 5.28.4 is maintenance/evidence only. **A6** narrow fixes
shipped in 5.28.3; the owner reopened broader DEEP simplification on
2026-12-29 (separate follow-up, not part of 5.28.4). Future exceptions must be
recorded before work begins and do not relax silently.

## 5. Open work and evidence gaps

- **Audit remediation:** `TAKTWERK-AUDIT-TODO.md` (A0-A12). A0, A5, A7, A9,
  A10, A11 completed and verified; A6 narrowed as above; A8 closed on lead
  self-check only (no independent non-coder was available); A2-A4 human
  studies declined by the owner; A12 closed by this release/evidence pass.
  A10 raw GPU logs are archived under `.github/eval/evidence/gpu-proof-2026-12-29/`
  (redacted, own-run; faster-whisper CUDA remains unproven).
- **Privacy (still open):** 54 commits reachable from `main` at `3968c2e`
  (45 author, 9 committer; incl. release merge `41d81d2` and docs merges
  `7ca12a1`, `a16bfa7`, `591a601`; later bot merges add none) carry a
  personal-domain address. Local
  commits/tags use no-reply; since PR #307 owner PRs auto-merge as
  `github-actions[bot]`/noreply, so they no longer add records; manual web/API
  merges still can while private email is off. Owner must enable private
  email, rewrite/purge with support, then verify zero records.
- **Declined / not run:** R2 collection, native read-aloud/rap, human render
  study and the native-labelled checker study were declined by the owner
  (2026-12-29); optional `beat_this` not added. No better-songs, native or
  performance claim is made.

## 6. Owner actions requiring explicit approval

1. **Privacy:** enable private email, rewrite/purge personal-domain history,
   verify zero records on all refs; see `SECURITY.md`.
2. **Housekeeping:** optional audio/G2P upkeep remains; old research is now
   archived and off Pages. Registry/branch-protection/purge unchanged.

## 7. Authoritative documents

[`RELEASE.md`](RELEASE.md), [`AGENTS.md`](AGENTS.md), [`CHANGELOG.md`](CHANGELOG.md),
[`README.md`](README.md), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md),
[`TAKTWERK-AUDIT-TODO.md`](TAKTWERK-AUDIT-TODO.md), [`TAKTWERK-AUDIT-2026-12-29.md`](TAKTWERK-AUDIT-2026-12-29.md).
Shipped/evidence: [`SKILL.md`](skills/taktwerk/SKILL.md), [`TESTING.md`](skills/taktwerk/TESTING.md),
[`THIRD-PARTY.md`](skills/taktwerk/THIRD-PARTY.md), [`docs/field-notes-v6.1.md`](docs/field-notes-v6.1.md),
[`.github/eval/RESULTS.md`](.github/eval/RESULTS.md), [`.github/eval/NATIVE-REVIEW.md`](.github/eval/NATIVE-REVIEW.md).

Live status is this file. `archive/` is frozen history and must not be edited;
add a new dated archive file instead.
