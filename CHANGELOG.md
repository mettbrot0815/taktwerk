# Changelog

> **Privacy rewrite 2026-12-29:** all branches and tags were rewritten with
> `git-filter-repo` to replace personal email metadata with GitHub noreply
> identities. `main` is now `c73d547ab014dc1402ed8741690995ac5a090343`; tags
> v5.28.3/v5.28.4/v5.29.0 were moved under the owner's waiver. Every commit from
> 2026-12-23 onward changed SHA; historical SHAs mentioned below are pre-rewrite
> and no longer resolve. 292 PRs/old cached views await a GitHub Support purge;
> see `SECURITY.md`.

## Unreleased

- **Release-prep automation (2026-12-29):** added maintainer-only
  `scripts/release_prep.py` (stdlib, Python 3.12+). `--version X.Y.Z` updates
  every active version pin (`SKILL.md` `metadata.version`, `pyproject.toml`,
  README install tag/release label/link/attestation asset, `PACKAGE-README.md`,
  `TESTING.md`, `HANDOVER.md` `Version:`) and recomputes
  `metadata.manifest_sha256`; the new `CHANGELOG.md` section must exist first
  and any failed post-check rolls all files back. `--check` verifies pins and
  manifest; `--self-test` covers stale pins, missing/equal/lower/invalid
  versions, rollback and a successful bump. Wired into `validate.yml`,
  `release.yml` and the `RELEASE.md` checklist. No shipped skill change.
- **Privacy history rewrite (2026-12-29, owner-authorized):** all 46 branches
  and 48 tags rewritten with `git-filter-repo`, replacing two personal email
  addresses in author/committer metadata with GitHub noreply identities;
  branches/tags now contain **zero** personal-domain records. `main` is
  `c73d547ab014dc1402ed8741690995ac5a090343`; moved tags include v5.28.3
  (`d5187d80` -> `44cab406`), v5.28.4 (`17a50685` -> `cb7e75cc`) and v5.29.0
  (`7d7dc247` -> `9ebbca52`) (tag object -> rewritten target). The rewrite found
  an older webmail address in 190 historical PR refs: **292 PRs are affected**,
  and old PR refs/cached views remain on GitHub until the owner files a GitHub
  Support sensitive-data purge ticket. Release assets are byte-identical (tree
  unchanged); the pre-rewrite release workflow/attestation references old
  commit hashes. Local clones were replaced; all SHAs from 2026-12-23 onward
  changed and historical SHA references in older records are obsolete.
- **Optional-stack upkeep decision (2026-12-29):** keep the current opt-in
  G2P/audio stack frozen at its hash-locked pins; add no new optional tools;
  refresh only an affected lock for a concrete bug, security or OS need via the
  documented `uv pip compile` flow, then rerun optional-tools CI/proof. Old
  research is archived off Pages. No skill-code change.
- **Fresh-reader follow-up (2026-12-29, final SHIP/NONE on revised text):** five
  fresh-context runs traced `Hektor` revisions. Original, v2 and v3 returned
  `REVISE` with `HARD ERRORS: NONE` and specific line findings; v4 exposed one
  real hard error in the rewritten second Hook (the relative clause `was er hier
  gelassen hat` had no governing verb after `die Kisten sind raus`). Fixed in
  v5 (`Ich räumte die Wohnung aus, packte in Kisten, / was er hier gelassen hat –
  und du standst mittendrin.`); a fresh reader then returned **SHIP**, `HARD
  ERRORS: NONE`, `HIGHEST-IMPACT FIXES: NONE`. The literal A6 reader criterion is
  met on the final revised text; earlier results and the v5 text are recorded in
  `.github/eval/reader-check-2026-12-29.md` and
  `.github/eval/reader-check-2026-12-29-hektor-v5.txt`. Lead-guided iterative
  editing, one fresh reader per run; no quality/native claim.
- **Manual release-verification workflow (2026-12-29):** added
  `.github/workflows/verify-release.yml` (`workflow_dispatch` input `tag`). It
  downloads the published zip/SHA256SUMS, checks the checksum and build
  attestation, runs extracted validator/update/check_song self-tests and does a
  clean Skills CLI install from the tag in a throwaway profile, reporting to the
  job summary. Tested on `v5.29.0`: run `52499903279` passed all steps.
  `RELEASE.md` §7 documents it. No skill-code change.
- **Breadth-eval and anti-slop guard (2026-12-29):** added
  `.github/eval/anti-slop-guard/` — 8 literal-use fixtures (Feuer, Herz, Nacht,
  Regen, Tränen, Zeit, Tod, Freiheit used concretely) that must produce no
  slop/abstract warnings, 3 positive controls that must warn for stock phrases,
  clichés and an abstraction stack, plus doc/static invariants asserting “examples,
  not a ban” and that those topic words are not in the checker's slop/abstract
  lists. Extended `.github/eval/brief-compliance/` to 14 cases: new
  explicit-forbidden-word, character-range and English cases B11–B13 plus
  metamorphic detail-swap B14; checker now supports `forbidden_words`,
  `char_range`, configurable `evidence` and `required_words`; expanded mutation
  self-tests; provenance recorded in `briefs.json`. Both run in CI and release
  and are documented in `.github/eval/README.md` and `RELEASE.md` §3. Samples
  remain lead-authored structural fixtures, not independent/native evidence.

## 5.29.0 - 2026-12-29

- **DEEP simplification (A6 broad, owner-approved 2026-12-29).** DEEP now has
  a compact default read set: this file's `SKILL.md`, `craft.md`, `delivery.md`
  and `rap.md` for rap. Detailed material moved without deletion into on-demand
  lookup references: `craft-lookup.md` (idea starters, length math,
  prosody/melody, German rhyme names, registers, anti-slop detail, diagnostics),
  `rap-lookup.md` (rhyme tables, `-en`, cheap-rhyme diagnostics, Binnenreim,
  scene, regional markers, listening, checker limits, Suno bridge) and
  `delivery-lookup.md` (pocket vocabulary, contraction forms, checklist).
  Default core load is **18,038 cl100k tokens** versus 33,700 before
  (**-46.5%**); even including the optional reader and
  quality guide the loaded set is 23,309 (**-30.8%**). `german-rap-quality.md`,
  `anti-slop.md`, `audit-checklist.md` and `subagent-review.md` are on-demand.
- **Optional reader and checklist.** A fresh-context second reader is optional
  for good text (record `second reader skipped: <reason>`), uses a different
  model family when the host offers a choice, and remains advisory; the
  114-item checklist is an optional diagnostic, not a DEEP gate. `SKILL.md`,
  `subagent-review.md`, `review.md`, `audit-checklist.md`, `README.md`,
  `TESTING.md` and `PACKAGE-README.md` updated. `HIGHEST-IMPACT FIXES` remains
  capped at three with `NONE` valid.
- **10-case brief-compliance regression test.** Recorded 10 structural DEEP
  sample responses for fixed briefs under
  `.github/eval/brief-compliance/2026-12-29/` with a deterministic checker
  (`check_samples.py`): package fields, section order/lengths, verbatim hook
  repetition, required lyric words, BPM and the evidence block. The recorded
  samples were authored in the lead context on 2026-12-29 (parallel independent
  sample generation hit provider rate limits); this is a structural regression
  test, not independent/native/quality evidence. Checker and self-test run in
  CI and release.
- **Fresh-reader check (mixed).** A fresh-context subagent on the clean
  `Hektor` text, with the reader prompt unchanged, returned **REVISE**,
  `HARD ERRORS: NONE`, and three line-level findings (Z. 32 tense mix in
  "Und ich war der, der sagt"; Z. 57 regional "sacht" at a rhyme; Z. 29
  appended "dafür"). The findings are specific rather than padded to three,
  but the literal acceptance criterion (`SHIP`/`NONE` on the good DEEP text) is
  **not met** in this rerun; the earlier audit reader had returned `SHIP`/
  `NONE`. Parallel sample-generation subagents hit provider rate limits; this
  reader report was delivered on retry and is recorded as a mixed result.
- Release verification (2026-12-29): PR #310 head `d4aee56` passed all four
  required checks (run `52493940894`), merged as `66b45c3` by
  `github-actions[bot]` at 09:45:46Z; PR #311 head `80c9cde` passed checks (run
  `52494280831`), merged as `d8942e1` at 09:48:07Z. Annotated tag `v5.29.0`
  (tag object `0727a69` -> `d8942e1`); release workflow `52494534307` passed,
  including automatic release notes; published 09:48:39Z.
  `taktwerk-5.29.0.zip`: 438,837 bytes, SHA-256
  `929a7530993dd519b14d81034fb876bdc454475a418563e304c5db0a3a590ba6`; 49 entries;
  `SHA256SUMS` matched; attestation passed; extracted validator, update and
  `check_song` self-tests passed; clean throwaway install from tag: 48 files,
  20 references, version `5.29.0`, lookup refs present. Pages `52494504256`
  succeeded. No Suno render, credits, GPU compute or tag move.

## 5.28.4 - 2026-12-29

- **GPU proof raw artifacts archived (2026-12-29; evidence only, no skill
  change):** recovered the v5.28.2 RTX 3060 run logs, redacted personal paths
  and archived them under `.github/eval/evidence/gpu-proof-2026-12-29/`
  (`README.md`, install log, Demucs/transcription/alignment outputs, speech
  fixture and `SHA256SUMS`). `sources.md` now points to the raw proof. Still
  own-run, not independently reproduced; faster-whisper CUDA remains unproven.
- **Research archive and Pages cleanup:** moved `docs/genre-expansion-research*.md`
  and `docs/suno-v6-1-research/` to `archive/`, updated all active paths
  (`README`, `THIRD-PARTY`, `sources.md`, `suno-workflows.md`, `RELEASE.md`,
  CI/release checks), and removed the old research pages from the public
  Pages deployment. No research content was deleted.
- **Release consistency and automatic notes:** `validate_skill.py --project`
  now rejects stale install pins in `README.md`, `PACKAGE-README.md` and
  `TESTING.md`, plus README release-link/attestation-asset drift, against the
  canonical `SKILL.md` version. `scripts/release_notes.py` extracts the
  matching `CHANGELOG.md` section and the release workflow publishes it as the
  GitHub Release notes; both self-tests run in CI and release. Removed the
  stale `repo v5.28.1` label from `.github/eval/NATIVE-REVIEW.md`.
- **Bot auto-merge and privacy record:** owner PRs now auto-merge after required
  checks via `GITHUB_TOKEN` (`github-actions[bot]` / noreply committer; PR #307,
  repo setting `allow_auto_merge` enabled). This stops owner PR merges adding
  the personal-domain address: count stays 54 at `aba0759` (45 author,
  9 committer). Manual web/API merges still add a record until private email is
  enabled. `SECURITY.md` and `HANDOVER.md` updated accordingly.
- **Native-review instrument/reviewer UX (eval tooling only; no skill change):**
  added quick **pack G — Kaliber + Zeugenzeile** (~7–8 min, one combined
  form/export) for the two items still needing one full independent
  native-reviewer record each; pack revision `2026-12-29-r4` + reviewer-UX
  revision `2026-12-29-r5` (no lyric or question-text change; A–F links and
  old returns remain valid). Reviewer
  page now pre-suggests a pack-specific code, offers role/region suggestions,
  marks an item done automatically once read mode + all four verdicts are
  set (manual checkbox remains), and leads with an **"Antworten teilen /
  senden"** button: it opens the device share sheet (Web Share API) where
  available; cancelling sends nothing, and an unavailable/failed share falls
  back to copying the text. Copy and JSON download remain; no server or upload
  is added. Header/pack links, `NATIVE-REVIEW.md`, invitation and owner-side
  tracker updated; no reviewer evidence added.
- Release verification (2026-12-29): PR #308 head `c825734` passed all four
  required checks (run `52489418492`); merged as `3968c2e` by
  `github-actions[bot]` at 09:18:05Z. Annotated tag `v5.28.4` (tag object
  `f3fa033` -> `3968c2e`); release workflow `52489655841` passed all steps,
  including automatic release notes extracted from this section; published
  2026-12-29T09:18:45Z. `taktwerk-5.28.4.zip`: 435,349 bytes, SHA-256
  `15a2c7b106f7e236b3214875cd13fda4d6ef3795930c9395e5d0ed0d5a65e8f6`; 46
  entries; `SHA256SUMS` matched; attestation passed; extracted validator,
  update and `check_song` self-tests passed; clean throwaway install from the
  tag: 45 files, 17 references, version `5.28.4`. Pages `52489610778`
  succeeded; old research URLs return 404 and native-review remains 200. Bot
  merges do not trigger `push` validate runs; PR checks and the release
  workflow's canonical validation cover the tree. No Suno render, credits or
  GPU compute; no history rewrite or tag move.

## 5.28.3 - 2026-12-29

- **Audit-driven checker correctness fixes (`check_song.py`).**
  `[Chorus x2]` and other repeat-shorthand chorus/hook headers now count as
  that section: repeat shorthand warns once instead of a false
  `no [Chorus] section` error. Text after the first `[End]` is reported even
  when another section header follows. One full English line in a German lyric
  now warns, and an English-leaning lyric under `German vocals` (or German
  lyrics under `English vocals`) is flagged in both directions. `du` plus
  formal address is flagged only for `Ihnen` or `Ihr` before a lowercase finite
  verb, so possessive `Ihr Lachen` no longer false-alarms. Input is
  NFC-normalised so a decomposed title still matches its lyric. Four-digit
  years are checked in the 1900-2099 range only, `not only` is no longer a
  style negation, German `kein`/`ohne` are recognised, and ordinary `big
  drums`/`dry room sound` are no longer v6.1 stacking cues. The repeated-line
  statistic is labelled `hook` only when a majority of its occurrences sit
  inside chorus/hook sections; otherwise it prints `most repeated line`.
  README/`scripts.md` warning lists align with the code; the self-test adds
  regressions for each fix and CLI exit codes.
- **Suno claims and source corrections (docs only).** v6.1 is labelled the
  Taktwerk default, not an official account default (Suno publishes none;
  check the picker). Max Mode 2x/20 credits and Edit Lyrics 10 credits are
  labelled reported/observed: official pages say only "more credits" and
  publish no per-action price. Sources now cite the current plans article
  (14617153), mark the older two-plan article stale (2417089), drop the dead
  14878337 link, and record the public plan JSON `artist` key plus the
  80/100/256 title-limit nuance. The SKILL tagline no longer promises
  singability; `known-issues.md` default, spend and size facts are refreshed;
  `PACKAGE-README.md` clarifies no API client/keys, the MCP render path and
  policy-only spend rules. SKILL is trimmed to 333 lines, body 4,674 cl100k
  and whole file about 4,990 cl100k.
- **README and package install UX (docs).** README reordered around the reader:
  what it is and who can use it today, a labelled before/after package excerpt,
  honest limits, requirements (Node >=22.20 for the Skills CLI, Python 3.12+
  for checkers, OS tiers), install (including the non-TTY `--agent ... -y`
  form), modes, checker scope, optional stack, evidence, releases and security.
  The package README now names the Node requirement, pins v5.28.3, documents
  the non-interactive form and keeps the unpinned-main option. The old audit
  status is restated accurately as skill 5.23.0 rather than "pre-5.25.8".
- **Audio fallback narrowed and covered (F-11).** `take_check.py --device auto`
  now retries CPU/int8 only when the CUDA attempt fails with a recognised
  CUDA/library error (for example cublas/cuDNN, a CUDA driver error or a
  device-side assert), not on bad audio, a missing/corrupt model or an
  unrelated fault. Both-fail keeps the CPU error and chains the CUDA error as
  its cause; docs state the GPU proof is an own-run prose record with no
  archived raw log. Model-free self-test adds decode-time, missing-model,
  bad-audio and chained-cause cases; rhyme-gold's `G2P-BASELINE.md` and
  `TOOL-MAPPING.md` are marked frozen history (gruut removed, labels blank).
- **Positioning, licensing and hygiene (A11).** The research pack and its
  Pages site now carry a prominent historical-research/unofficial banner, the
  README links the pack as non-product research, and `suno-workflows.md` adds
  a no-API-client/no-keys scope paragraph. `check_docs.py` runs in CI and the
  release checklist. LICENSE covers HTML, images, fixtures, lockfiles and
  requirements; `.github/` is explicitly MIT-only and third-party research
  quotations are noted. `check_update.py` hashes only a closed shipped-file
  allowlist, so a user's own notes no longer trigger a false update (self-test
  added). Dead `_whisper_runtime` and a stale CPU-only separation comment are
  removed.
- **Governance and release-process fixes (A9).** `HANDOVER.md` reduced to a
  one-page current state (98 lines / 673 words) with the full pre-remediation
  handover frozen as `archive/HANDOVER-2026-12-29.md`; the freeze section
  records the post-freeze record gap (5.26.0–5.28.2 shipped without section-6
  entries). `release.yml` now installs the tokenizer pin, runs
  canonical core validation + docs check + token check before building,
  verifies required package entries without a hard-coded entry count, and
  keeps package self-test coverage. `RELEASE.md` documents the batch cadence.
- **DEEP reader contradiction fixed; broader simplification declined (A6,
  owner delegation 2026-12-29).** `subagent-review.md` replaces mandatory
  `FIRST THREE FIXES` with `HIGHEST-IMPACT FIXES` (up to three; `NONE` is
  valid; never invent a defect), and the SKILL fallback asks for the same
  field. `rap.md` now says technical rhyme can lead a draft without licensing
  a thin story and limits the bar-4 objective rule to battle/goal-driven
  verses; `craft.md`'s character estimate matches its own table (about 57,
  not 53, characters per line). The broader DEEP rewrite (optional
  reader/checklist, reference trimming) is declined for now because the human
  evidence that could justify it was declined; the freeze otherwise stands.
- Release verification (2026-12-29): PR #303 final head `bc71f2a` passed all
  four required checks (run `52478629441`), merged to `main` as `41d81d2`
  (2026-12-29T08:09:14Z); annotated tag `v5.28.3` (tag object `4d5a3a7` ->
  `41d81d2`); release workflow `52478939315` passed (tokenizer pin, canonical
  core/examples/docs/eval/node validation, tag/version, allowlist build,
  checksums, attestation, upload); published 2026-12-29T08:09:49Z.
  `taktwerk-5.28.3.zip`: 434,742 bytes, SHA-256
  `fea25689cf10cbd60fe753dc7dbf5f52d487dc31993e7b3917e63933c1579155`;
  `SHA256SUMS` matched; attestation passed; 46 entries; extracted validator,
  update and check_song self-tests passed; clean install from the tag in a
  throwaway profile: 45 files, 17 references, version 5.28.3, real home
  untouched. Post-merge `validate` run `52478912856` passed; Pages run
  `52478910736` succeeded. Release notes carry the changelog, asset hash and
  limits. No Suno render, credits or GPU compute during release.

## 5.28.2 - 2026-12-29

- **faster-whisper `--device auto` falls back safely (fix from GPU proof).**
  CTranslate2 can report a CUDA device while its CUDA runtime is unusable
  (here: missing `cublas64_12.dll` under the CUDA 13 `torch 2.16.0+cu132`
  setup). `take_check.py` now tries CUDA `float16` and, for `auto` only,
  retries CPU `int8` if CUDA model load or decoding fails, printing a stderr
  note when the fallback succeeds. `--device cuda` never silently falls back;
  it surfaces the real library error. `--device cpu` is unchanged.
  `_whisper_segments()`/`whisper_attempts()` are unit-tested (CUDA→CPU retry,
  explicit CUDA error, CPU-only path) and full/align self-tests pass with the
  optional stack.
- **GPU proof run (2026-12-29, Windows 11, Python 3.13, RTX 3060, clean TESTENV
  clone):** CUDA Demucs is verified — `torch 2.16.0+cu132`,
  `torch.cuda.is_available() True`, `auto` selected `cuda`, vocals produced
  (`vocal_active_share 1.0`; 5.72 s direct; full auto separate+transcribe
  12.5 s). faster-whisper CUDA transcription is **not usable with the current
  lock on this machine** (CTranslate2 reports 1 CUDA device, then CUDA load
  fails for want of CUDA 12 `cublas64_12.dll`/cuDNN); auto transcription and
  alignment succeeded on the CPU/int8 fallback (2 segments; alignment 19/19
  matched, share 1.0; 7.6 s) with the stderr note, while explicit
  `--device cuda` exited 1 with the library error. No Suno render, credits,
  audio upload or transcription-quality claim; docs (`README`,
  `tools/README`, audio README, `references/scripts.md`, `sources.md`) and
  HANDOVER §7 state the split result.
- Release verification (2026-12-29): PR #301 final head `469126a` passed all
  four required checks (run `52439778503`), merged to `main` as `8cda3e2`
  (2026-12-29T03:19:08Z); annotated tag `v5.28.2` (tag object `44ff14f` →
  `8cda3e2`); release workflow `52439993384` passed; published
  2026-12-29T03:19:27Z. `taktwerk-5.28.2.zip`: 428,547 bytes, SHA-256
  `7f19f18ad8ca384d091c1729cdd6ce66cabcf68ad255a05700417c320b6afab5`;
  `SHA256SUMS` matched; attestation passed; 46 entries; extracted validator,
  validator self-test and check_update self-test passed; fixed
  `take_check.py` present in the zip. No Suno render, credits or GPU compute
  during release.

## 5.28.1 - 2026-12-29

- **Validator guard for the reference index (`scripts/validate_skill.py`).**
  When a `references/` folder exists, every `references/*.md` must be named in
  backticks on a bullet line of `SKILL.md` (the reference index); a shipped but
  unlisted file now fails validation. Self-test covers both an unindexed file
  (error) and the indexed form (pass). All 17 current references pass.
- **Discoverability cross-links:** `delivery.md` §3/§6, `craft.md` §1,
  `anti-slop.md` and `suno.md` §4 now point to `stimmen.md` / `wortschatz.md`.
  Wording only; no behavior or default change.
- **v6-mini wording fix:** the `suno.md` model table no longer calls it
  "free": it is the Free-plan model and still uses credits (2 takes = 10).
- **HANDOVER §7 sync:** optional-tools paragraph now reflects the 5.27.0
  GPU-preferred default, the 5.27.1 CUDA-index fix, the still-unproven GPU
  runtime path (proof deferred), and the 2026-12-29 model hash ledger (OT-10
  closed). No checker behavior changed: lean-STYLE/wide-EXCLUDE remains opt-in;
  promoting it would require updating `check_song.py`/`check_jobs.py`, their
  self-tests and existing references after a logged A/B. No Suno render,
  credits or GPU compute.
- Release verification (2026-12-29): PR #298 final head `292a449` passed all
  four required checks (run `52435388483`), merged to `main` as `adc1f36`
  (2026-12-29T02:45:54Z); annotated tag `v5.28.1` (tag object `02497435` →
  `adc1f36`); post-merge `validate` run `52435611041` passed all jobs; Pages
  deployment `52435608895` succeeded; release workflow `52435618196` passed;
  published 2026-12-29T02:46:11Z. `taktwerk-5.28.1.zip`: 426,519 bytes,
  SHA-256
  `0a0f32645f0bbe8fc1e2bdde08ed34bc974128b40cb92acfd11fd096f0b6e930`;
  `SHA256SUMS` matched; attestation passed; 46 entries; extracted validator,
  validator self-test and check_update self-test passed. No render, credits or
  GPU compute.

## 5.28.0 - 2026-12-29

- **Voices reference (`references/stimmen.md`).** Adds natural German rap voice
  directions as technique cues (register, timbre, articulation, flow), a wide
  cliché EXCLUDE, placement rules, and the own-run test finding (2026-12-25)
  that six text-only directions on v6.1 all returned the same base voice
  family while a selected voice reference from the user's own library carried
  individual timbre (own-run report; exact client tool/field names not
  recorded). Labelled practice, one account, unblinded; no controlled test.
  A short v6-mini test is noted as still consuming credits, not as free.
- **Vocabulary reference (`references/wortschatz.md`).** Adds the plain-base /
  one-lift diction rule, a false-shine watchlist, Fremdwort rhyme families
  with German pronunciation traps, native words and verbs with rhyme anchors,
  and the pre-delivery pass. Labelled craft/practice. Pronunciation/rhyme
  notes were corrected against Duden/Wiktionary: `-ɪst`, `-ɛːʁə`, removal of
  `Känguru` from `-uː`, the `Chiffre/Ziffer/Schiffer` trap, and the
  `Telefon`/`Balkon`/`Beton` stress and regional variants; native-word rows
  corrected for `Nische`, `Aderlass`, `Kleinod`, `Plunder`, `Gelüst`,
  `Dämmer`, `Kabuff`, `Zerwürfnis`; the false blanket "gehoben/literary"
  register claim replaced by per-word notes, and tail rhymes labelled.
  Not a native-listener certification; the user's veto list stays in their
  project notes, not the shipped file.
- **Opt-in lean-STYLE experiment (`suno.md` §4, `known-issues.md`).** Records
  the own-run practice (2026-12-24/25, one account, unblinded) of a lean STYLE
  with detail in lyric cues and a wide concrete EXCLUDE as an **opt-in
  experiment, not the default**. Normal §8/§9 defaults and the shipped checker
  stay unchanged; the extreme empty/short STYLE and standalone genre-bracket
  forms are documented as test-only deviations that trigger checker
  warnings/errors. Its tension to short-list/dilution reports and the
  2026-12-18 controlled crowd-voice run stays visible; log an A/B before
  quoting an effect. `SKILL.md` only gains the two reference-index entries
  (no always-loaded craft rule); the plain-base rule lives in `wortschatz.md`.
  Version 5.28.0; manifest refreshed.
- Release verification (2026-12-29): contributor confirmed authorship and
  CC BY 4.0 / MIT consent; privacy pass completed; independent adversarial and
  dictionary/Fremdwort audits' findings addressed (default held opt-in,
  cost/voice-tool claims corrected, pronunciation and native-word errors
  fixed). PR #290 final head `56a3b40` passed all four required checks (run
  `52433920262`), was approved after review and merged to `main` as `332502c`
  (2026-12-29T02:34:41Z). Annotated tag `v5.28.0` (tag object `4a6ef2e` →
  `332502c`); post-merge `validate` run `52434149555` passed all jobs; release
  workflow `52434156400` passed; published 2026-12-29T02:35:00Z.
  `taktwerk-5.28.0.zip`: 425,793 bytes, SHA-256
  `321451a81a507797434e065b0e3578d9c67bad3484d5576e1f5fb0fbec7996f9`;
  `SHA256SUMS` matched; attestation passed; 46 entries; extracted validator and
  check_update self-tests passed. No render, credits, GPU compute or named
  human native-listener certification.

## 5.27.1 - 2026-12-28

