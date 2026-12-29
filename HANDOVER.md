# Handover

Current state, decisions and next steps; read this first. Last rewritten
2026-12-29. `CHANGELOG.md` is authoritative release history, `RELEASE.md` the
checklist and `AGENTS.md` the maintenance rules. Prior handovers and closed
backlogs are frozen in [`archive/`](archive/) (latest:
[`HANDOVER-2026-12-25.md`](archive/HANDOVER-2026-12-25.md)).

## 1. What Taktwerk is

A standalone songwriting product packaged as an Agent Skill: a method, genre
recipes, Suno v6-family references and a stdlib text checker. Suno only, German
first; not part of any band, album, game or agency project.

- **Is:** an early-access craft workflow (`TITLE / STYLE / EXCLUDE / lyrics`,
  delivery map, mechanics checks), a linter and dated own-run field notes.
- **Is not:** a hit generator, a "better songs" claim, native-speaker
  certification, a proofreader, an audio judge or a cross-engine tool. The ear
  decides; a check is not a rewrite.
- Repo: https://github.com/mettbrot0815/taktwerk (`main` protected; work via
  branches/PRs). Text CC BY 4.0, code MIT.

## 2. Version, release and branch (checked 2026-12-29)

- **Current version (unreleased):** Version: 5.28.3, branch
  `fix/checker-audit-2026-12-29`. Audit-driven `check_song.py` correctness
  fixes (repeat-shorthand chorus headers, post-`[End]` text under a later
  header, one-line English detection, context-sensitive `Ihr`, NFC, year and
  risk-word edges, honest repeated-line label), Suno default/pricing/source
  corrections, an audience-first README/install rewrite and narrowed audio
  CUDA fallback with chained errors and tests, plus research-pack/Pages scope
  banners, licensing closure and a shipped-file allowlist in `check_update`;
  README/`scripts.md` and self-tests updated. Not tagged or released; tag,
  release workflow and
  evidence follow after merge.
- **Previous version:** Version: 5.28.2, merged on `main` 2026-12-29 as
  `8cda3e2` (PR #301); annotated tag `v5.28.2` (tag object `44ff14f` →
  `8cda3e2`); release workflow `52439993384` passed. Fixes faster-whisper
  `--device auto`: tries CUDA and retries CPU/int8 when CUDA load/decoding
  fails (e.g. missing `cublas64_12.dll`), with a stderr note; explicit
  `--device cuda` surfaces the error; unit tests + full/align self-tests. GPU
  proof 2026-12-29: CUDA Demucs verified on RTX 3060; CTranslate2 CUDA was
  unusable in this stack, so auto transcription/alignment ran on CPU fallback.
  Docs/§7 updated; no Suno render/credits.
- **Earlier version:** 5.28.1, merged on `main` 2026-12-29 as
  `adc1f36` (PR #298); annotated tag `v5.28.1` (tag object `02497435` →
  `adc1f36`); release workflow `52435618196` passed. Adds a validator guard
  that every `references/*.md` is listed in the `SKILL.md` reference index,
  discoverability cross-links from `delivery.md`/`craft.md`/`anti-slop.md`/
  `suno.md`, the v6-mini credit wording fix, and the §7 sync. No checker
  behavior change; lean-STYLE stays opt-in. No Suno render, credits or GPU
  compute.
- **Earlier version:** 5.28.0, merged on `main` 2026-12-29 as
  `332502c` (PR #290); annotated tag `v5.28.0` (tag object `4a6ef2e` →
  `332502c`); release workflow `52434156400` passed. Adds
  `references/stimmen.md` (German rap voice directions, text cues vs. voice
  references) and `references/wortschatz.md` (rare words, lifted diction,
  Fremdwort rhymes); `SKILL.md` only adds the two reference-index entries.
  The own-run lean-STYLE/wide-EXCLUDE practice is included only as an
  **opt-in experiment** (`suno.md` §4, `known-issues.md`); normal §8/§9
  defaults and the checker stay unchanged. Own-run practice, not controlled
  tests. Contributor authorship and CC BY 4.0/MIT consent confirmed owner-side;
  privacy pass completed; independent adversarial and dictionary/Fremdwort
  audit findings addressed (default held opt-in, cost/voice-tool claims
  corrected, four anchor/trap errors plus native-word, register and
  tail-rhyme fixes applied); approved after review. Dictionary-checked, not a
  named human native-listener certification. See `CHANGELOG.md`.
