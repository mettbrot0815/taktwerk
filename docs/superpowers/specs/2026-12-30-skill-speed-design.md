# Taktwerk 6.0 — Skill speed restructure

Status: design approved in chat on 2026-12-30; the owner delegated written-spec
review to the lead, and the self-review was completed on 2026-12-30 (see section 9).
Date: 2026-12-30. Owner-approved scope: Option 2 (task playbooks + progressive
disclosure) with Option 1 token budgets and the low-risk half of Option 3
(workflow and maintainer batching). This is a methodology/reference change and
requires the freeze exception recorded in Phase 0 before implementation starts.

## 1. Problem and measured baseline

Taktwerk is a German rap/Suno songwriting Agent Skill with a stdlib text checker.
Its 5.29.0 simplification cut the default read set, but the skill is still slow
in three places: context loaded per DEEP run, end-to-end delivery ceremony, and
maintainer process overhead.

Measured on 2026-12-30 (cl100k_base, tiktoken):

| Item | Baseline |
|---|---|
| `SKILL.md` | 4,926 tokens |
| Default DEEP read pack (`SKILL.md` + `craft.md` + `delivery.md` + `rap.md`) | 18,038 tokens |
| 20 files in `references/` | 104,679 tokens |
| References loaded by the audit's fresh DEEP run (rap, delivery, craft, anti-slop, german-rap-quality, subagent-review, suno, genres, known-issues, stimmen, scripts) | 11 files; 52,988 tokens at current sizes (audit estimated ~35–40k at the time) |
| `check_song.py` on an example / `--self-test` | ~86 ms / ~0.29 s |
| `doctor.py` | ~121 ms |
| `validate_skill.py --project --tokens` | ~0.6 s |
| Recent maintainer activity | 87 PRs merged in 7 days; 123 commits since 2026-12-24 (26 shipped skill, 46 docs/CI-only, 51 other); 67 commits on 2026-12-29 |
| CI / merge | `checks` job 33 steps, validate workflow ~70–80 s; owner PRs auto-merge ~1.5 min after creation when checks pass |
| Release history noted by audit | 42 tags in 8 days; heavy release/ledger ritual; `release_prep.py`, `release_notes.py`, `release_evidence.py` now automate parts |

Runner commands are not the bottleneck. The costs are read load, serial
turns, repeated ceremony, and PR/ledger churn.

## 2. Goals, success bars, non-goals

Goals:

1. Cut tokens loaded per DEEP run: default writing pack from 18,038 to <= 7,500;
   typical full DEEP reference load to <= 12,000 (from 11 files / ~53k today).
2. Cut end-to-end delivery turns: a complete brief starts without a mode-only
   turn; a vague brief is delivered in <= 2 assistant turns (audit: 6); no
   nudge needed on a fully specified brief (audit: 1 nudge).
3. Cut maintainer churn: target <= 15 PRs/week (from 87) and <= 1 release/week
   (from 42 tags/8 days), with no record-only PRs and no loss of required checks.
4. Keep every craft rule, factual claim, honesty label, consent gate and render
   gate: zero regressions in existing automated checks and a traceable new home
   for every old rule section.

Non-goals: no new genres, methodology claims, evaluators, dashboards, optional
tools, runtime dependencies, auto-rendering, or cross-engine claims. QUICK, edit
levels L0–L3, check-is-not-a-rewrite, render read-back, consent/spend rules,
privacy rules and support limitations are unchanged. No native-quality or
better-songs claim is created or implied.

## 3. What is verified and what is a hypothesis

Verified before writing this spec:

- Token counts above (tiktoken cl100k_base), script timings, and token-packet
  sizes are measured. The audit's DEEP run loaded the 11 references listed.
- `validate_skill.py` enforces an index rule: every top-level `references/*.md`
  must appear in backticks on a bullet line of `SKILL.md`; referenced paths must
  exist; the manifest hash must match; SKILL currently warns >5,000 and fails
  >8,000 estimated, and `--tokens` fails above 5,000 cl100k body tokens.
- Main is protected by the repository ruleset `Protect main` (the classic
  branch-protection API returns 404). Required status checks are `checks
  (windows-latest)`, `optional-tools`, `portability (ubuntu-latest)` and
  `secret-scan`; PRs are required, force-push/deletion are blocked, and
  auto-merge is enabled.