- **Fix NVIDIA `--separate` install (issue #291).** `pip_install_command()` now
  passes `--extra-index-url https://download.pytorch.org/whl/cu132` when the
  CUDA `demucs.lock` is selected, so `torch==2.16.0+cu132` is resolvable; the
  dry-run preview shows the same command. CPU and all other locks stay on PyPI
  alone. Hash pinning still applies. Unit tests cover GPU vs CPU/other
  commands. No GPU compute was run for this release; the reporter's manual
  install confirmed the `+cu132` wheel resolves with that index.
- **Epitran install caveat (issue #292).** `editdistance==0.8.1` has no cp313
  Windows wheel; on Windows + Python 3.13, `setup_tools.py --g2p epitran`
  requires Microsoft C++ Build Tools to build the sdist (or skip Epitran;
  phonemizer remains the default). The wizard now prints this before install
  and adds a hint if pip fails; docs say so plainly. No hand-written
  editdistance shim is shipped and Epitran is not silently installed.
- **Open items at 5.27.1 (resolved later):** PR #290 (voices/vocabulary/
  lean-STYLE) and PR #293 (research pack) were still open then; PR #293 merged
  as `be07b1f`; PR #290 is recorded in 5.28.0.
- Release verification (2026-12-28): PR #294 final head `54091d6` passed all
  four required checks (run `52404431140`); merged to `main` as `a00c72d`
  (2026-12-28T23:03:32Z); annotated tag `v5.27.1` (tag object `338b47bd` →
  `a00c72d`); post-merge `validate` run `52404679097` passed all jobs. Release
  workflow `52404688220` passed; published 2026-12-28T23:03:50Z.
  `taktwerk-5.27.1.zip`: 412,304 bytes, SHA-256
  `ae402e977ea6d527430aa8bef4e87f740a316d0f6264aecfa9a01447251d7b8d`;
  `SHA256SUMS` matched; attestation passed; extracted validator and setup
  self-test passed. PR #293's placeholder auth literal was replaced with an env
  var and its history squashed so secret-scan passes; left open for review. No
  GPU compute was run.

## 5.27.0 - 2026-12-28

- **GPU is the preferred default; CPU is the fallback.** `take_check.py`
  gains `--device auto|cpu|cuda` (default `auto`). `auto` prefers CUDA when the
  relevant runtime reports a usable GPU and falls back to CPU; `--device cpu`
  or `--device cuda` forces one. faster-whisper now uses CUDA `float16` when
  CTranslate2 reports CUDA devices and CPU `int8` otherwise (was hardcoded CPU).
  Demucs resolves CUDA from the separate venv's torch and passes
  `--device cuda` or `--device cpu` (no longer hardcodes CPU). The CPU fallback
  is unit-tested and the previous CPU-only policy is reversed. **GPU runtime
  execution is not proven in this release:** no GPU work was run while the
  owner was using the GPU; CUDA transcription/separation proofs remain
  pending until a GPU-free window.
- **GPU Demucs install by default when NVIDIA is present.** `--separate`
  selects `demucs.lock` (CUDA `torch 2.16.0+cu132`, `numpy 2.5.5`, hash-pinned
  from the PyTorch cu132 index) when `nvidia-smi` is found, otherwise
  `demucs-cpu.lock` (CPU `torch 2.16.0`, `numpy 2.5.5`). `--gpu` forces the CUDA
  lock; `--cpu-only` forces the CPU lock; both are mutually exclusive. Both
  locks are checked against the direct pins. Package now ships 43 files / 44
  zip entries (adds `demucs-cpu.lock`); release assertion updated.
- **Proof descoping:** prior v5.26.0/v5.26.1 CPU-only torch pins and “no GPU”
  docs are superseded. No GPU benchmark, quality or CUDA-compatibility claim
  is made until GPU execution is actually run.
- Release verification (2026-12-28): PR #287 final head `9cf17f0` passed all
  four required checks (run `52350176641`); merged to `main` as `4e385f4`
  (2026-12-28T17:44:10Z); annotated tag `v5.27.0` (tag object `0219dae4` →
  `4e385f4`); post-merge `validate` run `52350464926` on `4e385f4` passed all
  jobs. Release workflow `52350474083` passed; published
  2026-12-28T17:44:32Z. `taktwerk-5.27.0.zip`: 411,337 bytes, SHA-256
  `1fb4727f9cf3ff82600e09ed53fc57af75b4e463c0086baec2fc27b25ec62535`;
  `SHA256SUMS` matched; attestation passed; extracted 44 entries / 43 shipped
  files, validator and shipped core self-tests passed. No GPU compute was run;
  CUDA execution remains unproven until a GPU-free proof run.

## 5.26.1 - 2026-12-28

- **Fix upgrade path for existing Python 3.12 optional venvs (review
  finding).** `setup_tools.py` now reads each existing target venv's
  `pyvenv.cfg`. Wizard-managed `tools/.venv` / `tools/.venv-separate` created
  by v5.25.x on Python 3.12 are shown in the preview as `replace:` and are
  recreated with Python 3.13 after consent, instead of being reused and
  failing inside pip on `librosa==1.1.0`. A custom `--venv` whose Python is not
  3.13 is refused before any download with a clear remove-or-fresh-path
  message. Self-tests cover `pyvenv.cfg` parsing, outdated-venv detection,
  managed vs custom paths and the preview `replace:` line.
- **Optional Python support claim narrowed to Python 3.13.** The predicate,
  messages and docs now say Python 3.13 (not 3.13+): `editdistance` in the
  epitran lock has no cp314 Windows wheel and `onnxruntime` has no cp315
  wheel; 3.14/3.15 are not claimed until per-minor locks and proofs exist.
  The core still supports Python 3.12+.
- **Active eval references fixed.** Manual case R1 now uses
  `rhyme_lab.py --g2p phonemizer`, and `score_rhyme_tool.py` no longer accepts
  the removed `gruut` backend. `G2P-BASELINE.md`, `TOOL-MAPPING.md` and
  `RESULTS.md` remain frozen history.
- Release verification (2026-12-28): PR #285 final head `7e64677` passed all
  four required checks (run `52348222576`); merged to `main` as `a80d111`
  (2026-12-28T17:32:50Z); annotated tag `v5.26.1` (tag object `c42a736b` →
  `a80d111`); post-merge `validate` run `52348491200` on `a80d111` passed all
  jobs. Release workflow `52348500943` passed; published
  2026-12-28T17:33:09Z. `taktwerk-5.26.1.zip`: 386,705 bytes, SHA-256
  `9836707e29421095d58e064b10eb632cfaf12a8aa07505e64d066427efd1a869`;
  `SHA256SUMS` matched; attestation passed; extracted validator and shipped
  core self-tests passed; pinned install 42 files / v5.26.1 / manifest
  `268f7ced…8b6cc`. Upgrade proof: legacy Python 3.12 default venv was
  previewed as `replace:` and recreated as Python 3.13.15 in isolated
  TESTENV; custom old venv refused with exit 2 and left untouched.

## 5.26.0 - 2026-12-28

- **Optional tools modernized; archived gruut removed.** The default G2P is
  now `phonemizer` 3.6.0 + eSpeak NG 1.52.0, a maintained stack. `--all`
  installs phonemizer, audio and transcription and plans the SHA-256-pinned
  portable eSpeak MSI when no system eSpeak is available; `--g2p
  phonemizer` plans the same extraction, `--dry-run` lists it before consent,
  and `--espeak-portable` forces it. `--g2p gruut`, its lock and its docs are
  removed (`rhasspy/gruut` archived, last push 2024-11-15, latest 2.4.0 from
  2024-07-03, 29 open issues). `epitran` 1.36.0 stays an optional alternative.
  Optional tools now require Windows and Python 3.13 (core stays Python
  3.12+); `setup_tools.py` refuses installs below 3.13 and `doctor.py` reports
  the optional-Python status.
- **Refreshed locks and toolchain.** All optional locks are now
  Windows-targeted for Python 3.13 (uv `--python-version 3.13 --upgrade
  --generate-hashes`): librosa 1.1.0, soundfile 0.14.0, numpy 2.5.5,
  faster-whisper 1.2.1 + av 18.1.1 (latest published pair; PyAV-19 fix
  unreleased), ctranslate2 4.9.5, onnxruntime 1.32.0, huggingface-hub 2.8.0,
  tqdm 4.70.2, demucs 4.1.0 with torch 2.16.0 + numpy 2.5.5. The old
  torch 2.2.2 / numpy 1.26.4 workaround is gone; OSV reported 24 advisories
  against torch 2.2.2 and zero against torch 2.16.0. The Demucs venv uses the
  CPU-only torch wheel and `take_check.py --separate` now passes `--device cpu`
  explicitly, so separation never takes the user's GPU (regression-tested).
  Epitran 1.36.0 works on a non-UTF-8 Windows code page only under
  `PYTHONUTF8=1`; `rhyme_lab.py` catches that data-load failure with a clear
  hint, and the proof workflow sets the variable for its epitran step. CI/dev bumps: ruff
  0.17.8, tiktoken 0.14.0, pre-commit-hooks v6.0.0, ruff-pre-commit v0.17.8,
  gitleaks-action v3.0.0 (Node 24; inputs unchanged).
- **CI proves the real paths.** The Windows `optional-tools` job now runs on
  Python 3.13, installs through `setup_tools.py --all --yes` and executes
  every check with the wizard-created venv (phonemizer + portable eSpeak,
  audio/MP3 self-test, transcription import). `take_check.py --self-test`
  round-trips a generated MP3 through libsndfile (`soundfile` 0.14) and
  `analyze()`; it passed without ffmpeg on PATH, so docs now call ffmpeg
  optional for M4A/other formats rather than required for MP3. A new
  `optional-tools-proof.yml` manual dispatch proves epitran,
  faster-whisper base/large-v3-turbo (incl. the model-download gate) and
  Demucs `--separate` on generated speech; it is not part of per-PR CI.
  Verified on head `3a5c0e1`: PR CI run `52342628245` green (optional-tools on
  Python 3.13.17); manual proof run `52342653213` green — phonemizer stress
  marks, epitran transliteration, `torch 2.16.0+cpu`/`numpy 2.5.5`, tiny-model
  gate failed closed on a fresh cache, base transcript, large-v3-turbo
  alignment 17/18 tokens (share 0.944), Demucs vocals `share 1.0` plus
  transcript. Local isolated TESTENV run reproduced the stack on Python
  3.13.15; `torch.cuda.is_available()` was false and no GPU work was run.
- **Docs/sources aligned:** READMEs, `tools/README.md`, G2P/audio docs,
  `references/scripts.md`, `rap.md`, `sources.md`, `SKILL.md`, `SECURITY.md`,
  `RELEASE.md`, `AGENTS.md` and Dependabot notes now describe the maintained
  default and Python 3.13 optional path. No Suno render, model download or
  audio upload was made for this change; verification used only the isolated
  `TESTENV` clone and hash-locked installs.
- Release verification (2026-12-28): PR #283 final head `25fd28e` passed all
  four required checks (run `52343356859`), merged to `main` as `dd5676b`
  (2026-12-28T17:05:26Z); annotated tag `v5.26.0` (tag object `54b6d30a` →
  `dd5676b`); post-merge `validate` run `52343576203` on `dd5676b` passed all
  jobs. Release workflow `52343600887` passed and published the release at
  2026-12-28T17:05:49Z. Downloaded `taktwerk-5.26.0.zip`, 385,517 bytes,
  SHA-256
  `67c7c942e1ea3f248c31fe7a0964e92f7fdd00de08258c0366a060520431d8a5`,
  matched `SHA256SUMS`; `gh attestation verify` passed. Extracted package: 43
  entries / 42 shipped skill files; validator and shipped core self-tests
  passed. Isolated pinned Skills CLI installs for `claude-code`, `codex` and
  `opencode`: each 42 files / v5.26.0 / manifest `6a06a287…4113a`, zero
  maintainer/eval files; unpinned install checked (42 files). Manual
  `optional-tools-proof.yml` runs `52342653213` (head `3a5c0e1`) and
  `52343858686` (main `dd5676b`) passed all heavy proof steps. No Suno render,
  credit spend, audio upload or GPU work was used during verification.

## 5.25.36 - 2026-12-28

- **Optional-tools maintenance (2026-12-28).** `setup_tools.py --dry-run`
  no longer prints a `create:` line twice or announces `tools/.venv` for
  `--separate` alone, and now previews the portable eSpeak download. Its
  self-test covers the preview and checks each direct pin against its lock.
  `doctor.py` also reports `av`, `demucs`, `torch` and `tools/.venv-separate`,
  and counts a portable eSpeak DLL only when it matches the pinned hash. Docs:
  Demucs row, `--separate` install steps, missing wizard flags, the phonemizer
  venv claim, and the oh-my-pi global skill path. No optional package or model
  was installed or run; no new runtime proof is claimed.
- **Linux refused by the wizard; `openai-whisper` fallback removed.**
  `setup_tools.py` now exits with a clear Windows-only message for Linux as
  well as macOS on install and dry-run paths; `--help` and `--self-test` stay
  platform-neutral so Ubuntu `portability` CI still exercises the self-test.
  `take_check.py` drops the undocumented `openai-whisper` fallback, and
  `doctor.py` drops the `whisper` probe; `faster-whisper` is the only
  documented and installed transcription path. No new runtime proof or
  optional download is claimed.
- Release verification (2026-12-28): PR #281 final head `aa8a5d6` required
  checks passed (`validate` run `52328337528`: checks Windows, `optional-tools`,
  `portability` Ubuntu, `secret-scan`); merged to `main` as `106efa5`
  (2026-12-28T15:44:55Z); annotated tag `v5.25.36` (tag object `cf63c5a7` →
  `106efa5`); post-merge `main` `validate` run `52329104540` on `106efa5`
  passed all jobs. Release workflow `52329366488` passed and published the
  release at 2026-12-28T15:46:35Z. Downloaded `taktwerk-5.25.36.zip`, 392,508
  bytes, SHA-256
  `40b296810f957891dfe0ad94d3987b9cc4462cf29cdff97be86fa2f1b6afc86f`,
  matched `SHA256SUMS`; `gh attestation verify` passed. Extracted package: 44
  entries, validator valid and shipped core self-tests passed. Isolated pinned
  `npx skills add mettbrot0815/taktwerk@v5.25.36 --agent <client> --copy
  --global -y` for `claude-code`, `codex` and `opencode`: each 1 skill / 43
  files / v5.25.36 / manifest `6593768…64909`, no maintainer/eval files.
  Unpinned `npx skills add mettbrot0815/taktwerk` checked with `claude-code`:
  43 files, v5.25.36. No optional package, model or MSI was installed or
  downloaded; no new runtime proof is claimed.

## 5.25.35 - 2026-12-28

- **Taktwerk is host-neutral; OpenCode is an install option, not a requirement
  (owner direction, 2026-12-28; maintenance only, no checker or scoring logic
  changed).** Active README, TESTING, package README, generated INSTALL text
  and the release checklist now lead with the host-neutral Skills CLI command
  (`npx skills add mettbrot0815/taktwerk@v5.25.35 --global`) and explicit
  `--agent <client>` / `--agent '*'` options instead of defaulting to
  `--agent opencode`. Manual-install examples use a client-neutral placeholder;
  the install table and client list keep OpenCode and other clients as
  supported options. `SKILL.md`, `references/known-issues.md` and
  `references/scripts.md` no longer treat one client as the default or
  prerequisite; subagent guidance is capability-based; `SECURITY.md` AST10 is
  updated. The package self-test guards the host-neutral primary install
  command and rejects "only OpenCode" wording in packaged install docs.
  `references/sources.md`: removed the OpenCode-only host row because no active
  claim depends on it.
- **Single-client eval harnesses retired.** `.github/eval/pilot/` and
  `.github/eval/suite/` (which launched the OpenCode CLI, archived its sessions
  and pinned its provider models) moved frozen to
  `archive/eval-harness-2026-12/`; their self-tests were removed from
  `.github/workflows/validate.yml` and `RELEASE.md`; `.github/eval/README.md`,
  the human runbook path and `SECOND-HOST-LOADING-PREREG-2026-12.md` are marked
  historical/superseded. Historical eval results, pre-registrations, audits and
  archive records are unchanged; no eval tooling was added.
- **Release prep consistency.** `references/known-issues.md` now reports
  `Last checked: 2026-12-28`, matching the `SKILL.md` warning date; README
  release links and the attestation example point at `v5.25.35`; manifest
  refreshed after the register-date edit.

- Pre-registered the independent single-song repeatability check in
  `.github/eval/INDEPENDENT-REPEATABILITY-PREREG-2026-12.md` against released
  5.25.34: fresh "Hinterhof" brief, fixed listener questions and scoring,
  exact-text gate, one standard v6.1 job first (10 credits), at most two jobs /
  20 credits, publish regardless. Status NOT STARTED: blocked on an eligible
  independent listener and fresh explicit owner budget; no audio generated and
  no credits authorized. Docs/eval-only; no skill or package change.
- Owner confirmed the inputs on 2026-12-26 (~01:58 local / 00:58 UTC): eligible
  independent listener (identity owner-side), budget cap 10 credits first / 20
  total, and the owner-side candidate v2 frozen at SHA-256 `87ba5372…be4`.
  Registration status updated to READY, NOT STARTED; no audio generated, no
  listener session and no credits spent.
- Independent repeatability job 1/1 ran on 2026-12-26 ~01:06–01:07 UTC under the
  pre-registration: one Custom v6.1 standard `audio-create`, 10 credits spent,
  no retry/Max/download/second job; transport field hashes matched, read-back
  0 deviations before title edits, both takes complete, title edits
  `Hinterhof Clip 1`/`Clip 2` read back. Both links and fixed questions were
  handed to the owner-side independent listener at 01:08:44 UTC; **verdict
  pending, no label yet**. Docs/eval-only; no skill or package change.
- **Independent repeatability check completed: BORDERLINE, preferred Take 1.**
  One independent listener, one "Hinterhof" song, one controlled v6.1 job
  (10 credits, read-back 0 deviations): Q1 ja, Q2 ja, Q3 maybe, preferred Take
  1, positive overall atmosphere, two lines flagged as linguistically unusual.
  No PASS reported; Q1–Q3 returned as one set and scored against preferred
  Take 1 (Take 2 not separately rated) -> pre-registered **BORDERLINE**. No
  second job, no badge or claim upgrade. Result in `.github/eval/RESULTS.md`;
  docs/eval-only, no skill/package change.
- Owner all-clear (2026-12-26): all blockers and holds are cleared; no active
  hold or standing blocker remains. `HANDOVER.md` stale blocked/unavailable
  labels removed (reviewer availability, second-host packet), with the freeze
  and per-action consents unchanged; no new study, render or approval implied.
- Release verification (2026-12-28): PR #279 final head `cef246d` required
  checks passed (`validate` run `52323684105`: checks Windows, `optional-tools`,
  `portability` Ubuntu, `secret-scan`); merged to `main` as `c271597`
  (2026-12-28T15:16:42Z); annotated tag `v5.25.35` (tag object `69545819` →
  `c271597`); post-merge `main` `validate` run `52324015334` on `c271597`
  passed all jobs. Release workflow `52324332877` passed and published the
  release at 2026-12-28T15:18:45Z. Downloaded `taktwerk-5.25.35.zip`, 391,073
  bytes, SHA-256
  `4b1fb5a8a54acb8e4ccc53248e9b80eacf580c5ae5b4d7cb077d9181d82d999a`,
  matched `SHA256SUMS`; `gh attestation verify` passed. Extracted package: 44
  entries, validator valid and shipped core self-tests passed. Isolated pinned
  `npx skills add mettbrot0815/taktwerk@v5.25.35 --agent <client> --copy
  --global -y` for `claude-code`, `codex` and `opencode`: each 1 skill / 43
  files / v5.25.35 / manifest `ed1cb99b…878d52`, no maintainer/eval files.
  Unpinned `npx skills add mettbrot0815/taktwerk` checked with `claude-code`:
  43 files, v5.25.35. No native-listener or performance certification is
  claimed.

## 5.25.34 - 2026-12-26

- **Exact-text delivery gate added to the render workflow (practice; docs and
  guardrails only, no checker or script logic changed for this item).** A clean
  mechanics check does not prove the validated package reached Suno. The new
  procedure in `references/suno-workflows.md` §4 makes the validated package
  the single source, maps it field for field in Custom mode (`TITLE` ->
  `title`, `STYLE` -> `style`, `EXCLUDE` -> `negative_style`, lyric body ->
  `lyrics`, plus model, controls and idempotency key), and separates four
  things: the canonical validated source, the outgoing render payload, the
  stored Suno result and what read-back actually verified. When a canonical
  package file exists, its SHA-256 and length are recorded before the call;
  arguments come from the file (or the exact in-conversation text), never a
  retyped copy; a handoff renderer verifies the received payload before
  calling. No extra file or hash is created for ordinary text-only songwriting.
  After generation, every readable stored field is compared with the canonical
  source and reported as Verified, Deviation or Unverified: title, STYLE,
  EXCLUDE, lyrics, plus model and controls where the interface exposes them.
  Matching STYLE alone verifies nothing else; the read-back covers stored
  metadata and text, not sung audio or pronunciation, and `audio-listen` /
  `audio-analysis` are not proofreaders. On any deviation: do not call the take
  an exact delivery or clean master, name the field and difference, preserve
  the canonical source, keep the clip out of accepted masters, and do not start
  another paid generation without fresh explicit consent and a stated price.
  `references/suno.md`, `references/known-issues.md`, `references/genres.md`,
  `references/sources.md`, `docs/field-notes-v6.1.md` and the `SKILL.md` render
  guardrail point to the gate. Evidence counts and scope are reconciled: six
  paid v6.1 standard jobs (12 takes, two songs); the first three exploratory
  jobs (6 takes) produced the palette findings; an earlier batch with the
  approved darker sound reached Suno with hand-transcription errors and is not
  accepted as a master; the clean rerender (1 job, 2 takes) was hash-checked
  before the call, read back with zero deviations on title, STYLE, EXCLUDE and
  lyrics, and both takes were accepted.
- **macOS support dropped (owner decision, 2026-12-26).** Windows remains the
  official tested platform; Linux stays best effort / experimental. macOS is
  now unsupported and not provided: removed the macOS job from
  `.github/workflows/validate.yml` (`portability` is Ubuntu-only, still named
  `portability (ubuntu-latest)` for the required check); `doctor.py` reports
  `darwin` as unsupported and exits 1 on unsupported platforms;
  `setup_tools.py` refuses macOS and no longer offers Homebrew commands;
  `scripts/package.py` INSTALL text, `SKILL.md`, `PACKAGE-README.md`,
  `TESTING.md`, `README.md`, `AGENTS.md`, `RELEASE.md`, `SECURITY.md`,
  `CONTRIBUTING.md` and `known-issues.md` state the tier; self-tests updated.
  This removes the cancelled best-effort macOS job that made `main` `validate`
  red after docs-only merges while every required check passed.
- **README and handover consistency pass.** Fixed the README `Field notes`
  navigation anchor. Replaced the `field-tested v6.1 workflow` badge with
  `early access · v6.1 field notes` so a one-listener, one-account, six-job
  own-run record is not presented as broader field validation; the field-note
  summary now states the transcription-error batch, the read-back scope and
  the evidence base, and keeps the accepted boom-bap result as one song's
  practice rather than a formula. `genres.md` labels the palette guidance as
  practice, keeps trap/organ out of the universal-ban trap and ties the
  evidence to the six-job record. Refactored `HANDOVER.md` to a short
  current-state page; the previous release history, evidence ledger and closed
  owner actions are frozen unchanged in `archive/HANDOVER-2026-12-25.md`, and
  the development freeze is explicitly reconciled (5.25.33 field-note guidance
  recorded as a one-time owner-approved narrow exception from already-paid
  renders, not precedent; freeze remains in force; this pass is maintenance).
- No checker, scoring or evaluation logic changed; no new genre rule
  collection, methodology cycle, quality claim or better-songs claim. Version
  5.25.34 (`SKILL.md`, `pyproject.toml`, `PACKAGE-README.md` pin for the next
  release); manifest refreshed.
- Release verification (2026-12-26): PR #271 final head `069fc2e` required checks
  passed (`checks` Windows, `optional-tools`, `portability` Ubuntu,
  `secret-scan`; validate run `51871795955`); merged to `main` as `44443c0`
  (2026-12-26T00:37:55Z); annotated tag `v5.25.34` (tag object `74d2e38` →
  `44443c0`); release workflow `51871991022` passed and published the release at
  2026-12-26T00:38:22Z. Post-merge `main` `validate` run `51871971358` on
  `44443c0` passed all jobs. Downloaded `taktwerk-5.25.34.zip`, 390,379 bytes,
  SHA-256 `4d679a7199505f8281ab9d3a54e9e7e14303de3fb5d0cd5bb5896405358f8608`,
  matched `SHA256SUMS`; `gh attestation verify` passed. Extracted package: 44
  files, 0 forbidden, validator valid and all shipped core self-tests passed.
  Isolated pinned `npx skills add mettbrot0815/taktwerk@v5.25.34 --agent
  opencode --global -y` in a throwaway profile: 1 skill, 43 files, version
  5.25.34, manifest `fcedb64e79ff14b09d8842f8fca4c66b929945dc24be616fd416e94e07ebaf8f`,
  no maintainer/eval files. Release notes updated with the changelog, asset hash
  and limits. No native-listener or performance certification is claimed.

## 5.25.33 - 2026-12-25

- **Hard-rap palette guidance from paid v6.1 renders (practice; low-confidence
  field evidence, one listener, no controlled comparison).**
  - `references/genres.md`: added **"Pick a palette, not a costume box"** to the
    style-prompt formula. Instrument nouns arrive literally and up front; in
    hard rap, name a small dark rhythm-section core instead of stacking novelty
    timbres. "Organic" is not a tone. Updated the hard street / gangster-rap
    lane's evidence boundary with the actual v6.1 field record: one ear-approved
    boom-bap job (two takes accepted); a trap palette rejected as too
    electronic; an organ/guitar "organic" variant heard as not electronic, with
    good gangster rap, but a less gangster, organ-heavy "funny" beat; and a
    darker boom-bap + low-strings direction that ear-approved the sound; the
    clean canonical pair was then accepted by the listener ("both pass as
    gangster rap; they sound good").
  - `references/known-issues.md`: added the dated field note with the exact
    caveats. `audio-listen` called the organ-led takes trap/digital while the
    human listener said they were not electronic and objected to the
    organ-heavy comic beat; `audio-analysis` stayed neutral. Automated listen
    or tag reports can sense a wrong vibe yet misname the cause; they are never
    the verdict. Also records that a clean mechanics check did not stop
    hand-transcription errors from entering paid takes, so the delivery
    workflow needs an exact-copy gate; the checker is not a proofreader.
  - New `docs/field-notes-v6.1.md`: public, anonymous field notes with wins,
    misses, the palette lesson, the exact-text gate and explicit limits.
  - `README.md`: clearer status badge, Field notes section and link, and
    early-stage wording retained in honest limits. No better-songs, guaranteed
    hit or independent-review claim.
- **No checker or script logic changed.** Version 5.25.33, manifest refreshed.
- Also included from the unreleased docs work: GitHub presence rework
  (`docs/brand/banner.png`, `docs/assets/pipeline.png`,
  `docs/assets/checker-output.png`, visual-first README, refreshed repository
  description/topics). No shipped skill file was affected by that rework
  beyond the field-note guidance above.
- Release verification (2026-12-25): PR #269 required checks passed (`checks`
  Windows, `optional-tools`, `portability` Ubuntu, `secret-scan`); merged as
  `352d165`; annotated tag `v5.25.33`; release workflow `51860390742` passed.
  Downloaded assets: `taktwerk-5.25.33.zip` 383,919 bytes, SHA-256
  `bcae4c2f982bf7dde24b625487d2b90e669e0a9b0c89f5fa58d80db1c52b91e1`, matched
  `SHA256SUMS`; `gh attestation verify` passed. Isolated pinned `npx skills add
  mettbrot0815/taktwerk@v5.25.33 --agent opencode --global -y`: 1 skill, 43
  files, version 5.25.33, no maintainer/eval files. Registry audits checked on
  skills.sh: Agent Trust Hub pass, Socket pass; Snyk warn `W012` for the
  documented install/read-only update locator (generic unverifiable external
  dependency, not a malicious finding). No native-listener or performance
  certification is claimed.

## 5.25.32 - 2026-12-25

- **Model policy clarified: v6.1 is the default; change the model only on the
  user's explicit request.** Updated `SKILL.md` warning block and rendering
  guardrail, `references/suno.md` §1/§9, `references/known-issues.md` §1,
  `references/suno-workflows.md` render example/runbook rules, and the render
  troubleshooting row. `v6` is now labelled a legacy control available only
  on explicit request and when listed; its earlier clean-lead advantage is
  recorded as an engineering tradeoff, not permission to override the default.
  Official v6.1 FAQ rechecked 2026-12-25: v6 remains available in the picker.
- **Hard street / gangster-rap prompt guidance added** to `references/genres.md`
  under Deutschrap: boom-bap and trap starting points built around one
  identity, one male rap vocal in German, concrete raw drums/bass/melody and
  positive hard/dry delivery; cautions against stacking `Deutschrap` and
  `Gangster-Rap`, singer-coded `one solo male lead`, and polish words
  (`punchy`, `crisp`, `polished`, `clean pop`). Includes reported melodic/
  autotuned delivery drift, Exclude cautions, and the explicit evidence
  boundary (practice/reports, no controlled v6.1 German gangster-rap test).
  `references/suno.md` §9 and `references/suno-workflows.md` troubleshooting
  point to the lane. `references/sources.md` adds labelled rows for the
  community guidance, delivery-drift reports and first-week v6.1 reports.
- No checker logic changes; no new render or quality claim. Version 5.25.32,
  manifest refreshed. `SKILL.md` is 324 lines / 17,522 body chars / 4,531
  cl100k / 4,467 o200k tokens.
- Release verification 2026-12-25: PR #266 CI passed (`checks` Windows,
  `optional-tools`, `portability` Ubuntu, `secret-scan`); annotated tag
  `v5.25.32` on `6f14afb`; release workflow passed. Published assets
  `taktwerk-5.25.32.zip` (382,245 bytes, SHA-256
  `3e9317a143b6c052bb50a91b053862b6d640c876ff61a5777a12b98b01e77d6e`) and
  `SHA256SUMS` downloaded and checksum-matched; `gh attestation verify`
  passed. Isolated pinned `npx skills add mettbrot0815/taktwerk@v5.25.32
  --agent opencode --global`: 1 skill, 43 files, version 5.25.32, no
  forbidden files. Post-merge `main` validate: Windows, Ubuntu, optional-tools
  and secret-scan success; macOS best-effort portability still queued when
  recorded. No native-listener or performance certification is claimed.