- **Latest published release: `v5.28.2`** (published 2026-12-29T03:19:27Z).
  Asset `taktwerk-5.28.2.zip` is 428,547 bytes, SHA-256
  `7f19f18ad8ca384d091c1729cdd6ce66cabcf68ad255a05700417c320b6afab5`
  (`SHA256SUMS` matched; `gh attestation verify` passed); 46 entries;
  extracted validator, validator self-test and check_update self-test passed;
  manifest `66e7937c…d130`. Release notes carry the changelog, asset hash and
  limits.
- **Release commit:** `8cda3e2` on `main` (PR #301 merge; tag target). CI on
  validated head `469126a` passed all four required checks (run
  `52439778503`); post-merge `validate` run `52439986507` on `8cda3e2` passed
  all jobs; Pages deployment `52439984688` succeeded.
- **Earlier version:** 5.27.1, merged on `main` 2026-12-28 as
  `a00c72d` (PR #294); annotated tag `v5.27.1` (tag object `338b47bd` →
  `a00c72d`); release workflow `52404688220` passed. Fixes issue #291 (CUDA
  `--extra-index-url` for `demucs.lock`) and documents the issue #292
  Epitran/MSVC requirement with a preflight note. No GPU compute was run.
- **Earlier version:** 5.27.0, merged on `main` 2026-12-28 as
  `4e385f4` (PR #287); annotated tag `v5.27.0` (tag object `0219dae4` →
  `4e385f4`); release workflow `52350474083` passed. Restores
  **GPU as the preferred default** with CPU fallback: `take_check.py --device
  auto` (default) prefers CUDA when usable; faster-whisper uses CUDA float16
  when CTranslate2 reports CUDA devices; Demucs selects cuda/cpu from the
  separate venv's torch. `--separate` installs CUDA torch 2.16.0+cu132 by
  default when NVIDIA is detected, else CPU-only torch 2.16.0 (`--gpu` /
  `--cpu-only` override). CPU fallback and selection logic are tested; GPU
  execution proof is pending a GPU-free window (none run while owner used GPU).