- `check_update.py` compares the local copy with `SKILL.md` on `main`, and treats
  a higher version or changed SKILL text/manifest at equal version as an update.
  Batching tags/releases therefore does not hide main changes; it can show an
  update between merge and batch tag (advisory, already documented).
- Existing guardrails and their commands exist and are wired into CI:
  `validate_skill.py --project --tokens`, the 30-case brief-compliance suite,
  the anti-slop literal guard, core and maintainer self-tests, example/package
  checks, release-prep pin check, release evidence, secret scan, attestation.
- Workspace Python is 3.12.10; optional tools are frozen and out of scope.

Hypotheses to test, not proven yet:

- The rewritten references can hit the budgets without losing rule coverage or
  draft quality. Budgets are project-owned targets, not externally validated
  constants.
- One compact brief card yields complete-enough answers without reducing input
  quality; the compact second-reader protocol preserves the reader's verdict
  behaviour (to be sampled in fresh contexts when available).
- Maintainer PR count and release count can fall to the targets while keeping
  the same checks and evidence; auto-merge/PR latency is already fine.
- A docs-only conditional skip of `optional-tools` is safe only if the required
  check still reports green; this is unverified and stays an optional Phase 2
  experiment. Phase 1 must not touch required-check wiring.

## 4. Design

### 4.1 Information architecture and budgets

`SKILL.md` becomes the always-on contract and router (<= 3,000 whole-file
tokens): scope, German-first rule, mode selection, edit levels, honesty labels,
consent/spend and render gates, routing table, output/evidence template, script
entry points. It is the only file loaded for every request.

`references/` drops from 20 files to 10. Budgets are whole-file cl100k tokens:

| File | Role and sources | Budget | Load |
|---|---|---|---|
| `core-craft.md` | shared craft core: voice, seven answers, three gates, structure, rhyme, German stress/compounds, delivery map, facts/numbers, revision; from `craft.md`, essential `delivery.md`, shared hook/anti-slop quick checks | <= 2,800 | every writing route |
| `rap.md` | rap overlay: five tests, bar, rhyme ladder, flow/stress, the 16, verse QA; trimmed `rap.md` | <= 1,500 | rap route only |
| `song.md` | hook-led/non-rap overlay: hook candidates/repeat, sung vs spoken, shape, delivery; new compact route from hook material in `craft.md`, `delivery.md` and SKILL | <= 1,200 | song route only |
| `review.md` | edit levels, diagnosis order, diff, check-is-not-a-rewrite, humanize; compact second-reader protocol; optional 25-item audit checklist; from `review.md`, `german-rap-quality.md`, `subagent-review.md`, `audit-checklist.md` | <= 3,000 | review/edit route; `second reader` section only when a reader is run |
| `suno.md` | package fields, STYLE/EXCLUDE, metatags/cues, models/limits, render workflow/logs/repair; merged and trimmed `suno.md` + `suno-workflows.md` | <= 6,500 | targeted sections at packaging/rendering |
| `anti-slop.md` | six tests, mechanisms, repair ladder, what is not slop, Suno tells, handoff check; trimmed `anti-slop.md` | <= 2,500 | self-check / revision trigger |
| `genres.md` | style formula, descriptor vocabulary, 36 cards, BPM, exclude, adapting; trimmed `genres.md` | <= 4,000 | only when genre is open/needed; read one card |
| `lookups.md` | merged deep lookup: `craft-lookup.md`, `rap-lookup.md`, `delivery-lookup.md`, `wortschatz.md`, `stimmen.md`, `style-reference.md`; section reads only | <= 12,000 | only on a concrete trigger |
| `limits.md` | model limits, evidence limits, checker limits, spending; trimmed `known-issues.md` | <= 1,800 | before paid render or claims |
| `sources.md` | evidence appendix; content kept as the source-of-truth table for claims | <= 16,500 | fact checks only |

Retired files in the same change: `craft.md`, `delivery.md`, `rap-lookup.md`,
`craft-lookup.md`, `delivery-lookup.md`, `subagent-review.md`,
`german-rap-quality.md`, `audit-checklist.md`, `wortschatz.md`, `stimmen.md`,
`style-reference.md`, `suno-workflows.md`, `known-issues.md`, `scripts.md`. Their
content moves to the destinations above; nothing is silently dropped. `scripts.md`
retires because each script's `--help`/docstring is its contract; SKILL keeps the
short entry-point table and a concise scripts section. Any contract currently
only in `scripts.md` that is missing from `--help` is moved into the script
docstring in the same PR.