## 5.25.31 - 2026-12-24

- `check_song.py`: added the scenario-observed transliterated umlaut stems
  `buendel`, `haett`, `wuensch`, `koennt`, `muesst`; self-test probes extended.
  (Friend-OC repeatedly wrote `Buendel` and `haette` while the checker stayed
  silent.) README and PACKAGE-README install-tag examples refreshed to
  `v5.25.31`. Version 5.25.31, manifest refreshed.
- No evidence-claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.31` install: 1 skill, 43 files, version 5.25.31, no forbidden
  files. CI-built zip SHA-256
  `c3818fab5d2b88af8854bd945d36fe290cf2b66e7b86f0550af7a578550e6238`
  (379,592 bytes).

## 5.25.30 - 2026-12-24

- `check_song.py` warns when verse sections have strongly imbalanced line counts
  (one verse at least twice as long as another and 4+ lines apart), catching
  drafts that promise 16 bars but deliver 8 + 4. Warning only; self-test covers
  the lopsided fixture and the near-balance no-warning case. `scripts.md`
  updated. Version 5.25.30, manifest refreshed.
- No evidence-claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.30` install: 1 skill, 43 files, version 5.25.30, no forbidden
  files. CI-built zip SHA-256
  `7aea6352bfd0a40ebf1b05f9c952332601d55c9e52ef354a284aeeab37ad845a`
  (379,536 bytes).

## 5.25.29 - 2026-12-24

- Trim `SKILL.md` headroom from 4,755 to 4,499 `cl100k_base` tokens (321
  lines, 17,402 body chars; 4,435 `o200k_base`) by tightening prose and
  removing duplicated wording; validator warning gone. No rule removed: scope,
  wizard, edit levels, checks, delivery, evidence, references and scripts are
  all intact. Refreshed the size fact in `known-issues.md`. Version 5.25.29,
  manifest refreshed.
- No checker or evidence-claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.29` install: 1 skill, 43 files, version 5.25.29, no forbidden
  files. CI-built zip SHA-256
  `50386a1b84fa2aaba79a353e5d797d1a13475984ad5e935a82128110b2fa5f78`
  (379,102 bytes).

## 5.25.28 - 2026-12-24

- `check_song.py` warns when two verse sections carry identical lyrics (word
  for word after normalisation); self-test covers a duplicated Verse 2.
  `scripts.md` updated. Version 5.25.28, manifest refreshed. Warning only; no
  evidence-claim change.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.28` install: 1 skill, 43 files, version 5.25.28, no forbidden
  files. CI-built zip SHA-256
  `4bf96a5fbf436b5ec2951950c794817f08d7dea81c33fb0455bb5b467fb9a308`
  (379,450 bytes).

## 5.25.27 - 2026-12-24

- Scope/docs alignment from the overnight audit: `SKILL.md` description and
  intro now say German rap is the focus (English words inside German lyrics
  fine; English-language song only on explicit request); README tagline/bullets
  and TESTING share text aligned; README install-tag examples updated to
  5.25.26; known-issues date refreshed to 2026-12-24 and SKILL.md size fact
  updated. Version 5.25.27, manifest refreshed.
- No checker or evidence-claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.27` install: 1 skill, 43 files, version 5.25.27, no forbidden
  files. CI-built zip SHA-256
  `17b20cd0fd48b4d926a2536993b6299dd49f63936cbd5f3f3e5fbc436ef94024`
  (379,223 bytes).

## 5.25.26 - 2026-12-24

- Scope clarification after owner correction: German rap is the home turf;
  English words inside German lyrics are fine, but do not switch the song
  language to English unless the user explicitly asks for an English-language
  song. Added to `SKILL.md`; refreshed SKILL.md size fact in `known-issues.md`.
  Scenario-test log written in owner-side research notes; CR7z reference
  remains optional only (not a hard rule).
- Version 5.25.26, manifest refreshed. No checker or evidence-claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.26` install: 1 skill, 43 files, version 5.25.26, no forbidden
  files. CI-built zip SHA-256
  `01119e2ced327ac2f1296a315b735bb1958fa42514ddca64f2ac816c307ff3df`
  (379,217 bytes).

## 5.25.25 - 2026-12-24

- Scenario-test fixes: `check_song.py` warns on empty lyric sections (for
  example a bare `[Verse 2]` header before the next section; `[End]` and
  non-lyric sections stay exempt) and the single-chorus warning now names
  both `[Chorus]/[Hook]`. `suno.md` says EXCLUDE takes sound/style/vocal
  elements only - never story/content constraints or forbidden-motif lists
  from the brief (they can prime the lyrics). `scripts.md` updated; self-test
  covers an empty verse.
- Version 5.25.25, manifest refreshed. Warning-only; no evidence-claim change.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.25` install: 1 skill, 43 files, version 5.25.25, no forbidden
  files. CI-built zip SHA-256
  `f13c5b9826e7097165ee63b55d61acdd98e009df2a946dd017b079bf14a41b44`
  (379,150 bytes).

## 5.25.24 - 2026-12-24

- `check_song.py` placeholder/template QA guard: warns on bracketed tokens in
  STYLE/EXCLUDE (`[mood]`, `[Verse]` - brackets belong in lyrics only),
  template phrases (`Gefühl & Energie`, `Szenen-Grund`, `freitext`, `template`,
  `Platzhalter`, `keine offiziellen Begriffe`) and bare `Stimmung:` meta labels
  in STYLE/EXCLUDE. Negation `no vocals` in EXCLUDE is not a placeholder
  warning (separate STYLE negation check exists). Self-tests cover all cases.
- Docs updated in `scripts.md`, `suno.md`, `genres.md`; research session
  summary in owner-side research notes. Version 5.25.24, manifest refreshed.
  Warning-only; no errors and no evidence-claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.24` install: 1 skill, 43 files, version 5.25.24, no forbidden
  files. CI-built zip SHA-256
  `e5b1bebc2d0dfd8c28051a6cfbfbc63c54272dbbb3a9b360107d8425c4b250fa`
  (378,898 bytes).

## 5.25.23 - 2026-12-24

- E2E follow-up after the 5.25.22 wizard test: `suno.md` now requires a
  positive vocal descriptor for vocal songs (derive from brief; never `no
  vocals`/`without vocals` in STYLE) and says EXCLUDE is a concrete term list
  or omitted (never meta labels like `freitext`). `genres.md` menu says fill
  every bracket with real scene words and never output the template itself.
  `style-reference.md` adds rap task-QA targets (syllables per bar, at least
  two end-rhyme pairs, pocket/energy) as editorial checks, not checker rules.
- Version 5.25.23, manifest refreshed. No checker or evidence claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.23` install: 1 skill, 43 files, version 5.25.23, no forbidden
  files. CI-built zip SHA-256
  `eab94099f045366cb67467a3ea08cead0370000fb3e35b181ed377f608db745e`
  (377,865 bytes).

## 5.25.22 - 2026-12-24

- Wizard Q3 option: when the scene is concrete and genre/hardness/feeling are
  still open, the skill may append 2-3 optional scene-fitting bundles as an
  A/B/C menu; each starts with a plain-German human-facing
  `Stimmung: Gefühl & Energie` label (optional scene reason), then
  subgenre/BPM, 3-5 instruments, vocal/delivery and production; clearly
  optional with a free-text path; skip if genre is given or it crowds the
  one-question message. Replaced the bare last-slot `[mood]` placeholder: no
  numeric mood meter, no abstract adjective at the end. In STYLE translate
  feeling via `suno.md` feeling table and energy via hardness/delivery tables,
  placed after genre + tempo (community tag-order practice; research sources
  in `sources.md`). No artist names, no tuning claims, no Pop unless asked;
  never choose silently. Added to `SKILL.md` wizard step 3 and `genres.md`
  style formula.
- Version 5.25.22, manifest refreshed; refreshed SKILL.md size fact.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.22` install: 1 skill, 43 files, version 5.25.22, no forbidden
  files. CI-built zip SHA-256
  `3b6d9832e20afbf0296d7edf82a5d4ca47b2c3a4a8658754586552bfab156fbf`
  (377,506 bytes).

## 5.25.21 - 2026-12-24

- Tuning-claim rule corrected: `suno.md` now says never add tuning keywords
  (`tuned to A=432 Hz`, `440 Hz`, `concert pitch`) by default; include them
  only when the user explicitly asks for that tuning claim, never as a house
  rule for every STYLE. Same clarification in `known-issues.md`, plus a
  historical-filler warning on `docs/v6-1-chorus-stacking.md` (its old test
  STYLE strings carried the filler). Added official Suno v6.1 `[bracket]`
  production-cue source row in `sources.md`.
- Version 5.25.21, manifest refreshed. No checker or evidence claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.21` install: 1 skill, 43 files, version 5.25.21, no forbidden
  files. CI-built zip SHA-256
  `f06411f99506ee2e773661d9b18c4e14c6154272246649d0fec95e7a478a8a76`
  (376,232 bytes).

## 5.25.20 - 2026-12-24

- Documented skill updates inside running OpenCode V2 sessions: skills are
  listed at each model step and loaded from the current definition; `/reload`
  or `opencode reload` refreshes config without a full restart while running
  sessions continue with fresh services at the next step boundary; supporting
  references are read on demand from disk, but already-loaded skill text and
  conversation history stay. Guidance added to `known-issues.md` §4,
  `TESTING.md` (install + "After an update: sessions and reload"),
  `PACKAGE-README.md` and `sources.md`; best practice: state installed
  version + manifest, reload host, load `@taktwerk` or start a new session;
  reset long-lived bridge sessions. Refreshed the stale `SKILL.md` size fact
  in `known-issues.md` (328 lines, 17,719 chars, 4,605/4,542 tokens).
- Version 5.25.20, manifest refreshed. No checker or evidence claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.20` install: 1 skill, 43 files, version 5.25.20, no forbidden
  files. CI-built zip SHA-256
  `8316df61781c4a65516fc4115a0d3b965fb592824435b86b9bd4d7fb12092f78`
  (376,035 bytes).

## 5.25.19 - 2026-12-24

- Expanded `suno.md` §8 Exclude beyond the official minimum: added what the
  public record says (practice/reported, not official spec) - plain
  comma-separated terms, working default around 2-5 specific items, never
  exclude what Style asks for, one change per round, Exclude is a steer that
  can be ignored and rarely fixed drift alone; community reports treat v6
  prompt-level negations in Style as ingredients. Added official Music
  Glossary as vocabulary-only and a `sources.md` row for community
  practice/reports with confidence labels.
- Version 5.25.19, manifest refreshed. No checker or evidence claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.19` install: 1 skill, 43 files, version 5.25.19, no forbidden
  files. CI-built zip SHA-256
  `0ccc967777f934c9982f537801c9675edab0731b5159a260b7c5c6e8ae44c149`
  (374,927 bytes).

## 5.25.18 - 2026-12-24

- Clarified official Suno Exclude guidance after a premium-user prompt to check
  the official list instead of guessing: Suno publishes no official Exclude
  term list or controlled vocabulary (help article 3161921 and the 2024-09-19
  Exclude Styles release note, checked 2026-12-24). Exclude is free text for
  unwanted instruments, styles and vocal styles; concrete term lists in the
  skill are practice/community choices, not official. `suno.md` §8 and the
  field table updated; `sources.md` row expanded with official quotes.
- Version 5.25.18, manifest refreshed. No checker or evidence claim changes.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.18` install: 1 skill, 43 files, version 5.25.18, no forbidden
  files. CI-built zip SHA-256
  `36471194e584fd7d822e17c70f0b11264d5b6c3bb3f1ee858a124fa0951f9bfa`
  (374,237 bytes).

## 5.25.17 - 2026-12-24

- Fixed the release workflow package-entry assertion for the 44-entry package
  (43 installed files plus `INSTALL.txt` after `references/style-reference.md`);
  updated HANDOVER install-layout counts. `v5.25.16` tag push stopped at this
  assertion before publishing any release; `v5.25.17` is the verified release
  candidate containing 5.25.14-5.25.17.
- Release tooling/docs only; no skill-content change beyond the version bump.
- Release verification 2026-12-24: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; isolated `npx skills
  add ...@v5.25.17` install: 1 skill, 43 files, version 5.25.17, no forbidden
  files. CI-built zip SHA-256
  `b3affba3820c458e4863d9c7a8f141d37591dc671c496ab9538b3c1d2c319717`
  (373,839 bytes).

## 5.25.16 - 2026-12-24

- Strengthened `references/style-reference.md` after a design review with a
  second OpenCode session: 2-3 songs minimum for a profile (one song = sketch),
  titles/links-only path without lyric ingestion, and a No-copy gate section
  (schema-level profile fields only; ban signature phrases, hook cadence,
  ad-lib catchwords, metaphor families, syntax tics, persona biography and
  1:1 line/section shapes; transient word 5-gram, line-ending rhyme and
  hook-skeleton audit with false-positive boundaries; mechanical artist-name
  check for STYLE and lyrics).
- Wording only; version 5.25.16, manifest refreshed.

## 5.25.15 - 2026-12-23

- Added `references/style-reference.md`: turns a named rapper, song, album or
  scene into a compact technique profile (bar shape, flow/stress, rhyme
  architecture, imagery mechanics, register, structure) without ingesting or
  quoting third-party lyrics. Covers rights boundaries, no-memory-lyrics,
  copying check and artist-name-free STYLE translation; listed in `SKILL.md`.
- Scrubbed remaining concrete example props from shipped references: `Flur` in
  `anti-slop.md` and `Koffer im Flur` in `craft.md` now use placeholders or
  meta-description.
- Version 5.25.15, manifest refreshed. No checker or evidence claim changes.

## 5.25.14 - 2026-12-23

- Stop reference-example leakage: removed kitchen/coffee motifs from shipped
  `references/anti-slop.md` and `references/review.md`; concrete repairs and
  before/after examples now use bracketed placeholders. Added an explicit
  "examples are patterns, not material" rule to both files and a "fresh
  material, not examples" rule in `SKILL.md` against copying props, lines or
  stock formulas from references or earlier drafts in the same conversation.
- Skill wording and reference examples only; version 5.25.14, manifest
  refreshed. No checker or evidence claim changes.

## 5.25.13 - 2026-12-23

- Security hardening/docs: added `SECURITY.md` (trust model, reporting,
  release verification, OWASP Agentic Skills Top 10 self-check); documented
  base-directory-qualified script invocation for hosts that run commands in
  the session cwd (Claude Code `${CLAUDE_SKILL_DIR}`); added CI timeouts and
  concurrency and a release-workflow timeout.
- `flow_check.py`: accepts `[Strophe]` as a verse section for `--bars` and
  bounds `--target-sps` to 0.1-50 (finite) so absurd values exit 2 instead of
  crashing with an overflow traceback.
- Added `.github/eval/SECOND-HOST-LOADING-PREREG-2026-12.md` (10-session packet
  per host; status BLOCKED: no second host CLI installed; claims freeze holds).
- Docs only + one shipped script; version 5.25.13, manifest refreshed. No
  methodology/evidence claim changes.
- Release verification 2026-12-23: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; extracted package
  validated and core self-tests passed. CI-built zip SHA-256 is
  `8c1ccf81653d859423b9127ce1a9370961c5f0d6cc62cf732b653c1f1bed24e7`
  (370,611 bytes).

## 5.25.12 - 2026-12-23

- Release provenance: added `.github/workflows/release.yml` for `v*` tags. It
  checks the tag against `metadata.version`, builds the allowlist package,
  writes `SHA256SUMS`, attests build provenance with
  `actions/attest-build-provenance`, and creates/updates the GitHub Release
  with the zip and checksum file. README/PACKAGE-README/RELEASE document
  tag-pinned install and verification (`sha256sum -c`, `gh attestation verify`).
- `check_update.py`: added `--ref TAG` (tag/branch instead of `main`;
  mutually exclusive with `--url`), validated ref names, and made the output
  say the check is advisory and point to releases. Docs updated.
- Maintainer-only changes plus shipped script/docs; version 5.25.12, manifest
  refreshed. No methodology/evidence claim changes.
- Release verification 2026-12-23: release workflow passed; downloaded assets
  verified with SHA256SUMS and `gh attestation verify`; extracted package
  validated and core self-tests passed. CI-built zip SHA-256 is
  `2fad4f89d0db272fe9ed9a5ede0bb52619c238e74ea63fcefab5d1d22aa4b3e6`
  (370,389 bytes), which differs from the local Windows rebuild hash; the
  CI-built hash is canonical.

## 5.25.11 - 2026-12-23

- Master-audit Week 1 fixes. Checker: `--rap` now also acts as a bare-verse
  check on a package-less draft; `--verse-only`/`--lyrics-only` no longer emit
  full-song completeness warnings for bare drafts; German language spot checks
  run on one-line drafts; `du` plus formal address (`Ihnen`, `Ihr...`) warns
  while ambiguous capitalised `Sie` does not; two `[Hook]` sections differing
  by more than one line warn; bare `live` is no longer flagged as a v6.1 risk
  word.
- Rhyme lab: orthographic signatures keep the stripped ending in the coda, so
  inflected pairs such as `Hund/Stunde` and `Kind/Kinder` no longer print
  `exact`; tokenizer keeps apostrophes/hyphens and accented letters (`geht's`,
  `Café`, `STRAẞE`).
- Skill guidance: artist names are now a Suno-moderation risk (translated into
  traits; pre-flight added); v6.1 stacking advice softened to a confounded
  single-tester lead, contradictory `chorus lift` phrase qualified, batch units
  defined; stale `suno.md §4` clean-lead references corrected to §1; repo-only
  doc citations removed from shipped references; package README/INSTALL carry
  the Codex description caveat; gruut archive date corrected (2025-10-06) and
  labelled legacy; edit/cover/extend price arithmetic clarified as unpublished.
- `SKILL.md` trimmed from 4,993 to 4,484 cl100k_base tokens; seven craft
  answers moved into `craft.md`; validator estimate calibrated (0.26
  tokens/char) and `--tokens` warns below 300 tokens of headroom.
- Eval tooling: fixed the ranking-stage `ReferenceError` in the maintainer
  session page (template and regenerated `docs/session.html`) and added a Node
  VM smoke test wired into CI and `RELEASE.md`.
- Refreshed `metadata.manifest_sha256`; version and `pyproject.toml` bumped to
  5.25.11.

## Unreleased

- 2026-12-23: Added pre-registration designs for the two open evidence studies:
  `.github/eval/RENDER-STUDY-PREREG-2026-12.md` (3 frozen example packages x 3
  v6.1 generations = 18 takes, blind human-listened clean-lead verdicts, all
  takes reported, gate at 15/18 with Wilson 95% lower bound >= 60% and >= 4/6
  per package; 90 credits plus optional v6 control) and
  `.github/eval/CHECKER-STUDY-PREREG-2026-12.md` (fixed 40-line native-labelled
  sample: 20 controls + 20 probes across the five lyric-language warning
  families F1-F5, strict/lenient warning precision, probe recall, control
  warnings, agreement). Neither study is run; credits, listeners and native
  labellers need owner approval. Docs-only; no skill-content, manifest or
  version change.
- 2026-12-23: Documented native-review return intake (verbatim, one file per
  export, supplements separate, replacement only with dated note, missing
  metadata never inferred silently) and that quick packs close fixture rows
  only, not the HANDOVER quality gate. Protocol/docs only; no skill-content,
  manifest or version change.
- 2026-12-23: Split quick pack C into C (Technik §1 + §2, ~3 min) and new
  pack F (Technik §6, ~3 min); six quick packs A–F, page revision
  `2026-12-23-r3`, header/nav and `NATIVE-REVIEW.md` §3 updated, seven hosted
  pages regenerated. No lyric or question-text change; eval-tooling/docs only.
- 2026-12-23: Questionnaire revision `2026-12-23-r2` for the native-review
  page (no lyric text change; schema v2-compatible, additive `uncertain`):
  split compound questions into single questions (Technik §1+§2 4→5 with the
  §2 pair separate, Technik §6 4→6 separating annotations and stress sketches,
  Kaliber 3→4 separating speaker/change from prepared-vs-surprise, Zeugenzeile
  3→5 separating speaker/topic, change, rhyme perception and unrhymed-stretch),
  removed IPA/jargon from question text (kept in annotations), reworded the
  Nicht-rangehen "dated?" question to register fit, added a neutral
  `weiß nicht` (`uncertain`) verdict button, regenerated the six hosted pages.
  Eval-tooling/docs only; no skill-content, manifest or version change.
- 2026-12-23: Revised the native-review instrument (page revision `2026-12-23`;
  no lyric text changed): fixed the stale Spätschicht `aus / auf` question and
  Laufzettel `Stichwort / wer du bist` annotation, the Technik §2
  `mehrsilbiger Reim` heading and the §6 `-gerechnet` wording; renamed the
  stress row to "Betonung / Sprechbarkeit", showed line numbers, added the
  export guard plus `pack`/`pageRevision`/`writeUpHelp` fields, stated the AI
  write-up rule and recruitment limitation, relabelled Pack C 6–8 minutes;
  regenerated the six hosted pages and recorded the erratum in
  `RESULTS.md`/`NATIVE-REVIEW.md`. Docs/eval-tooling only; no fixture lyric
  change, no skill-content, manifest or version change.
- 2026-12-23: Released 5.25.10: annotated tag `v5.25.10`, GitHub Release
  `Taktwerk 5.25.10` with `taktwerk-5.25.10.zip` (367,037 bytes, SHA-256
  `690a2d927c21a72b47027fde852da3b400d112129b28ee385f74fe075a020004`), and
  post-publish `npx skills add` check (1 skill, 42 files, version 5.25.10).
  Docs-only record; changes listed under 5.25.10.
- 2026-12-23: Recorded the native-review availability ceiling: owner reports no
  further independent native reviewers available. Fixture packet closed at six
  items 3 of 3 independent page/unspecified-read records (concerns open) and
  Kaliber/Zeugenzeile 2 full + T66 partial; no independent read-aloud/rap
  evidence; TTS/LLM/owner re-reads are not substitutes. Quality gate remains
  unmet without new human reviewers; no skill-content or version change.
- 2026-12-23: Added five quick native-review packs A–E (one long item or two
  short items per page, ca. 3–5 minutes) generated by
  `.github/eval/human/make_native_review.py` alongside the full eight-item page;
  same v2 export schema, separate browser storage per pack, pack links in the
  page header. `NATIVE-REVIEW.md` now allows per-item coverage via one pack
  while keeping the three-independent-reviewer threshold per item and all
  read-mode labels. CI `--check` covers all six generated pages. No fixture or
  skill-content change, no manifest or version change.
- 2026-12-23: Recovered and recorded native reviewer `R-2026-12-20` after
  confirming with the reviewer that AI was used only to write down his own
  verdicts (not AI-generated opinions). Raw free-text return preserved
  privately; verdicts recorded in `.github/eval/RESULTS.md`; metadata
  (role/region/read mode) not recorded, no read-aloud/rap claim. Six items
  now have 3 of 3 independent reviewer records at page/unspecified-read level
  with open concerns; Kaliber/Zeugenzeile have 2 full + T66 partial and need
  one more full independent reviewer; no quality gold standard or performance
  claim added. Docs-only; no skill-content, manifest or version change.