- **Earlier version:** 5.26.0, merged on `main` 2026-12-28 as `dd5676b`
  (PR #283); annotated tag `v5.26.0` (tag object `54b6d30a` → `dd5676b`);
  release workflow `52343600887` passed; published 2026-12-28T17:05:49Z.
  Replaced archived gruut with phonemizer 3.6.0 + eSpeak NG 1.52.0, raised
  optional tools to Python 3.13 (core 3.12+), refreshed locks to librosa
  1.1.0, CPU-only torch 2.16.0, numpy 2.5.5 and current transitive pins,
  upgraded lint/CI tooling, and added real wizard/MP3 CI proof plus a manual
  heavy proof workflow.
- **Earlier version:** 5.25.36, merged on `main` 2026-12-28 as `106efa5`
  (PR #281); annotated tag `v5.25.36` (tag object `cf63c5a7` → `106efa5`);
  release workflow `52329366488` passed. It fixed optional-tools dry-run
  previews, self-test pin checks, `doctor.py` reporting, Linux refusal in the
  wizard, removal of the undocumented `openai-whisper` fallback, and docs.
- **Earlier version:** 5.25.35, annotated tag on `c271597` (release
  workflow `52324332877`); made the active skill, package and install/update
  docs host-neutral, with OpenCode retained as one supported install option
  and single-client eval harnesses retired to `archive/eval-harness-2026-12/`.

## 3. Repository layout

- **Shipped (`skills/taktwerk/`, 45 files):** `SKILL.md`, `references/`,
  stdlib-only `scripts/`, optional `tools/`, `TESTING.md`, `PACKAGE-README.md`,
  `THIRD-PARTY.md`, `LICENSE`. `scripts/package.py` builds
  `dist/taktwerk-<version>.zip` (46 entries: adds `INSTALL.txt`, renames
  `PACKAGE-README.md` to `README.md`).
- **Repository-only:** `scripts/` (maintainer tools), `examples/` (original
  fixtures/teaching drafts, not gold standards), `.github/` (CI,
  pre-registrations, eval results and remaining eval tools), `docs/` (field
  notes, brand assets), `archive/` (frozen history, including the retired eval
  harnesses in `archive/eval-harness-2026-12/`), root docs and rules. `study/`
  is gitignored; never commit it.

## 4. Product status and evidence limits (2026-12-26)

**Status:** early-access craft workflow, mechanics linter and dated own-run field
notes; sellable only as that, with explicit limits. README badge: "early access ·
v6.1 field notes" (not "field-tested"). Full dated register:
[`known-issues.md`](skills/taktwerk/references/known-issues.md).

- **Own-run field record (2026-12-25, v6.1 standard):** one listener, one
  account, six paid v6.1 jobs (12 takes) on two songs; four takes accepted (two
  from the first boom-bap job, two from the clean final rerender), eight rejected
  or not accepted as masters. An earlier darker-sound batch with the approved
  sound carried hand-transcription errors and is not a master. The clean pair
  came from the hash-checked canonical package and matched read-back (title,
  STYLE, EXCLUDE, lyrics) with zero deviations. Low-confidence own-run practice,
  not independent replication. No more renders are needed for those songs; no
  credits authorized for new ones; the owner closed that accounting.
- **Independent repeatability check (pre-registered 2026-12-26): BORDERLINE.**
  One independent German-speaking listener (identity owner-side), one new
  "Hinterhof" song, one controlled v6.1 standard job (10 credits, one of at
  most two), exact-text read-back 0 deviations. Listener: Q1 ja, Q2 ja, Q3
  maybe; preferred Take 1; positive overall atmosphere; two lines flagged as
  linguistically unusual. Fixed scoring -> **BORDERLINE** (no PASS reported;
  Q1+Q2 ja, Q3 maybe). One Q1–Q3 set was returned and scored against preferred
  Take 1; Take 2 was not separately rated. Single listener, one song, one
  session: no native certification, no better-songs claim, no badge upgrade.
  Result: [`.github/eval/RESULTS.md`](.github/eval/RESULTS.md).
- **No better-songs claim:** blind A/B round 1 was 7/15 (QUICK arm, pre-5.25.8,
  one model, three listeners, page-only), inside the pre-registered 0–8
  stop-claim band. Round 2 is pre-registered, not run.
- **No native certification:** owner read-aloud evidence is not independent;
  independent records cover unshipped fixtures only and are at their ceiling.
  The owner reported no further independent reviewers available (2026-12-23);
  on 2026-12-26 the owner states all blockers and holds are cleared. No new
  independent reviewer is recorded yet. Needed: independent non-owner native
  German speakers (minimum two; never owner plus one).
- **v6.1 clean lead / stacking not guaranteed:** `audio-listen` clean-rate leads
  (4/10 vs v6 10/10; follow-up 1/14; stripped diagnostic 1/2) are confounded; a
  human pass heard crowd in 12/12 takes `audio-listen` had passed. Clean-lead
  checklist and stacking caution stand as practice; render study pre-registered,
  not run.
- **Checker is mechanics only:** precision/recall unmeasured; no rhyme analysis,
  approximate syllables, short-list spot checks; never a proofreader. Checker
  study pre-registered, not run. The exact-text gate is a workflow control, not a
  checker guarantee.
- **Hosts:** Taktwerk is host-neutral. Any client that reads the open Agent
  Skills format can install and use it; no particular client is required,
  defaulted or privileged, and OpenCode remains one supported install option
  among several. Load and behaviour vary by client and model; no host
  certification or two-host claim is made. Earlier loading records were
  gathered on OpenCode only and are historical single-client evidence. The
  single-client pilot/suite runners are retired under
  `archive/eval-harness-2026-12/` (owner direction, 2026-12-28). No active
  hold/blocker (owner, 2026-12-26).
- **Platforms:** Windows official; Linux best effort / experimental (Ubuntu core
  CI); **macOS unsupported / not provided** (owner decision 2026-12-26; removed
  from CI, docs and platform code on this branch). Optional tools Windows-only.
- **Privacy:** tracked files genericized; 2026-12-22 history rewrites removed
  personal author/committer emails on all refs; old objects may stay cached until
  the owner's GitHub Support purge completes. No private names, handles, emails,
  titles, paths or account data in tracked files.

## 5. Operating decisions and constraints

- **Suno only, German first.** English second; no third language without a
  native tester; no other engines or cross-engine claims. **Default model v6.1**,
  changed only on the user's explicit request; `v6` is a legacy control only when
  explicitly requested and listed.
- **Stdlib-only core, Python 3.12+.** Optional tools live under `tools/`, are
  never required and are Windows-only. The core is offline except the opt-in
  read-only `check_update.py` GET.
- **Host-neutral by default (owner direction, 2026-12-28).** No particular
  client is required, defaulted or privileged; OpenCode remains one supported
  install option among several. Active skill, package and install docs must not
  hardcode one client as the primary install, and no host certification or
  two-host claim is made. OpenCode-only maintainer eval harnesses are retired
  and must not run in CI or required checks.
- **No unprompted downloads or spend.** Optional installs need an explicit yes
  after naming tool, lockfile, target venv and download. Every render needs a
  fresh explicit go after the price is stated; feedback is not consent; the
model never changes silently (Taktwerk defaults to v6.1; Suno publishes no account default). Validated packages go through the
  exact-text delivery gate in `references/suno-workflows.md` §4.
- **Layout and versioning.** Only `skills/taktwerk/` ships; `SKILL.md` stays under
  500 lines/~5k tokens; references stay one level deep. Bump `metadata.version`
  when shipped content changes; refresh `metadata.manifest_sha256` with
  `check_update.py --manifest`; add a dated `CHANGELOG.md` line. Doc-only edits
  keep the version. Never move a tag or hold a stale version over shipped changes.
- **No silent behaviour change.** State the L0–L3 edit level, show the diff before
  replacing, a check is not a rewrite, never silently replace a lyric.
- **Claims and workflow discipline.** Fact needs a dated `sources.md` row or repo
  record; practice needs a reason; judgement is opinion; never state a negative
  without saying how/when checked. Branch + PR; stage by path; imperative commits;
  canonical checks live in `RELEASE.md` §3 (link, don't copy); gitleaks findings
  are removed and rotated, never allowlisted. A release does not prove lyric
  quality.

## 6. Development freeze — in force, and 5.25.33 reconciled

**The freeze (since 2026-12-22) stands:** no new methodology, features, scorers,
dashboards or eval tooling beyond regression tests, pre-registration and minimal
round-2 analysis; no new genre-rule collections, evaluation machinery or large
audits. Deferred feature ideas (Song Blueprint, five user jobs, structured Song
Package, `take_check` loop, metrics dashboard) stay deferred; original wording in
[`archive/HANDOVER-2026-12-22.md`](archive/HANDOVER-2026-12-22.md).

**What the record shows for 5.25.33.** It shipped field-derived methodology
guidance (hard-rap palette rule, dated field note, `docs/field-notes-v6.1.md`)
drafted from already-paid v6.1 renders; no new credits or evaluation study were
involved. The owner reports that the field-note addition was approved around
the 2026-12-25 release in the owner-side Discord channel. That chat record is
the approval authority and stays owner-side: do not copy channel content,
handles or links into this public repo. PR #269 was merged and the annotated
tag pushed under the owner GitHub account, so the public repo shows the release
effect; the written HANDOVER rule was not updated with the exception at the
time. This section records the decision now (owner report, 2026-12-26).

**Reconciliation (recorded 2026-12-26).** The 5.25.33 field-note guidance was
an explicitly owner-approved, one-time narrow exception: field notes from
already-paid renders, with low-confidence caveats. It is not a new methodology
cycle and not precedent; it does not relax the freeze. Keep the Discord decision
message pinned/bookmarked or exported owner-side; this file carries only the
decision, not the transcript. Any future exception needs explicit owner
approval recorded in this file before work starts.

**This post-release pass (5.25.34)** is maintenance only: documentation and
consistency, the exact-text delivery-integrity procedure, the owner-directed
macOS removal, and version/package integrity. No new methodology, evidence
claims, scorers or evaluation tooling.

**This pass (5.25.35, 2026-12-28)** is maintenance only: host-neutral active
docs, package text, install/release instructions and CI/check list, plus
retirement of the single-client eval harnesses. Owner approved the cleanup and
PR, and then the v5.25.35 tag, release and Discord announcement, on
2026-12-28. No new methodology, evidence claim, scorer, checker logic or eval
tooling is added.

**This pass (5.25.36, 2026-12-28)** is maintenance only: optional-tools
dry-run previews, self-test pin checks, doctor reporting, Linux refusal in the
wizard, removal of the undocumented `openai-whisper` fallback, and docs. No
new methodology, evidence claim, scorer, checker logic, runtime proof or
optional download. Released and verified on 2026-12-28.

**This pass (5.26.0, 2026-12-28)** is optional-toolchain maintenance and
proof only: owner approved "go with your recommendation" after the live
tool-landscape research. Removes archived gruut, makes phonemizer + eSpeak NG
the default, raises optional tools to Python 3.13, refreshes hash-locked
dependencies and dev/CI tools, and adds runtime proof for the real wizard,
phonemizer/eSpeak, MP3, transcription and Demucs paths. No new methodology,
craft rule, scorer, checker logic or eval tooling; no Suno render, credits or
audio upload.

**This pass (5.26.1, 2026-12-28)** is a review-driven bug fix: existing
wizard-managed Python 3.12 optional venvs are replaced with Python 3.13
instead of being reused into a pip failure; custom incompatible `--venv`
paths are refused early; the optional Python claim is narrowed to 3.13
exactly; active eval references stop naming removed gruut. No checker,
methodology, scorer or new feature; no render, credits or GPU work.

**Allowed:** bug fixes with regression tests; pre-registrations; minimal round-2
analysis; documentation/consistency maintenance; recording evidence and release
verification. **Still frozen:** new methodology or craft-rule collections,
features, scorers, dashboards, eval tooling beyond that allowance, and large
audits. Tags/releases, history rewrites, credit spend and recruitment need
explicit owner approval. The 5.25.34 merge and release were explicitly
owner-approved on 2026-12-26. The owner's later 2026-12-26 all-clear clears
blockers and holds only; it does not lift this freeze or pre-authorize credit
spend or releases.

## 7. Open work and evidence gaps

- **Independent replication:** pre-registered on 2026-12-26 in
  [`.github/eval/INDEPENDENT-REPEATABILITY-PREREG-2026-12.md`](.github/eval/INDEPENDENT-REPEATABILITY-PREREG-2026-12.md)
  against released 5.25.34: fresh "Hinterhof" brief, fixed listener questions
  and scoring, exact-text gate, one standard v6.1 job first (10 credits), at
  most two jobs / 20 credits, publish regardless. **Owner confirmed the inputs
  on 2026-12-26** (eligible independent listener, identity owner-side; budget
  cap 10 credits first / 20 total; owner-side candidate v2 frozen at SHA-256
  `87ba5372…be4`). **Job 1/1 ran 2026-12-26 ~01:06–01:07 UTC:** one Custom v6.1
  standard `audio-create`, 10 credits spent, no retry/Max/download/second job;
  package verified pre-call (transport hash `4258f673…` after Discord stripped
  the final newline), read-back 0 deviations before title edits, titles
  `Hinterhof Clip 1`/`Clip 2` read back. Listener answers received 2026-12-26
  ~09:35 local (08:35 UTC): Q1 ja, Q2 ja, Q3 maybe; preferred Take 1; positive
  overall; two lines flagged as linguistically unusual. Fixed label:
  **BORDERLINE** (no PASS reported; Q1–Q3 one set scored against preferred
  Take 1, Take 2 not separately rated). No second job; 10 credits spent of the
  20 cap. The existing listener is the own-run field record, not independent;
  further independent replication on fresh briefs remains open.
- **2026-12-25 songs:** both delivered with approved v6.1 takes; no more renders
  needed; no audio download requested or authorized; accounting closed by the
  owner — do not reopen.
- **Optional tools (owner-side review, 2026-12-28; 5.26.0):** proven on head
  `3a5c0e1` by PR CI run `52342628245` (all four jobs; optional-tools on
  Python 3.13.17 through the real wizard `--all --yes`, portable eSpeak MSI,
  phonemizer stress regression, WAV+MP3 self-test, transcription import) and
  manual `optional-tools-proof.yml` runs `52342653213` (head `3a5c0e1`) and
  `52343858686` (main `dd5676b`): phonemizer stress marks, epitran 1.36.0
  transliteration, `torch 2.16.0`/`numpy 2.5.5` in the separate venv, tiny
  model gate failed closed with fresh cache, faster-whisper `base` transcript,
  `large-v3-turbo` alignment 17/18 tokens (share 0.944), and Demucs
  `--separate` producing vocals (active share 1.0) with a 2-segment
  transcript. The same stack was reproduced locally in isolated TESTENV on
  Python 3.13.15. That 5.26.0 proof used CPU-only torch and `--device cpu`;
  since 5.27.0 the default is GPU-preferred (CUDA torch 2.16.0+cu132 lock when
  NVIDIA is detected, CPU fallback) and 5.27.1 fixed the missing PyTorch
  extra-index in the install command. **GPU proof run 2026-12-29 (Windows 11,
  Python 3.13.1, RTX 3060, driver 621.47, clean TESTENV on v5.28.1 plus the
  5.28.2 `take_check.py` fix):** CUDA Demucs is verified — `torch
  2.16.0+cu132`, `torch.cuda.is_available() True`, auto selected `cuda`,
  `vocal_active_share 1.0`, 5.72 s direct and 12.5 s full separate+transcribe.
  CTranslate2 reports 1 CUDA device but CUDA transcription is unusable in this
  stack (missing CUDA 12 `cublas64_12.dll`/cuDNN); with the 5.28.2 fix auto
  retried CPU/int8 (stderr note) and produced 2 segments; alignment auto
  19/19 matched, share 1.0 (7.6 s); explicit `--device cuda` exited 1 with the
  library error. No Suno render or credits; model/MSI downloads happen only in
  explicit proof runs/installs. Archived gruut was removed; optional tools
  require Windows and Python 3.13. Model revisions/file hashes for `base`,
  `large-v3-turbo` and `HTDemucs` are recorded (OT-10 closed 2026-12-29).
  Remaining open evidence targets: CUDA faster-whisper (needs CUDA 12
  cuBLAS/cuDNN or a different CTranslate2/runtime pairing), independent repeat
  evidence, a native-review pack-G return and the optional `beat_this`
  benchmark (not added).
- **Not run:** blind round 2; native read-aloud/rap review; human-listened render
  study; native-labelled checker study. No active blocker or hold remains
  (owner, 2026-12-26); these are open optional studies, not blocked. Each still
  needs named participants, explicit scope/budget and (for renders) credits.
  Decide wording after results; "better songs" still needs the pre-registered
  A/B. Host-specific load certification is no longer an active goal: the skill
  is host-neutral and claims no host certification (owner direction,
  2026-12-28).

## 8. Owner actions requiring explicit approval

**Owner all-clear (2026-12-26): all blockers and holds are cleared; no active
hold or standing blocker remains.** The entries below are per-action consents
and follow-ups under standing policy, not holds. The development freeze and
fresh-go rules stay in force.

1. **Paid renders / credits:** independent-test job 1/1 approved and used
   (10 credits); result BORDERLINE, no second job requested or run. Up to 10
   credits remain under the cap, but a second job may run only under the
   pre-registered one-axis rule with explicit owner approval before the call.
   No other renders, optional audio downloads, Max Mode or retries are
   authorized.
2. **Independent humans — no active hold/blocker (owner, 2026-12-26):** the
   2026-12-23 availability limit is cleared by the owner's all-clear; no
   standing blocker remains. No new reviewer or listener is recorded yet.
   Still open to run: further replication on fresh briefs, independent native
   German speakers and native labellers. Name participants and record
   scope/budget before starting; no new evidence exists until run.
3. **GitHub Support purge:** owner checks the portal/email, records the ticket id
   locally (never in this repo) and updates the request with latest refs; old
   cached objects remain until it completes.
4. **Privacy setting:** enable GitHub's "Keep my email addresses private" before
   web/API merges; local commits use no-reply. Further history rewrites need
   separate explicit owner approval.
5. **Registry follow-ups (low priority):** skills.sh shows Agent Trust Hub pass,
   Socket pass, and a generic Snyk `W012` external-dependency warning for the
   documented install/update locator. Answer at product level if it recurs; never
   claim "all scanners pass" or suppress it.
6. **Ruleset `Protect main`:** unchanged for the macOS removal; it already
   requires `checks (windows-latest)`, `optional-tools`, `portability
   (ubuntu-latest)` and `secret-scan`. Other edits are an owner action outside
   this repo.

**Closed:** releases 5.25.4–5.26.1 are tagged and verified; the 2026-12-25
two-song delivery and accounting, status-doc collapse, manifest hash, Linux
required check, eval-records archive, GitHub-presence rework and the macOS
removal (shipped in 5.25.34) and the host-neutral cleanup (shipped in 5.25.35)
and the optional-tools maintenance pass (shipped in 5.25.36), the
optional-tools modernization/proof pass (shipped in 5.26.0) and its
venv-upgrade review fix (shipped in 5.26.1) are done.

## 9. Commands and authoritative documents

```sh
git clone https://github.com/mettbrot0815/taktwerk.git
pre-commit install
python skills/taktwerk/scripts/doctor.py
python skills/taktwerk/scripts/check_update.py --manifest   # after shipped edits
python scripts/package.py
```

- **Authoritative:** [`RELEASE.md`](RELEASE.md), [`AGENTS.md`](AGENTS.md),
  [`CHANGELOG.md`](CHANGELOG.md), [`README.md`](README.md),
  [`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md).
- **Shipped references:** [`SKILL.md`](skills/taktwerk/SKILL.md),
  [`known-issues.md`](skills/taktwerk/references/known-issues.md),
  [`sources.md`](skills/taktwerk/references/sources.md),
  [`genres.md`](skills/taktwerk/references/genres.md),
  [`suno.md`](skills/taktwerk/references/suno.md),
  [`suno-workflows.md`](skills/taktwerk/references/suno-workflows.md),
  [`TESTING.md`](skills/taktwerk/TESTING.md),
  [`THIRD-PARTY.md`](skills/taktwerk/THIRD-PARTY.md).
- **Field notes / eval:** [`docs/field-notes-v6.1.md`](docs/field-notes-v6.1.md),
  [`.github/eval/RESULTS.md`](.github/eval/RESULTS.md),
  [`.github/eval/NATIVE-REVIEW.md`](.github/eval/NATIVE-REVIEW.md).
- **Archive (frozen, not live):**
  [`HANDOVER-2026-12-25.md`](archive/HANDOVER-2026-12-25.md) — full previous
  handover (release history, old evidence ledger, closed actions, superseded
  macOS wording); older backlogs and reports are the dated files in `archive/`.
  [`archive/eval-harness-2026-12/`](archive/eval-harness-2026-12/README.md) —
  retired single-client pilot and craft-suite eval harnesses, frozen and not
  run in CI or required checks.

Live status is this file. Everything under `archive/` is frozen history and must
not be edited; add a new dated archive file instead.
