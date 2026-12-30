# Handover

Current state, decisions and next steps; read this first. Last rewritten
2026-12-30. Full pre-remediation history is frozen in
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

## 2. Version and release (2026-12-30)

- **Current:** Version: 6.0.2, published 2026-12-30T14:16:19Z via release
  workflow `52767934925` (28s, success); tag `v6.0.2` on merge commit `dd65506`
  (PR #327). Asset 350,865 B, SHA-256
  `cbde7b8517c1817e85f043d07badb4ae080676741ccf055c80782ed622270de5`; 39 entries;
  SHA256SUMS, attestation, extracted self-tests and clean install verified
  (claude-code via skills@1.12.2: 38 files, 10 references; other clients not
  tested). `release_prep.py --check` and `check_all.py` passed on `dd65506`.
  Patch: SKILL shape contract, empty-section and retired-filename validator
  guards with self-tests; SKILL 2,976/3,000, default packs 7,275/6,935.
- **Previous:** `v6.0.1` (published 2026-12-30T12:50:22Z, workflow
  `52753494295`, 31s; tag on `8062153`, PR #325; asset 349,992 B, SHA-256
  `aa3762aa694f53b7785e53bc4c14cf162eae58e6842e2e7525043c9db2ec316f`; 39 entries;
  verified). `v6.0.0` (published 2026-12-30T10:20:18Z, workflow `52729593937`,
  29s; tag on `5a35c99`, PR #322; asset 350,087 B,
  `b4978ca6411489b5098572394cd2e3765b1fd3a169452b3be8000e176993f334`; 39 entries;
  verified). Both clean-installed claude-code via skills@1.12.2 (38 files, 10
  references; other clients not tested). `v5.29.0` published 2026-12-29
  (438,837 B, `929a7530…a590ba6`); tags v5.28.3–v5.29.0 moved by the privacy
  rewrite; SHAs from 2026-12-23 changed. No Suno, credits or GPU.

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
- **DEEP load (6.0.2):** SKILL.md 2,976 whole-file; default writing pack
  (`SKILL.md` + `core-craft.md` + `rap.md`) **7,275** cl100k tokens (18,038 in
  5.29.0; -59.7%); total shipped (SKILL + ten refs) **54,500** (from 109,605;
  -50.3%). Task-routed packs replace the four-file default; reader and 25-item
  checklist optional. Five fresh-reader runs traced `Hektor`: original/v2–v3
  REVISE without hard errors, v4 found one hard grammar error, v5 fixed it and
  returned **SHIP / NONE** (`.github/eval/reader-check-2026-12-29.md`).
  Post-release fresh-context validation (2026-12-30) is in
  `docs/skill-speed/measurement.md`: clean reader runs returned SHIP/NONE
  (Hektor v5) and REVISE with all three injected errors (broken); 6.0.0 exposed
  an empty `lookups.md` §1 and 18,655-29,896-token DEEP loads. 6.0.1 restored
  §1 and tightened routing. 6.0.2 added the shape contract and validator guards;
  six repeated runs were all checker-clean, 5/6 omitted a non-requested Outro
  (1 still added one), and reference reads had median 10,914 (4/6 <= 12,000;
  median 12,437 incl. heading/search greps). 14 brief samples are lead-authored
  structural fixtures, not native evidence.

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

**6.0 speed restructure — owner-approved exception (2026-12-30):** the owner
approved the speed-focused restructure toward the 6.0 targets: task-routed
references with enforced token budgets, the DEEP brief/reader/evidence changes,
and maintainer batching. Spec:
[`docs/superpowers/specs/2026-12-30-skill-speed-design.md`](docs/superpowers/specs/2026-12-30-skill-speed-design.md).
Shipped as version 6.0.0 (PR #322; tag `v6.0.0` published 2026-12-30); the
maintainer-loop batching part landed in the same PR. All other freeze terms
stand; no new genres, methodology claims, optional tools or evaluators are
covered. 6.0.1 (2026-12-30) is a patch under the same exception: restore the
dropped `lookups.md` §1 and tighten routing; no new scope. 6.0.2 (2026-12-30)
is a patch under the same exception: shape contract and validator guards; no
new scope.

## 5. Open work and evidence gaps

- **Speed restructure (2026-12-30):** reference/workflow/maintainer work under
  `docs/superpowers/` and `docs/skill-speed/` (spec, plan, coverage map,
  measurement). Implemented and merged in PR #322, released as v6.0.0: ten
  budgeted references, DEEP workflow changes, batched PR/release rules,
  `scripts/check_all.py`. 6.0.1 (PR #325, tag `v6.0.1` published 2026-12-30)
  restored `lookups.md` §1 and tightened routing; final runs are under 12,000
  (see measurement.md). 6.0.2 (PR #327, tag `v6.0.2` published 2026-12-30) added
  the shape contract and validator guards; repeated runs 5/6 omitted added
  Outro, reference reads median 10,914. Open: one (b) repeat still added an
  Outro; no second model family available for an independent reader run; 7-day
  batching follow-up measurement; docs-only `optional-tools` skip not enabled
  (required check).
- **Lyric-quality evidence (2026-12-30):** frozen text-only
  [pre-registration](.github/eval/LYRIC-QUALITY-PREREG-2026-12.md) and
  [rubric](.github/eval/LYRIC-QUALITY-RUBRIC-2026-12.md) for a blind native-reader
  DEEP-vs-baseline pilot on 6.0.2 (10 frozen briefs, 60 text samples, 3 readers,
  30 choices); generation via OpenCode CLI (not DSH subagents), free
  `opencode/deepseek-v4.1-flash-free` selected for all samples (owner-only primary
  `opencode-go/deepseek-v4.1-flash` with free fallback in protocol); $0 budget with
  unpaid independent German-native volunteers only; file hashes in
  `.github/eval/README.md`. **Generation complete 2026-12-30: 60/60 usable
  (30 per arm), 0 failed, $0**; retries and two free-quota pauses logged; no
  paid/Go or alternate model used. Scripted extraction is an unsigned draft
  (51/60 clean, 9 shape deviations flagged, all Arm B). Open: independent
  second-person extraction sign-off, manual flagged-sample cleanup, evidence
  archival, key, packs and reader recruitment; no readers yet; study not run. If
  <3 eligible readers, stays not run. **Recommended next:** independently re-check
  extraction first, resolving the 9 flagged Arm B shape deviations conservatively
  (delete only non-lyric labels/cues/annotations with every deletion recorded;
  never drop actual lyric words just to fit counts), then archive the signed
  ledger/evidence. Only then build key/packs and confirm three eligible unpaid
  independent German-native readers; treat that as the go/no-go gate (if <3,
  leave not run; no LLM/TTS/paid substitutes). Decode only after all return; do
  not mix models/routes or rerun generation (extra model inputs are a separate
  study). Suno render/audio outcomes are downstream and excluded; no better-songs
  claim.
- **Audit remediation:** `TAKTWERK-AUDIT-TODO.md` (A0-A12). A0, A5, A7, A9,
  A10, A11 completed; A6 broad in 5.29.0; A8 closed on lead self-check only;
  A2-A4 human studies declined; A12 closed by the release/evidence pass. A10
  raw GPU logs: `.github/eval/evidence/gpu-proof-2026-12-29/` (redacted,
  own-run; faster-whisper CUDA unproven).
- **Privacy (rewrite done; Support purge pending):** 2026-12-29 `git-filter-repo`
  rewrote all 46 branches and 48 tags, replacing two personal email addresses
  with noreply; `main` `c73d547` and all branches/tags contain **zero** such
  records. An older webmail address remained in 190 historical PR refs; **292
  PRs** remain until the owner files a GitHub Support sensitive-data purge
  ticket (old PR refs/cached views, e.g. old `54462c0`). Bot merges add none;
  enable private email for future manual merges. See `SECURITY.md`.
- **Declined / not run:** R2 collection, native read-aloud/rap, human render
  study and the native-labelled checker study were declined by the owner
  (2026-12-29); optional `beat_this` not added. No better-songs, native or
  performance claim is made.

## 6. Owner actions requiring explicit approval

1. **Privacy (remaining):** file the GitHub Support sensitive-data removal
   ticket for 292 affected PRs/old cached views; enable private-email setting.
   No rewrite left; see `SECURITY.md` and the workspace Support-ticket note.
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
Speed restructure: [`docs/superpowers/specs/2026-12-30-skill-speed-design.md`](docs/superpowers/specs/2026-12-30-skill-speed-design.md),
[`docs/superpowers/plans/2026-12-30-skill-speed-restructure.md`](docs/superpowers/plans/2026-12-30-skill-speed-restructure.md),
[`docs/skill-speed/rule-coverage.md`](docs/skill-speed/rule-coverage.md),
[`docs/skill-speed/measurement.md`](docs/skill-speed/measurement.md).

Live status is this file. `archive/` is frozen history and must not be edited;
add a new dated archive file instead.