- 2026-12-23: Recorded native reviewer r369 (Hörer; Frankfurt; page-only;
  self-declared independent, no prior exposure) in `.github/eval/RESULTS.md`
  with verbatim verdicts and notes; updated `.github/eval/NATIVE-REVIEW.md`
  status and `HANDOVER.md` counts. Six items now have 2 of 3 independent
  reviewers (T66 + r369, both page-only); Kaliber and Zeugenzeile have 1 full
  current-text reviewer (r369) plus T66's partial supplement; one more full
  independent non-owner reviewer is needed. Raw JSON kept privately in
  `out/b1-returns/`, not committed. Docs-only; no skill-content, manifest or
  version change.
- 2026-12-23: Corrected native-review independence accounting in
  `.github/eval/NATIVE-REVIEW.md`, `.github/eval/RESULTS.md`, `HANDOVER.md`
  and the genre-expansion research notes: the repository owner (R1) is not an
  independent reviewer for any item, not only `Kaliber`; T66 is the only
  independent reviewer to date (silent page-only; supplements partial), so
  every item needs two more independent non-owner reviewers. Docs-only; no
  skill-content change, no manifest or version change.
- 2026-12-23: Released 5.25.9: annotated tag `v5.25.9`, GitHub Release
  `Taktwerk 5.25.9` with `taktwerk-5.25.9.zip` (366,899 bytes, SHA-256
  `e6171335402edbb0cbaa2107ac04b3fa2302a3189f3efcdf9c9506b7f8cfa0ec`), and
  post-publish `npx skills add` check (1 skill, 42 files, version 5.25.9).
  Docs-only record; changes listed under 5.25.9.
- 2026-12-23: Fixed the hosted native-review page
  (`docs/native-review.html`, generator `.github/eval/human/make_native_review.py`,
  template `.github/eval/human/native-review.html`): `Technik §1 + §2` and
  `Technik §6` showed the raw English fixture notes instead of the German
  passages; they now show only the German rap texts, with the German rhyme
  claims and stress sketches in the collapsed help block. All eight items drop
  the English Suno metadata lines (`TITLE`/`STYLE`/`EXCLUDE`) and use German
  section tags; page title, footer and helper labels are German. No fixture,
  lyric, protocol or skill-content change.
- 2026-12-22: Released 5.25.8: annotated tag `v5.25.8`, GitHub Release
  `Taktwerk 5.25.8` with `taktwerk-5.25.8.zip` (364,490 bytes, SHA-256
  `7b239199018a09113289cbe97153924ee601574b3a25f3acc366e290352749d2`), and
  post-publish `npx skills add` check (1 skill, 42 files, version 5.25.8).
  Docs-only record; changes listed under 5.25.8.
- 2026-12-22: Released 5.25.7: annotated tag `v5.25.7`, GitHub Release
  `Taktwerk 5.25.7` with `taktwerk-5.25.7.zip` (363,696 bytes, SHA-256
  `7168477f9923378fac8e28818fec69bbd7b084d667767803bd7bfb137497039a`), and
  post-publish `npx skills add` check (1 skill, 42 files, version 5.25.7);
  existing releases/assets renamed and unflagged as pre-release.
- 2026-12-22: Released 5.25.6: annotated tag `v5.25.6`, pre-release GitHub
  Release with `taktwerk-beta-5.25.6.zip` (363,667 bytes, SHA-256
  `95a909c99aece263e8040afdaf28793f7931333d4ebbd8a5d6a63f5d0514d3e8`), and
  post-publish `npx skills add` check (1 skill, 42 files, version 5.25.6).
  Docs-only entry; no skill-content change.
- 2026-12-22: Released 5.25.5: annotated tag `v5.25.5`, pre-release GitHub
  Release with `taktwerk-beta-5.25.5.zip` (361,764 bytes, SHA-256
  `eecc217bfd119c154a710f68205692f7e3d1ce3e684778c13f24fba88ea5ad35`), and
  post-publish `npx skills add` check (1 skill, 42 files, version 5.25.5).
  Docs-only entry; no skill-content change.
- 2026-12-22: Released 5.25.4: annotated tag `v5.25.4` on `main`, pre-release
  GitHub Release with `taktwerk-beta-5.25.4.zip` (361,328 bytes, SHA-256
  `b33dca434ead0f2a3826c10c3d4f727606668f57c392704d83d5968ab7f9f625`), and
  post-publish `npx skills add` check (1 skill, 42 files, version 5.25.4).
  Docs-only entry; no skill-content change.
- 2026-12-22: Archived 172 frozen eval run records (`suite/samples`,
  `pilot/samples`, blind-test, behaviour and loading-gate outputs) from
  `.github/eval/` to the public `mettbrot0815/taktwerk-eval-records` repo;
  harness scripts, fixtures, templates and `RESULTS.md` stay in the product
  repo. No skill-content change.
- 2026-12-22: Collapsed status into the one-page `HANDOVER.md` and moved the
  old handover, `QUALITY-TODO.md`, `RESEARCH-TODO.md` and
  `RELEASE-READINESS.md` verbatim to `archive/`; added
  `portability (ubuntu-latest)` to the required ruleset checks and left macOS
  best-effort on main/manual runs. Docs/CI governance only; no skill-content
  change.
- 2026-12-22: Rewrote author and committer email metadata across all commits,
  branches and tags to the GitHub no-reply address (names preserved);
  remapped stale commit hashes in current docs, eval records and GitHub
  Releases. No skill-content change; old objects remain cached on GitHub until
  the owner's Support purge completes.
- 2026-12-22: CI speed: pip wheel caches keyed on the optional-tool lock files
  and `.github/ci-requirements.txt`, `--no-compile` for the optional-tool
  install (measured faster than compiling ~90 packages and importing only a
  few), and macOS portability on main pushes/manual runs (Ubuntu on PRs).
  Workflow/docs only; no skill-content change.
- 2026-12-22: Updated the GitHub repository description and README, pyproject
  and handover wording from "Suno v6" to the Suno v6 family (v6.1). Docs-only;
  no skill-content change.
- 2026-12-22: Recorded the 5.25.1 release (PR #184, tag `v5.25.1`, asset
  SHA-256) and post-release `npx skills add` verification in `HANDOVER.md`;
  annotated the v5.25.0 GitHub Release as superseded. Docs-only; no skill
  content change, no renders or credits.
- 2026-12-22: Refreshed repository history and published refs to remove
  private data; remapped stale commit hashes in current docs and eval records.
  Takedown details stay in owner-local records. No skill-content or
  package-asset change.

## 5.25.10 - 2026-12-23

Corrected the shipped native-review status in `references/known-issues.md` to
match the evidence ledger: the repository owner is not independent for any
item; independent records are T66 (silent page-only; Kaliber/Zeugenzeile
current-text supplements partial), r369 (page-only), and R-2026-12-20
(free-text own verdicts written down with AI help; role/region/read mode not
recorded); six items have three independent page/unspecified-read records with
open concerns, Kaliber/Zeugenzeile have two full records plus T66 partial; no
independent read-aloud/rap evidence exists and no further reviewers are
available for now. No fixture, example, method or checker change; manifest
refreshed; version 5.25.10.

## 5.25.9 - 2026-12-23

Audit remediation (P0 truth, consistency, checker and method conflicts; no
native, performance or human-listener evidence added, no credits spent):

- Evidence and method wording: positioned the blind A/B as a QUICK-arm 7/15
  pilot, made final-chorus changes conditional, marked performance beats as
  ear-only, softened over-absolute rhyme/mixing rules, fixed phonetic examples
  (`Tag/Takt` vowel length, `Stammtisch/nicht` coda, `lyke` -> `lyve`, open
  vowel examples, `is`/`ham`/`nich` register wording), and replaced negations
  inside four genre Style cards with positive cues.
- Truth and docs: added root `LICENSE` and `THIRD-PARTY.md`, dual-licence
  metadata, updated Cline/Windsurf/Codex host notes, clarified Suno upload,
  Free trial-download and MCP wording with dated source notes, documented the
  archived `gruut` upstream, updated update-check manifest wording, R2
  pre-registration wording, checklist count/tiers and privacy anonymisation.
- Checker and tools: fixed `check_song.py` syllabifier cases (`ay` diphthong,
  `Familie`/`Familien`, `Museen`, `Team`/`Beat`, `aero*`), fixed
  `pronunciation_sheet.py` number advice and mixed-case abbreviation reasons,
  handled embedded-NUL job paths in `check_jobs.py`, and gated
  `take_check.py` Whisper downloads behind `--allow-model-download` with
  `--model-revision` pinning.
- Evaluation and CI: guarded `make_blind.py` against empty input, used the
  actually drawn seed in `make_ab_packs.py`, widened local-path redaction and
  redacted error prints, hash-locked CI lint/tokenizer requirements with
  `--require-hashes`, and archived-register notes in active eval docs.

## 5.25.8 - 2026-12-22

Suno Premier read-only UI/MCP check over 5.25.6/5.25.7 (no renders, no credits
spent by us): confirmed the Premier picker and `allowed_models` included `v6`,
`v6-mini`, `v6-wild`, `v6.1` and `v6.1-wild` (one 2026-12-18 picker showed no
v6, tier unrecorded; verify your own picker). Max Mode's info label reads
"Costs 2x credits per song"; the Create button shows no per-submit price before
sending. Custom is labeled Advanced; fields showed Lyrics 0/5000, Styles
0/1000, Exclude maxlength 1000 (no counter); Edit Lyrics button showed only
"Edit lyrics"; Replace Section showed the selected 30 s range
(`01:22.5–01:52.5`) without a "10–30 s" label. Studio Clip Settings -> Pitch
accepts `-0.32` in the Semitones field (shows -32 cents); entering `-32` in the
Cents field flips to `+0.32` — use the Semitones field. Updated `suno.md`,
`known-issues.md`, `suno-workflows.md`, `sources.md`, README; manifest
refreshed; version 5.25.8. No code or checker behaviour changed.

## 5.25.7 - 2026-12-22

Beta-label removal over 5.25.6: Taktwerk is one unfinished project, not a beta
product. Removed the active-project beta framing from README (status badge
removed; "unfinished project" wording), `TESTING.md` (named `BETA.md` before),
`PACKAGE-README.md` (before `BETA-README.md`), `RELEASE.md`, `CONTRIBUTING.md`,
`AGENTS.md`, `HANDOVER.md`, the issue template (now `feedback.yml`, title
`[feedback]`), and the packaging script (`scripts/package_beta.py` ->
`scripts/package.py`, package output `dist/taktwerk-<version>.zip`).
`check_update.py` package-README alias and self-tests updated; manifest
refreshed. Historical archive, changelog entries and eval records keep their
historical wording; factual "Suno MCP (beta)" references remain. No checker
behaviour changed.

## 5.25.6 - 2026-12-22

Tuning-claim limit over 5.25.5, beta label intact. `check_song.py` now warns
when STYLE carries tuning/frequency claims (`432 Hz`/`440 Hz`/`444 Hz`/`528 Hz`,
`A=432`/`A=440`, `concert pitch`): prompt text is a style cue, not a tuning
control. Exact A=432 Hz needs a post pitch shift of about **-31.8 cents**
(`1200*log2(432/440) = -31.77`; ratio `432/440 = 0.981818`); `suno.md` and
`known-issues.md` document the math and paths (Studio Clip Settings -> Pitch in
semitones.cents on Premier/Platinum, help negative-value example still a
placeholder; otherwise a DAW; resampling to 98.18% speed also lengthens
~1.85%). `sources.md` records the official Studio pitch pages (checked
2026-12-22) and the third-party 20-generation no-retune report (low-medium
confidence); `docs/v6-1-chorus-stacking.md` calls the phrase a style cue, not a
tuning instruction. Manifest refreshed; no render or audio measurement claimed.

## 5.25.5 - 2026-12-22

Second-reader recovery fix over 5.25.4, beta label intact. Issue #200 reported
a DEEP second-reader subagent whose completed reply arrived truncated (tail
fields only, no `VERDICT`). `references/subagent-review.md` now treats a
completed reply missing `VERDICT` as pending, not as SHIP or skipped: ask the
same reader once to resend the report with every field, starting with
`VERDICT`, `HARD ERRORS` and `FIRST THREE FIXES`; only if the resend still
lacks `VERDICT` (or a host/provider error leaves no reply) fall back and
disclose `second reader skipped: truncated response` (or the failure reason).
The prompt asks for a compact report and never to omit those three fields;
`SKILL.md` carries the same rule (trimmed elsewhere to stay at the 5,000-token
body limit) and `metadata.manifest_sha256` is refreshed. No script behaviour
changed.

## 5.25.4 - 2026-12-22

Checker wording fix over 5.25.3, beta label intact. `check_song.py` no longer
warns when the `TITLE` does not appear in the lyric or in the chorus: title
placements are craft guidance (`references/craft.md`, `references/rap.md`), not
a rule, and title occurrences remain reported as the `title mentions`
statistic. `craft.md` now says conditional placement (if the hook uses the
title), `references/scripts.md` documents the stat, and
`scripts/check_rap_examples.py` drops its old title-warning exemption.
Manifest (`metadata.manifest_sha256`) refreshed for 5.25.4; no other checker
rules changed.

## 5.25.3 - 2026-12-22

Update-check hardening patch over `v5.25.2`, beta label intact. `SKILL.md`
metadata now carries `manifest_sha256`, a SHA-256 over every other shipped
file (relative path plus LF-normalised content; local venvs/caches,
`tools/espeak` and generated `INSTALL.txt` ignored; the beta-zip
`BETA-README.md` -> `README.md` rename maps to one path). `check_update.py`
compares it alongside version and `SKILL.md` in its single read-only GET, so
reference- or script-only changes at an equal version are detected;
`--manifest` prints the local hash (no network) after shipped-file edits and
`--self-test` fails when the field is stale. `validate_skill.py` verifies a
present manifest field, including in the extracted beta package. No new
network call, render or evidence claim.

## 5.25.2 - 2026-12-22

Audit-09 hardening patch over `v5.25.1`, beta label intact. The installable
skill now lives in `skills/taktwerk/` so `npx skills add mettbrot0815/taktwerk`
copies only that folder (no `.github/`, examples, handover or maintainer
scripts); `scripts/package_beta.py` builds the same allowlisted zip layout.
`flow_check.py` warns only on outliers more than 1.5 syllables/s outside the
profile target (band pinned by a self-test and the `example-de.txt` regression
instead of 39/40 warnings). `check_song.py` prunes everyday stock phrases
(`nicht nur`, `in mir`, `für immer`), adds calques (`ich erinnere das`, `das
macht Sinn`, `am Ende des Tages`), a `weil` verb-order check, two clichés and a
conservative dropped-umlaut list; `SKILL.md` documents `--verse-only` and
`--lyrics-only` for bare verses/16ers. Wizard Q3 is genre-aware, asks hardness
only for rap/rock, and gives English wording for Q2–Q5. Suno rows now match the
pricing page and FAQ checked 2026-12-22 (v6/v6.1/wild on paid tiers, picker
note with unrecorded tier), Max Mode is labelled 20 credits (reported), and
v6/v6.1 clean rates are labelled a lead rather than a result given the
human-heard crowd caveat; `sources.md` records sources and dates. Also:
`doctor.py` Windows-only advice on non-Windows hosts, `validate_skill.py
--project` paths, `check_update.py` upstream URL for the new layout, install
docs/manual clone routes, the stray quote in `examples/example-de.txt` and its
`jobs-example.json` sync, `RELEASE-READINESS.md` release line, the AGENTS.md
mailbox injection rule and checklist, and shortened privacy wording. No native,
performance or superiority claim; no renders or credits spent.

## 5.25.1 - 2026-12-22

Installability fix over `v5.25.0`, beta label intact. The 5.25.0 rewrite of the
`SKILL.md` frontmatter left the `compatibility` value unquoted with `Core
scripts: ...` inside it. A plain YAML scalar cannot contain `: `, so strict
parsers reject the whole file: `npx skills add mettbrot0815/taktwerk --agent
opencode --global` failed with `YAML parse error` (Skills CLI 1.12.1), while
`v5.24.0` installed cleanly in the same isolated check. Quote the value, teach
`validate_skill.py` to reject unquoted `: ` in top-level frontmatter plain
scalars with a self-test, bump `metadata.version` and `pyproject.toml` to
5.25.1, and rebuild the beta package. No body text, reference, checker or
optional-tool behaviour changed; body token counts stay 4,908 `cl100k_base` /
4,848 `o200k_base`. No native, performance or superiority claim.

## 5.25.0 - 2026-12-22

Trust and hardening beta patch over `v5.24.0`, beta label intact. Since
`v5.24.0`: feedback report form fixed (public-sharing warning, short excerpt,
consent, nonexistent label removed); every optional install, including DEEP
`gruut`, requires an explicit yes; private data redacted from current public
files (history refreshed 2026-12-22; see Unreleased);
clean-lead contradictions
and drift corrected; checker probes fixed and regression-tested (umlaut stems,
calques, word-boundary stock phrases, German compound number tokens, contextual
risk words, syllable fixes, stem/suffix echo labels, two-sided flow density,
`--rap` rejected by `rhyme_lab`/`flow_check`); README/SKILL claims narrowed to
short-list spot checks; `SKILL.md` trimmed to 350 lines / 4,908 `cl100k_base`
tokens with `validate_skill.py --tokens` in CI; `doctor.py` OS tiers and a
Linux/macOS portability CI job; beta package drops `CHANGELOG.md`;
`check_update.py` compares SKILL text at equal versions. No native-speaker
certification, no measured superiority claim and no performance verdict is
claimed; see `references/known-issues.md`.

- 2026-12-22: Hardening PR1: `.github/ISSUE_TEMPLATE/beta-feedback.yml` warns
  that issues are public, asks for one short redacted excerpt instead of a full
  lyric/package, records consent and drops the nonexistent `beta-feedback`
  label. `SKILL.md` and `setup_tools.py` require an explicit yes naming tool,
  pinned lock, target venv and network before any optional install (including
  DEEP `gruut`). Redacted third-party names/handles/mailbox from current public
  files and `.gitleaks.toml`; fixed clean-lead contradictions in
  `anti-slop.md`/`suno-workflows.md` and version/OS/offline drift in README,
  `BETA.md`, `BETA-README.md`, `RELEASE.md`, `references/known-issues.md`;
  `doctor.py` reports the support tier; CI adds an Ubuntu/macOS `portability`
  core job and wires doctor/pronunciation/setup self-tests; `package_beta.py`
  drops `CHANGELOG.md`; `check_update.py` treats differing upstream SKILL text
  at equal versions as an update; `validate_skill.py --tokens` checks 5,000
  `cl100k_base` tokens with `tiktoken==0.12.0` in CI. No renders or credits.
- 2026-12-22: Hardening PR2: `check_song.py` now catches common transliterated
  umlaut stems/prefixes (`zurueck`, `Bruecke`, `laeuft`, `haelt`, `Tuer`,
  `Uebung`, `Ausuebung`) without flagging `Quebec`/`blueberry`/`Dreieck`;
  expanded calques; word-boundary stock phrases (`Mein Mirko` no longer matches
  `in mir`); German compound number tokens (`dreihundertfünfzig`,
  `zweitausend`, `zwölfhundert`) for `--facts`; contextual risk phrases
  (`big room`, `wide chorus`) without flagging `big heart`/`living room`;
  syllable fixes (`Ruine`, `Museum`, `beenden`, `Familie`, `Money`, `Ocean`).
  `rhyme_lab.py` labels shared stems/suffixes/compound elements `stem`/`suffix`/
  `element` instead of `exact`; `flow_check.py` warns on under-density as well
  as over-density; both reject unknown `--rap` with exit 2. Added
  `references/scripts.md` and narrowed checker claims across README, BETA,
  references; self-tests cover the probes. No renders or credits.
- 2026-12-22: Hardening PR3: trimmed `SKILL.md` body to 18,815 chars / 350
  lines, 4,908 `cl100k_base` and 4,848 `o200k_base` tokens (chars/4 estimate
  4,703), keeping edit levels, rap minimum and script notes before the
  5,000-token mark; updated `references/known-issues.md` size bullet. Added the
  5.25.0 claims/evidence ledger, host tiers, positioning ("a careful,
  opinionated workflow"), freeze and promotion gates to `HANDOVER.md` and
  README. No renders or credits.
- 2026-12-22: Bumped `metadata.version` in `SKILL.md` and `pyproject.toml` to
  5.25.0, rebuilt the beta package without `CHANGELOG.md`, and ran the
  canonical checks plus a clean OpenCode install/load smoke check (see
  `HANDOVER.md` and `RELEASE.md`). No push, tag, release or ruleset change yet.
  No renders or credits.
- 2026-12-22: Easier human feedback. New
  `.github/eval/pilot/r2/make_listener_page.py` builds one self-contained
  listener page per round-2 pack (`T04.html`-`T06.html`, generated locally in
  `out/blind-test-r2/send/`, never committed): eligibility check, big A/B
  buttons, optional confidence and reason, one-tap save of the same `T0x.md`
  with only the answer block filled (stimuli byte-identical, `decode.py`
  unchanged), plus a copyable answer-block fallback. `session.html` now opens
  in the facilitator view (`Sitzungsleitung`), with a plain participant note,
  collapsed setup and the non-official quick round demoted behind the toggle;
  `docs/session.html` regenerated. Runbook/pre-reg got the matching notes
  (amendment 2026-12-22, before distribution). Eval tooling and docs only; no
  skill content change, no renders or credits.
- 2026-12-22: Added the Taktwerk brand assets in `docs/brand/`
  (`logo.png`, `logo.svg`, `banner.png`: metronome-T emblem with orange
  pendulum, Impact wordmark with orange block) and the banner in `README.md`.
  Docs-only; no skill content change, no renders or credits.
- 2026-12-22: Recorded the 5.24.0 release (PR #176, tag `v5.24.0`, asset
  SHA-256) in `HANDOVER.md`. Docs-only; no skill content change, no renders or
  credits.
- 2026-12-22: Recorded native-review return T66 (Hörer, Standarddeutsch;
  review dated 2026-12-20) in `.github/eval/RESULTS.md`: silent page-only read
  of all eight items; second reviewer on six items, quoted lines in `Kaliber`
  and `Zeugenzeile` match pre-revision text (recheck still open). Updated
  `NATIVE-REVIEW.md` status, `QUALITY-TODO.md`, `RESEARCH-TODO.md` and
  `HANDOVER.md`. Docs/eval record only; no skill content change, no renders or
  credits.
- 2026-12-22: Recorded T66's confirmation that the `Kaliber` and `Zeugenzeile`
  items were reviewed on the pre-revision text; re-review on the current page
  requested (the other six rows stand). Docs/eval record only; no skill
  content change, no renders or credits.
- 2026-12-22: Recorded T66's current-text supplements for `Kaliber` and
  `Zeugenzeile` (three detailed questions each, silent partial re-review) in
  `RESULTS.md` and updated B1 status in `NATIVE-REVIEW.md`, `QUALITY-TODO.md`,
  `RESEARCH-TODO.md` and `HANDOVER.md`: `Kaliber` 1/3 non-owner current-text
  reviewers, `Zeugenzeile` 2/3 independent. Docs/eval record only; no skill
  content change, no renders or credits.

## 5.24.0 - 2026-12-22

Verified beta maintenance release over `v5.23.2`, beta label intact. Since
`v5.23.2`: binding delivery/flow pass (`references/delivery.md`), the
hardness-meter and low/medium/high energy rework, checker warnings for
suspected style tags, v6.1 risk words, bare headers and breath-like tags, the
render gate for every generation, the version-2 full-package flow, repeated
DEEP evidence with every checker warning listed, `--rap` tolerated by
`flow_check.py` and `rhyme_lab.py`, and README/BETA-README updates. No
native-speaker certification, no measured superiority claim and no performance
verdict is claimed; see `references/known-issues.md`.

- 2026-12-22: Released 5.24.0: `metadata.version` and `pyproject.toml` bumped
  from the post-tag hold at 5.23.2; beta zip with clean-install test; tag and
  pre-release GitHub Release. No renders or credits.
- 2026-12-22: Recorded PR #173 and #174 in `HANDOVER.md` (Git state and next
  session header). Docs-only; no skill content change, no renders or credits.
- 2026-12-22: Updated `README.md` and `BETA-README.md` for the delivery pass,
  render gate, version-2 full-package flow, checker warnings and the `--rap`
  compatibility note. Docs-only; no skill content change, no renders or
  credits.
- 2026-12-22: Refreshed `HANDOVER.md` through PR #172 (Git state, mailbox
  recheck, render-gate/version-2 workflow, 2026-12-22 verification run).
  Docs-only; no skill content change, no renders or credits.
- 2026-12-22: Tightened render and version-2 guardrails and delivery UX:
  `SKILL.md` and `references/suno-workflows.md` now define the render gate for
  every generation (quote the user's fresh go, state the expected credits and
  generation count, record before → after and stop on a larger drop), the
  feedback → version 2 flow (name text vs style, edit level, re-fill every
  brief/package/generation box, re-check the full package including a pasted
  style prompt), and repeat the DEEP evidence block
  plus every checker warning on every version. `flow_check.py` and
  `rhyme_lab.py` accept `--rap` as a no-op so a copied `check_song.py` command
  runs; self-tests cover it. `metadata.version` stays `5.23.2` (post-tag rule).
  No renders or credits.
- 2026-12-22: Labeled the delivery-pass thresholds and hardness-meter anchors
  as editorial starting points, and reconciled the cue-free case with the
  checker: `delivery.md` §6/§7 now say explicitly that `check_song.py` warns on
  any full song with bare headers and that a deliberately uniform song states
  its one-line reason (D17) instead of adding a tag to silence the warning.
  `suno.md` hardness anchors labelled practice/judgement. `metadata.version`
  stays `5.23.2` (post-tag rule). No renders or credits.
- 2026-12-22: Refreshed `HANDOVER.md` through PR #169 (Git state, mailbox
  recheck, delivery reference and checker warnings, 2026-12-22 verification
  run, editorial-anchor open question). Docs-only; no skill content change, no
  renders or credits.
- 2026-12-22: Reworked the two colliding 1–5 scales. Wizard Q3's "Mood
  meter" in `references/suno.md` is now the **hardness meter** (track sound
  weight, 1 leise to 5 volle Härte, with a plain-language anchor per level; the
  feeling word stays the separate mood axis). The per-section delivery map in
  `references/delivery.md` replaces the undefined 1–5 energy numbers with
  anchored `low` / `medium` / `high` levels, relative to the track's hardness;
  `SKILL.md` (Q3, rap minimum), `references/audit-checklist.md` D17 and
  `references/sources.md` aligned. `metadata.version` stays `5.23.2` (post-tag
  rule). No renders or credits.