Target shipped reference footprint: <= 54,800 cl100k tokens across SKILL + 10
references (from 109,605 = 4,926 + 104,679), about -50%. The earlier draft's
50,500 ceiling was relaxed during self-review to leave realistic room for the
merged review, Suno and lookup material; the default writing pack budget is
unchanged.

### 4.2 Routing

The routing table in `SKILL.md` names the task, the exact files or sections to
load, the token budget and the trigger for later loads. It is backed by a
complete bullet index (every reference filename in backticks on a line starting
with `- `), because the validator's index rule only reads bullet lines; a
Markdown table row alone does not satisfy it.

| Task | Read first | Triggered later |
|---|---|---|
| New rap song (DEEP) | SKILL + `core-craft.md` + `rap.md` (~7,300) | anti-slop section on slop suspicion/revision; `suno.md` package sections at packaging; `genres.md` one card only if genre is open; one `lookups.md` section only for a named problem; `review.md` second-reader section only if a reader runs |
| New hook-led / non-rap song | SKILL + `core-craft.md` + `song.md` (~7,000) | same triggers as rap |
| Review / check / edit L0–L1 | SKILL + `review.md` (~6,000) | anti-slop if slop is suspected; for L2/L3 or new lines add `core-craft.md` + the matching overlay |
| Suno style/package only | SKILL + the needed `suno.md` sections | `limits.md` if spending/claims; `sources.md` for facts |
| Render job / log / repair | SKILL + `suno.md` render sections | `limits.md` before spend; `sources.md` for facts |
| Full audit / benchmark | SKILL + `review.md` (25-item checklist) + `core-craft.md` + matching overlay | anti-slop, lookup sections as triggered |
| Fact / claim check | SKILL + targeted `limits.md` / `sources.md` sections | none |

Rules:

- Default writing pack is <= 7,500 tokens; post-draft triggered loads for a DEEP
  run are budgeted at <= 4,500 and total reference load target <= 12,000.
- Never preload `sources.md`, `limits.md`, `suno.md`, `genres.md`, `lookups.md`,
  `anti-slop.md` or `review.md` "just in case".
- On-demand files are read by section (a genre card, one lookup section, the
  package sections), not as whole files, unless a test/task genuinely needs the
  full file. A deeper task (full audit, render troubleshooting, fact audit) may
  load more; state why in the evidence line.
- If the route is unclear, load `core-craft.md` + the closest overlay and state
  which files were loaded; never guess an obscure lookup. If a file cannot be
  read, say so and follow the core fallback; do not pretend it was loaded.

### 4.3 One home per rule and the rule-coverage map

Each rule, fact label (fact/practice/judgement), number, source row, consent
rule, render gate, edit-level promise and honesty limit has exactly one home.
Duplicated explanations are removed; cross-references point to the home instead
of restating it. The `sources.md` table remains the evidence home for factual
claims; moving prose that cites a fact keeps the corresponding source row and
confidence/date labels. Any factual claim whose wording changes gets its
`sources.md` row updated.

Deliverable: `docs/skill-speed/rule-coverage.md` (maintainer-only), a table
mapping every section/heading of the old `SKILL.md` and all 20 old references to
its new home, or marking it as deliberately changed/removed with the reason.
Reviewers check this table before approving the shipped change. It is a
review artifact, not shipped in the skill package.

### 4.4 DEEP workflow

Brief intake for a new full song:

- If the request already supplies the content answers (theme + who/whom, genre +
  feel/hardness where relevant, hook mode/ad-libs, constraints), default to DEEP
  and say so once ("DEEP (default) — say QUICK for one fast draft"); do not
  spend a turn on a mode-only question.
- If answers are missing, send one compact brief card: the mode line plus only
  the unanswered content questions, one per line, answerable in one reply.
  Defaults ("egal") are allowed; do not interrogate. Ask a follow-up only when
  an answer is genuinely ambiguous.
