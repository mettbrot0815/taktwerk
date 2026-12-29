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

- **Current:** Version: 5.29.0, `main` `d8942e1` (PR #310/#311, bot); tag
  `v5.29.0` (`0727a69`); release workflow `52494534307` passed; published
  2026-12-29T09:48:39Z. Asset 438,837 B, SHA-256 `929a7530…a590ba6`; 49 entries;
  SHA256SUMS, attestation, extracted self-tests and clean throwaway install
  (48 files, 20 references) verified; Pages `52494504256` passed. Broad DEEP
  simplification; no Suno render/credits/GPU. Full record: `CHANGELOG.md`.
- **Previous:** `v5.28.4` (tag -> `3968c2e`; workflow `52489655841`); verified;
  archived GPU proof, Pages cleanup, release checks, bot merge.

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
- **DEEP load (5.29.0):** default read set 18,038 cl100k tokens (33,700 before;
  -46.5%); 23,309 (-30.8%) with optional reader + quality guide. Reader and
  114-item checklist optional. Three fresh-reader runs on `Hektor`/two revised
  copies returned REVISE (`HARD ERRORS: NONE`, specific line findings), not
  SHIP/NONE; literal reader criterion remains unmet (earlier audit reader
  SHIP/NONE). 10-case brief samples are lead-authored structural fixtures, not
  independent quality/native evidence. Details: `.github/eval/reader-check-2026-12-29.md`.

## 4. Development freeze — reconciled 2026-12-29

**The freeze since 2026-12-22 stands:** no new methodology, features, scorers,
dashboards or eval tooling beyond regression tests, pre-registration and
minimal round-2 analysis; no new genre-rule collections or large audits.
**Record gap:** 5.26.0-5.28.2 shipped without section-6 entries; 5.27.0 (GPU
default) and 5.28.0 (references, lean STYLE) added scope, the rest fixes/docs —
a record gap, not retroactive approval. 5.28.4 was maintenance/evidence only;
**A6** broad DEEP simplification is the owner-approved 5.29.0 work (reopened
2026-12-29). Future exceptions must be recorded before work begins and do not
relax silently.

## 5. Open work and evidence gaps

- **Audit remediation:** `TAKTWERK-AUDIT-TODO.md` (A0-A12). A0, A5, A7, A9,
  A10, A11 completed; A6 broad in 5.29.0; A8 closed on lead self-check only;
  A2-A4 human studies declined; A12 closed by the release/evidence pass. A10
  raw GPU logs: `.github/eval/evidence/gpu-proof-2026-12-29/` (redacted,
  own-run; faster-whisper CUDA unproven).
- **Privacy (still open):** 54 commits reachable from `main` at `3968c2e`
  (45 author, 9 committer; incl. `41d81d2`, `7ca12a1`, `a16bfa7`, `591a601`;
  later bot merges add none) carry a personal-domain address. Local commits/tags
  use no-reply; bot merges add none, manual merges until private email is on.
  Owner must enable private email, rewrite/purge with support, then verify zero.
- **Declined / not run:** R2 collection, native read-aloud/rap, human render
  study and the native-labelled checker study were declined by the owner
  (2026-12-29); optional `beat_this` not added. No better-songs, native or
  performance claim is made.

## 6. Owner actions requiring explicit approval

1. **Privacy:** enable private email, rewrite/purge personal-domain history,
   verify zero records on all refs; see `SECURITY.md`.
2. **Housekeeping (decided 2026-12-29):** keep the current opt-in G2P/audio
   stack frozen at its hash-locked pins; add no new optional tools; refresh only
   an affected lock for a concrete bug/security/OS need via the documented
   `uv pip compile ...` flow, then rerun optional-tools CI/proof. Old research
   is archived off Pages; registry/branch-protection/privacy unchanged.

## 7. Authoritative documents

[`RELEASE.md`](RELEASE.md), [`AGENTS.md`](AGENTS.md), [`CHANGELOG.md`](CHANGELOG.md), [`README.md`](README.md),
[`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md), [`TAKTWERK-AUDIT-TODO.md`](TAKTWERK-AUDIT-TODO.md),
[`TAKTWERK-AUDIT-2026-12-29.md`](TAKTWERK-AUDIT-2026-12-29.md). Shipped/evidence: [`SKILL.md`](skills/taktwerk/SKILL.md),
[`TESTING.md`](skills/taktwerk/TESTING.md), [`THIRD-PARTY.md`](skills/taktwerk/THIRD-PARTY.md), [`docs/field-notes-v6.1.md`](docs/field-notes-v6.1.md),
[`.github/eval/RESULTS.md`](.github/eval/RESULTS.md), [`.github/eval/NATIVE-REVIEW.md`](.github/eval/NATIVE-REVIEW.md).

Live status is this file. `archive/` is frozen history and must not be edited;
add a new dated archive file instead.