- 2026-12-21: Added the binding delivery/flow pass: new
  `references/delivery.md` (per-section pocket/energy/emotion map, pocket
  vocabulary, emphasis, breath, natural German speech contractions, Suno
  cue/formatting rules and limits), required in `SKILL.md` QUICK self-check,
  DEEP evidence, rap minimum and render packages; cross-linked in `rap.md`,
  `german-rap-quality.md`, `review.md`, `suno.md`, `suno-workflows.md`,
  `subagent-review.md`, `audit-checklist.md` (C21, D17–D20) and
  `known-issues.md`. `check_song.py` now warns on full songs whose section
  headers carry no delivery/arrangement cue and on breath-like unknown tags
  (`[breath]`, `[Pause]`) in headers or lyric lines, with self-tests.
  `metadata.version` stays `5.23.2` (post-tag rule). No renders or credits.
- 2026-12-21: Refreshed `HANDOVER.md` through PR #167: merged PR list, checker
  description for suspected style-tag/risk-word warnings, and the 2026-12-21
  verification plus temp package clean-install check. Docs-only; no renders or
  credits.
- 2026-12-21: Added suspected-tag and risk-word warnings to `check_song.py`:
  bracket style directions in lyrics (`[Style: ...]`, `[120 BPM]`, style word
  clusters) or inline in a lyric line, brackets in the STYLE field, unknown
  style-like section headers, and suspected v6.1 clean-lead risk words in STYLE
  (practice-based string heuristics, warnings only, never errors; the existing
  stacked-vocal cue warning takes precedence when it covers the same words).
  `references/suno.md` §4/§6, `references/known-issues.md` §3 and `SKILL.md`
  tell the agent to surface these warnings to the user; `check_jobs.py` and
  self-tests cover the new paths. `metadata.version` stays `5.23.2` (post-tag
  rule). No renders or credits.
- 2026-12-21: Removed the local Gmail mail-check tooling and its stored
  encrypted app-password file from `taktwerk-business/` (`gmail_auth.py`,
  `gmail_check.py`, `gmail.config.json`, `mail/`,
  `%LOCALAPPDATA%\Taktwerk\gmail.dat`) after the Agensi task was dropped; no
  local mailbox polling remains. The Google app password still has to be
  revoked by the owner. Docs-only note; no skill content change, no renders
  or credits.
- 2026-12-21: Added the B1 native-review ask to the tester handoff (private
  channel, issue #161, step 2b): a native German contact was asked to review
  the eight German rap texts as independent reviewer R2 (0/8 returned).
  `HANDOVER.md` and `RESEARCH-TODO.md` record the ask without naming the
  person. Docs-only; no skill content change, no renders or credits.
- 2026-12-21: Removed the test-only hard Exclude lists (owner decision
  2026-12-21). `references/suno.md` no longer prescribes a 178-char or core
  stacked-vocal Exclude list in the clean-lead protocol, §4, §7–§9; the genre
  cards drop their fixed `choir, crowd, …` Exclude defaults (opt-in stack
  notes stay); `check_song.py` stacking warnings no longer tell users to add
  that list. The 2026-12-18 controlled test still gave 0/6 clean with the
  expanded list, so it is recorded as a test setting, not a default;
  `references/known-issues.md`, `docs/v6-1-chorus-stacking.md`, `sources.md`
  and `HANDOVER.md` are updated to match. No renders or credits.
- 2026-12-21: Deferred the commercial track (Track C) until the owner brings
  the business topic up again: `RESEARCH-TODO.md` marks Track C deferred and
  moves the commercial items to "Parked, not queued", and `HANDOVER.md` records
  the deferral. Docs-only; no skill content change, no renders or credits.
- 2026-12-21: Dropped the Agensi mail-check and reply follow-up from the open
  tasks in `HANDOVER.md` and `RESEARCH-TODO.md` (owner decision 2026-12-21).
  Docs-only; no skill content change, no renders or credits.
- 2026-12-20: Simplified the hosted native-review page
  (`docs/native-review.html`, template `.github/eval/human/native-review.html`):
  per text one read-mode row, four quick verdicts (natural German, stress/flow,
  rhyme/annotations, sense), optional strongest/weakest line and one note; the
  detailed questions and annotation checks now sit in a collapsed help block.
  Shortened header/setup copy; export schema `version: 2` (`rhyme` + `note`
  replace the per-question fields). No fixture, protocol, verdict or skill
  content change; no renders or credits.
- 2026-12-19: Added the German translation
  `docs/genre-expansion-research-de.md` (including the questions for
  independent native readers in section 9) alongside the English research note. Docs only; no skill content
  change, renders or credits.
- 2026-12-19: Added `docs/genre-expansion-research.md`, a research note on
  expanding the genre library: current 36-card audit, repo history/process
  checks, catalog and market evidence, one-skill vs split-references vs
  separate-project options, and a proposed family split/evidence-label
  checklist. Linked from `RESEARCH-TODO.md` (parked item) and `HANDOVER.md`
  (open question 1). Research only; no skill content change, renders or
  credits.
- 2026-12-19: Recorded the post-merge eval follow-up on `09a57f8`: packaged
  `W13-2` loaded the skill (W13 now three clean skill-loaded samples across
  versions) while `W14-2` ran unassisted again and is preserved as non-method
  evidence (W14 stays at two clean samples); manual B14 passed routing/no mode
  line/no package but added a heading and an unrequested repeat note (noted
  excess); the DEEP second-reader check passed with a full `subagent` call
  whose `REVISE`/`HARD ERRORS: NONE` verdict was reported before delivery and
  no pending reader. Added `suite/samples/2026-12-19/`,
  `behaviour-2026-12-19/` and updated RESULTS/HANDOVER/QUALITY/RESEARCH docs.
  No skill content change, renders or credits.
- 2026-12-19: Added the dated startup-warning register: a compact
  critical-warning block near the top of `SKILL.md`, the shipped
  `references/known-issues.md` (model picker and v6.1 stacking, evidence gaps,
  checker limits, credit spend, platform, `SKILL.md` size warning and the
  maintainer mailbox limit), and a `doctor.py` preflight line that reports the
  register date. Added README/BETA-README pointers and the LLM-judge
  misalignment source row in `references/sources.md`. Workflow guidance only;
  no renderer change, no renders or credits.
- 2026-12-19: Merged the startup-warning register as PR #156 (`09a57f8`, CI
  green) and synced both OpenCode agents: the external tester agent pulled
  `b7d572e` -> `09a57f8`, reloaded the skill and confirmed
  `references/known-issues.md`, the `SKILL.md` top warning block and the
  `doctor.py` checked-date line. No renders or credits.
- 2026-12-19: Closed the private mailbox items (#5, #8, #9, #10 and unmerged
  proposals PR #6/#7) and removed stale branches from both repos (only `main`
  remains in each); refreshed the HANDOVER cursor to 0 open issues/PRs. No
  skill behaviour change, renders or credits.
- 2026-12-19: Fixed two workflow gaps found in a read-only skill probe:
  a direct request for just a hook, verse, 16er or chorus now takes the QUICK
  path without asking the mode line or running the wizard; DEEP must collect
  the second reader's verdict before delivery and otherwise discloses
  `second reader skipped: <reason>` in the evidence line instead of ending on
  a pending reader. Updated README, the review/craft references, eval behavior
  case B14 and HANDOVER triage/cursor; no render or credits.