- `prüf`/check/review/audit remain DEEP without asking; `QUICK`/"kurz" switches.
  Never silently downgrade DEEP to QUICK. Fragments (hook, verse, 16er, chorus)
  keep the no-mode, no-wizard behaviour.

Workflow after intake:

1. Read only the routed pack (files in parallel when the host allows).
2. Draft the complete requested text.
3. Self-check using the in-pack checks (natural German, meaning, forced
   rhyme/filler, breath, delivery map). Load the anti-slop section only when the
   quick check flags slop, the text is being revised, or the user asks for
   anti-slop work.
4. Run `check_song.py` once after the draft; fix errors and explain every
   warning with a reason or fix. Rerun only after material text changes. Run
   `flow_check.py` only when flow is in question.
5. Second reader stays optional on the existing triggers (uncertain/risky text,
   review/audit, user request, before spending credits). Run it with the compact
   protocol inside `review.md`; pass the brief, checker-clean text and checker
   output. It returns `VERDICT`, `HARD ERRORS`, `HIGHEST-IMPACT FIXES` (max 3;
   `NONE` valid) as line findings, never a rewrite. When a reader is started,
   assemble the delivery map/STYLE/EXCLUDE/package while it runs. At most one
   field re-ask; at most one revision pass that fixes hard errors and applies
   only the highest-impact fixes that improve the text, records rejected items,
   and treats `NONE` as valid (no forced fixes). Missing, failed or pending
   reader is not delivery: record `second reader skipped: <reason>`.
6. Deliver the package in the existing format. Evidence uses a compact block
   with one line per field: `refs` (loaded files/sections, or skipped reasons),
   `delivery` (section pocket/energy/emotion and contractions, or the uniform
   choice), `checker` (errors fixed; every warning with reason/fix; or skipped
   because ...), `reader` (verdict and rejected items; or skipped: reason).
   Versions repeat the full package, `changed from`, and the evidence block.

Phase 1 changes the reference homes, routing, brief intake, reader compactness
and evidence formatting. It does not change QUICK, L0–L3, the check-is-not-a-
rewrite rule, spend/consent, the exact-text render read-back gate, German-first
scope, or any honesty/support claim.

### 4.5 Maintainer loop

- One PR per coherent change or work session: shipped edit + version bump +
  manifest + CHANGELOG + relevant HANDOVER/evidence updates in the same PR.
  Commit hygiene stays (one concern per commit, stage by path); no separate
  record-only/"verified" PRs.
- Releases are batched: version bumps still land on each shipped change (so
  `check_update.py` sees fixes and equal-version edits are not hidden), tags and
  releases are cut at batch boundaries (target <= 1 per week; hotfixes exempt).
  Existing `release_prep.py`, `release_notes.py`, `release_evidence.py` do the
  mechanics. Because `check_update.py` compares against `main`, it may report an
  update between merge and batch tag; that is the documented advisory behaviour
  and the batch window stays short. README keeps pinned-release install.
- Required checks stay as they are: `checks (windows-latest)`,
  `optional-tools`, `portability (ubuntu-latest)`, `secret-scan`, plus release
  attestation and evidence. No change to the ruleset, check names, secret
  scanning or required release verification.
- Optional CI experiment: skip `optional-tools` for docs-only changes only if the
  required check still reports green (e.g. job-level condition that reports
  success) and a test PR confirms auto-merge is unaffected. Until proven, CI
  stays unchanged; 70–80 s is not the bottleneck.
- Add one maintainer-local command, `python scripts/check_all.py` (with
  `--self-test`, per AGENTS.md), that runs the checks-job commands plus the
  canonical pre-commit step, lists what it runs, and reports the failing command.
  `RELEASE.md` section 3 remains the single source of truth; the script calls the
  same commands and does not replace the list. Requires the same local tools as
  CI (documented in the script docstring/RELEASE.md).
- Ledger discipline: HANDOVER updated once per batch/release, not per PR;
  CHANGELOG entries written in the change PR under the new/current version;
  archive superseded records instead of growing live status files.
- Update CONTRIBUTING.md/AGENTS.md wording for PR batching and release cadence;
  keep the privacy, licensing, staging-by-path and one-concern-per-commit rules.

### 4.6 Enforcement and validation

`validate_skill.py --project --tokens` extends to enforce:

- SKILL whole-file cl100k_base <= 3,000 (stricter project limit; generic
  non-project check stays as-is);
- each budgeted reference at or below its budget in the table above;
- default writing packs: `SKILL.md` + `core-craft.md` + `rap.md` <= 7,500 and
  `SKILL.md` + `core-craft.md` + `song.md` <= 7,500;
- existing index/link/manifest/line checks remain. Over-budget is an error in
  `--project --tokens` (CI); without tiktoken, `--tokens` exits 2 as today and
  the project run reports budgets skipped. Self-tests cover an over-budget
  SKILL, an over-budget reference, an over-budget pack and a passing budget set
  using the existing injected-encoder path.

Behavior and regression checks that remain mandatory: validator/update/check_song/
check_jobs/rhyme_lab/flow_check/pronunciation_sheet/setup_tools self-tests;
examples; annotated rap examples; brief-compliance 30 cases; anti-slop literal
guard; release-prep pin check; release-evidence self-test; pre-commit list.
`package.py` includes only the new shipped files; check the zip allowlist.

Measurements outside CI (recorded in `docs/skill-speed/measurement.md`):

- Baseline before Phase 1 from the audit and this spec; re-run the same fixed
  scenarios after Phase 1/2 when fresh-context quota allows: (a) vague new DEEP
  song, (b) fully specified DEEP rap 16er/hook package (the Hektor brief),
  (c) bare hook fragment QUICK, (d) L1 review of a fixture draft, (e) style-only
  package change. Record assistant turns, questions asked, nudge needed, files/
  sections loaded and their cl100k token sum, wall clock, checker warnings, reader
  status/verdict and brief-compliance result. If fresh contexts are unavailable,
  label runs as lead-run; if rate-limited, record skipped/unverified. No
  qualitative "better songs" claim is derived from these numbers.
- Maintainer baseline from `gh`/git: merged PRs/week, commits, tags/releases,
  docs-only PR count, validate workflow duration, and after Phase 2 the same
  counts plus `check_all.py` runtime. Targets are reviewed, not assumed met.
- Reader regression: fresh-context reader run on the final Hektor v5 fixture and
  one deliberately broken sample to confirm the compact prompt still returns the
  three-field format and NONE-or-fixes behaviour. Manual/periodic because CI has
  no model; if quota prevents it, record the gap.

## 5. Rollout

Phase 0 — record and baseline: commit this spec; record the owner-approved freeze
exception for the 6.0 speed restructure in HANDOVER.md section 4 and a CHANGELOG
Unreleased line (no shipped skill change); capture any missing baseline numbers.

Phase 1 — shipped restructure (version 6.0.0): write/rewrite the 10 references,
retire the 14 old filenames (6 keep their names, 4 are new; 20 -> 10 net),
rewrite SKILL.md router/workflow/evidence, extend
`validate_skill.py` budgets and self-tests, update every repo reference to retired
filenames (README, TESTING.md, PACKAGE-README.md, AGENTS.md, RELEASE.md, eval and
packaging docs as applicable), write the rule-coverage map, regenerate the
manifest and version pins (`release_prep.py --version 6.0.0` after the CHANGELOG
section exists), run all required checks and both suites, and measure. The
reference rewrite + workflow change ship as one coherent batch; no release is cut
in the middle of it. This is a major bump because the reference layout and DEEP
interaction change for hosts and installed copies.

Phase 2 — maintainer loop (maintainer/CI-only PR, no `skills/taktwerk/` change,
no version bump):
batching rule in CONTRIBUTING.md/AGENTS.md, release cadence wording in
RELEASE.md/HANDOVER.md, `scripts/check_all.py` + self-test + CI wiring if it
needs testing, optional docs-only `optional-tools` experiment only after a safe
green-check test; measure PR/release counts afterward.

Phase 3 — measure, review, adjust: run the post-change benchmarks; if budgets are
missed, trim or move content to lookups; if any craft regression appears in the
samples or reader check, restore the affected rule and change the budget with a
recorded reason. Only raise a budget by an explicit owner-approved change.

Rollback: the reference restructure is one revertable shipped change in git; the
old files remain in history. The maintainer-loop PR is independent and can be
reverted without touching the skill.

## 6. Risks and mitigations

- Lost craft nuance: rule-coverage map, diff review, behavior suites, fresh
  reader/benchmark samples; no claim of native or quality validation.