- 2026-12-19: Synced both OpenCode agents on `main` `2610ead`: the external
  tester agent refreshed `65e20ca` -> `2610ead`, reloaded the skill and confirmed
  `docs/v6-1-chorus-stacking.md` §5, `references/suno.md` clean-lead protocol
  and link, `references/genres.md` risk words and `check_song.py --self-test`
  (mailbox #9 comment 00:48Z). Added an explicit v6.1 clean-lead /
  stadium-choir/hall guard pointer to the `SKILL.md` reference index and
  recorded the sync/cursor in `HANDOVER.md`. No behaviour change.
- 2026-12-18: Refreshed the live docs after PR #149 (`0acc33c`): `HANDOVER.md`
  git state and friend-loop refresh basis, mailbox recheck cursor at 19:45Z
  (no change), `QUALITY-TODO.md` evaluation status, B4 wording, Windows-only CI
  and B3 PR #148 references, and the `RESEARCH-TODO.md` B3 merge note. Docs
  only; no skill content change.
- 2026-12-18: Recorded no-spend Track C trademark/domain research in
  `RESEARCH-TODO.md` and refreshed `HANDOVER.md` after B3 PR #148: DPMA hits
  found through third-party tmdb.eu (`Taktwerk` nos. 3020262670970 and
  3020252503753, `TW TAKTWERK` no. 3020252520968, expired no. 3020140162334),
  existing businesses using the name/close spellings, and domain/DNS status.
  Facts for the owner's decision only - no legal conclusion, registration or
  spend; confirm on DPMA/EUIPO before deciding. Handover also records the
  packaged rerun outcomes (`W11` evaluated, four rerun slots unassisted, no
  native review or performance test). Docs only.
- 2026-12-18: Fixed the W08, W11 and W14 prompt wording defects in
  `.github/eval/GERMAN-RAP-QUALITY.md` (`1a58b6b`): W08 asks about the two
  quoted lines instead of four, W11 now includes the original draft it asks to
  review, W14 no longer calls bare lines "annotierten". Original sample
  `.prompt.txt` files keep v1 verbatim.
- 2026-12-18: Isolated package-zip suite calls also pass `--standalone`
  (`1142e2c`) because the shared background service ignores `XDG_CONFIG_HOME`
  and would load the maintainer install. Reran the 12 affected slots
  (`W06-1`, `W08-1..3`, `W11-1..3`, `W13-1..2`, `W14-1..3`) from
  `taktwerk-beta.zip` (SHA-256
  `E63C12EBF8889F57F759A4183BA620AAE69BF3DDA4361CD59099025ECA25BD41`);
  samples, prompts and metadata are under
  `.github/eval/suite/samples/2026-12-18-rerun/` with notes in `RESULTS.md`.
  All 12 exited 0 on attempt 1; 8 loaded the skill (all three W11 slots,
  `W06-1`, `W08-1`, `W08-3`, `W13-1`, `W14-3`), while `W08-2`, `W13-2`,
  `W14-1` and `W14-2` ran unassisted and are kept as non-method evidence. W11
  is now evaluated; W13 and W14 still have only two clean skill-loaded samples
  each across runs, and there is still no native review or performance test.
  Docs/eval only; no skill content change.
- 2026-12-18: Added the registered craft-suite runner
  (`.github/eval/suite/run_suite.py`, `--self-test`, CI step) and recorded all
  36 B3 samples for W03–W14 under `.github/eval/suite/samples/2026-12-18/`
  with the ledger filled in `.github/eval/RESULTS.md`. All 36 exited 0
  (`W14-1` retried once after a 1200 s timeout). Limits recorded: `W06-1`,
  `W13-1`, `W13-2` and `W14-3` ran unassisted (`skill_loaded: false`); the W11
  prompt omits its draft so all three slots are blocked; `W14-2` read
  repo-only eval files through the maintainer junction and is contaminated;
  W08/W14 wording defects noted. Docs/eval only; no skill content change.
- 2026-12-18: Removed local Windows user/temp paths from committed eval
  metadata (`loading-gate-2026-12-14/*/run-meta.json`, B4 pilot
  `run-meta.json`), lockfile header comments in `tools/locks/*.lock`, and
  updated the loading-gate/pilot docs to match. `run_pilot.py` and the suite
  runner now store read paths as portable labels (`skills/taktwerk/...`,
  `<workdir>/...`, `<external>/...`) and redact local paths in recorded error
  text, so future metadata cannot leak an owner path.
- 2026-12-18: Housekeeping only, no skill behaviour change. Added the
  per-session agent-mailbox check (owner-local; name not recorded in this public
  repo) and the
  `HANDOVER.md` pointer to `AGENTS.md`; refreshed `HANDOVER.md` to `main`
  `f735937` and the open reports items #5/#8/#9 plus the reports-repo
  protection limit; removed the pip ecosystems from `.github/dependabot.yml`
  (GitHub Actions stays monthly, majors off). Optional Python tool pins are
  exact and install from hash-verified `tools/locks/*.lock`; Dependabot saw
  only the direct requirements files, so its pip PRs left the lock behind and
  CI could not test them (PR #51 jsonlines reverted; PR #133 numpy closed
  because demucs 4.1.0/torch 2.2.2 predate the NumPy 2 C ABI). Refresh them
  manually by bumping direct pins and regenerating the affected locks. Decided
  the private reports mailbox stays private and unprotected on GitHub Free
  (branch protection 403 and read/triage collaborator roles 422 verified
  2026-12-18; making it public would expose friend local paths, Pro not
  purchased); documented in `HANDOVER.md` and the reports README.
- 2026-12-18: v6.1-only reality: own runs stacked stadium-choir/hall hooks on v6.1 (4/10
  clean after hardening vs 10/10 clean on v6); Suno's v6.1 FAQ still says v6
  remains in the model picker, but a live picker on 2026-12-18 showed no v6,
  and an independent 2026-12-16 v6.1-vs-v6 review also saw doubled
  single-singer lines and an unprompted crowd sound. `references/suno.md` no
  longer assumes v6 is selectable; it adds a v6.1 clean-lead protocol (positive
  solo dry target, chorus lift in instruments, risk-word avoidance, solo cue on
  drift sections, 178-char Exclude list, slider starting points, 2-4-batch stop
  rule, Replace Section/Song Editor repair, Studio Remove Effects note;
  non-Variety slider ranges and the rest of the workflow are labelled
  heuristics/unvalidated starting points, with the 4/10 result scoped to the
  combined R1 to R2 package change).
  `references/genres.md` cards are dry-first with deliberate stacks as opt-in
  bullets; `examples/example-de-pop.txt`, `examples/example-en.txt` and
  `examples/jobs-example.json` follow, and the example job packages now use
  `model: "v6.1"`. `check_jobs.py` stays model-neutral: a
  v6.1 label is not an error or warning, so deliberate stacked v6.1 songs and
  wild exploration packages still pass `--strict`.
- v6.1 chorus/hall stacking guard: `check_song.py` now warns (never errors)
  when STYLE carries `ad-libs`, when a stacking term (`doubled`,
  `double-tracked`, `harmony stack`, `layered harmonies`, `backing vocals`,
  `gang vocals`, `gang shouts`, `choir`, `crowd`, `call-and-response`) sits
  with `wide`/`hall`/`cathedral`/`cavernous` reverb, or when a
  chorus/hook/final-chorus header names a stack, hall reverb or `ad-libs` (also
  in `--lyrics-only` mode, where STYLE may be absent); `check_jobs.py` inherits
  the warnings and both self-tests cover them. Run evidence and the slider gap
  (R1/R2 not separately logged) are recorded in `docs/v6-1-chorus-stacking.md`.
- `check_jobs.py`: accept the `v6.1` and `v6.1-wild` model labels already
  listed in `references/suno.md` (previously job packages using them were
  rejected with `model 'v6.1' not one of ...`). The self-test now compares
  `check_jobs.MODELS` with the Suno model table in `references/suno.md`, so a
  documented model cannot be missing from the validator again.
- Published `v5.23.1`: annotated tag on `9c0c500`, pre-release GitHub
  Release, zip asset `taktwerk-beta-5.23.1.zip` (333,090 bytes, SHA-256
  `E761719FFDD5F74D7773F7FBBC0F16D6161A43E8B1370BCE7AF9587F2379063A`).
  Beta label intact. The `npx skills add` install check was not re-run for
  this release (stated in the release notes); the packaged-zip
  clean-install test is the installation evidence.

## 5.23.2 - 2026-12-15

Unreleased candidate. Third audit sweep over the 5.23.1 hardening:

- Audit cycle 20 (whole-tree review after cycle 19): session page simple-mode
  undo no longer pulls a vote from a finished round into the current queue,
  and the finish card names the real save button; delete-all also restores
  the default simple mode and survives blocked `localStorage`; refreshed
  embedded pairs/packs now clear the matching stale strict-session answers
  when their content actually changed. Platform support is now explicitly
  Windows-only: Linux and macOS are marked unsupported in `SKILL.md`, README,
  BETA, tool docs, AGENTS, HANDOVER and the CI matrix (`checks` runs on
  Windows only; `secret-scan` stays on GitHub's Ubuntu runner; the `Protect
  main` ruleset now requires only `checks (windows-latest)`). Stale docs
  aligned with the DEEP-default
  5-question wizard and the v5.23.2 tag: README quick start/second-reader
  wording, `craft.md` no-idea flow, `review.md` second-reader handoff,
  eval README behaviour/quality bar, RELEASE.md's canonical self-test list
  (now includes `score_rhyme_tool --self-test`, `make_session_page --self-test`
  and `--check`, and `take_check --self-test-align`), HANDOVER version/tag/
  CI state, BETA/BETA-README checks, and tool READMEs.
- B4 rhyme-claim experiment pre-registered and run for W02 (3 samples per arm,
  `opencode-go/deepseek-v4.1-flash`, same IPA rhyme-minimum rubric and bands).
  Amendment 1 before any usable sample: client timeouts were too short (model
  needed ~12 min reasoning); timed-out completed message discarded, timeout
  raised to 1200s for a fresh six-slot run. All six captured exit 0 (sessions
  audited, all matched saved text); arm A 0 over-claims/17 claims vs arm B
  2/14 (2/3 samples) → pre-registered band `signal` (exploratory n=3, not a
  quality claim). Side finding: `Posten/Kosten` is a valid rhyme; fixture/W14
  correction tracked separately. Evidence in
  `.github/eval/pilot/samples/2026-12-15-b4/`.
- Native review page: `docs/native-review.html` (generated from current
  fixtures by `.github/eval/human/make_native_review.py`, hosted alongside the
  session page) gives reviewers a phone-friendly German form with eight items,
  progress saving, and JSON/text export; CI runs `--self-test` and `--check`.
  `NATIVE-REVIEW.md` links it and records the three-independent-reviewer
  requirement (Kaliber needs three non-owner reviewers). Rules audit updated
  `AGENTS.md`/`RELEASE.md` (validate_skill self-test, CI secret-scan, post-tag
  version policy, canonical check list) and bumped the package `INSTALL.txt`
  to state Windows-only support.
- Reviewer-1 native-read follow-ups: revised flagged fixture lines in
  `Laufzettel` (1, 8), `Spätschicht` (8), `Kaliber` (21, 30), `Zeugenzeile`
  (21); synced `jobs-example.json`, `NATIVE-REVIEW.md` questions/status,
  `RESULTS.md` follow-up record and `RESEARCH-TODO.md` B2. Recheck by native
  reviewers remains pending.
- Handover refresh 2026-12-16: record current `main` `fe7d824`, PR #131
  `Posten/Kosten` correction status and verified run date.
- Factual correction from the B4 fact-check: `Posten` and `Kosten` both have
  short open /ɔ/ (`[ˈpɔstn̩]`, `[ˈkɔstn̩]`) and are a clean two-syllable
  internal rhyme on `[ɔstn̩]`; corrected `rap-technique-examples.md` §1/table,
  `GERMAN-RAP-QUALITY.md` W14 pass/fail, `NATIVE-REVIEW.md` and the hosted
  native-review question; retracted reviewer-1's confirmation of the old false
  non-rhyme claim pending recheck.
- `take_check.py` report verdict line: text and JSON reports now carry a
  `verdict` string that points at lines below full word match or states the
  measurement-only limit (never a pronunciation or take-quality verdict).
- Eval-tool docs and blind-key placement: `make_blind.py` now writes its key
  outside the packs folder by default (sibling `<out>-key/key.json`, or
  `--key-out`), refuses a key path inside the packs folder, cleans up an old
  in-folder `key.json`, and refuses an explicit `--out` folder containing
  anything other than previous blind packs; the ranking/human/pilot READMEs
  now name the current fixture path, required private `--seed`, and
  outside-form key path.
- `take_check.py` Demucs interpreter selection compares venv directories,
  not resolved interpreter files (POSIX venv symlinks conflated distinct
  venvs; junction aliases disagreed with `setup_tools.py`).
- Scoped `metadata.version` parsing skips YAML comment lines at any
  indentation and handles `version: # comment` / trailing `#pinned`.
- `check_song.py`: one shared chorus-line definition for the
  differs/identical warnings and the JSON final-chorus delta; the
  outside-chorus hook warning compares global counts (ties and
  chorus-majority hooks stay silent, mostly-outside hooks warn); decimal
  tokens with an all-zero fraction normalise to the integer (`3,0` -> `3`).
- Ranking scorer: arms-only keys (no `pairs`) score again when no pairs
  exist; cut evidence must carry the pack line's exact text and point at a
  lyric line, not a section header; falsy non-object pair cuts rejected.
- Eval loaders: signed ledger requires literal `true` sign-off and rejects
  unknown sample tags; blank pair words and whitespace-only tags rejected
  or skipped by name; CSV formula neutralisation covers NBSP/ZWSP/control
  prefixes; `rhyme_lab --index` caps directory entries too;
  `pronunciation_sheet.py` honours `--` as end-of-options.
- Fourth sweep over the same fixes: `--` also bounds flag parsing in
  `pronunciation_sheet.py`; Demucs interpreter identity survives aliased
  spellings; `attempts` provenance validated in the round-2 merge;
  unquoted `version: 1.2.3#x` is an invalid token again (YAML plain
  scalars keep their `#`); ranking cut checks require integer indexes and
  non-blank lyric lines; the hook warning only lets majority-inside chorus
  lines suppress it and stays off in verse-only mode; CSV neutralisation
  covers the full Unicode space/format prefix family.
- Fifth sweep: `merge_meta.py` normalizes a padded tag in the stored row
  itself, not just the dict key; both rhyme scorers reject interleaved
  invisible-only pair words; `take_check.py` interpreter identity also
  matches separator-less names resolved through PATH; `run_pilot.py`
  rejects invisible-only metadata fields and normalizes invisible-padded
  ones; an anchor row carrying an invalid truth label in the rhyme tool
  scorer now errors instead of silently leaving the denominator.
- Sixth sweep: `take_check.py` interpreter identity compares lexical venv
  directories (canonical-file equality alone conflated distinct POSIX
  venvs) and only claims identity for separator-less running names under
  the identical bare spelling; `merge_meta.py` normalizes
  invisible-padded tags, skips invisible-only ones, and stores deep copies
  so caller rows are never mutated or aliased; invisible stripping is a
  single-pass end scan everywhere and covers U+2061-U+206F/U+061C; a falsy
  truth label counts as no label for anchor template rows.
- Ninth sweep: interpreter identity compares grandparent (venv root) only
  for Scripts/bin layouts, so install-root executables match their
  directory aliases again while distinct venvs sharing one Scripts dir
  stay apart; `merge_meta.py` rejects rows whose keys collide after JSON
  stringification (duplicate JSON keys) instead of silently dropping a
  value on reload; anchor truth labels are classified type-first, so
  falsy/invisible-only labels count as blank for template rows while
  truthy invalid labels (and labels whose truthiness raises) are named
  in the error before word validation.
- Tenth sweep: the Scripts/bin grandparent gate now triggers when either
  side looks like Scripts/bin lexically or by resolved parent name, and
  only discriminates when a grandparent carries a `pyvenv.cfg` marker
  (install roots named `bin` stay exempt); the junction self-test gains a
  relocated-alias case; invalid truth labels that raise from `__eq__` or
  `__repr__` surface as named `ValueError`s via a safe-repr helper;
  stored rows with duplicate JSON keys are reported as such, not as
  unserializable.
- Suno v6.1 notes in `references/suno.md` (checked 2026-12-14 against the
  official announcement, with a `sources.md` row): better adherence to
  bracket production cues including duet pickup, longer/part-specific
  prompts followed better, clearer pronunciation as a reported claim to
  still verify by ear, and v6.1-wild's wider melodic variety. Ad-lib and
  bracket-cue guidance is explicitly opt-in per moment/track, never a
  default ingredient.
- Eleventh sweep: grandparent discrimination in `take_check.py` now
  fires when both sides are lexically Scripts/bin, or when the candidate
  claims a marked venv root - a renamed running-side segment no longer
  discriminates a Scripts-level alias of the same venv, and unmarked
  distinct Scripts roots still discriminate; `pyvenv.cfg` presence is
  tested with `.exists()`; the rhyme scorer validates label type before
  membership, so eq-spoofing labels cannot pass as a category.
- Twelfth sweep: the interpreter grandparent gate also fires on a
  renamed running-side venv claim (swapped spellings discriminate
  symmetrically for marked venvs), the `pyvenv.cfg` marker counts any
  created entry (`lexists`), and the rhyme scorer captures truth
  presence/label exactly once so split-mapping spoofs cannot smuggle a
  second label into the fallback path.
- Fourteenth sweep: plain-str normalization uses `str.__str__` (plain
  `str()` dispatches overridden `__str__`, which could spoof a label to
  "perfect" or leak a raising `__str__`); stratum and pair words are
  captured once and normalized the same way, and hostile row mappings
  fail with a named row-lookup `ValueError`.
- Fifteenth sweep: the rhyme scorer captures the row `id` inside the same
  guarded lookup (a raising `get("id")` now fails by name), error
  messages render rows via the safe-repr helper (a raising `__repr__` no
  longer defeats the `ValueError`), and label truthiness is read exactly
  once so stateful labels cannot leak on the second interrogation.
- Sixteenth sweep: row-field capture is split again — the id is captured
  and validated first (hostile `get("id")` still fails by name), then
  stratum/pair fields under the pair-named row-lookup wrap, so
  missing-id and duplicate errors are no longer masked by a hostile
  later field; `_safe_repr` plain-normalizes its result so a hostile
  `__format__` on a repr-returning subclass cannot defeat the error
  being built.
- Seventeenth sweep: plain-str normalization goes through a guarded
  `_plain_str` helper, so `__class__`-spoofed objects (which pass
  `isinstance(str)` but are not str storage, and made `str.__str__`
  raise `TypeError`) fail with the named validation errors for the id,
  stratum, pair words, and label alike instead of leaking.
- Eighteenth sweep: `_plain_str` guards its own `isinstance` (a raising
  `__class__` property must not leak past the guard that exists to catch
  it), the label path captures str-ness exactly once, and a label that
  claims `str` without str storage now fails closed by name instead of
  silently downgrading to the author's stratum.
- Thirteenth sweep: the renamed running-side venv claim now only
  discriminates when the candidate grandparent is meaningful (lexical
  Scripts/bin or itself marked), so a Scripts-level alias of the same
  marked venv matches again; the `pyvenv.cfg` marker counts only regular
  files again (dangling links/directories claim nothing); truth labels
  and stratum are normalized to plain `str` at capture, closing
  str-subclass eq spoofs and raising-strip stratum objects.
- Seventh sweep: `take_check.py` interpreter identity compares resolved
  parent directories (junction-aliased spellings of one venv now match,
  distinct shallow install dirs no longer collapse); anchor template
  rows skip only when their words are actually blank, so a
  present-but-blank truth label on a real pair errors by name; pair
  words are invisible-stripped before prediction; `merge_meta.py` rows
  that cannot be copied or serialized fail with a named `ValueError`;
  CSV neutralisation uses the full invisible-character set in both
  scorers.
- Eighth sweep: `take_check.py` interpreter identity also compares the
  resolved grandparent (venv root), so venvs sharing one resolved
  Scripts directory stay distinct while whole-venv junctions still
  match, and the junction self-test now runs on POSIX via symlinks;
  `merge_meta.py` wraps stored-row serialization failures by name and
  accepts non-string keys the way `merge()` writes them (canonical
  round-trip comparison); anchor template rows skip on any falsy or
  invisible-only present label, not just empty strings.
- DEEP tools default: gruut (G2P stress analysis) installs automatically
  on first DEEP use (`setup_tools.py --g2p gruut --yes`, small hashed
  lock, noted once in delivery); audio tools (librosa/whisper/demucs)
  stay opt-in for rendered-take analysis only, with one explicit yes
  because of download size. Text work never needs audio installs.
- Audit cycle 19 fixes (sweep of the post-5.23.2 diff): the session
  page's delete-all reset now also clears simple-mode votes and the embed
  fingerprint and restores the default mode; regenerated embedded
  datasets replace stored ones in returning browsers via fingerprint
  instead of pinning the first seed forever; the page generator refuses
  placeholder-carrying pack content and BOM/duplicate/ragged pairs CSVs
  fail loudly; `flow_check.py` text mode keeps `--bars` warnings on the
  no-lyrics path. All findings were hostile-edge/legacy cases; the
  <= 3.9 guard limit stays a documented residual (loud failure, never a
  silent pass).
- Explicit language is asked, not assumed: wizard Q5 now names
  "explizite Sprache ja/nein", and the brief/battle rules state that
  confrontational writing keeps the exact word its punchline needs
  (Hurensohn included when it fits) instead of euphemised politeness —
  clean only when the user said clean.
- Intros are not a default section: SKILL.md's shape rule and craft.md's
  rap-shape arithmetic now say an `[Intro]`/`[Outro]` is added only when it
  does a job nothing else does (most songs start at Verse 1 or the hook) —
  after friend-test songs kept opening with formulaic three-line fragment
  intros copied from the "standard shape" template.
- Second-reader verdicts are written in the language of the lyrics
  (German text → German verdict): the template previously never said so,
  and a test reader returned an English verdict on a German text, losing
  the idiom nuance the step exists for.
- Second-reader protocol aligned with the DEEP promise: the reader is the
  expected second look for DEEP new songs (not only reviews), run with the
  `subagent-review.md` prompt in full on the checker-clean text — the
  reference previously called it optional even in DEEP, and its return
  template had no hook/shape field, so a friend-test DEEP text got a
  self-narrowed language-and-wit reader on an intermediate draft that
  could not flag a premise-repeating hook or filler stanzas. The prompt
  now judges hook-as-claim, per-stanza change and unpaid props explicitly,
  and post-reader edits require a recheck or disclosure.
- DEEP evidence gate: a song package must now always state which
  references were read, whether the checker ran (result or skip reason),
  and the second-reader verdict or why none ran — previously both were
  required only "if one was run", so an agent could skip `rap.md`, the
  checker and the second reader with no trace in the delivery. After a
  friend-test text came back bad enough to ask whether the host used the
  skill at all, omission now has to be written down to happen.
- Python-version precondition made explicit: every core script exits 2
  with a clear "Python 3.12+ required" message on older interpreters
  instead of dying mid-run, `doctor.py` stays the gate (exit 1; postponed
  annotations let it report cleanly, and its gate is self-tested), and
  SKILL.md/BETA.md state the check-before-any-script rule including the
  Windows `py -3.12` path — after a friend's host resolved an older
  `python` than the 3.13 its tests ran under.
- First friend-test fixes (private reports mailbox): wizard questions are
  sequential by rule now — the mode line alone in its own message, one
  content question per message, a `craft.md` §1 move proposes material
  without answering the wizard, and QUICK asks at most one question (the
  missing subject) instead of replaying the DEEP list; `flow_check.py`
  exits 1 with `ERROR no lyrics` on empty/metadata-only input instead of
  a vacuous pass; the eval README's stale QUICK-default line aligned to
  DEEP (`BETA.md` was already correct in the published 5.23.2 zip — the
  reporter's copy predated the alignment).
- Ask before rendering: after delivering a draft or package the agent
  offers the next step (work on lyrics / work on style / render to Suno)
  and never generates or uploads unasked — a request to write is not a
  request to render, whatever the MCP tool's own go-ahead wording says.
- Suno MCP rendering mapping (`references/suno-workflows.md` §4, SKILL.md
  DEEP): `audio-create` Custom mode field-for-field (lyrics/style/title/
  negative_style/model/controls with the 0–100 → 0–1 slider conversion and
  grant-aware retries), never description-only for a validated package,
  with stored-style verification after generation — a friend's test render
  came back styles-less because the mapping was previously implicit.
- Token budget retiered in `validate_skill.py`: the Agent Skills ~5,000
  figure is a recommendation, not a cap (checked 2026-12-15 against the
  specification and Anthropic's own ~7,000-token skill bodies), so the
  validator now warns past ~5,000 chars/4 est. and errors only past
  ~8,000, keeping the 500-line rule as the hard guardrail. The estimate
  itself was already accurate (within ~3% of tiktoken on this file);
  the success line now reports the estimate.
- Mood meter in the wizard: question 3 now asks a fully-labelled 1–5
  intensity number (1 leise · 2 ruhig · 3 mittel · 4 hart · 5 volle Härte)
  plus an optional feeling word and the German-rap-only subgenre options;
  the number never enters the Style prompt — `references/suno.md` gained
  the translation table (vocal/drums/bass swaps per level, feeling-word
  mapping, research-backed valence/arousal split in `sources.md`).
- Wizard flip: DEEP is now the default for new songs. The mode question
  comes first on every new song (silence means DEEP), followed by at most
  four content questions (theme/speaker, mood/genre/tempo, hook sung-or-
  rapped + ad-libs yes/few/no, optional extras); the agent then works
  autonomously to a finished package. QUICK remains on explicit request.

## 5.23.1 - 2026-12-14

Validator hardening from the full-repo audit (Phases 1-3 of `RESEARCH-TODO.md`
were eval-tooling only; this release is the shipped-script half):

- `check_song.py`: duplicate TITLE/STYLE/EXCLUDE lines, field lines inside
  the lyric, and header values continued on the next line are now errors
  instead of silent overwrites; number tokens cover `einhundert`-style
  hundreds and normalise thousand separators (`1.000` -> `1000`); files over
  5 MiB are rejected with a named error.
- `check_jobs.py`: a `source` that leaves the package folder is an error
  (previously a warning that still read the file).
- `validate_skill.py`: gains `--self-test`; the version is read from
  frontmatter only, referenced files inside `references/` are checked, XML
  tags in the description are rejected, and an approximate body token count
  is reported.
- `pronunciation_sheet.py` exits 1 on unreadable input; `doctor.py` and
  `check_update.py` no longer traceback when `SKILL.md` is missing;
  `doctor.py` lists only self-test commands for scripts that are present.
- `rhyme_lab.py --index` no longer follows symlinks and caps the file count;
  `tools/audio/take_check.py` caps input size, reports corrupt audio as a
  one-line error, and its self-test fails when librosa is missing.
- Ranking/pack builders refuse corrupting inputs (slug ids, string lines,
  fence-bound examples, `\u003c` payload escaping), write blinding keys
  outside the distributable form folder, and `ranking_form.py` honours
  `--out`, falls back to a built form only when building fails, and no
  longer claims the beta zip ships a form it does not ship.
- `rhyme_lab.py`: groups now separate stress levels (a secondary-stress match
  is labelled weaker, never merged into the primary group), the report prints
  pairwise `compare()` verdicts and word-building echo hints (stem/suffix/
  compound element, landed from `fix/rhyme-gold-and-echo`), and JSON groups
  carry `stress` and `relations`.
- Lean/install: historical audits moved out of the shipped references,
  duplicated style rules single-sourced, `SKILL.md` trimmed under the
  5,000-token budget (validator-enforced), installs pointed at the beta
  zip instead of hand-copying a repo folder, the portable eSpeak DLL is
  hash-verified before trust, `doctor.py` probes the venv without executing
  its interpreter, and four redundant branch pointers were deleted.
- Hook craft upgraded from the 2026-12-14 research pass: `craft.md` Gate 3
  gains a candidate-generation and singability-test workflow, contiguous
  repetition, sung-vs-spoken hook budgets and placement/payoff rules;
  `rap.md` hooks and the SKILL.md chorus rules say the same in short form.
  `check_song.py` warns when a sung chorus is denser than its verses, when
  chorus line lengths vary widely, and when the title never reaches the
  chorus. Sources recorded in `references/sources.md`.
- `check_update.py` accepts only https URLs (no `file://` or plaintext LAN
  fetches through the one opt-in network call).
- Supply chain: optional-tool installs now go through per-group hashed
  lockfiles in `tools/locks/` (generated with `uv pip compile` from the
  exact direct pins, the single source), used with `--require-hashes` by
  `setup_tools.py` and CI. Confirmation precedes any download; the eSpeak
  download is timed and size-capped. GitHub Actions and pre-commit hooks
  are pinned by commit SHA, checkout does not persist credentials, a
  gitleaks job runs in CI, and Dependabot covers the pip files.

- Render check (`tools/audio/take_check.py`): word-level lyric alignment
  (`--align`, probability-gated with uncertain tokens counted separately),
  optional Demucs vocal separation (`--separate`) in its own venv
  (`tools/.venv-separate`, since torch 2.2.2 needs NumPy 1.x while the main
  venv keeps NumPy 2.x), a vocal-active share over the separated stem, and a
  model-free `--self-test-align`. On the `Zwei Mieter - Noir` pair with
  large-v3-turbo on separated vocals: 94.0% / 93.1% confident lyric tokens,
  against the recorded 94.4% / 95.5% reference pipeline.
- Hashed lockfiles renamed `tools/locks/*.txt` -> `*.lock` so Dependabot
  proposes direct-pin bumps only; generated lock contents are no longer
  scanned as requirements.
- Second full audit sweep (core and eval tooling): scoped
  `metadata.version` parsing in `validate_skill.py`, `doctor.py`,
  `check_update.py` and `package_beta.py`; decimal number tokens keep
  fraction leading zeros (`3,05` != `3,5`) and normalise thousand+decimal
  forms; HTTPS-only redirect following (relative Locations resolved) in the
  update check and the eSpeak download; bounded `rhyme_lab` echo scan and
  `--index` walk; ranking scorer key-coverage and cut-bound checks;
  ledger/metadata shape validation with named errors throughout.

- Published `v5.23.0`: annotated tag on `8ea7c12`, pre-release GitHub
  Release, zip asset `taktwerk-beta-5.23.0.zip` (194,552 bytes, SHA-256
  `CFD298C255B8A1DAB61CF5AB1C2BFA5961EC7F2F68FA30E39DD766B273EB8AC9`).
  `HANDOVER.md` and `RESEARCH-TODO.md` record the tag and release. No skill file
  changed.

## 5.23.0 - 2026-12-14

Package scope change: the shipped skill is the method and the checkers, not an
example pack.

- The package no longer ships `examples/`, `ranking.html`, `ranking_form.py` or
  `check_rap_examples.py`. The example lyrics and render fixtures stay in the
  repository as regression and evaluation material. `SKILL.md` loses the ranking
  section and no longer lists `examples/` as a reference; `BETA.md`,
  `BETA-README.md`, `INSTALL.txt` and the package allowlist follow. The DEEP
  audit checklist is the review instrument.
- `LICENSE`: the Python files under `tools/` are now explicitly MIT; the CC BY
  paragraph still covers the Markdown there.
- `examples/README.md`: point the teaching-draft row at
  `.github/eval/fixtures/rap-examples.md`, note that fixtures are repository-only,
  and stop implying they ship. `references/suno-workflows.md` says the worked job
  package is repository material.
- `BETA.md`: privacy section now names the one opt-in read-only update GET.
- Audio: `take_check.py` now defaults to `base` instead of `tiny` (tiny loops on
  sung German over a beat) and transcribes with beam 5 plus VAD; README and
  docstring updated. Optional tool only, no core change.
- Refresh `HANDOVER.md` to 5.22.5: current release line, the measured Noir pair,
  the resolved model default and the `RESEARCH-TODO.md` pointer.
- Add `RESEARCH-TODO.md`: full open-work inventory in four tracks (render tool,
  native/eval evidence, commercial, release debt) plus what blocks on the owner.
  Sweep found 21 beta zips but no tags or GitHub releases, `RELEASE-READINESS.md`
  stuck at 5.11.9 and `HANDOVER.md` naming 5.17.0 as current. Docs only; no
  skill file changed.
- Render evidence: one matched Suno pair (`Zwei Mieter — Noir`, take 1 and 2,
  v6, 86 BPM) analysed with Demucs + Whisper large-v3-turbo and cross-checked
  against a Descript transcript. Word match 94.4/95.5 % (Whisper) and
  98.6/96.1 % (Descript); both takes sing the text in order. The one open line
  is resolved by the owner's ear: „und ich wohn dazwischen“ is audible at both
  hook ends in take 2, so Descript's omission was segmentation, not a Suno cut.
  Recorded in `QUALITY-TODO.md`; no skill file changed.

## 5.22.5 - 2026-12-13

Records the second run on the approved text, and what it caught.

- Run one: 3 FAILs — missing `[End]`, a verse-length spread, repeated `doch`.
- Run two: 3 FAILs — the same blocker, the same `doch`, and a real missing
  preposition (`während euch der Nächste vorüberzieht`; Duden lists
  `an jemandem vorüberziehen`) that run one had missed.
- Consequence for use: the tier-B verdict is stable, a craft item can vary by one
  between runs. Treat a single craft FAIL as a question, and approve nothing on
  one run alone.
- Clean example text: 0 FAILs on 5.22.4, which closes the false-positive chase.

## 5.22.4 - 2026-12-13

Names the traps and scopes the last genre-blind item.

- An independent audit of the same 305-character example produced 2 FAILs and
  no blocker. It counted images again (item-wide, not model-specific) and
  flagged D3 on a sung verse with a 12/8 syllable spread.
- **D3** is now genre-aware: +/-3 syllables is a rap rule; in sung genres the
  melody phrase decides.
- New **"Common misreadings"** section, read before the tiers: no closing tags,
  "at least one" means presence, D3/D4 are genre-aware, E4 needs a stated rhyme,
  the brief overrides defaults, N/A beats a guess.
- Calibration record covers six runs.

## 5.22.3 - 2026-12-13

Removes two phantom FAILs from the checklist.

- A fifth calibration run on a 305-character indie-pop example produced 2 FAILs,
  both caused by wording, none by the text.
- **A4** said a tag "opens and closes" and a model invented `[/Verse]`. Suno has
  no closing-tag syntax; the item now says so. This was a phantom blocker.
- **F2** said "one concrete detail per verse" and a model counted images. It is
  now "at least one", presence rather than count.
- Calibration record covers five texts.

## 5.22.2 - 2026-12-13

Adds the context rule and stops the list from overriding the brief.

- A fourth calibration run on a synthetic indie-pop text with full context
  produced 2 FAILs and no blocker. One was fair (a filler that restated the word
  before it); one was wrong (G7 failed the final-chorus turn the brief had asked
  for).
- New section "Context the audit needs": items that cannot be judged from the
  lyric alone are N/A, never guessed, with the items listed by package, brief and
  music.
- New rule: **the brief overrides a craft default**. A verbatim final chorus, an
  unrhymed pre-chorus, a long line or a labelled near rhyme that the brief asked
  for is a PASS with a note.
- G7 is now "no unplanned information": a briefed turn is not new information.
- Calibration record covers four texts.

## 5.22.1 - 2026-12-13

Scopes four checklist items after a third calibration run.

- A slow acoustic song produced 9 FAILs from a model applying the list: two real
  (a parenthetical cue that Suno would sing, a case error in „das graue Stahl“),
  three stretched past their scope, four from D4's rap threshold applied to a
  sung genre.
- D4 is now relative to the section median, with the 60-character figure limited
  to rap at 90 BPM or faster.
- A5 names the parentheses rule: `(...)` is sung, so a cue belongs in a bracketed
  header.
- F2 applies to verses only; E4 only to a stated rhyme; G6 allows a deliberate
  verbatim repeat; C10 points case and adjective errors to C4/C15.
- "One defect gets one ID" added to the reporting rules.
- Calibration record now covers three texts, not two.

## 5.22.0 - 2026-12-13

Adds a repeatable audit: 109 testable checks, no examples, no score.

- `references/audit-checklist.md`: 13 blockers, 93 craft checks, 3 ear questions
  across package and length, structure, German naturalness, prosody and flow,
  rhyme, image and meaning, hook, slop, and claims. Every item has a concrete
  test; FAILs are reported as `ID + bar + quoted words`.
- Wired into DEEP only, so it costs nothing until a full audit is asked for.
- Calibrated on two real texts. A 5,467-character lyric got 11 FAILs including
  the length blocker; the 4,057-character lyric approved by ear got 3, one of
  them a true blocker (missing `[End]`). The list did not drown the good text.
- Replaces the teaching role the example passages used to carry: the skill now
  ships criteria, not sample verse.

## 5.21.0 - 2026-12-13

The skill ships the method, not uncertified example lyrics.

- `references/rap-examples.md` and `references/rap-technique-examples.md` move to
  `.github/eval/fixtures/`. They stay in the repository as evaluation material
  and are no longer packaged or presented as teaching models.
- Reason: they are not native-certified, the certification is blocked, and an
  uncertified passage anchors whatever it contains. The method - checks, gates,
  diagnostics, anti-slop - is the defensible part; sample lyrics are the
  commodity part.
- `references/rap.md` keeps the technique and drops the pointers to the moved
  files; `SKILL.md`'s file map says where the fixtures live and that they are not
  models.
- `scripts/check_rap_examples.py` reads the fixture path and fails with a clear
  message in an installed copy, where the fixture does not exist.
- `QUALITY-TODO.md`: native review now gates shipping an example again, not the
  next release.
- Reversal test, if the examples are ever wanted back: 8 prompts with and without
  them, blind, three readers; reinstate only if the example-free version loses.

## 5.20.1 - 2026-12-13

Keeps a long track under the field ceiling instead of at it.

- Test: with 5.20.0 and a 4,000–5,000 brief, a no-tools model wrote 90 lines /
  **5,152 characters** — over the 5,000 limit, so the text would be rejected or
  clipped. The shape line claimed 4,785 because it ignored tags and line breaks.
- The long row is now **78–82 lines, ~4,500**, not 88 lines / ~4,800. Aim at the
  middle of a range, never the top.
- The handback estimate adds 150 for tags and line breaks; the `craft.md` table is
  recalibrated to the four measured runs (~55 characters per line before tags).
- 5.20.0's precedence rule is unchanged: a user-named length still wins.

## 5.20.0 - 2026-12-13

An explicit length from the user overrides the default band.

- Bug, found in a shared browser session: asked for 4,000–5,000 characters, the
  model cut to ~2,700 because `SKILL.md` named 1,200–2,500 and never said a
  user's number wins. The same session then wrote 4,077 when told the range
  directly, so the model was capable; the instruction was wrong.
- `SKILL.md` step 5: a user's length wins, up to the 5,000 ceiling. Say once that
  renders above ~3,000 rush, then write to their range. Never cut back to the
  default after they asked for length.
- "Frame and shape": 12-bar verses are the default only when no length is named.
  A 4,000–5,000 request gets the long shape — three 16s, full hooks, intro,
  outro, ~80–90 lines.
- `references/craft.md` gains that row at ~4,800; `suno.md` says the same.

## 5.19.1 - 2026-12-13

Calibrates the shape line against the third test.

- The model counted 48 lines for a 51-line text: the `[End]` block was left out.
  The handback now says to count every vocal line, `[End]` included.
- The multiplier was 50; three test texts measured 50.2, 53.8 and 51.1 characters
  per line before tags and newlines. It is now 55, so a 48-line estimate reads
  ~2,600 instead of ~2,400 and errs high rather than low.
- 72 bars is ~3,900, not 3,850.

## 5.19.0 - 2026-12-13

Makes the length a shape a writer can state, not a count a model cannot do.

- Tested: a no-tools model given "three verses plus hook" wrote 63 lines /
  3,287 characters under 5.17.1, and 52 lines / 2,905 under 5.18.1. The bar
  budget cut 12 %, but the required length line was never emitted.
- The handback now asks for the **shape**, not a character count:
  `3 verses x 12 + 3 hooks x 4 = 48 lines, ~2,400 characters`. The same model
  claimed 48 lines for a 52-line text, so a self-counted character figure is not
  trustworthy; a shape is.
- "Three verses" now means **12 bars each**, not 16. The `craft.md` table adds
  that row at ~2,600 characters and keeps 3 x 16 at ~3,850, rushed.
- A request for three 16s gets the cost named and an offer of two verses.

## 5.18.2 - 2026-12-13

Corrects the length arithmetic and records the mode line in the eval.

- 56 bars at ~53 characters is 2,968 before tags and newlines, and the checker
  counts both: the figure is **~3,000**, not 2,900, in `SKILL.md` and the
  `craft.md` table. 72 bars is ~3,850.
- The handback says how to estimate: about 50 characters per German rap line.
- `.github/eval/README.md` records that the mode line is the expected first
  action since 5.18.0 and is not an extra question.

## 5.18.1 - 2026-12-13

Makes the length budget something a writer can apply without a counter.

- `SKILL.md` "Frame and shape" now costs the structure in bars: 2 verses x 16 +
  3 hooks x 8 is about 2,900 characters in German rap, a third 16er adds about
  850. Asking for three verses gets the cost and an offer of two, not 72 bars
  written silently.
- The handback requires a length line — `48 lines, ~2,400 characters` — marked
  as an estimate when no checker ran, so an overshoot is visible before the text
  goes into Suno.
- `references/craft.md` adds characters to the bar table and a shape-to-render
  table: 16er clean, 56 bars at the rushing edge, 72 bars rushed.
- Measured on the four example lyrics at about 53 characters per German rap line.

## 5.18.0 - 2026-12-13

The wizard asks for the mode before it writes.

- `SKILL.md` opens with one line: `QUICK (one draft, one self-check) or DEEP
  (references, checker, second reader)?`, with QUICK named as the default.
- The question is skipped when the request already settles it: `prüf`, `check`,
  `review`, `audit` is DEEP; `schreib`, `improve`, `mach` is QUICK.
- Silence or "egal" means QUICK. The mode line does not count against the three
  content questions.
- README, HANDOVER, BETA and `craft.md` say the same thing, so the documented
  contract and the file agree.

## 5.17.1 - 2026-12-13

States the Suno lyric ceiling where a writer will see it.

- `SKILL.md` step 5 now names the **5,000-character** hard limit, the ~850-word
  equivalent and the 3,000-character warning. The entry point previously gave
  only the 1,200–2,500 soft target, so a draft could meet the brief and still be
  rejected by the field. The limit is characters, not words.
- `references/craft.md` puts the ceiling into the bar budget and says how to cut
  to it: whole bars at block endings, not a word from every line.
- `references/suno.md` adds the words-per-character estimate measured on the
  four example lyrics.
- `references/sources.md` re-checks the limit against three independent 2026
  sources; Suno still publishes no table.

## 5.17.0 - 2026-12-13

Adds a per-item rating battery to the validation form.

- Each item now asks for naturalness, craft, voice and memorability (1–5) next
  to topic interest, so two testers still produce a usable per-item profile.
- The summary adds a Ratings table; `summary.csv` carries each mean.
- With fewer than four testers the summary says: descriptive only.
- The runbook gains a small-n section for two testers.
- Eval tooling only; no skill or checker change.

## 5.16.0 - 2026-12-13

Adds weakest-line capture to the A/B side of the ranking form and pair-cut
counts to the scorer, so Session 3 can report which line a listener would cut
from each arm. Eval tooling only; no skill or checker change.

## 5.15.0 - 2026-12-13

Makes the human validation measure the right things.

- Ranking form: adds a separate **topic interest** rating (1–5), so rank and
  subject appeal can be read apart. The instructions say to rank execution, not
  topic.
- `make_pairs_pack.py`: builds a blind same-brief A/B pack from a JSON spec,
  randomizes A/B, and writes a hidden `key.json`.
- `score_rankings.py`: reports topic means and, with `--key`, maps A/B back to
  arms and adds an Arms table.
- Rhyme set: adds a `stratum` column and `check_rhyme_set.py`, which warns when
  the six labels are unbalanced. The 50 anchors are regression, not the
  measurement sample.
- Runbook: three questions, three methods; the example ranking is calibration,
  the same-brief A/B is the quality gate.

## 5.14.0 - 2026-12-13

Adds the "start the ranking" path for an installed skill, easier export, and the
human validation runbook.

- `scripts/ranking_form.py`: finds the prebuilt `ranking.html` in the beta zip,
  builds one from the current examples in a git/CLI install, or uses a previous
  `dist/ranking` build. Prints the path and `file://` URL; `--json`, `--out`,
  `--open`, `--self-test`.
- Adds `.github/eval/ranking/`: the self-contained ranking form, the examples
  pack builder and the stdlib scorer used by the start-the-ranking path.
- `SKILL.md` now tells the agent to run it when the user says "start the
  ranking", "rank the examples" or asks for the tester form.
- `rank.html`: adds **Teilen** (Web Share) and **JSON kopieren** next to the
  JSON download.
- `.github/eval/human/`: the one-time three-session runbook, the six-label rhyme
  rubric, 50 anchor pairs, two label templates, `adjudication.csv` and a
  Cohen's-kappa scorer.
- The beta zip ships `ranking_form.py`; `doctor.py` treats it as a core file;
  CI runs its offline self-test.

## 5.13.2 - 2026-12-13

Ships the tester ranking form in the beta zip. `package_beta.py` now generates
`ranking.html` from the current teaching examples, and `INSTALL.txt` points at
it. Documentation and packaging only; no skill, craft or checker change.

## 5.13.1 - 2026-12-13

Documents the update path where testers see it: the package README now has an
**Updating** section for zip, Skills CLI and git installs, and `INSTALL.txt`
says to replace the whole folder. No skill, craft or checker behaviour change.

## 5.13.0 - 2026-12-13

Adds an opt-in, read-only update check and documents the installer's update
path. The core stays offline by default; this is the core's only network call,
and it never downloads or installs anything.

- `scripts/check_update.py`: compares `metadata.version` with `SKILL.md` on
  `main`, reports current, update or ahead, and supports `--json`, `--timeout`,
  `--url` and `--self-test`. Exit 0 = current/ahead, 1 = update, 2 = could not
  check.
- Documents `npx skills check` and `npx skills update` in `README.md` and
  `BETA.md`, with the symlink/junction caveat: use `git pull` for a dev
  checkout, because the installer tracks a content hash.
- `doctor.py` treats the script as a core file; the beta package ships it; CI
  runs its offline self-test.

## 5.12.0 - 2026-12-13

Closes the mechanical Phase 0 findings of the 2026-12-13 audit and puts the
decisive rap rules where a run cannot miss them. The checker now reports lyrics
after `[End]`; `SKILL.md` carries a rap minimum; the pilot record no longer
claims a baseline check that was not run. The Kaliber craft lines stay open for
native review.

- `check_song.py` reports any non-empty line after `[End]` — an error in song
  mode, a warning in `--lyrics-only`/`--verse-only` — with a self-test. The line
  was previously dropped from the analysis without a word. The `in mir` reflex
  is now flagged as a possible stock phrase, so a named anti-slop mechanism gets
  a mechanical warning instead of passing unremarked.
- Removes the stray `Ich geh.` after `[End]` from `examples/example-de.txt` and
  `examples/jobs-example.json`.
- Fixes `weggesieht` to `wegsieht` in the `Laufzettel` craft note.
- Adds a **Rap minimum** block to `SKILL.md` (bars, primary stress, stem and
  suffix echoes, honest rhyme labels, one good and one weak pair), makes reading
  `references/rap.md` a required first step, and states that a brief asking for
  rhyme analysis overrides QUICK's limit on unrequested rhyme reports.
- Adds the stem-echo / `Suffixreim` rule to `references/rap.md` and a
  contents list to every reference over 100 lines.
- `run_pilot.py` records the path of every `read` in `run-meta.json`; the pilot
  README no longer explains the slow W02 slot as reference reading.
- Corrects `.github/eval/RESULTS.md`: the W02 arm-A runs read no reference file,
  and only A1 and A3 were rhyme-crosschecked, so the baseline is unverified, not
  clean. Updates `QUALITY-TODO.md` and the fixture audit to match.
- Adds `RELEASE.md`, a reusable release checklist with the evidence classes
  (automated, mechanical, editorial, native, performance), the clean-install
  package test and the publish/verify steps. The version-specific status stays in
  `QUALITY-TODO.md`.
- Fixes the two files that made `pre-commit run --all-files` fail on `main`
  (missing final newline in `.github/eval/README.md`, trailing blank line in
  `.github/eval/RESULTS.md`). The hook was already configured; the tree was not
  clean against it.
- Links `RELEASE.md` from `README.md`, `HANDOVER.md` and `AGENTS.md`.
- Adds `.github/eval/pilot/`: a matched Taktwerk-vs-neutral-baseline runner, a
  blind-pack builder and the judge brief, plus the 2026-12-11 W01/W02 samples,
  prompts, key and both blind reads. Eval tooling and evidence only; no skill,
  craft or checker behaviour change.
- Adds `.github/eval/NATIVE-REVIEW.md`, the prepared native-review packet, so a
  later result can name a reviewer, a date and a verdict instead of an
  assumption. No reviewer has been recruited and no verdict is recorded.
- Adds `RELEASE-READINESS.md`, the filled-in readiness report for 5.11.9, and
  lists it in `LICENSE`.
- Ends the pilot tool's sample, prompt and key files with a newline, so
  `pre-commit run --all-files` is clean on a Windows checkout too.

## 5.11.9 - 2026-12-11

Clarifies that mechanical validation is optional: a lyric is no longer described
as "validated before credits are spent". QUICK returns Suno-formatted text and
runs no checker; the checker is available on request or in DEEP. Follow-up to
the 5.11.8 QUICK/DEEP documentation alignment; no craft or checker behaviour
changes.

## 5.11.8 - 2026-12-11

Aligns the documentation with the QUICK/DEEP contract: QUICK is the default for
ordinary writing and runs no checker or second reader by default, while DEEP
runs only on an explicit review, audit, benchmark or technical-validation
request or when the user names DEEP. A complex or risky task gets a DEEP
recommendation, not an automatic escalation. Updates `SKILL.md`, the review,
craft and genre references, the evaluation rules, the beta documentation and the
handover to state the same contract. Documentation and evaluation alignment
only; no new craft rules and no checker behaviour changes.

## 5.11.7 - 2026-12-11

Corrects the technical boom-bap teaching example: the `-gerechnet` suffix echo is no longer mislabelled as a rhyme because the prefixes carry lexical stress. Adds a genuine `Kunden/Stunden` two-syllable internal rhyme and a `Bericht/Gesicht` end rhyme, corrects the false `Posten/Kosten` rhyme claim in the technique examples and W14, and classifies `Spalte/halte` as a two-syllable internal rhyme, and aligns W02 with stress-aware rhyme evidence, and sharpens the battle example's final cue-dependent punchline.

## 5.11.6 - 2026-12-11

Adds a technical German boom-bap teaching candidate with two explicitly audited sound devices, a lexical-stress sketch and an adversarial rhyme-first contrast. Strengthens W02 to require accurate phonetic spans rather than inflated multi labels. Native review and performance remain pending.

## 5.11.5 - 2026-12-11

Corrects the skill's example-mode description to match the street/social portrait and removes stale TODO wording about the superseded draft corpus.

All notable changes to this skill. Version follows semver.

## 5.11.4 - 2026-12-11

Corrects example annotations and adds a transparent evaluation run ledger.

- **Annotation audit:** removes stale line references and incorrect rhyme labels
  from the four replacement passages; remaining craft weaknesses are stated
  explicitly rather than presented as successes.
- **Evaluation ledger:** adds a blank results template for repeated writing and
  review runs. No synthetic results are recorded.

## 5.11.3 - 2026-12-11

Rewrites all four German rap teaching passages as complete blocks.

- **Four modes:** replaces the earlier battle, storytelling, trap/melodic and
  street drafts with complete 8-bar editorial candidates. The old line-level
  audit remains as a record of the superseded drafts.
- **Honest status:** rhyme labels are conservative; unresolved phrasing and
  performance questions are called out. Native review and read-aloud/rap tests
  remain pending.

## 5.11.2 - 2026-12-11

Adds provisional positive German rap technique examples.

- **Technique examples:** `references/rap-technique-examples.md` demonstrates
  internal sound, shared rhyme tails, honest end-rhyme labels, lexical stress,
  pickups and density contrast. It distinguishes written cadence sketches from
  spoken/performance verification.
- **Integration:** linked from the rap guide and loaded in the skill reference
  map. Examples remain editorial drafts pending native review and performance.

## 5.11.1 - 2026-12-11

The first audit pass withdraws unreliable teaching claims and adds fixed
German-rap craft evaluations.

- **Example audit:** `references/rap-examples.md` now labels all four passages
  provisional and withdraws the previous overconfident annotations.
  `references/rap-examples-audit.md` records line-level language, meaning and
  rhyme findings; `references/rap-fixture-audit.md` reviews the full rap
  fixtures. The examples are not native-speaker certified.
- **Mode-relative openings:** battle and goal-driven verses get an early objective; observational storytelling may delay it when the scene earns the delay.
- **Evaluation suite:** `.github/eval/GERMAN-RAP-QUALITY.md` adds fourteen fixed
  writing/review cases, adversarial checks and a human review record.
- **Scope:** this does not yet replace the four example passages or constitute
  a successful evaluation run. Those remain open in `QUALITY-TODO.md`.

## 5.11.0 - 2026-12-11

A dedicated German-rap quality method separates natural language and craft
judgement from mechanical checks and later Suno performance tests.

- **New reference:** `references/german-rap-quality.md` adds a German mouth
  test, a rap-specific review order, sound-based rhyme diagnostics, flow and
  breath questions, mode-relative quality questions, and a review hand-back.
- **Honest verdicts:** the method distinguishes language errors, unnatural
  phrasing and deliberate artistic departures; written flow is not labelled
  performance-verified without an actual spoken or rapped test.
- **Scope:** this is the first quality-method pass, not a native-speaker
  certification of the existing examples. `QUALITY-TODO.md` tracks the
  remaining example and evaluation work.

## 5.10.4 - 2026-12-11

The first session tests the brief wizard, not a preset scene.

- **Wizard first.** `SKILL.md` sends a no-brief request to the seven-question
  wizard; the three no-idea moves are only for "I have no idea" or an explicit
  request to invent the subject.
- **BETA.** The first session says only "I want a German rap song"; the tester
  defines the song through the wizard. German rap only; the outside-genre test is
  replaced by another rap mode.

## 5.10.3 - 2026-12-11

The beta's first session tests free ideation: no scene supplied.

- **BETA first session.** Ask for a 16er without a scene; the skill must choose
  one, name the no-idea move it used, and keep it concrete. Asking the tester to
  supply the scene is the bug.
- **Install prompt.** The tester prompt no longer carries a scene placeholder.

## 5.10.2 - 2026-12-10

A high-skill axis table and a user-nominated German rap benchmark, without a
canon.

- **High skill is four axes.** `rap.md` §14 names rhyme architecture, flow and
  breath, diction, and long-form construction; a track can be strong on one and
  weak on another.
- **Listening benchmark.** Kollegah — "Armageddon" (2013 freetrack) is recorded
  as a user nomination for the four axes, with the caveat that its conspiracy
  persona is not a model. `sources.md` records the release context and labels it
  judgement.
- **Docs:** README and HANDOVER point at the axis table.

## 5.10.1 - 2026-12-10

The Kaliber hook stops explaining the plot; the Deutschrap card gets a cold,
sparse variant for grim narratives.

- **Hook fix.** `examples/example-de.txt` now ends the hook on `Kaliber, Öl auf
  meinen Händen` / `Sie liegt noch da`, and the final hook on `Sein Zettel bleibt
  hier`; `abgegeben` and the report line are gone. `jobs-example.json`
  regenerated.
- **Hook rule.** `craft.md`, `rap.md` and `review.md` say a hook is not a plot
  summary or a receipt; end on an image or a cost, and spoken hooks are valid.
- **Dark Deutschrap variant.** `genres.md` adds a cold, sparse boom-bap recipe
  for grim narratives; `suno.md` adds the `[Hook: spoken, full beat]` cue and the
  Free-plan feature gate.
- **Evidence.** `HANDOVER.md` records the 2026-12-10 Free render; `sources.md`
  records the observed Free-plan refusal and labels the hook rule as practice.

## 5.10.0 - 2026-12-10

A rap flagship revised with two fresh-context reads, a second-reader protocol
for every finished text, and hard language kept where the character carries it.

- **Flagship example is rap.** `examples/example-de.txt` is now the full German
  rap song `Kaliber` (a 9mm inherited in a shoebox, handed in), not the old
  night-shift fixture. Hook answers the father's note, objective by bar 7,
  oil on the hands, misspelled name, one drawer line. `jobs-example.json` is
  regenerated. The Deutschpop and English examples stay for range.
- **Hard language.** `Kaliber` and the 16er use profanity where the character is
  angry; `SKILL.md`, `craft.md`, `anti-slop.md` and `review.md` now say not to
  sand it off or add it as decoration.
- **Second reader.** `references/subagent-review.md` gives the fresh-context
  subagent protocol for the final text: brief, text and checker output in;
  `SHIP / REVISE / REJECT` and line numbers out; no rewrite, no score. Host-
  agnostic, with a checklist fallback. Labelled practice, not a measured quality
  gain.
- **Checker:** `--verse-only` accepts a bare verse without `TITLE`/`STYLE`, not
  just a verse without a chorus.
- **Docs:** README quick-start asks for a human situation, not the example's gun;
  `suno.md` uses the same invite; BETA asks for a second-reader report line.

## 5.9.0 - 2026-12-10

The rap reference becomes a mode-relative diagnosis and a scene map; the
checker grows a rap profile, a facts check and JSON output.

- **No canon.** `rap.md` §14 is now a five-era listening shelf with local
  scenes, women and the DACH scene, not a four-track calibration list. The old
  list is gone, including the wrong Morlockk entry.
- **Diagnosis by mode.** `rap.md` §1 adds a battle/storytelling/street/trap
  table and a strong/adequate/weak matrix with space and pause as a dimension.
  Words, not scores.
- **Four original passages.** `references/rap-examples.md` annotates battle,
  storytelling, trap/melodic and street/gangsta; no borrowed lyrics; each is
  checked with `--verse-only`.
- **Eval T12 recorded.** A full Deutschrap song (16er, Hook, 16er, Hook, Ende,
  boom-bap 90 BPM) loaded the skill, ran the checker, rhyme lab, flow grid and
  pronunciation sheet, and explained its one warning.
- **Checker:** `Deutschrap` now triggers the rap profile (24-syllable line cap,
  no flat-verse warning); valid Suno tags (`[Male Vocal]`, `[Whisper]`,
  `[Ad-lib]`, `[Piano Solo]`, ...) are accepted; UTF-8 falls back to
  Windows-1252 with a warning and rejects UTF-16; title matching is
  word-boundary aware; a final chorus is only compared with an earlier chorus;
  `--rap` forces the profile; `--facts` traces numbers to a source; `--json`
  prints one object per file; `--verse-only` missing structure is a warning.
- **Tools:** `rhyme_lab.py` (candidate rhymes, optional IPA), `flow_check.py`
  (BPM/bar grid, `--bars` per verse), `pronunciation_sheet.py` (hard words for a
  take), `doctor.py` (what the host can run), `package_beta.py` (reproducible
  tester zip with `INSTALL.txt`).
- **Optional install:** `setup_tools.py --all` creates `tools/.venv` with
  `gruut` + `gruut-lang-de` (German IPA, pure Python, no eSpeak binary),
  `librosa`/`soundfile` and `faster-whisper`; `av` is pinned below 19 because
  faster-whisper 1.2.1 still passes `metadata_errors`. eSpeak NG is only needed
  for `--g2p phonemizer`; the wizard prints the platform command and never runs
  a system installer. On Windows, `--espeak-portable` downloads the official MSI,
  verifies its SHA-256, extracts it into `tools/espeak/` with `msiexec /a` (no
  admin), and `rhyme_lab.py` finds the DLL and data path.
  `tools/audio/take_check.py` reports duration, tempo, beat grid and an optional
  transcript.
- **Policy:** the blanket lyric ban is replaced by a workable one: committed
  lyrics are original, user-owned, public domain or licensed; up to two bars of
  a third-party work may be quoted for criticism with source and notice; a
  private `study/` corpus is gitignored and never distributed. `THIRD-PARTY.md`
  records quotations; the LICENSE excludes them from CC BY.
- **Public beta.** The repository is public and testers install from the link;
  no invitation and no separate build. `BETA.md` is the 15-minute guide, and
  `CONTRIBUTING.md` carries the pull-request checks.
- **Docs:** HANDOVER truth pass (mechanism count, eval counts, baseline row,
  commands, safety rule), genres BPM table and Deutschrap card lead, Suno
  free-trial wording, README provenance, BETA Python 3.12+, LICENSE scope,
  gitleaks comment, `dist/`, `out/`, `study/` and `tools/.venv/` ignored,
  `CLAUDE.md` imports `AGENTS.md`. New `tools/g2p` and `tools/audio` docs.
- **Validator:** `--help`, accurate line count, pyproject and HANDOVER version
  checks, recipe-count regex, reusable `check_skill()`.

## 5.8.0 - 2026-12-09

Consistency pass for the beta. P0 fixes and consistency, no new genre cards.

- **Safety instruction replaced.** The skill no longer says Suno moderation is the
  only gate. It preserves the user's subject, tone and fictional perspective when
  the request is permissible, and follows applicable safety requirements
  independently of the platform.
- **Adaptive brief and conditional output.** A rich brief goes straight to
  writing; a partial one gets only the missing decisions. A draft or verse comes
  back as text; only a render preparation gets `TITLE / STYLE / EXCLUDE / lyrics`.
- **Consistency:** two concrete details are a diagnostic, not a gate; the
  multi-rhyme rung is a recommendation for technical rap; eight AABB couplets are
  allowed when the isometry is deliberate; battle, narrative and technical modes
  are separated before block rules apply.
- **New rap example, `Zeugenzeile`,** replaces the rejected factory draft:
  objective by bar 4, the foreman as scene counterpart, a clear form layout
  (checker line vs witness line), the refusal's cost is bureaucratic rather than
  violent, and the exit no longer references an unestablished "diesmal".
- **Checker:** `--help` on both scripts; long-lyrics warning no longer claims a
  universal 3,000-character rush threshold; number warning asks whether each
  number earns its place.
- **Suno facts:** free trial downloads split by account creation date (before/on
  or after 3 Sep 2026); commercial rights attach to songs downloaded while
  subscribed, not to every song merely made on a paid plan.
- **Packaging:** `BETA-README.md` is the tester-facing README, so the package no
  longer advertises maintainer files or a private clone command.

## 5.7.2 - 2026-12-09

Calibration changes from the review of the revised rap example.

- **Anti-slop test refined:** replace the rhyme word with a natural non-rhyming
  alternative instead of deleting it. Deletion breaks the grammar of almost any
  sentence; replacement tests whether the image has a reason to exist.
- **`rap.md`:** *objective* and *scene counterpart* are now separate from the
  *lyric addressee*. A verse can be narrated to the listener while the foreman
  stands in front of the speaker. An observational opening may delay the
  objective, but not past bar 8.
- **`craft.md` / `SKILL.md`:** concrete details must have narrative function. A
  cable, a form, a signature are props until the character acts on them, refuses
  them, or pays for them.
- No example or render change; the next eight bars await approval.

## 5.7.1 - 2026-12-09

The example was teaching the pattern the critique named, so the rule and the
example both changed.

- **`anti-slop.md`:** new mechanism, *the rhyme-driven metaphor* — a personified
  action invented to finish a rhyme (`bis der Morgen es wagt`). Test: remove the
  rhyme word and ask what the image means. Repair: keep the action, drop the
  metaphor.
- **`rap.md`:** *The first four bars* (one objective, one addressee, or it is a
  scene report); *Draft 8 before 16* (read aloud, then expand, then render);
  *Vary the scheme* against eight uninterrupted AABB couplets.
- **`examples/example-de-rap-16.txt`:** rewritten around the line a native reader
  kept (`Ich hab geschwiegen, als die Maschine Funken schlug`). The objective —
  not signing the report — is clear by bar 4; the foreman is the addressee; the
  pseudo-profound ending and the unidiomatic `niemand hat's geschaut` are gone;
  the scheme moves between couplets, a near rhyme and an unrhymed dialogue block.
- **`SKILL.md`:** the rap paragraph now carries the 8-bar and objective rule.

## 5.7.0 - 2026-12-09

First Suno evidence, from the Free plan's 50 credits.

- **German rap baseline** (`v6-mini`, 90 BPM, 16 lines, two takes): one take
  delivered all 16 without rushing; the other dropped lines 5–8 and rushed 9,
  10, 12. Both judged native German by Suno's listening agent. Bar adherence is
  **take-dependent**; the skill now says so instead of calling it unverified.
- **Deutschpop cross-check** (112 BPM, full song, 143 s): hook 5/5, verse scene
  5/5, chorus lift 5/5, native German, structure followed, final chorus lands
  around 2:00.
- **Free-plan finding:** the MCP rejects `negative_style` with
  `feature_not_on_plan`; retry without it and let Style carry the exclusions.
- Updated `rap.md` §16, `suno-workflows.md`, `BETA.md` and `HANDOVER.md` with the
  result and the keeper links. The listening agent is not a native ear; the
  native-listener caveat stays.

## 5.6.2 - 2026-12-09

Weekend hardening, before testers touch it.

- **Workflow:** the validate step now names `--verse-only` and `--lyrics-only`,
  so a 16er is not "fixed" by adding a chorus nobody asked for.
- **`BETA.md`:** a "What the checker cannot do" section (approximate syllables,
  no rhyme analysis, no verified render, no native ear) and a five-minute blind
  baseline task.
- **`rap.md`:** two "one line that looks right" examples — `Stadt/Staat` as a
  quantity near-rhyme and `Maschine` as a stress clash — so the promise is
  visible in ten seconds.
- **Eval T12:** a full Deutschrap song (16er, Hook, 16er, Hook, Ende) added to
  the case list.
- **`check_song.py`:** usage text includes `--verse-only`.

## 5.6.1 - 2026-12-09

- `rap.md`: the colloquial use of *unrein* for all imperfect rhymes is marked
  unverified; the stress rule is a default with a deliberate-emphasis exception,
  not an absolute.

## 5.6.0 - 2026-12-09

Correctness release after an external audit of the beta package. The audit's
code findings reproduced; the claims that mattered most were about the checker,
not the prose.

- **Syllable counter fixed.** It now understands diphthongs (`ei`, `au`, `eu`,
  `ie`), doubled long vowels (`See`, `Boot`), hiatus (`Feuer`, `Familie`,
  `Chaos`) and `qu` (`Quelle`). `Feuer` was 1, now 2; `Familie` 2, now 3. Every
  count is printed as `approx.`, because a spelling heuristic is not a
  pronunciation dictionary.
- **Rhyme scheme removed.** The old key reduced `Miete`, `Liebe`, `Hase` and
  `Hasse` to the same `e`. Calling that a rhyme scheme was false authority; the
  report no longer pretends to hear rhyme.
- **Number detector fixed.** `Gold`, `Kills`, `Tode`, `Minuten` and similar stat
  words no longer count as numbers. Actual number words and digits do.
- **Verse-only profile.** `--verse-only` accepts a 16er without a chorus;
  `[Hook]` now counts as a chorus for repeat checks. A verse-only request no
  longer fails with `no [Chorus]`.
- **Rap thresholds.** Long-line warnings use 24 syllables for rap styles instead
  of 16, matching `rap.md`; the flat-verse warning is skipped for rap, where
  isometric bars can be deliberate.
- **Validator split.** `validate_skill.py` checks the Agent Skills format by
  default and Taktwerk's release hygiene only with `--project`. CI uses
  `--project`; a beta zip no longer fails for missing `AGENTS.md`.
- **Editorial overreach softened.** POV is the user's choice, not third person by
  default; "never name the feeling" is now "prefer the cause"; two details is a
  diagnostic; chorus-first is for hook-led songs; one number is a default, not a
  law; the blunt ending is an option; punchline and bar placement are
  conventions.
- **`Doppelreim` softened.** The taxonomy is used inconsistently; the file now
  asks for "how many syllables or words correspond" instead of asserting one
  count as the scene standard. The worked example is labelled illustrative, not
  validated.
- **Anti-slop framing.** Added: these are low-specificity patterns, not proof of
  AI authorship. The checker says "possible stock phrase", not "slop".
- **Genre cards** are labelled recipes, not validated genre competencies.
- **New `examples/example-de-rap-16.txt`**: a 16-bar German rap verse, checked
  with `--verse-only` in CI — the gap the audit named.
- **Suno facts rechecked:** the help centre still says 7 lifetime free downloads
  and commercial use on paid plans. No change needed; the audit's correction was
  wrong there.

## 5.5.1 - 2026-12-09

- **Validator:** the changelog check skips an `Unreleased` section and compares the
  latest versioned entry, so docs-only work no longer requires a fake release.
- **Rules:** `AGENTS.md` now separates fact, practice and judgement; version
  bumps only when the skill changes; scripts are self-tested or CI-exercised;
  the four review promises are named; the checker's limits are explicit; real
  lyrics may be read transiently but never stored; German first, English second;
  stage by path; plus a repository map.
- **Beta:** rap-first framing, the promise "German that sounds German", fixed
  invitations and a list of tester communities.
- **Eval:** T11 (16er Deutschrap) passed; blind-test protocol added; the verdict
  harness accepts the new skill id.
- **HANDOVER:** pending Suno tests section, updated next moves.
- **Suno workflows:** German rap bar adherence marked untested.

## 5.5.0 - 2026-12-09

- **Three cards:** Karneval / Kölsche Musik (context before production, one
  repeatable line, dialect named in Style), Hamburger Schule (Tocotronic,
  Blumfeld, Die Sterne; unusual syntax that still sings), Mittelalter-Rock
  (bagpipes, hurdy-gurdy, double-kick; a setting, not a vocabulary).
- **Refreshed:** Schlager now notes modern dance-pop production with unchanged
  lyrical subjects; NDW is a compositional influence, not 1980s fancy dress;
  Deutschrock gets the "not every German rock song" caveat; punk density is
  closer to folk than rap, hardcore excepted; folk names Dota Kehr, Gisbert zu
  Knyphausen and Niels Frevert as writing references.
- 33 → 36 cards, counts corrected in `SKILL.md`, `README.md` and `HANDOVER.md`.

## 5.4.0 - 2026-12-09

- **`craft.md` prosody:** three accents (word stress, sentence focus, beat
  accent) must not all collide; hold the vowel and release the consonant;
  high notes want open vowels; `-en` is a performance choice, not a spelling
  rule.
- **`craft.md` German:** Austrian and Swiss vocabulary kept as one consistent
  variety; loanwords keep their local pronunciation; gender-neutral wording that
  sings; four calques that survive translation.
- **Register library:** bureaucratic, legal, medical, technical, financial,
  architectural and scientific word banks, with the test that the character must
  know the word and have a reason to use it.

## 5.3.0 - 2026-12-09

Second research pass integrated into the rap reference. The corrections matter
more than the additions.

- **`Doppelreim` corrected:** two corresponding syllables, not three. The umbrella
  is `mehrsilbiger Reim`; `Dreifachreim` is three, `Vierfachreim` four. Writers
  usually just say *Multis*.
- **Near rhymes split into four groups:** safe perfect pairs, performance-dependent
  near rhymes, non-rhymes and homophones. `Tag/Takt` is not a rhyme; `Rat/Rad` is
  a homophone; `Stadt/Staat` is an imperfect rhyme by quantity. Ten near-rhyme
  candidates are labelled as needing delivery, not approved.
- **`-en` is guidance, not a scene rule.** 2 lines normal, 3 fine if the pattern
  develops, 4 needs complexity, 8 needs a reason. No invented example of a
  respected deliberate chain.
- **No universal snare rule.** Boom-bap often aligns stress with the snare; trap is
  freer; `vor dem Beat` and `hinter dem Beat` are descriptive, not fixed terms.
- **The five tests** now open the file: say it without the beat, stress, vowel
  length, cover the rhyme word, syntax. The thesis is explicit: tell when a line
  looks right and sounds wrong.
- **Scene:** era guidance, subgenre fingerprints, regions (Berlin/Hamburg/Ruhr
  first; Vienna/Zurich separate), code-switching with a reason, gangsta vs street,
  rap vs Schlager hooks, observed vs manufactured imagery, the portrait rule, and
  the 2026 cliché list.
- **Calibration tracks:** Kollegah, OG Keemo, Morlockk Dilemma, plus SSIO and a
  current scene set. Tracks are named as listening references; no technique is
  claimed to occur in them without analysis.
- Sources: Kollegah case study (Cambridge), LMU dissertation, tagesschau youth
  language. Ranges, thresholds and slang currency stay labelled judgement.

## 5.2.0 - 2026-12-09

German rap gets its own reference — the lead wedge for the beta.

- **`references/rap.md`** (new): the bar and syllables per style; the rhyme
  ladder with `Doppelreim` (two syllables), `Dreifachreim`, `Reimkette` and
  `Wortspaltung`; a near-rhyme verdict table; the `-en` threshold; Binnenreim
  density by verse type; flow and stress; the 16; German rap costumes and AI
  tells; regional markers; three calibration tracks.
- **Corrections from scene research:** `Doppelreim` is two syllables, not three;
  `Tag/Takt` is not a rhyme; there is no universal snare-placement rule; the
  syllable ranges are writing practice, not industry standards. The file labels
  every claim established / convention / judgement.
- `SKILL.md` loads the file for rap requests; `craft.md` points to it from the
  rhyme section; `HANDOVER.md` records rap as the lead wedge.
- Sources: the Cambridge Kollegah case study, the LMU dissertation on German rap
  and the tagesschau youth-language report. Ranges and thresholds are marked as
  judgement, not sourced as fact.

## 5.1.0 - 2026-12-09

Research pass on lyric analysis, after the question of whether we should measure
German hits ourselves.

- **No pipeline.** The German corpus exists (Songkorpus, 15,000+ annotated lyrics,
  copyright-protected) and the hit-lyric research is already large (353,320
  English lyrics). Both describe the average; anti-slop exists to resist it.
  Decision recorded in `HANDOVER.md`.
- **`anti-slop.md` §4** gains "The average is not the target": the 1970–2020
  simplification trend (Parada-Cabaleiro et al., 2024), the concreteness curve
  (Choi & Downie, 2019) and the Songkorpus as a future tool, not a source.
- **Repetition rule sharpened:** lexical repetition is a success factor in #1
  hits (Nunes et al., 2015), so the target is *semantic* repetition, not the hook.
  The checker's "identical chorus" warning stays a craft rule, not a market claim.
- **`examples/example-de-pop.txt`** (new): a Deutschpop song at 112 BPM, clean on
  the checker, next to the flagship German example so the German mainstream has a
  reference. CI, `AGENTS.md`, `README.md` and the handover now check all three.
- **`sources.md`**: new "Research — lyrics and popularity" table with four rows
  and confidence labels. No lyrics from any corpus are stored or shipped.

## 5.0.0 - 2026-12-09

The skill has a name. **Taktwerk**: `Takt` is the bar you count and the tact you
review with, `Werk` is the work. It replaces the descriptive `songwriting-skill`,
which read like a file name.

- Breaking: the skill id, folder, repo and local junction change from
  `songwriting-skill` to `taktwerk`. Reinstall the junction; a copied install has
  to be replaced, not merged. Old GitHub URLs redirect.
- Renamed in `SKILL.md` (frontmatter `name`, H1), `README.md` (title, tagline,
  install table, clone URL, tree), `BETA.md` (install path and both invitations),
  `HANDOVER.md` (repo, entry point, junction, decisions), `pyproject.toml`,
  `LICENSE` attribution and the issue template.
- No content change: every validator, example and package check stays green.

## 4.13.3 - 2026-12-09

- Scope: chart eligibility is not songwriting. The BVMI/GfK rule checked during
  the 4.13.2 correction is documented in `CHANGELOG.md` and nowhere in the skill;
  an earlier draft put it in `suno-workflows.md` §8 and was wrong to. No
  behaviour change.

## 4.13.2 - 2026-12-09

Correction, after a challenge to a claim I had stated too confidently.

- **Wrong claim:** 4.11.0 and `HANDOVER.md` said no German AI act had a real chart
  run. That is false. Butterbro's `Verknallt in einen Talahon` — made with Udio, a
  1960s/70s Schlager pastiche sung by the fictional La Chaya — entered the German
  singles chart at #48 in August 2024 and stayed two weeks. It is the first
  AI-generated song in the German charts, and it was criticised for racist
  stereotypes.
- **Checked, then left out:** the BVMI/GfK rule of 30 July 2026 (AI music in the
  Official German Charts must be substantially human-created) surfaced while
  correcting the claim. Chart eligibility is release strategy, not songwriting;
  it is not in the skill. Sources keep the one documented chart case only.
- **Decision unchanged:** no chart trawling. The documented case is meme plus
  pastiche plus a fictional singer; that is novelty, not a craft model. The next
  named case gets one paragraph, not a research session.

## 4.13.1 - 2026-12-09

- **`BETA.md`** (new): the tester kit that removes the setup call. Install check,
  a 15-minute first session (new song, own text with a check request, one
  unstated choice, optional v6-mini render), the paste-back report, what happens
  to a report, what is out of scope, privacy, and a forwardable German/English
  invitation. Linked from `README.md`; the recruitment next move now points at it.
- No behaviour change.

## 4.13.0 - 2026-12-09

German first means the German mainstream, not only punk, metal and rap. The card
set was strongest in Anglo subgenres and missing the three genres most German
users actually ask for.

- **Deutschpop** — 112 BPM, clean guitars, bright piano, gang-vocal chorus, clear
  diction; the chorus is a crowd line, not a vocal showcase.
- **Deutschrock** — 148 BPM, distorted power chords, raspy lead, terrace-chant
  chorus; earnest, never ironic, riff and chorus share the same three notes.
- **Partyschlager / Ballermann** — 136 BPM, brass, four-on-the-floor, key change,
  shouted lead; one hook phrase four times, written for a beer tent at 1 a.m.
- 30 → 33 cards, with the count corrected in `SKILL.md`, `README.md` and
  `HANDOVER.md` (wrapped lines had escaped the earlier single-line rewrite).
- Eval **T10** (`Schreib mir einen Deutschpop-Song…`) run on 4.13.0: the card was
  used, the validator was clean, assumptions were labelled. Recorded.

## 4.12.0 - 2026-12-09

The method had no answer to "I have no idea". It does now, without adding a third
entry path.

- `craft.md` §1 gains **No idea yet**: three one-minute moves — five objects
  within reach, thirty seconds before the obvious event, one sentence someone
  actually said. Do one, not all three, then write. If every start is rejected,
  one question (`Was soll der Song nicht sein?`) builds the frame. No prompt menu,
  no journaling.
- `SKILL.md` points at it from the brief: run a move first, ask only what is still
  missing.
- Eval **T9** (`Ich hab keine Idee, hilf mir`) added and run on 4.12.0: loaded,
  took the user's own sentence as the quoted line, stated the frame, wrote
  concrete details, ran the validator, defended the one warning. Recorded in
  `RESULTS.md`.
- The case first expected "three concrete starts". That was a menu, which the
  method rejects; the expectation now checks one named move with a concrete
  result.

## 4.11.0 - 2026-12-09

The anti-slop section was a banned-word list, which is the weakest form of the
advice: it catches `Herz` and misses a lyric built entirely from genitive
metaphors. Rebuilt as a method.

- **`references/anti-slop.md`** (new): why word lists fail; the principle that
  unsteered model output is the mean of its corpus, so a good line is a
  deviation that is still true; six tests (referent, cost, substitution,
  explanation, mouth, symmetry); eleven mechanisms with a German example, a test
  and a repair each — abstraction stacking, the genitive metaphor, the `in mir`
  reflex, personified abstraction, machine symmetry, the explaining line, pathos
  inflation, the universal address, the adjective as payload, register collision,
  stock specifics; the six-step repair ladder with a worked German rewrite; what
  is *not* slop, so the fix is not over-correction; the Suno performance tells.
- **`craft.md` §7** is now a pointer: one home for anti-slop, not two lists.
  Diagnostics gained three rows (genitive metaphor, flat lines, explaining line).
- **`check_song.py`** warns on a metrically flat verse (four or more lines within
  one syllable) — the one mechanism that can be counted — and the slop-phrase
  warning now asks for the referent. Self-test covers both; both examples and
  `jobs-example.json --strict` stay clean.
- **`SKILL.md`**: the Cut step and the reference index point at the new file.
- **Sources**: Korrektureule, NWZ on an AI chart hit, Wikipedia Instapoesie,
  Penke on formulaic lyric, Vordermeier on the Schlager "Wortkiste",
  starnewsfabrik on Schlager conventions, school grammar on the genitive
  metaphor, two German practice guides. The method is labelled as our synthesis,
  not as measured fact.

Research decision: the German AI-hit session was dropped as a standing task. The
reason given at the time — "no documented German AI act has a real chart run" —
was wrong and is corrected in 4.13.2. The decision stands because the one
documented case is novelty pastiche, not a craft model.

## 4.10.1 - 2026-12-09

- Scope the 4.11.0 ideation path in `HANDOVER.md`: a case inside the new-song
  route, three extraction moves, and a should-load eval case before it ships.
  No behaviour change.

## 4.10.0 - 2026-12-09

German-first craft pass, after reviewing German songwriting providers (Celler
Schule, Boraud/Matz coaching, zoundroom, delamar, the Reimlexika, German AI-lyric
tools). Their methods exposed five gaps; none of them ships a checker, so the
validator and L0–L3 review stay the differentiator.

- **Bars, not just characters** (`craft.md` §3): bar and second budget, one line
  per bar in rap, the 16er, punchline on the last bar of a 4- or 8-bar block. The
  1,200–2,500 character target is now framed as the same budget from the page
  side, not a second one. `SKILL.md` gets one bar bullet.
- **German rhyme and metre names** (`craft.md` §4–5): reiner/unreiner Reim,
  Assonanz, Binnenreim, mehrsilbiger Reim, Paar-/Kreuz-/umarmender Reim;
  `Tonbeugung` named as the fault and `schwebende Betonung` as the deliberate
  form, with `Hebung`, `Senkung`, `Auftakt`.
- **Melody first / Topline** (`craft.md` §5): what to do when the user brings a
  melody or a beat, and the German studio word for it.
- **Words we blurred:** `Vers` vs `Strophe`, `Refrain` vs `Hook`, one paragraph
  with the Suno mapping.
- **Rap revision test:** run it over the beat and cut every word you rush.
- **`sch`/`tsch` density** in `suno-workflows.md`: swap a word before respelling.
- Sources: zoundroom rap guide and glossary, Wikipedia Tonbeugung, one German AI
  lyric guide (reported practice).

Left out on purpose: GEMA and lyric rights, ghostwriting prices, and the
Boraud/Matz five-step method (not published, not guessed).

## 4.9.7 - 2026-12-09

- Scope: cross-host verification is not a release task. The eval runs on the
  host installed here; other clients are covered by beta reports, not by
  installing Claude Code, Codex, Gemini or Cursor. Removed the second-host item
  from next moves and pending.

## 4.9.6 - 2026-12-09

- "Improve" still defaults to L1, but a draft with no concrete image to polish
  may start at L2 when the reason is stated. This matches the T2 eval and the
  diagnosis order in `references/review.md`; the old wording forbade it.

## 4.9.5 - 2026-12-09

- The checker now treats `[Strophe]`, `[Refrain]` and `[Brücke]` as valid
  verse/chorus/bridge structure and only warns to translate them, instead of
  also failing with `no [Verse]` / `no [Chorus]`. A German-tagged draft is no
  longer called structurally broken; the self-test covers it.
- The T6 draft that exposed the double error now exits 0 with five warnings.
  T6 rerun on the new checker: diagnosis only, warnings named, no rewrite.

## 4.9.4 - 2026-12-09

- A check request is diagnosis plus validator output, not an unsolicited
  rewrite. `SKILL.md` and `references/review.md` say so; eval T6 failed on
  4.9.3 and passes on rerun.
- Handoff packages now run `check_jobs.py --strict`. If strict fails only on a
  warning you can defend, name it and give the plain run. Eval T7 rerun passes.
- Description adds "format a lyric for Suno" (671 chars). Full trigger rerun:
  T1-T8 and B3 load, N1-N7 stay out.
- Eval wording: B3 uses "for Suno"; T2 allows a justified L2.
- `RESULTS.md` now covers B1-B12, with notes on B3 triggering, B6's unsourced
  fact and B11's L2 fix.

## 4.9.3 - 2026-12-09

- T4 passes: a pop-ballad drift is diagnosed from soft cues, Style is rewritten
  without touching lyrics, and Exclude plus settings are added. Recorded in
  `.github/eval/RESULTS.md` with the model that ran it.
- Note the first T4 attempt hit the free-provider limit mid-run; rerun on a
  second free model. The limit is not a skill failure.

## 4.9.2 - 2026-12-09

- First trigger eval run recorded in `.github/eval/RESULTS.md`: OpenCode with
  DeepSeek V4.1 Flash Free loaded the skill for German and English new-song
  requests and for a German L1 review, and stayed out of a TypeScript refactor.
- The run also notes one L1 edge case (`leer` → `zu groß`) and the optional L2
  upsell, both worth watching in later runs.

## 4.9.1 - 2026-12-09

- `check_song.py`: German section tags (`[Strophe]`, `[Refrain]`, `[Brücke]`)
  get a targeted warning with the replacement tag instead of the generic unknown
  tag. They are reported to be sung as words. Self-test covers it.

## 4.9.0 - 2026-12-09

- `check_song.py` warns when a German lyric's STYLE never names the language, or
  names English vocals. Suno defaults to English, so a missing `German vocals`
  is a real failure, not a style opinion. Self-test covers both cases.

## 4.8.0 - 2026-12-09

- New `.github/eval/`: eight should-load prompts, seven should-not-load prompts
  and twelve behaviour cases, with a recording table and a release bar. Trigger
  testing is manual because the host agent decides what loads.
- Sharpen the `description`: German trigger nouns (`Songtext`, `Liedtext`,
  `Refrain`) and "review a translation" so German requests match as reliably as
  English ones.
- AGENTS: trigger cases are now part of the update protocol and the review
  checklist.

## 4.7.2 - 2026-12-09

- `check_song.py`: `[Final Chorus]` now counts as a chorus repeat, so a song
  that ends on a final chorus no longer gets "only one [Chorus]". One changed
  line in the final chorus is accepted, matching the craft rule; a verbatim
  repeat still warns, and a two-line rewrite warns with the new wording.

## 4.7.1 - 2026-12-09

- `check_jobs.py`: skip the lyric check when a job field is malformed (a newline
  in title, style or negative_style, or a `TITLE:`/`STYLE:`/`EXCLUDE:` line in
  the lyrics), so the package error is not buried under misleading text
  warnings. Self-test covers the style case.

## 4.7.0 — 2026-12-09

- New `scripts/check_jobs.py` with `--self-test` and `--strict`: validates a
  `jobs.json` render package before handoff. Checks the array shape, required
  and unknown keys, unique `id` and `order`, the v6 model set, settings ranges
  and types, relative source paths and missing or stale sources; every lyric
  runs through `check_song.py`.
- New `examples/jobs-example.json`: a two-song package built from the existing
  examples and validated in CI with `--strict`.
- `suno-workflows.md` §7 documents the package validator, the source-relative
  rule and the exact settings ranges.
- `suno.md`: Variety is five stops (0–4), not a 0–100 slider; Weirdness and
  Style Influence are 0–100. Sources updated.
- CI runs the new self-test. SKILL, README, HANDOVER and AGENTS point to it.

## 4.6.0 — 2026-12-09

- `suno-workflows.md`: a fixed listening order, A/B rules that keep one variable,
  and a take log with words instead of scores. Judging takes is now a procedure,
  not a feeling.
- `craft.md`: Nominalstil added to the German traps — verbs, not noun stacks.
- README and HANDOVER describe the take-judging loop.

## 4.5.2 — 2026-12-09

- Fix the validator false positive: `Sinn machen` is colloquial and `Ich bin
  heiß` is a false friend, not a calque. Only `bekomme müde` stays a calque
  check; the false friends are documented in `craft.md`.
- `craft.md` voice questions now ask what the character wants, what stops them
  and what is at stake.
- `review.md` caps the hand-back at three prioritized fixes.
- `suno-workflows.md`: Voices replaced Personas in the Create menu (Style
  Personas stay inside it); Suno MCP endpoint, sign-in without an API key,
  Library storage and plan scope documented. Sources added.
- HANDOVER tooling line corrected: CI has no secret scan, pre-commit does.

## 4.5.1 — 2026-12-09

- Correct the German review traps: `Sinn machen` is colloquial, not a calque;
  `bekommen`, `Handy` and `heiß` are false friends; the L1 example now uses a
  real calque. Sources added.

## 4.5.0 — 2026-12-09

- New `references/review.md`: the diagnosis order, L0–L3 worked examples in
  German and English, the old → new → why diff format, the keep-list, and how
  to handle translations and machine-written text.
- `SKILL.md`, README and HANDOVER point to it.

## 4.4.3 — 2026-12-09

- Python 3.12 is now the supported baseline: `requires-python`, the ruff target,
  the skill's compatibility metadata and the docs say 3.12; the per-file
  `from __future__` imports are gone.
- `zip()` calls now pass `strict=False` explicitly (ruff B905 under py312).
- CI is a single Windows job on Python 3.12. No matrix, no Linux legs.
- gitleaks stays in pre-commit. The action has no working Windows asset path,
  so CI does not run it.
- `pyproject.toml` version and description now match the skill (was 2.0.0,
  "any genre").

## 4.4.2 — 2026-12-09

- CI moved to Windows only.

## 4.4.1 — 2026-12-09

- `validate_skill.py` fails when `SKILL.md`, `HANDOVER.md` and the latest
  `CHANGELOG.md` heading disagree on version, or when a doc states a genre-card
  count that differs from `genres.md`.

## 4.4.0 — 2026-12-09

- German checks in `check_song.py`, warnings only and only when German is the
  dominant lyric language: transliterated umlauts (`schoen`, `Strasse`), mixed
  German/English lines (suppressed when `[DE]`/`[EN]` tags are present),
  `du`/`Sie` mixing, classic calques, and years written as digits.
- Self-test covers all five German warnings; both examples stay clean.
- `SKILL.md` and `README.md` document the new warnings.

## 4.3.0 — 2026-12-09

- `check_song.py` reports the hook: title mentions, the most repeated line and
  its count, chorus line count and average syllables, the final-chorus delta and
  section order.
- New warnings: no line repeats (the hook may be buried) and the most repeated
  line sits outside the chorus.
- Self-test covers the title warning and the outside-chorus hook.

## 4.2.1 — 2026-12-09

- Fixed `[Chorus 1]` / `[Chorus 2]`: the number is no longer read as part of the
  section kind, so numbered choruses count as choruses.
- Self-test covers numbered chorus tags.

## 4.2.0 — 2026-12-09

- `check_song.py --lyrics-only` (or `-l`): reviews a pasted lyric without
  requiring `TITLE`, `STYLE` or `EXCLUDE`. Missing verse and chorus become
  warnings instead of errors; normal mode is unchanged.
- Self-test covers a bare draft, the same draft failing in normal mode, and a
  tagless fragment.
- `SKILL.md` and `README.md` document the review flag.

## 4.1.3 — 2026-12-09

- Fixed a reversed example: `ÜBERsetzen` is ferry across, `überSÉTZen` is
  translate. Added the `ÚMfahren` / `umFÁHren` pair.
- German stress corrected and completed: first heavy syllable (with `Holunder`,
  `Forelle`, `lebendig` and loanwords as exceptions), the full IDS suffix list,
  and compound stress as meaning-changing rather than a fixed first-element rule.
- Sentence stress now describes topic and focus instead of "last content word";
  the `-en` note allows a feminine cadence but keeps it off the peak.
- Added vowel-quantity rhyme pairs (`Stadt/Staat`, `Hase/Hasse`), German year
  forms, classic calques/false friends, and elision as marked spelling.
- Schlager and Deutschrap cards get one technique line each.
- `sources.md`: Grammis 2344/2347/2348/4893, Reim, Duden numbers, and standard
  metre references.

## 4.1.2 — 2026-12-09

- Corrected official mechanics: Replace Section needs a 10–30 s region (not one
  word); Edit Lyrics reopens Advanced, generates two songs (10 credits) and may
  change other parts; uploads are free up to 8 min and paid up to 30 min;
  Custom is labelled Advanced in the current UI.
- `suno.md`: dropped `[Refrain]` from the structural tags; translated tags are
  reported to be sung, so tags stay English.
- `suno-workflows.md`: pronunciation varies between takes — judge two
  generations before respelling; German tags troubleshooting row; MCP described
  as conversational creation, not field parity.
- `craft.md`: removed `schoen` as a respelling example (it teaches the
  anti-pattern); umlauts stay standard; German compound hyphenation added.
- `sources.md`: confidence for `english accent` lowered, thread date corrected,
  German-tag row added, Edit Lyrics and upload rows updated.

## 4.1.1 — 2026-12-09

- Corrected the genre count everywhere: the repo has 30 cards, not 25 or 27.
  `HANDOVER.md` also caught up from 3.0.0 to the current version.
- `craft.md`: copulative compounds (`schwarz-rot-gold`) noted as the one
  multi-stress exception; replaced an ungrammatical nested-genitive example;
  added ich/ach, final devoicing, `-en` reduction, r-vocalisation and dialect
  as style rather than spelling.
- `suno-workflows.md`: clarified that changing displayed lyrics does not re-sing
  a song — Edit Lyrics or Replace Section does; added English heteronyms.
- `sources.md`: German phonology reference.

## 4.1.0 — 2026-12-09

- `craft.md`: a German section that generic advice skips — word stress
  (unstressed `be-/ent-/er-/ver-/zer-`, stressed separable prefixes, weak case
  endings), compound stress, sentence stress, elision, and masculine/feminine/
  rich cadence with German rhyme traps.
- `suno-workflows.md`: German pronunciation under Suno — full German to hold the
  accent, language + tradition in Style, English-looking trigger words,
  abbreviations and numbers, one spelling per respelling, Replace Section for a
  single line.
- `genres.md`: Deutschrap and Neue Deutsche Welle cards; `sung in German` plus
  the tradition as the lead; `english accent` in the German Exclude row.
- `sources.md`: German stress and cadence references, plus the German Suno
  practice guides, all labelled.

## 4.0.0 — 2026-12-09

- **Language scope: German and English only, German first.** The description,
  intro and handover no longer promise "any language"; other languages come back
  only after a native speaker tests them.
- `suno-workflows.md`: Edit Lyrics (web, Dec 2026) as the dedicated way to change
  words without rebuilding, and Suno MCP beta (Oct 2026) as a handoff path.
- `README.md`: MCP handoff and the corrected "no API client" wording.
- `sources.md`: official rows for Edit Lyrics and Suno MCP.

## 3.0.1 — 2026-12-09

- CI: `actions/checkout` v7, `actions/setup-python` v7 and
  `gitleaks/gitleaks-action` v3, all on the Node 24 runtime. No workflow
  behaviour change.

## 3.0.0 — 2026-12-09

- **Suno only.** Removed Udio, Riffusion and ACE-Step from the description,
  docs and feedback template. The v6 family is the target; there is no
  portability layer.
- `references/suno.md`: rewritten against Suno's help centre — plans and credits,
  feature gates, Simple-mode requests, field limits, sliders, tag vocabulary,
  directed headers, parentheses, Exclude, pre-flight.
- `references/suno-workflows.md`: new. Generate and judge, repair without
  rerolling (in-place edit, Song Editor, Extend, Replace Section, Remaster,
  Cover, Inspire), Voice/Persona/Studio, pronunciation, troubleshooting, render
  packages, plans and rights.
- `SKILL.md`: two entry paths — new song, or your own text for review and
  rework — plus an optional short interview, an output contract, and no
  topic-sanitising.
- `check_song.py`: v6-only limits (removed the pre-v6 profile); new warnings for
  negations in Style, repeat shorthand, overlong section cues and duplicate verse
  numbers; UTF-8 console output on Windows; self-test extended.
- Artist names are allowed as style touchstones, paired with concrete traits;
  the blanket prohibition and its source row are gone.
- `sources.md`: rebuilt around official help-centre rows, with reported and
  catalog evidence separated.
- `README.md`, `HANDOVER.md`, `AGENTS.md`: refocused on Suno.

## 2.2.1 — 2026-12-09

- `README.md` now leads with what the repo is: an Agent Skill for coding agents,
  not a standalone app. Adds the agent workflow (ask → load → draft → validate →
  paste-ready text) and a one-command install with the Skills CLI.
- Per-agent install table (OpenCode, Hermes Agent, Codex, Claude Code, Cursor,
  Gemini CLI, GitHub Copilot, Cline, Windsurf) with project and global paths;
  corrected the Codex path to `.agents/skills/`.

## 2.2.0 — 2026-12-09

- `references/suno.md`: Simple vs Custom mode, and a slider table (Variety,
  Weirdness, Style Influence, Max Mode) with defaults and confidence labels.
  Simple mode is the right path for a vibe or a reference; Custom mode is the
  only one that controls lines and pronunciation.
- `references/craft.md`: performance copy vs reader copy. Respell one word,
  write sung numbers as words, space acronyms, hyphenate for syllables only in
  the performance copy.
- `README.md`: install with `npx skills add` (local checkout or private-repo
  access), then the per-agent clone paths.
- `references/sources.md`: rows for the v6 FAQ reference inputs, the 10-take
  slider test, Style Influence practice, and the pronunciation practice; removed
  the stale "Style Influence unknown" row.

## 2.1.0 — 2026-12-09

- `check_song.py` warns when a lyric line carries a stage direction in
  parentheses (`(whispered)`, `(guitar solo)`, `(x2)`) instead of a bracket
  header; v6 sings parentheses, so the words would land as backing vocals.
  Self-test covers it. Backing vocals like `(all night long)` stay clean.
- `references/suno.md`, `SKILL.md` and `README.md` list the new check;
  `HANDOVER.md` records the heuristic's limits.

## 2.0.0 — 2026-12-09

First private beta.

- Rewritten as a standalone, genre-agnostic Agent Skill. It was previously
  bound to a single project and is now a separate product.
- Removed the last project branding from frontmatter, license attribution and
  docs; added `HANDOVER.md`.
- `SKILL.md`: seven-question brief, workflow, the bar, edit levels L0–L3,
  pointer-based progressive disclosure.
- `references/craft.md`: voice, three gates, structure arc, rhyme, prosody,
  anti-slop in German and English, revision protocol, diagnostics.
- `references/genres.md`: style-prompt formula, descriptor vocabulary, 25 genre
  cards, BPM map, exclude sets, genre adaptation procedure.
- `references/suno.md`: v6 model landscape, field limits, directed section
  headers, bracket/parenthesis rules, `[End]`, exclude strategy, iteration loop,
  render packages and runbook.
- `references/sources.md`: evidence register with confidence labels.
- `scripts/check_song.py`: stdlib validator — limits, structure, chorus
  consistency, line length, number density, filler/slop, rhyme scheme;
  `--self-test`.
- `scripts/validate_skill.py`: validates the skill folder against the Agent
  Skills spec.
- `examples/`: one German example, one English indie-folk song.
- CI and a beta feedback issue template.
- Repo hygiene: ruff (config in `pyproject.toml`), pre-commit (ruff, gitleaks,
  whitespace, YAML, line endings), `.gitattributes`, `.editorconfig`,
  full-history secret scan in CI, Dependabot for actions.