- Route misclassification: fallback to core-craft + closest overlay, name loaded
  files in evidence, validator link/index checks, test with the fixed scenarios.
- Over-compression: budgets are ceilings; if a rule needs more space, move detail
  to lookups or record an owner-approved budget change rather than squeezing away
  a rule.
- Brevity reducing answer quality in the brief card or compact reader: sample
  with fresh contexts; if quality drops, restore the fuller prompt/card and
  record it.
- Maintainer changes weakening evidence: forbidden list in 4.5; required checks,
  ruleset, secret scan and release attestation untouched; docs-only CI skip only
  after a green-check test.
- Rate limits/unavailable model: second reader and fresh-context measurement are
  optional; record skipped; never block delivery on them.

## 7. Acceptance criteria

- [ ] `validate_skill.py --project --tokens` passes with SKILL <= 3,000, every
      reference within its budget, both default packs <= 7,500 and all 10
      references indexed in bullet lines.
- [ ] `docs/skill-speed/rule-coverage.md` accounts for every section of the old
      SKILL.md and all 20 old references; no unexplained removal.
- [ ] All required automated checks listed in RELEASE.md section 3 pass, including
      brief-compliance 30 cases, anti-slop literal guard, validator/update/
      check_song self-tests, examples, package, release-prep pin check and
      pre-release evidence.
- [ ] A fresh-context benchmark (or a recorded quota-limited substitute) shows:
      default writing pack <= 7,500; typical DEEP reference load <= 12,000;
      fully specified DEEP starts without a mode-only turn/nudge; vague DEEP
      delivered in <= 2 assistant turns; evidence block present; no regression
      on brief compliance.
- [ ] Reader regression on Hektor v5 + one broken sample (when quota allows) keeps
      the three-field format and SHIP/NONE/fixes behaviour; otherwise recorded as
      not run.
- [ ] Phase 2 maintainer outcomes recorded: PR/release counts after the batching
      rule; <= 15 PRs/week and <= 1 release/week against the measured baseline;
      required check names and ruleset unchanged.
- [ ] Owner exception, version 6.0.0, manifest, CHANGELOG, README/TESTING/pack
      references and HANDOVER updated consistently; no stale old filenames remain
      in shipped docs or validation lists.
- [ ] No change to QUICK, L0–L3, consent/spend, render read-back, privacy or
      honesty/support claims beyond the listed workflow and reference changes.

## 8. Resolved decisions

- Reference organization: task-routed packs with one shared core, not topic files
  loaded by default; 10 reference files with hard budgets.
- Default mode for a complete full-song brief: DEEP, stated once; no mode-only
  turn. Missing answers: one compact card.
- Second reader: optional as before; compact protocol; runs in parallel with
  package assembly; one revision pass; skipping is recorded.
- Releases: version bump per shipped change; tags/releases batched; update check
  stays main-based/advisory.
- Required checks/ruleset: untouched; optional docs-only skip only after proving
  the required check still reports green.
- Budgets are project targets enforced in CI; changes require owner approval and
  recorded evidence, not silent raising.

## 9. Spec review record (2026-12-30, owner-delegated self-review)

Reviewed against the measured baseline, the validator/CI source, the `gh`
ruleset and the repo's AGENTS/RELEASE rules. Findings fixed in this revision:

- Budget realism: `review.md`, `suno.md` and `lookups.md` ceilings raised from
  2,200/5,000/10,000 to 3,000/6,500/12,000 because each merges 13-22k tokens of
  existing material. Default writing pack and total DEEP target unchanged; total
  reference ceiling now ~54,800 (-50%, not -54%).
- Routing/index consistency: made explicit that the routing table needs a
  separate bullet index because `validate_skill.py` only checks bullet lines.
- Triggered-load arithmetic: post-draft triggered loads raised to <= 4,500 so
  7,300 + anti-slop + Suno package sections stay within the 12,000 target.
- Reader rule sharpened: apply hard errors and accepted highest-impact fixes;
  record rejected items; `NONE` is valid; no forced repairs.
- Phase 2 classification: it adds a maintainer script, so it is no longer called
  "docs/CI-only"; it is maintainer/CI-only with no shipped `skills/taktwerk/`
  change and no version bump.
- Checked for placeholders, stale counts and contradictions; pre-commit passes.
