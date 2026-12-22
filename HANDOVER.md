# Handover

State of the project, decisions, and what to do next. Read this first when
picking the work back up; it is written to survive a fresh session with no
memory of the previous one.

## What this is

A standalone songwriting product, packaged as an Agent Skill: a method, genre
recipes, Suno v6-family references and a text validator. Suno only, by design.
It is not a feature of any band, album, game or agency project. Projects consume
it; they do not own it.

- Repo: https://github.com/mettbrot0815/taktwerk
- Layout (2026-12-22): the installable skill lives in `skills/taktwerk/`
  (`SKILL.md`, `references/`, shipped `scripts/`, `tools/`, `BETA.md`, license);
  maintainer files stay at the repository root and are not installed.
- Version: 5.25.4, on branch `release/5.25.4-title-fix` (title warnings
  removed; pending merge and tag) over 5.25.3, merged on `main` `89ab7f8` (PR
  #193, 2026-12-22), the update-check manifest patch (manifest_sha256); latest
  published tag is still `v5.25.2` on `0ad89fe` (pre-release GitHub Release
  with beta zip 358,739 bytes, SHA-256 `e990f79c...`); over 5.25.1 on `bd1ff90`
  (PR #184) and earlier tags `v5.25.1`/`v5.25.0` as published.
- 5.25.4 title-warning fix (2026-12-22): `check_song.py` drops the two
  `title never appears` warnings; title repetition/placement is guidance in
  `craft.md`/`rap.md` (craft.md now conditional), title mentions stay a
  reported stat, `scripts.md` documents it, `check_rap_examples.py` drops its
  exemption; manifest refreshed. Version 5.25.4 in `SKILL.md`/`pyproject.toml`;
  no renders or credits.
- 5.25.3 update-check manifest (2026-12-22): `SKILL.md` metadata adds
  `manifest_sha256`, a SHA-256 over every other shipped file (relative path
  plus LF-normalised content; local caches/venvs, `tools/espeak` and generated
  `INSTALL.txt` ignored; beta-zip `BETA-README.md` -> `README.md` maps to one
  path). `check_update.py` compares it with the single upstream GET; `--manifest`
  prints the local hash (no network) after shipped-file edits and `--self-test`
  fails when stale. `validate_skill.py` verifies a present manifest field,
  including in the extracted beta package. Version bump in `SKILL.md` and
  `pyproject.toml`; no new network call, render or credits. Verified locally:
  ruff lint/format, `validate_skill.py --project --tokens` (354 lines,
  4,992 `cl100k_base` / 4,931 `o200k_base` body tokens), canonical 38/38
  checks, `package_beta.py` (361,242 bytes, 43 entries) with clean extract
  passing `validate_skill.py .` and `check_update.py --self-test`.
  Tag/release pending owner approval.
- 5.25.2 audit-09 fixes (2026-12-22): branch `release/5.25.2-audit09` off
  `e2750c4`, five commits, merged in PR #187 (`0ad89fe`); installable skill
  moved into `skills/taktwerk/` (maintainer scripts, examples, `.github/`, root
  docs stay at repo root); flow warnings limited to a ±1.5 syllables/s band;
  checker short-lists pruned and extended; wizard Q3 genre-aware with English
  wording; Suno plan/picker/Max-Mode/clean-rate rows corrected from dated
  sources; Linux doctor advice, stray quote, checklist and stale release line
  fixed; mailbox issue-content rule added; privacy wording shortened. Released
  2026-12-22 as tag `v5.25.2` and pre-release GitHub Release (asset above). No
  renders or credits spent; global git `user.email` set to the GitHub no-reply
  address; author/committer email metadata rewritten to no-reply on all refs
  2026-12-22 (owner-approved); GitHub Support purge status stays with the owner.
- 5.25.1 installability fix (2026-12-22): branch `release/5.25.1-install-fix`
  off `cc19627`, commit `1fb0d93`, merged in PR #184 (`bd1ff90`); annotated tag
  `v5.25.1`, pre-release GitHub Release with asset `taktwerk-beta-5.25.1.zip`
  (355,601 bytes, SHA-256
  `08406a251d32a9b17f5c4bf79316f4e61f09bcfdcc526df38543883511614ac5`). It quotes
  the `compatibility` frontmatter scalar, adds a `validate_skill.py` check and
  self-test for unquoted `: ` in top-level frontmatter plain scalars, and bumps
  `SKILL.md`/`pyproject.toml` to 5.25.1. Post-publish
  `npx skills add mettbrot0815/taktwerk --agent opencode --global` (Skills CLI
  1.12.1, fresh isolated home) installed 1 skill with exit 0, version 5.25.1,
  installed `SKILL.md` SHA-256 matching `main`; the v5.25.0 release is
  annotated as superseded. No body text, reference, checker, example,
  optional-tool or evidence change; `SKILL.md` stays 350 lines with 4,908
  `cl100k_base` / 4,848 `o200k_base` body tokens. CI: PR #184 run 50976657115
  had `checks (windows-latest)`, `portability (ubuntu-latest)`,
  `optional-tools` and `secret-scan` green while `portability (macos-latest)`
  waited 15 minutes without a runner and was cancelled by GitHub (twice); the
  post-merge run 50981677000 on `bd1ff90` then succeeded on all five jobs,
  including `portability (macos-latest)`.
- History maintenance (2026-12-22): repository history and published refs
  were refreshed; stale commit references in current docs/eval records were
  remapped. Takedown details stay in owner-local records.
- 5.25.0 release (2026-12-22): branch `release/5.25.0-hardening` off `226edba`
  (PR #182 merge), 33 tracked files plus new `references/scripts.md`, merged in
  PR #183 (`4f2eb24`, merge `cc19627`); annotated tag `v5.25.0`;
  pre-release GitHub Release `Taktwerk 5.25.0 (beta)` with asset
  `taktwerk-beta-5.25.0.zip` (355,125 bytes, SHA-256
  `584dcab530791447648443f5601fc2389849ab4d5b4a25d9bcc43bf394bfeb2a`); PR CI
  run 50975485557 and post-merge run 50975827294 green on all five jobs.
  Audit/recommendation files and probes stay outside git under
  `taktwerk-business/reviews/skill-audits/`. `Protect main` (ruleset 29248242)
  now requires `checks (windows-latest)`, `optional-tools` and `secret-scan`,
  with no bypass actors; no credits spent.
- Git state: `main` holds the `v5.25.1` beta release (pre-release GitHub
  Release, 2026-12-22; install fixed); branch `release/5.25.2-audit09` carries
  the Audit-09 fixes with `SKILL.md`/`pyproject.toml` at 5.25.2 (pending merge
  and tag) over the `v5.25.0` release and the earlier post-`v5.23.2` work:
  audit, tooling, eval and docs PRs through #167 (merge `2a1b11f`, 2026-12-21;
  base PR #145 `a8fa5db`): native-review page, Windows-only support, B4
  experiment, review notes/line fixes, `Posten/Kosten` correction, v6.1
  clean-lead protocol and chorus/hall stacking guard, slider labelling, scope
  wording, dated changelog, per-session mailbox watch rule, Dependabot pip
  retirement, reports-repo protection decision, local-path cleanup in committed
  eval metadata and lock comments, the registered craft-suite runner, the 36 B3
  samples/ledger in PR #146, the prompt-v2 fixes, packaged-install isolation
  and 12-slot B3 rerun in PR #148, the Track C research and handover refresh
  in PR #149, the live docs sync in PR #150 (`65e20ca`), the stripped v6.1
  clean-lead test finding + mailbox cursor in PR #151 (`2610ead`), and the
  `SKILL.md` reference-index pointer to the v6.1 clean-lead/stadium-choir/hall
  guard in PR #152 (`072db9b`, merge `aafbd73`), the two read-only probe
  workflow fixes (quick-fragment routing, second-reader completion) in PR #153
  (merge `b7d572e`), the docs-only PR #154 (`022e8b1`) recording the PR #153
  merge and tester-agent sync, the startup-warning register in PR #156 (merge
  `09a57f8`, 2026-12-19): `SKILL.md` top warning block,
  `references/known-issues.md`, `doctor.py` known-issues preflight, and the
  2026-12-19 eval follow-up in PR #157 (merge `61cdc7e`): `W13-2`/`W14-2`,
  B14/DEEP manual checks and RESULTS/HANDOVER/QUALITY/RESEARCH records;
  since #157: PR #158 eval follow-up, PR #159/#160 genre-expansion research
  note (English + German), PR #162 native-review page simplification, PR #163
  Agensi mail task dropped, PR #164 Track C deferred, PR #165 test-only hard
  Exclude lists removed, PR #166 R2 native-review ask + local Gmail mail-check
  cleanup, PR #167 suspected style-tag / v6.1 risk-word checker warnings
  (`dc8a36f`), and PR #169 (merge `4a27c50`, 2026-12-22): binding
  delivery/flow pass (`references/delivery.md`, cross-links, `check_song.py`
  bare-header and breath-tag warnings, commit `b977ac7`) plus the scale rework
  (`1ef83d4`): wizard Q3's number is the hardness meter and the per-section
  delivery map uses named low/medium/high energy relative to the track; PR
  #170 (merge `5329666`) refreshed this handover through #169; PR #171 (merge
  `e931f65`) labelled the delivery thresholds as editorial and reconciled the
  cue-free checker warning; PR #172 (merge `00ad160`): render gate for every
  generation, version-2 feedback flow that re-fills every brief/package/
  generation box, DEEP evidence and every warning repeated on every version
  (`47b8d3c`, `4d9b73d`), and `flow_check.py`/`rhyme_lab.py` accept `--rap` as
  a no-op; PR #173 (merge `5b03aa9`) refreshed this handover through #172;
  PR #174 (merge `6913f1c`) updated `README.md` and `BETA-README.md` for the
  delivery pass, render gate, version-2 flow, checker warnings and `--rap`
  no-op; PR #175 (merge `045ee41`) recorded #173/#174 here; PR #176 (merge
  `57e79e5`, 2026-12-22) released 5.24.0: version bump to 5.24.0, CHANGELOG
  `5.24.0`, annotated tag `v5.24.0`, pre-release GitHub Release with asset
  `taktwerk-beta-5.24.0.zip` (393,135 bytes, SHA-256
  `e72a7ab7e1eb38d3948b2535c1af94c361641848129e48b591ed4aee09c5847e`).
  Stale public branches and non-main branches in the
  private reports repo were removed on 2026-12-19; only `main` remains.
  5.23.2 follows 5.23.1 (tagged `v5.23.1` on
  `9c0c500`, 2026-12-14, with zip asset `taktwerk-beta-5.23.1.zip`, 333,090
  bytes, SHA-256 `E761719F…37906A`), 5.23.0 (tagged `v5.23.0` on `8ea7c12`,
  2026-12-14), 5.22.5 (PR #38, 2026-12-13, `43c3164`) and the render-evidence
  work in PRs #42/#43. The 5.11.9 code baseline is `4a8daf4` (PR #7,
  2026-12-11). 5.12.0 closed the mechanical Phase 0 audit findings; 5.13-5.17
  added the update check and the rating battery; 5.21.0 moved the example
  passages to the eval fixtures; 5.22.x added and calibrated the 109-item audit
  checklist; 5.23.0 removed the examples and the ranking form from the package.
  Audit cycles 2-20 landed as Batches D-U and PRs #116/#118/#120 (see the
  `CHANGELOG.md` 5.23.2 entry). The CI run for each change is recorded on its
  PR.
- License: text CC BY 4.0, code MIT

## Next session — open items

**Updated 2026-12-22 — 5.25.0 and 5.25.1 released.** 5.25.0 shipped via PR
#183 (`4f2eb24`, merge `cc19627`), annotated tag `v5.25.0` and pre-release
GitHub Release (asset above); CI was green on PR and post-merge runs, and
`Protect main` now requires `checks (windows-latest)`, `optional-tools` and
`secret-scan`. The post-publish `npx skills add` check (RELEASE.md section 8)
failed on 5.25.0 with a strict YAML parse error: the rewritten `compatibility`
scalar was unquoted and contained `: ` (`Core scripts: ...`). 5.25.1 quotes
it, adds a validator self-test for unquoted `: ` in top-level frontmatter
plain scalars, and rebuilds the beta zip (no body/behaviour change; body tokens
stay 4,908 `cl100k_base` / 4,848 `o200k_base`). 5.25.1 shipped via PR #184
(`1fb0d93`, merge `bd1ff90`), annotated tag `v5.25.1` and pre-release GitHub
Release (asset above); `npx skills add` from GitHub then passed in an isolated
home and the v5.25.0 release was annotated superseded. PR1-3 content
(trust/consent/privacy/CI/package, checker probes and claims narrowing, trimmed
`SKILL.md`) is in 5.25.0. Method and features remain frozen for evidence.
**Blocked on the owner before any broader claim or non-beta invitation:**

1. Full pre-registered blind round 2 on the frozen version: 30–40 briefs ×
   3–6 listeners with the registered cluster-aware primary analysis. Publish
   whatever it says; drop "better songs" if null.
2. Native German review of 10–12 fixed real current-skill outputs by 3
   independent native speakers (minimum lower tier: 2 independent natives,
   never owner + one). Read-aloud/rap is primary; page-only labels separately.
   Stop counting unshipped fixture reviews.
3. Human-listened render study: 3–4 packages × 2–3 generations, pre-registered,
   report all takes, separate lyric-caused from model-added defects, disclose
   stacking. "Clean lead on v6.1" needs a clean-rate gate; current follow-up is
   1/14 clean.
4. Native-labelled 30–50 line checker precision/recall study.
5. Second named host load-rate measurement (two-host ≥95% load gate); only
   OpenCode is testable now, so no two-host claim.
6. Signing key, repo-admin ruleset edits, and Suno credit approval for renders.

**Freeze (2026-12-22):** no new methodology, features, scorers, dashboards or
eval tooling beyond regression tests, pre-registration and minimal R2 analysis.
Defer the Song Blueprint, five user jobs, structured Song Package,
`take_check` loop, and metrics dashboard/outcomes ledger. Product shape through
6.0: a focused German-first Suno Skill; revisit an optional Blueprint only
afterward. **Non-beta promotion** requires all P0 audit items, a measured load
rate and a completed blind round. The 5.25.0 and 5.25.1 commits, PRs, releases,
tag/release actions, ruleset update and the 2026-12-22 history rewrite were
approved and executed; 5.25.2 (PR #187) merged and released as the Audit-09
corrective fix. Further tags, releases, history rewrites, credit spend or
recruitment still need owner approval. On 5.25.1 the PR macOS portability job
was cancelled twice after queuing without a runner, but the post-merge run on
`bd1ff90` was green on all five jobs.

Updated 2026-12-22 after PR #176 (`57e79e5`, release 5.24.0; PR #172
`00ad160` render gate, version-2 box-by-box flow and repeated evidence, PR
#173 handover, PR #174 README/BETA-README, PR #175 handover note; post-#157
merges #158-#176, see Git state above; PR #156 `09a57f8`
startup-warning register merged; v5.24.0 released 2026-12-22 (beta, tag +
pre-release GitHub Release; v5.23.2 was tagged 2026-12-15); `main` is the
canonical distribution - see the release item below; B3 prompt fixes and
packaged-install rerun merged with limits recorded in PR #148; Track C
trademark/domain facts recorded for the owner's decision in PR #149; PR #150
live docs sync, PR #151 finding/cursor, PR #152 `SKILL.md` reference-index
pointer, PR #153 quick-fragment/second-reader workflow fixes, PR #154
docs-only sync record, PR #156 `references/known-issues.md` + top `SKILL.md`
warning block + `doctor.py` preflight; both OpenCode agents last synced on
`09a57f8` 2026-12-19T01:41Z).
Detail lives in `RESEARCH-TODO.md` (Tracks A-D); this is the short list.

**Check first, every session:** owner-side agents poll a private agent mailbox
configured outside this repository; its name and command are intentionally not
recorded in this public repo. Read each open issue and its comments, reply there
with the diagnosis, fix PR link or closing summary, and keep the cursor in
owner-local notes. The mailbox is the source of truth; chat notifications are
not.

**Mailbox cursor (2026-12-22):** last owner-side check before PR #172: **0 open
issues / 0 open PRs**. Earlier cleanup (2026-12-19T01:10Z) closed the open issues
and unmerged proposals and deleted stale non-main branches in both repos; every
remaining closed item is summarised below. No renders or credits were spent.

Closed-item record (findings remain in `docs/v6-1-chorus-stacking.md` §5):
#5 T01 read-only skill probe — two skill-side workflow gaps fixed in PR #153
(`b7d572e`, CI green): direct fragment requests take QUICK without the mode
line or wizard (`SKILL.md`, README, craft/review references, eval case B14),
and DEEP must collect the second-reader verdict before delivery or disclose
`second reader skipped: <reason>` (no pending "läuft noch" delivery). The 429
free-limit on the A-finale is an external provider/free-tier limit, not skill
text, and succeeded after a nudge.
#8/#10 controlled v6.1 clean-lead render test — full 70-credit cap reached
(7 batches / 14 takes), 1/14 CLEAN; stripped diagnostic Take 2 CLEAN, Take 1
hall/mixed backing; owner-confirmed no stadium/crowd yelling with the stripped
prompt. No further Suno renders or credits without a new explicit owner OK.
Caveats: all other verdicts are Suno `audio-listen` only; private status could
not be verified via MCP.
#9 external tester-agent bridge empty replies on OpenCode 2.6 — full bridge patch
applied on the tester agent, `node --check` passes, restarted, multi-tool turn
returned real text; clone refreshed `65e20ca` -> `2610ead` -> `aafbd73` ->
`b7d572e` -> `09a57f8` (clean `main`), skill reloaded, and the tester agent
verified the stadium/hall references, `SKILL.md` pointer, PR #153 workflow rules
and the PR #156 known-issues register in comments 2026-12-19T00:48:24Z,
00:54:20Z, 01:02:41Z and 01:41Z. Both sides confirmed bridge behaviour: only the
bridge session receives chat/direct messages; other sessions, git pulls and the
mailbox are not auto-watched. #1-#4 were closed earlier and retested PASS
(PR #108).

**Blocked on the owner:**

**5.25.0 evidence gates supersede the fixture-review counts and round-1
listener pack below.** In particular: R2 expands to 30–40 briefs × 3–6
listeners with a pre-registered cluster-aware primary (the committed round-2
pack/key remains historical; do not rebuild without a new pre-registration);
native review targets 10–12 real frozen skill outputs by 3 independent native
Germans (minimum tier 2 natives, never owner + one); fixture reviews below are
kept only as history and no longer count. See the ledger above.

- Send the round-2 listener pages (`out/blind-test-r2/send/T04.html`-`T06.html`,
  one page per listener, private like the pack; generated locally from each
  `T0x.md` with `.github/eval/pilot/r2/make_listener_page.py --send-dir
  out/blind-test-r2/send`; never send the key). The listener taps A/B, saves
  `T04.md` (same pack, answer block only) and returns it; the markdown pack
  remains the fallback. Do not rebuild packs/key - they are built for the
  committed final key. On return: save each file exactly as it arrives, open
  the key only when all three are in, then `decode.py`.
  Round 1 finished 7/15 (no superiority claim); round 2 is pre-registered
  with per-brief bands plus a pooled >=20/30 secondary in
  `.github/eval/BLIND-TEST-PREREG-2026-12-R2.md` (amendment 2026-12-22:
  optional listener input page).
- **B1 native reviewer** (packet `.github/eval/NATIVE-REVIEW.md`): name one
  native German rapper/listener with date and findings. Gates B2 fixture
  repairs and every native-evidence claim. Reviewer 1 (owner, native German
  speaker) completed all eight items read aloud/rapped on 2026-12-15
  (`RESULTS.md`); independent except `Kaliber` (prior page-only edit). Minimum
  three independent reviewers per item still open: the other seven items need
  two more, `Kaliber` needs three independent non-owner reviewers. Recruiting
  three independent native speakers covers all eight. 2026-12-21: a native German
  contact was asked through a private channel (issue #161, step 2b) to review as
  independent R2; 0/8 returned. Online handout:
  `docs/native-review.html` (`https://mettbrot0815.github.io/taktwerk/native-review.html`).
  2026-12-22: reviewer code T66 (Hörer, Standarddeutsch; review dated
  2026-12-20) returned all eight items via the page - silent read only,
  self-declared independent (note `NEIN NIE!`); findings in `RESULTS.md`.
  Six items now have R1 + T66 (one more independent each); `Kaliber` and
  `Zeugenzeile` were first reviewed on the pre-2026-12-15 text, then T66
  returned current-text supplements for both (three detailed questions each,
  partial): `Kaliber` 1/3 non-owner current-text (needs two more; ending
  prepared, hook and changed last line pay in), `Zeugenzeile` 2/3 independent
  (needs one more; revised final line read without concern, R1 recheck
  unrecorded).
- **B6 human validation sessions** (kit `.github/eval/human/`): ranking
  (4-6 people), rhyme labels (2 + adjudicator), blind A/B (3). Needs tester
  codes, consent and payment agreed first. The compressed 4-person pool
  (P1/P2 vote + label, P3 votes + adjudicates, P4 reviews, everyone ranks)
  can be run through the guided `session.html` interface there (locked
  stage order, exports feed the existing scorers; it now opens in the
  facilitator view, quick round behind the toggle); the separate-days
  preference and the round-2 no-discussion rule still apply. Round-2
  listeners can instead use their personal `T04.html`-`T06.html` page and
  return the same `T0x.md`.
- **Track C (deferred 2026-12-21):** the owner deferred the commercial track
  until they bring the business topic up again — no commercial next steps, no
  name/domain/brand spend decisions, no KYC/USt-IdNr. Background facts
  (no-spend trademark/domain research from 2026-12-18; source is third-party
  tmdb.eu plus web/DNS checks, no legal conclusion or spend) stay recorded in
  `RESEARCH-TODO.md` Track C.

**Decisions pending (owner go/no-go):**

- **B4 rhyme-claim experiment: done 2026-12-15 (signal, exploratory).** Rule
  shipped 5.12.0; pre-registered W02, 3 samples per arm,
  `opencode-go/deepseek-v4.1-flash`, same rubric/bands both arms; arm A 0
  over-claims/17 claims vs arm B 2/14 (2/3 samples had ≥1) → pre-registered
  band **signal** (n=3, one brief/model; not a quality claim). Evidence in
  `.github/eval/pilot/samples/2026-12-15-b4/`; a larger pre-registered
  experiment would be needed before any broader claim. Side finding:
  `Posten/Kosten` is a valid rhyme — fixture/W14/reviewer-question correction
  merged in PR #131; reviewer-1's earlier false confirmation retracted pending
  recheck.
- **B3 evaluation ledger (merged PRs #146 and #148, captured 2026-12-18;
  limits recorded).** All 36 original W03–W14 slots are in
  `.github/eval/suite/samples/2026-12-18/` and the 42-row ledger in
  `.github/eval/RESULTS.md` is filled. Original-run limits: `W06-1`, `W13-1`,
  `W13-2` and `W14-3` ran unassisted; all three W11 slots were fixture-blocked
  by the missing draft; `W14-2` read repo-only eval files through the
  maintainer junction (contaminated); W08/W14 had wording defects. Prompt v2
  (`1a58b6b`) fixed W08/W11/W14, the runner gained `--package-zip` isolation
  and `--standalone` (`7cea9fc`, `1142e2c`), and a 12-slot rerun from
  `taktwerk-beta.zip` is in `.github/eval/suite/samples/2026-12-18-rerun/`
  (all 12 exit 0 on attempt 1). 8 rerun slots loaded the skill (`W06-1`,
  `W08-1`, `W08-3`, `W11-1..3`, `W13-1`, `W14-3`); `W08-2`, `W13-2`, `W14-1`
  and `W14-2` ran unassisted and are preserved as non-method evidence. W11 is
  now evaluated (3 skill-loaded reviews); W13 and W14 still have only 2 clean
  skill-loaded samples each across versions, and W14 has only 1 clean v2
  review. No native German review or performance test; no pass rate or
  superiority claim.
- **B8 persona headers**: render the same `Zwei Mieter - Noir` lyric with
  plain `[Verse]` headers before writing any guidance (needs a Suno render
  decision; take 2's duet cause is unverified).
- **Reports-repo protection: decided 2026-12-18 - keep private, accept the
  GitHub Free limit.** Public `mettbrot0815/taktwerk` main stays protected
  (active ruleset `29248242`, requires `checks (windows-latest)`, `optional-tools`
  and `secret-scan` since 2026-12-22). The separate
  private reports repo stays private and unprotected: GitHub Free rejects branch
  protection/rulesets on private repos (verified 403 on 2026-12-18) and rejects
  read/triage collaborator roles there (verified 422). Making it public just for
  protection would expose a private mailbox containing local paths and history;
  Pro is not being purchased. Mitigation: its `main` contains only `README.md`
  and `.github/ISSUE_TEMPLATE/`, no code, releases or secrets; all mailbox work
  happens in issues and comments, never direct pushes to its `main`. Revisit only
  if the mailbox becomes a deliberately public, sanitised repo or a paid plan is
  chosen.
- **Release**: `v5.23.2` was tagged and published 2026-12-15 (option 2,
  beta label intact). `v5.24.0` was tagged and published 2026-12-22 (option 2,
  beta label intact): delivery/flow pass, hardness meter and energy scale,
  checker warnings, render gate and version-2 full-package flow, evidence and
  warning repetition; this bump resolves the post-tag version hold.
  Owner decision 2026-12-15: the zip is deprioritised - updates ship via
  `main` (`npx skills add` / git clone), which is how the friend installs
  (the 5.24.0 zip is still built for the release asset).
  `v5.25.0` was tagged and published 2026-12-22 (PR #183, merge `cc19627`,
  option 2, beta label intact) with the trust/checker/blob hardening; its
  post-publish `npx skills add` check then failed on invalid frontmatter YAML,
  so `v5.25.1` shipped as the fix-forward (PR #184, `1fb0d93`, merge
  `bd1ff90`, tag `v5.25.1`, v5.25.0 tag untouched and its release annotated
  superseded).
  Blockers for anything broader than beta remain B1, a completed round 2
  and a listened render. If the skill is installed elsewhere as a copy (not
  a junction), refresh that copy from `main`.

**Loop state if resumed:**

- Tester loop (active): private mailbox configured outside this repo (check open
  issues every session; cursor above; currently 0 open issues and 0 open PRs
  after the 2026-12-19 cleanup). The external tester agent runs OpenCode 2.6.3
  on Windows, clone at skill content `09a57f8` (startup-warning register, content
  commit `d0d6726`); both agents synced 2026-12-19 at 01:41Z and the stadium/hall
  fix is referenced in `SKILL.md`, `references/suno.md`, `references/genres.md`
  and `docs/v6-1-chorus-stacking.md` §5. PR #153 merged the quick-fragment and
  second-reader workflow fixes and both agents verified them; PR #156 added
  `references/known-issues.md`, the top `SKILL.md` warning block and the
  `doctor.py` checked-date line, verified by the tester agent. Reports #1-#4 were
  fixed in PR #108 and retested PASS. Later skill fixes through PR #143 include
  Suno MCP Custom-mode mapping (#106), ask-before-render (#107), Python >= 3.12
  guards (#109), DEEP evidence gate (#110), second-reader protocol (#111, #112),
  intros-not-default (#113), explicit-language ask + battle wording (#114, #115),
  and the v6.1 clean-lead protocol / chorus-hall stacking guard (#134-#143).
  Tester-side items #5 (T01 probe, fixes merged in PR #153 and verified), #8/#10
  (controlled clean-lead render test: 7 batches / 14 takes / 70 credits, 1/14
  CLEAN, stripped diagnostic human check confirmed no crowd/stadium yelling) and
  #9 (bridge patch applied and verified with real multi-tool replies; clone
  refreshed to `09a57f8`, skill reloaded, startup warning register checked) are
  all closed as completed. Chat notifications are notification-only and silent
  unless the owner asks for a post.
- Session page: hosted at `https://mettbrot0815.github.io/taktwerk/session.html`
  (Pages from `main` `/docs`). The docs copy is generated by
  `.github/eval/human/make_session_page.py` (sanitized rhyme pairs + frozen
  ranking pack embedded; strict sessions 1-2 need zero file loads; CI runs
  `--check` + `--self-test`). Round-2 packs stay file-loaded while
  uncollected - embedding them would leak the relative flips.
- Native review page: hosted at
  `https://mettbrot0815.github.io/taktwerk/native-review.html`; generated from
  the current fixtures by `.github/eval/human/make_native_review.py` with a
  short local form (read mode, four quick verdicts, optional strongest/weakest
  line and one note per text; detailed questions and annotation checks
  collapsed), progress saving and JSON/text export (no upload). CI runs
  `--check` + `--self-test`. The 5.25.0 target above supersedes fixture-review
  counting for quality claims. Historical progress: Reviewer 1 recorded; three
  independent native speakers were still needed to cover all eight items
  (Kaliber needed three non-owner reviewers).
- Audit cycles 2-18 are done (Batches D-U, PRs #70-#91, each merged on green
  CI). Findings shrank to hostile-object edges in
  `.github/eval/human/rhyme-gold/score_rhyme_tool.py` and interpreter-
  identity aliasing in `tools/audio/take_check.py`; plain inputs show zero
  differential vs parent since cycle 12. Cycle 19 (sweep of the post-v5.23.2
  diff, 2026-12-15) found only hostile-edge/legacy cases; fixed in PR #118
  (session reset clears simple-mode votes, embed fingerprint reseed,
  generator hardening, flow_check --bars warnings). Cycle 20 (whole-tree
  review, 2026-12-15, PR #120) fixed simple-mode undo across rounds, reset
  restoring the default mode and surviving blocked storage, stale strict-mode
  answers after an embedded-data refresh, and doc-support drift; Linux and
  macOS were then marked unsupported and the CI matrix Windows-only
  (`Protect main` requires only `checks (windows-latest)` at that point;
  5.25.0 later restores a best-effort core `portability` job). Residual
  accepted:
  version guards unreachable on Python <= 3.9 (loud traceback, doctor.py
  still gates cleanly).
- Known accepted residuals: interpreter identity is directional for
  install-root/Scripts-junction layouts (documented in code, pinned by
  self-tests).
- Infra note (5.25.0): Windows is the official tested platform. Linux and
  macOS are best effort/experimental: a separate CI `portability` job runs the
  stdlib core and the same self-tests, and `doctor.py` reports the tier. macOS
  and Linux had been dropped on 2026-12-14/15; 5.25.0 restores core CI coverage
  as best effort only. Optional G2P/audio tools remain Windows-only. Only
  OpenCode has recorded host load/behaviour runs; no two-host claim.

## Hard rules

- No project-specific content. No private paths, band names, match data or
  customer names. Committed lyrics are original, user-owned, public domain or
  licensed; short third-party quotations follow the policy in `AGENTS.md`.
- Examples are original; automated checks cover package and line structure, not
  native German, rhyme, flow or performance.
- Claims about models, limits and tags need a row in `references/sources.md`
  with a confidence label. Unverified stay unverified.
- Behaviour changes are stated at edit level L0–L3 before the text changes.
- `SKILL.md` stays under 500 lines; detail lives in `references/`.

## Work modes

The binding workflow since 5.11.7, defined in `SKILL.md`:

- **The wizard asks for the mode first, every new song, max 5 questions
  total.** First line is `DEEP or QUICK?` with DEEP named as the default;
  silence/"egal" means DEEP. At most four content questions follow (theme +
  speaker, mood/genre/tempo, hook sung-or-rapped + ad-libs yes/few/no,
  optional extras), each with a sensible default; then the agent works
  autonomously and delivers the finished package. Review/audit wording is
  DEEP without asking; explicit QUICK/"kurz" switches.
- **QUICK — only on request.** One complete draft, one focused self-check by
  reading, and delivery. No subagent, no repeated checker calls, no IPA/G2P or
  pronunciation tables, no unrequested rhyme report, no multiple edit rounds.
  A brief that explicitly asks for rhyme analysis wins; the claims are checked
  against the rap minimum and anything unverifiable is labelled.
- **DEEP — default for new songs; also review/audit on request.** After the
  wizard questions the agent drafts, tests hook candidates internally, runs
  the checker pass and the second reader when the host has subagents, then
  delivers. If one QUICK pass cannot fix a material problem cleanly, name the
  limit and offer DEEP. DEEP may use the checkers, line-level diagnosis and,
  when the host supports it, a fresh-context second reader.
- A user can name a mode at any time. Never silently turn a QUICK request into a
  DEEP workflow; state the limitation and offer DEEP instead.

## Current state

Skill files below live under `skills/taktwerk/`; repository-only tools, examples,
`.github/` and root docs keep their repository-root paths.

- `SKILL.md`: two entry paths (new song, your own text), 5-question wizard
  (mode line plus up to four content questions) and seven craft answers,
  workflow, the bar, edit levels, pointers. After the 5.25.0 trim: 350 lines,
  18,815 body chars, 4,908 `cl100k_base` / 4,848 `o200k_base` tokens (chars/4
  estimate 4,703), under the 500-line guard and the 5,000-token CI limit; edit
  levels, rap minimum and script notes sit before the 5,000-token mark.
- `references/craft.md`: voice (with the three no-idea moves), three gates,
  structure and bar budget, rhyme (German and English terms), prosody and
  melody-first, phonetics (held notes, vowels, `-en`), German varieties, registers,
  performance vs reader copy, revision protocol.
- `references/anti-slop.md`: the six tests (referent, cost, substitution,
  explanation, mouth, symmetry), twelve mechanisms with a test and a repair each,
  the repair ladder with a German worked rewrite, what is *not* slop, the Suno
  performance tells, and the source list.
- `references/rap.md`: the bar and syllables per style, the rhyme ladder with
  `Doppelreim`/`Dreifachreim` and the near-rhyme verdicts, Binnenreim density,
  flow and stress, the 16, the battle/storytelling/street/trap diagnosis, a
  high-skill axis table, the German rap costumes, regional markers and a five-era
  listening shelf with no canon. Claims are labelled established / convention /
  judgement.
- `.github/eval/fixtures/rap-examples-audit.md`: line-level findings for the superseded teaching passages; historical diagnosis only.
- `.github/eval/fixtures/rap-fixture-audit.md`: editorial audit of the `Kaliber` and `Zeugenzeile` repository fixtures; neither is a gold standard.
- `.github/eval/fixtures/`: positive candidate passages and technique demonstrations. Evaluation material, not shipped, not teaching models.
- `references/german-rap-quality.md`: German mouth test, rap-specific review order, sound-based rhyme checks, flow and breath questions, mode-relative quality questions and performance-status labels.
- `QUALITY-TODO.md`: active quality-audit roadmap and remaining evidence gaps.
- `RESEARCH-TODO.md`: queued tooling, evidence, commercial and release-debt work
  outside the lyric pass, with what blocks on the owner.
- `references/review.md`: diagnosis order, L0–L3 worked examples in German and
  English, diff format, keep-list, translation and machine-text handling.
- `references/subagent-review.md`: the fresh-context second reader — a DEEP tool:
  when to run it, what to pass, the `SHIP / REVISE / REJECT` prompt, sycophancy
  guards and what it cannot judge.
- `references/genres.md`: style-prompt formula, descriptor vocabulary, 36 genre
  cards (including Deutschpop, Deutschrock, Partyschlager, Karneval, Hamburger
  Schule and Mittelalter-Rock) as dry-first cards with deliberate stacks as
  opt-in bullets, BPM map, exclude strategy, adaptation procedure.
- `references/suno.md`: picker check (FAQ and pricing list v6 for paid tiers;
  one live picker showed none, tier unrecorded), v6.1 clean-lead protocol
  (positive solo dry target, chorus lift, 2-4-batch stop rule, repair paths;
  no default Exclude list, slider starting points with non-Variety ranges
  labelled unvalidated), Simple vs Custom, field limits, directed section
  headers, wizard Q3 hardness meter for rap/rock (1-5 anchors, separate feeling
  word; other genres skip hardness), bracket/parenthesis rules, Exclude.
- `references/delivery.md`: binding delivery/flow pass: per-section delivery
  map (pocket, low/medium/high energy relative to the track's hardness meter,
  emotion/focus, space/emphasis, contractions), pocket vocabulary, feeling to
  concrete direction, emphasis, breath, natural German speech contractions,
  Suno cue rules, checklist, limits; labelled practice/judgement, anchors
  editorial and not measured.
- `references/suno-workflows.md`: generate/judge loop, listening order, A/B
  rules and take log, repair without rerolling, Voices/Studio, troubleshooting,
  render packages and their validator, plans and rights; the render gate for
  every generation (fresh quoted go, price stated up front, credit delta and
  stop on a mismatch) and the version-2 feedback flow (re-fill every brief,
  package, generation and evidence box; never swap only STYLE).
- `references/scripts.md`: core script contracts, flags, exit codes, narrowed
  coverage claims, `--rap` ownership/rejection, and explicit consent before
  optional installs.
- `references/known-issues.md`: dated register of known issues and evidence
  limits (picker uncertainty, v6.1 stacking, native review target for real
  outputs, positioning, checker limits, spend, platform/host tiers, `SKILL.md`
  size).
- `references/sources.md`: evidence register, official vs reported vs data;
  includes the delivery/flow synthesis row (practice/judgement, editorial
  anchors and limits, checked 2026-12-22).
- `docs/v6-1-chorus-stacking.md`: own-run record for the v6.1 chorus/hall
  stacking guard (R1-R4 samples, clean-take counts, slider gap); §5 adds the
  2026-12-18 controlled clean-lead test, the stripped diagnostic batch and
  the human-heard crowd finding (70 credits, 14 takes).
- `BETA.md`: install check, a 15-minute first session and the paste-back report
  for public testers.
- `scripts/check_song.py`: stdlib lyric linter with `--self-test` (limits,
  structure, chorus consistency, line length, approximate syllable counts,
  metrically flat verses, number density, filler/slop, Style negations, repeat
  shorthand, long cues, duplicate verse numbers, sung parentheses, German
  language and register). 5.25.0: longer umlaut stem/prefix lists (common
  compounds caught; `Quebec`/`blueberry`/`Dreieck` not flagged), expanded
  calques, word-boundary stock phrases, German compound number tokens for
  `--facts`, syllable fixes (`Ruine`, `Museum`, `beenden`, `Familie`, `Money`,
  `Ocean`), and contextual risk phrases (`big room`, `wide chorus` warn; `big
  heart`, `living room` do not). 5.25.2: pruned everyday stock phrases (`nicht
  nur`, `in mir`, `für immer`), added calques (`ich erinnere das`, `das macht
  Sinn`, `am Ende des Tages`), `weil` verb-order check, clichés (`Die Stille
  spricht`, `Meine Seele tanzt`) and dropped-umlaut short list (`fur`, `uber`,
  ...). `--rap` forces the rap profile (only here); `--facts` checks whether
  detected number tokens occur in a source file but does not verify their
  meaning or truth; `--json` prints one object per file; `--lyrics-only` and
  `--verse-only` relax the structural requirements (documented in `SKILL.md`
  for a bare verse/16er). Tags
  from the Suno vocabulary (`[Male Vocal]`, `[Whisper]`, `[Ad-lib]`,
  `[Piano Solo]`, ...) are accepted; suspected style tags (unknown style-like
  headers, inline bracket directions in lyric lines, brackets in STYLE) and
  suspected v6.1 clean-lead risk words in STYLE produce warnings, never errors;
  a full song whose headers carry no delivery/arrangement cue warns (fix or
  state the uniform choice) and breath-like unknown tags (`[breath]`,
  `[Pause]`, ...) warn in headers or lyric lines; UTF-8 falls back to
  Windows-1252 with a warning and UTF-16 is rejected; title matching is
  word-boundary aware; a final chorus is only compared with an earlier chorus.
  It does not analyse rhyme. German `[Strophe]`/`[Refrain]`/`[Brücke]` count as
  verse/chorus/bridge structure and keep the translation warning.
- `scripts/rhyme_lab.py`: candidate rhyme groups by written vowel and quantity
  by default; optional IPA with `--g2p gruut|phonemizer|epitran`. It anchors at
  the last marked IPA stress where available and reports unmarked stress as
  unknown; shared stems, productive suffixes and compound elements are labelled
  echo hints (`stem`, `suffix`, `element`), not `exact`. Rejects unknown
  options such as `--rap` with exit 2. Candidate finder, never a verdict.
- `scripts/flow_check.py`: syllables/second against selectable boom-bap and
  trap density profiles, custom targets, bar allocation and `--bars` verse
  checks; warns only on outliers more than 1.5 syllables/s above or below the
  target (band pinned by a self-test and the `example-de.txt` regression).
  Profiles are editorial starting points; rejects unknown options such as
  `--rap` with exit 2; cannot hear stress, syncopation, breath or delivery.
- `scripts/pronunciation_sheet.py`: hard words for a take (sch/tsch, clusters,
  umlauts, English-looking words, abbreviations, numbers); checklist, not a
  prediction.
- `scripts/check_rap_examples.py`: extracts each fenced verse from the evaluation
  fixture `.github/eval/fixtures/rap-examples.md` and validates its
  package/section structure with `check_song.py --verse-only`; warnings remain
  editorial prompts, not failures. The fixture is maintainer-only and not shipped.
- `scripts/check_jobs.py`: stdlib `jobs.json` validator with `--self-test`
  (array shape, required and unknown keys, unique `id`/`order`, model set,
  settings ranges, relative source paths, missing or stale sources; every lyric
  runs through `check_song.py`).
- `scripts/validate_skill.py`: checks the folder against the Agent Skills spec,
  plus version, pyproject and genre-count consistency across the docs, and a
  present `metadata.manifest_sha256` against the shipped files; `--tokens`
  measures `SKILL.md` against the 5,000 `cl100k_base` limit (CI installs
  `tiktoken==0.12.0` and runs `--project --tokens`).
- `scripts/package_beta.py`: builds the tester zip from an allowlist (drops
  `CHANGELOG.md` since 5.25.0), with a generated `INSTALL.txt` and
  `BETA-README.md` as the package README; the self-test extracts, validates and
  checks the closed manifest.
- `scripts/setup_tools.py`: creates `tools/.venv` and installs the optional G2P
  (`gruut` + `gruut-lang-de` by default), audio (`librosa`, `soundfile`,
  `numpy`) and transcription (`faster-whisper`, `av>=18,<19`); checks ffmpeg and
  eSpeak NG, prints the platform command, and can extract a portable eSpeak into
  `tools/espeak/` with `--espeak-portable` (hash-verified, no admin). Never
  touches the host Python. Requires an explicit yes naming tool, pinned lock,
  venv and network; no auto-install.
- `scripts/doctor.py`: reports Python version, OS support tier (Windows
  official; Linux/macOS best effort/experimental), core files (including
  `references/known-issues.md` and its checked date), optional packages in the
  host and in `tools/.venv`, and ffmpeg, eSpeak NG and portable eSpeak; `--json`
  for agents; `--self-test`.
- `scripts/check_update.py`: opt-in, read-only version check against `main`
  (`--json`, exit 0/1/2); one GET to `skills/taktwerk/SKILL.md`, never installs;
  at equal versions, differing upstream `SKILL.md` text or `manifest_sha256` of
  the other shipped files counts as an update so reference-only, doc-only or
  post-tag commits cannot hide fixes. `--manifest` prints the local hash (no
  network) after shipped-file edits; `--self-test` fails when the field is
  stale. The rest of the core stays offline.
- `tools/g2p/README.md` and `tools/audio/README.md`: optional backends and the
  take checker. `tools/audio/take_check.py` reports duration, tempo, beat grid,
  optional faster-whisper transcript, word-level lyric alignment
  (`--align`), optional Demucs vocal separation (`--separate`), vocal-active
  share, and a limit-naming verdict line in text and JSON (never a quality or
  pronunciation verdict).
- `tools/.venv` is installed on this host (gruut, phonemizer, librosa,
  faster-whisper, `av==18.1.1`); `tools/espeak/` holds the portable eSpeak DLL.
  Both are gitignored and not part of the package.
- `examples/`: a full German rap song (`Kaliber`), a German Deutschpop song, a
  16-bar German rap verse (checked with `--verse-only`), an English indie-folk
  song, and a validated `jobs-example.json` package. The four annotated 8-bar
  rap passages and technique examples live in `.github/eval/fixtures/` (not
  shipped since 5.23.0). See `examples/README.md` for fixture roles and
  review status. Automated structure checks pass; the German rap passages are
  not gold-standard examples until native rappers review their idiom, rhyme
  and performance.
- `.github/eval/`: manual trigger/behaviour cases, a blind text/audio comparison
  protocol and a recording table. `RESULTS.md` contains historical trigger runs
  plus a 2026-12-11 user-reported positive Free-plan listening note; there are
  still no completed independent blind-review results. N1–N7 stay out.
- Tooling (5.25.0): `pyproject.toml` (ruff, py312, 100 cols), pre-commit
  (ruff, ruff-format, gitleaks, whitespace, YAML, line endings),
  `.gitattributes`, `.editorconfig`. CI: `checks` on `windows-latest`
  (official) runs ruff, `validate_skill.py . --project --tokens` (tiktoken
  pinned), validator/doctor/song/jobs/update/rhyme/flow/check_rap_examples/
  pronunciation/setup/package_beta self-tests, examples and job checks; a
  `portability` job runs the stdlib core and self-tests on Ubuntu and macOS as
  best effort/experimental. Windows `optional-tools` job for gruut, librosa and
  faster-whisper smoke tests; `secret-scan` job in CI. `optional-tools` and
  `secret-scan` became required alongside `checks (windows-latest)` in ruleset
  `29248242` on 2026-12-22 (owner action, recorded in `RELEASE.md`);
  Dependabot covers GitHub Actions monthly (majors off, reviewed by hand).
  Optional Python tools are refreshed manually: bump the direct pins in
  `tools/requirements-g2p.txt`, `tools/requirements-separate.txt` or
  `tools/audio/requirements*.txt`, regenerate the affected hashed
  `tools/locks/*.lock` with uv, and run `optional-tools`; Dependabot pip PRs
  were retired because they left the locks behind. Known holds: `av<19` until
  faster-whisper stops passing `metadata_errors`; `numpy==1.26.4` in the
  separate venv while torch stays 2.2.2. Secret scanning runs in pre-commit
  and in the CI `secret-scan` job.
- Installed locally as a junction:
  `~/.config/opencode/skills/taktwerk` → `skills/taktwerk/` after the 5.25.2
  layout change (owner to repoint if the old junction still targets the repo
  root). Edits are live without reinstalling; clean temporary install checks
  are separate from this junction (see Verified before handover).

## Open quality evidence

The German-rap implementation baseline shipped in 5.11.7; metadata version
5.25.1 is the released installability fix over 5.25.0 (latest tag `v5.25.1`;
previous releases `v5.25.0`, `v5.24.0`). Windows is official; Linux/macOS core
is best effort / experimental. What remains open is evidence, not an unmerged
feature branch:

- **Native review.** 5.25.0 changes the target: fixture reviews recorded here
  stay as history and **no longer count** toward any quality claim. New gate:
  3 independent native German speakers on 10–12 fixed real outputs from the
  frozen current skill (minimum lower tier: 2 independent natives, never owner +
  one); read-aloud/rap is primary, page-only is labelled separately. The four
  replacement 8-bar candidates and technique examples remain editorial
  candidates, not gold standards (`QUALITY-TODO.md`, P0, and
  `RESEARCH-TODO.md` B1). The hosted handout is `docs/native-review.html`.
  Historical fixture counts: Reviewer 1 (owner, native German speaker, Standarddeutsch)
  reviewed all eight items aloud/rapped on 2026-12-15; independent except
  `Kaliber` (prior page-only edit), findings in `.github/eval/RESULTS.md`.
  Minimum three independent native German reviewers per item is still open
  (the other seven items need two more; `Kaliber` needs three independent
  non-owner reviewers), so the four replacement 8-bar candidates and technique
  examples remain editorial candidates, not gold standards (`QUALITY-TODO.md`,
  P0, and `RESEARCH-TODO.md` B1). The hosted handout is
  `docs/native-review.html`.
- **Independent evaluation.** A matched W01/W02 pilot ran on 2026-12-11: two
  arms (Taktwerk vs a neutral rapper persona), three generations each, one pinned
  model, two blind reads per sample. The samples, prompts, key and both judge
  sheets are committed under `.github/eval/pilot/samples/2026-12-11/`; the
  per-dimension counts and the limits of the instrument are in `RESULTS.md`. The
  W02 rap runs read no reference file, so that case measured `SKILL.md`; only arm
  A was rhyme-crosschecked, so the baseline is unverified rather than clean. On
  2026-12-18 the other twelve cases ran three slots each (36 samples) in
  `.github/eval/suite/samples/2026-12-18/`, so all 42 ledger slots are
  accounted for. The original-run limits (four unassisted slots, W11 blocked by
  its missing draft, `W14-2` contaminated through the junction) are recorded
  in `RESULTS.md` and are not clean evidence. A same-day 12-slot prompt-v2
  rerun from a packaged install is in `suite/samples/2026-12-18-rerun/`: 8
  loaded the skill (W11 now evaluated), 4 ran unassisted (`W08-2`, `W13-2`,
  `W14-1`, `W14-2`), and no rerun slot read repo-only eval files. A
  2026-12-19 follow-up from merged `09a57f8` (`suite/samples/2026-12-19/`)
  loaded `W13-2` (W13 now has three clean skill-loaded samples across
  versions); `W14-2` ran unassisted again and is preserved as non-method
  evidence (W14 remains at two clean skill-loaded samples, one clean v2
  review). Manual behaviour checks B14 and the DEEP second-reader completion
  check are recorded in `RESULTS.md` and `behaviour-2026-12-19/`: B14 passed
  routing/no mode line/no package (it added a four-bar-hook heading and an
  unrequested repeat note, noted excess) and the DEEP second-reader check
  passed (subagent returned `REVISE`/`HARD ERRORS: NONE` before delivery; no
  pending reader in the answer). This is neither native review nor a
  performance test.
- **Performance.** One matched Suno pair has been measured (2026-12-14,
  `Zwei Mieter - Noir` takes 1-2), plus the v6.1 stacking runs below (not a
  performance verdict). Full numbers, method, and limits: Suno evidence below
  and `QUALITY-TODO.md`. Pocket and delivery are still unjudged, and one pair
  is not a rule; the pre-registered render study is the gate.

A clean checker run, a green CI matrix or a second-reader verdict closes none of
these.

## Claims and evidence ledger (5.25.x)

Facts and decisions as of 2026-12-22: 5.25.0, 5.25.1 and 5.25.2 are released;
beta label intact. Nothing in the right column is achieved yet.

| Claim | Status | Gate / next evidence |
|---|---|---|
| Positioning: "a careful, opinionated workflow" | Adopted; honest current position | Keep unless listener evidence; no outcome claim implied |
| "Better songs" / superiority over a baseline | Not shown: blind A/B round 1 7/15, inside the pre-registered 0–8 stop-claim band; round 2 not run | Full R2: 30–40 briefs × 3–6 listeners, pre-registered cluster-aware primary analysis; publish regardless; drop "better songs" if null |
| Clean lead on v6.1 / stacking protocol | Not guaranteed: stacked package 4/10 clean vs v6 10/10 by `audio-listen`, a lead not a result (earlier v6 takes not human-checked; later human pass heard crowd in 12/12 takes `audio-listen` passed); follow-up 1/14 clean (70 credits, 14 takes; human heard crowd in first 12); stripped diagnostic 1/2 | Pre-registered human-listened render study: 3–4 packages × 2–3 generations; report all takes; separate lyric-caused from model-added defects; disclose stacking limitation; clean-rate gate before "clean lead on v6.1" |
| Native naturalness / German quality | Not certified: only owner + one silent page reader on unshipped fixtures | 3 independent native German speakers on 10–12 fixed real current-skill outputs; minimum lower tier 2 independent natives, never owner + one; read-aloud/rap primary, page-only labelled separately; stop counting fixture reviews |
| Checker precision / recall | Not measured; self-tests and audit probes only; public claims narrowed to short-list spot checks | Native-labelled 30–50 line checker precision/recall study |
| Two-host loading | Not measured: only OpenCode recorded (rerun 8/12 loaded, 4 unassisted; W14-2 unassisted twice) | Second named host load rate; ≥95% two-host load gate; never claim two hosts before it |
| OS support | Windows official; Linux/macOS best effort (experimental) core CI; doctor reports tier; optional tools Windows-only | Keep tier labels; do not claim tested parity |
| Privacy and consent | Current tracked files redacted/genericized and consent wording added; public feedback template warns. New commits use the GitHub no-reply author address (global and repo-local config, 2026-12-22). History refreshed 2026-12-22; current hash references remapped. Takedown details stay in owner-local records | Consent required before naming anyone; no further history rewrite without separate approval; explicit yes before every optional install, including DEEP gruut; author metadata rewrite decision stays with the owner |
| Install path (`npx skills add`) | 5.25.0 broken: strict YAML rejected the unquoted `Core scripts: ...` in `compatibility` (Skills CLI 1.12.1, isolated home; `v5.24.0` control installed). Fixed in 5.25.1; post-publish `npx skills add mettbrot0815/taktwerk --agent opencode --global` from GitHub installed 1 skill, exit 0, version 5.25.1, `SKILL.md` hash matching `main` | Keep the validator's unquoted-`: ` check in CI; never move the published `v5.25.0` tag; v5.25.0 release annotated superseded |
| Release package | 5.25.0 released (`v5.25.0` on `cc19627`, asset 355,125 bytes, five CI jobs green); 5.25.1 released (`v5.25.1` on `bd1ff90`, asset 355,601 bytes, SHA-256 `08406a251d32a9b17f5c4bf79316f4e61f09bcfdcc526df38543883511614ac5`, beta zip drops `CHANGELOG.md`); 5.25.2 released (`v5.25.2` on `0ad89fe`, asset 358,739 bytes, SHA-256 `e990f79ce76b02b1e52f619023f4c89da57cd972ac833c1754582f4576967163`). 5.25.1 CI: PR #184 four jobs green with macOS cancelled twice after queuing; post-merge run 50981677000 on `bd1ff90` green on all five jobs. 5.25.2 CI: PR #187 run 51021195977 green on all five jobs; post-merge run 51023310406 on `0ad89fe` four jobs green with macOS cancelled after 15 min queued | Signed tags only when a key exists; keep macOS queue cancellations recorded; history rewrite already executed 2026-12-22 |
| Non-beta promotion / beta label | Not ready; beta label intact | All P0 audit items + measured load rate + completed blind round first |

## Verified before handover

5.25.2 audit-09 (PR #187, `0ad89fe`, 2026-12-22) on the branch tree:
`pre-commit run --all-files` passed (including gitleaks); `ruff check .` and
`ruff format --check .` passed; canonical `RELEASE.md` section 3 list 38/38
exited 0 (`validate_skill.py skills/taktwerk --project --tokens`: valid, 353
lines, 671-char description, ~4,773 est., 4,992 `cl100k_base` / 4,931
`o200k_base`; all core/eval self-tests, page `--check` syncs, examples and
`check_jobs.py --strict`). Optional-tools smoke on the Windows host: `rhyme_lab
--g2p gruut` exit 0, `av 16.1.0` / `faster_whisper 1.2.1` import,
`take_check --self-test` and `--self-test-align` exit 0. PR CI run 51021195977
green on all five jobs (`checks (windows-latest)` 52s, `optional-tools` 1m34s,
`portability (ubuntu-latest)` 6s, `portability (macos-latest)` 11s,
`secret-scan` 11s). `package_beta.py` built `dist/taktwerk-beta-5.25.2.zip`
(358,739 bytes, SHA-256
`e990f79ce76b02b1e52f619023f4c89da57cd972ac833c1754582f4576967163`), 43
entries, closed manifest, no forbidden entries; clean extract passed
`validate_skill.py .` and all 8 shipped self-tests. Post-merge `npx
skills@1.12.1 add mettbrot0815/taktwerk --agent opencode --global --yes --copy
--no-telemetry` in an isolated HOME installed 1 skill (exit 0), 42 files,
version 5.25.2, no `.github/`, handover, examples or maintainer scripts.
Post-merge `main` run 51023310406 on `0ad89fe`: `checks (windows-latest)`,
`optional-tools`, `portability (ubuntu-latest)` and `secret-scan` succeeded;
`portability (macos-latest)` was cancelled by GitHub after 15 minutes queued
without a runner (recorded, not a code failure). No renders or credits spent;
a Suno test with the owner's friend was proposed via Discord and had no reply
yet. Release (owner-approved 2026-12-22): annotated tag `v5.25.2` on
`0ad89fe` pushed; pre-release GitHub Release `Taktwerk 5.25.2 (beta)` with
asset `taktwerk-beta-5.25.2.zip` published (size and SHA-256 match the local
zip above); global git `user.email` set to the GitHub no-reply address.

CI speed (2026-12-22, PR #191): `.github/ci-requirements.txt` pins
`ruff==0.15.20`/`tiktoken==0.12.0`; `validate.yml` enables the setup-python pip
cache keyed on that file and the three optional-tool lock files, installs
optional tools with `--no-compile` (compiling all modules measured slower than
the extra import compile in the smoke tests), adds `workflow_dispatch`, and
runs the macOS matrix entry only on main pushes/manual runs (Ubuntu on PRs;
macOS core stays best effort). Measured on PR runs with warm caches: optional
install 17-27 s (was 66-125 s; first cold run pays 56 s plus a 15 s cache save),
optional-tools job 54-74 s (was 93-163 s), checks job 28-40 s with install
4-5 s (was 32-52 s, install 9-21 s); the PR no longer waits on a queued macOS
job. Runner CPU varies (audio self-test 9-17 s), so ranges are wider than the
install savings. Not adopted: a docs-only fast path (extra conditionals inside
a required check; revisit only if docs PR wall time matters again) and
splitting `optional-tools` into parallel jobs (more runner minutes and a
required-check rename; revisit only if cold-cache runs dominate). No new check
runner: the local suite is 5 s; cross-checked `RELEASE.md` section 3 against
`validate.yml` on 2026-12-22 - every canonical command except local-only
`pre-commit run --all-files` appears in CI (ruff and gitleaks cover it), and
CI extras are ruff, the lock install, the stress-mark regression and the
portability `validate_skill --project` without tokens. Add a command-drift
self-test only if that list diverges. The macOS matrix entry still runs on
main pushes, so a queued macOS runner can still decide the post-merge run's
conclusion, never a PR's.

Run the canonical list in `RELEASE.md` section 3. 5.25.0 release (PR #183,
`4f2eb24`, merge `cc19627`) was its last full run on the uncommitted 5.25.0
tree: every canonical command passed (`pre-commit`, ruff, validator
`--project --tokens` at 350 lines / 4,908 `cl100k_base` / 4,848 `o200k_base`,
all core and eval self-tests, page `--check` syncs, examples and
`check_jobs.py --strict`, plus external audit probes). PR CI run 50975485557
and post-merge run 50975827294 both succeeded on all five jobs:
`checks (windows-latest)`, `portability (ubuntu-latest)`,
`portability (macos-latest)`, `optional-tools` and `secret-scan`.

5.25.0 package: `dist/taktwerk-beta-5.25.0.zip` (355,125 bytes, SHA-256
`584dcab530791447648443f5601fc2389849ab4d5b4a25d9bcc43bf394bfeb2a`), 43
entries, closed manifest, no forbidden entries (`CHANGELOG.md`, `HANDOVER.md`,
examples, `.github`, eval, caches), includes `references/scripts.md`; clean
extraction passed `validate_skill.py .` and the shipped core self-tests.

Clean OpenCode check from that zip (`run_suite.py --package-zip`, isolated
config home, `--standalone`, OpenCode 2.6.6, model
`opencode/deepseek-v4.1-flash-free`): W04-1 exited 0 on attempt 1 with
`skill_loaded: true`, reads `skills/taktwerk/references/delivery.md` and
`skills/taktwerk/references/rap.md`, 169 chars, zip hash recorded in its
`run-meta.json` (kept locally outside git). A second smoke slot, W08-1, timed
out at 180 s on the free endpoint with no events; it is recorded as a local
timeout, not a sample or a package failure. This is one installed load proof,
not a load-rate measurement or quality evidence.

Post-release `npx skills add` check (RELEASE.md section 8, Skills CLI 1.12.1,
isolated temporary home): **failed on 5.25.0** with
`[SKILLS_SKILL_SKIPPED] ... YAML parse error: Nested mappings are not allowed
in compact mappings` at `compatibility: Python 3.12+. Core scripts: ...`, then
`[SKILLS_NO_VALID_SKILLS]`, exit 1. PyYAML `safe_load` also rejects the
frontmatter (`mapping values are not allowed here`). Control: `skills add` on a
`v5.24.0` clone in the same isolated setup installed 1 skill, exit 0. The
unquoted `: ` entered with the 5.25.0 compatibility rewrite; 5.24.0 used
semicolons.

5.25.1 release verification on `release/5.25.1-install-fix` (off `cc19627`:
quoted `compatibility`, validator scalar check + self-test, version bump; no
body or checker change; merged in PR #184, `1fb0d93` -> `bd1ff90`, same tree):

- `python skills/taktwerk/scripts/validate_skill.py skills/taktwerk --project --tokens`: valid, 350 lines,
  671-char description, ~4,703 chars/4 est., 4,908 `cl100k_base` / 4,848
  `o200k_base`; `--self-test` ok; PyYAML `safe_load` parses the frontmatter
  (version 5.25.1).
- `pre-commit run --all-files`, `ruff check .`, `ruff format --check .`:
  passed. All canonical core and eval self-tests, page `--check` syncs, example
  checks and `check_jobs.py --strict examples/jobs-example.json`: passed on the
  development host.
- `package_beta.py` built `dist/taktwerk-beta-5.25.1.zip` (355,601 bytes,
  SHA-256 `08406a251d32a9b17f5c4bf79316f4e61f09bcfdcc526df38543883511614ac5`),
  43 entries, closed manifest, no forbidden entries; clean extraction into an
  empty directory passed `validate_skill.py .`, strict YAML frontmatter parse
  and all 8 shipped core self-tests (`doctor`, `check_song`, `check_jobs`,
  `check_update`, `rhyme_lab`, `flow_check`, `pronunciation_sheet`,
  `setup_tools`).
- Local `npx skills add <temp clone with fixed SKILL.md> --agent opencode
  --global -y` (Skills CLI 1.12.1, fresh isolated home): installed 1 skill,
  exit 0; installed `SKILL.md` shows `version: "5.25.1"`.
- PR #184 CI run 50976657115 on `1fb0d93`: `checks (windows-latest)`,
  `portability (ubuntu-latest)`, `optional-tools` and `secret-scan` succeeded.
  `portability (macos-latest)` was queued for 15 minutes without a runner and
  cancelled by GitHub; a rerun queued for 15 minutes and was cancelled again.
- Post-merge `main` CI run 50981677000 on `bd1ff90`: green on all five jobs
  (`checks (windows-latest)`, `portability (ubuntu-latest)`, `portability
  (macos-latest)`, `optional-tools`, `secret-scan`); macOS started at
  05:36:16Z and passed in 11 s.
- Post-publish `npx skills add mettbrot0815/taktwerk --agent opencode --global
  -y` from GitHub (Skills CLI 1.12.1, fresh isolated home): installed 1 skill,
  exit 0; installed `SKILL.md` version 5.25.1 and SHA-256 matches the file on
  `main`. The v5.25.0 GitHub Release was annotated as superseded.
- Optional G2P/audio self-tests were not run locally; CI `optional-tools` runs
  them. No native, performance or superiority evidence is added.

## Decisions

- **Name `Taktwerk`** (id `taktwerk`, 2026-12-09). `Takt` is the bar you count and
  the tact you review with; `Werk` is the work. It replaces the descriptive
  `songwriting-skill`, which read like a file name. Folder, frontmatter, repo and
  junction move together; old GitHub URLs redirect.
- **Suno only.** The v6 family is the target; there is no portability layer and
  no second engine. Other tools change; a v6 field guide stays useful.
- **German and English only, German first.** Other languages are out of scope
  until someone actually tests them; do not promise "any language". German
  terminology leads where it exists (`Tonbeugung`, `reiner Reim`, `Binnenreim`,
  `Takte`); English stays the working language for Suno's Style vocabulary.
- **No content restrictions, but not no responsibility.** The skill writes the
  brief as asked when the request is permissible; it does not sanitise or refuse
  a topic for taste. Hard language and profanity stay when the character and
  genre carry them; do not replace them with euphemism. It follows applicable
  safety requirements independently of Suno's moderation, which is a platform
  gate, not the only gate.
- **Validator is a linter, not a judge.** Warnings are judgement calls; only
  hard limits and missing structure sections are errors.
- **Anti-slop is a method, not a word list.** Banned words are examples in
  `anti-slop.md`, never the rule: the rule is a referent, a cost, and no line
  explaining the image before it. The checker enforces only what can be counted —
  metrically flat verses — and points to the method instead of pretending to
  judge meaning.
- **Ideation is a case, not a third entry path.** "Ich hab keine Idee" runs one
  of three moves inside the new-song route. Two ways in stays the mental model;
  a menu of ten titles is the interrogation in disguise.
- **Package validation shares the lyric checker.** `jobs.json` is not a second
  text format; every job lyric runs through the same `check_song.py` rules.
  Unknown keys are errors so a typo cannot silently drop a field.
- **No API calls from the skill.** It produces text; the caller sends it.
- **German rap is the lead wedge.** The skill stays broad, but the beta promise
  leads with rap and rhyme technique: highest request volume, and rhyme is the
  one craft marker a listener can judge without hearing the track. `rap.md`
  labels every claim established / convention / judgement so scene advice does
  not turn into fake fact. There is no canon: the reference maps five eras and
  several lineages, and judges a verse against its mode (battle, storytelling,
  street, trap), not a universal score.
- **No shipped lyric-corpus pipeline.** The German corpus (Songkorpus, 15k+,
  copyright-protected) and the hit-lyric studies exist; both describe the
  average, which is what anti-slop resists. Cite them, do not calibrate to them.
  A scraper would add copyright risk and optimise for the mean. A private
  `study/` folder is allowed for local analysis only; it is gitignored and never
  distributed. Revisit only if a German-specific question cannot be answered
  from the literature.
- **Public repo, beta in the open.** The link is the tester package: install
  with `npx skills add mettbrot0815/taktwerk --agent opencode --global`.
- **The whole project is the beta.** There is no separate beta build, launch date
  or release candidate. Every version is a beta version; a tester session is the
  test. Version numbers track the work, not a launch.
- **Tool model: zero-setup core, one-command extras.** The host agent decides
  whether it may run shell commands; the skill cannot grant itself access. Every
  script in `scripts/` is stdlib-only so a host with Python 3.12+ needs no
  install. `scripts/setup_tools.py --all` creates `tools/.venv` and installs the
  optional tools there: `gruut` + `gruut-lang-de` for German IPA, `librosa` +
  `soundfile` for take analysis, and `faster-whisper` for transcription. The
  host Python stays clean. If the host blocks Python, the method still works as
  text, and validation is reported as skipped.
- **G2P default is gruut, not eSpeak.** `gruut` is pure Python and has a German
  lexicon/G2P model; `phonemizer` needs the eSpeak NG system binary. The wizard
  installs `gruut` by default, prints the `winget`/`brew`/`apt` command for
  eSpeak only when `--g2p phonemizer` is chosen, and never runs a system
  installer silently. On Windows, `--espeak-portable` downloads the official MSI
  and extracts it into `tools/espeak/` with `msiexec /a`, no admin; `rhyme_lab.py`
  sets the DLL and data path automatically. The MSI install via winget needs an
  interactive elevation prompt; a silent install returns 1602.
- **Transcription pins PyAV below 19.** faster-whisper 1.2.1 passes
  `metadata_errors` to `av.open`; PyAV 19 removed it. The wizard installs
  `av>=18,<19`. Upstream fix is merged but not released; relax the pin when a
  fixed faster-whisper ships.
- **Audio is a measurement, not a verdict.** `take_check.py` reports duration,
  tempo, beat count and the difference from the written grid, and can transcribe
  a take. The transcription default is `base`; `tiny` loops on sung German over a
  beat (observed 2026-12-14), and `large-v3-turbo` is the reference when a
  line-level check matters. Beat tracking is an estimate and the transcript is a
  model output; the ear still decides.
- **SKILL.md token budget (2026-12-22; supersedes the accepted >5,000
  warning).** The body is 18,815 chars / 350 lines, measured at 4,908
  `cl100k_base` and 4,848 `o200k_base` tokens (chars/4 estimate 4,703), under
  the 500-line guard and the 5,000-token limit enforced by
  `validate_skill.py --tokens` in CI (`tiktoken==0.12.0`). Edit levels, the rap
  minimum and script notes sit before the 5,000-token mark; detail stays in
  `references/`. The validator still prints the chars/4 estimate for bare
  machines without `tiktoken` and reports the token check unavailable, never a
  pass.
- **The second reader is a DEEP tool.** A fresh-context subagent gets the brief,
  the text and the checker output and returns `SHIP / REVISE / REJECT` with line
  numbers. It may not rewrite. QUICK runs none; a normal verse, hook or
  straightforward rewrite never spawns one. Two model passes can share blind
  spots; two models agreeing is not a native ear.
- **Lyrics policy: short quotes plus a private corpus.** Committed lyrics are
  original, user-owned, public domain or licensed. A reference may quote up to
  two bars of a third-party work for criticism with source and notice; those
  bars are excluded from the CC BY grant in `THIRD-PARTY.md`. A private `study/`
  corpus holds full texts, is gitignored and is never distributed.

- **Pilot before polish (2026-12-11).** A matched two-case pilot with blind model
  reads was run before any further craft edits. It found no consistent advantage
  and one concrete defect (rhyme spans over-claimed by the skill arm). The result
  is published in full, including the samples that lost, because a benchmark that
  only reports wins is decoration.
- **No Suno credits spent on unlistened takes (2026-12-11).** The available
  account is Free (`v6-mini`, 0 download credits). Generating a matched render
  pair would consume credits for audio nobody can download or hear, which is not
  evidence. Recorded as blocked instead of faked.
- **No measured craft claim on a three-sample signal.** The rhyme over-claim
  finding is recorded with the exact spans, and 5.12.0 ships the rule as craft
  guidance. The pilot does not show that the rule improves output; one case, one
  model and two non-native judges are enough to name a defect, not enough to claim
  a fix.

**5.25.0 hardening decisions (2026-12-22):**

- **Positioning: "a careful, opinionated workflow" (judgement).** Reliability
  and workflow honesty are the stable claims, not listener benefit. Outcome
  wording is gated on a positive pre-registered listener result; the full R2
  runs and is published whatever it says, and "better songs" is dropped if null.
- **Native review targets real frozen outputs.** 10–12 fixed current-skill
  outputs, 3 independent native German speakers for higher-tier claims, minimum
  lower tier 2 independent natives, never owner + one. Read-aloud/rap is
  primary; page-only is labelled separately. Fixture reviews stop counting.
- **Render clean-rate gate.** Pre-registered human-listened study: 3–4 packages
  × 2–3 generations; report all takes; separate lyric-caused from model-added
  defects; disclose the stacking limitation. "Clean lead on v6.1" requires a
  clean-rate gate (current follow-up 1/14 clean fails).
- **Checker precision/recall study.** Native-labelled 30–50 line study before
  any accuracy claim; public phrasing stays "short-list spot checks".
- **Hard freeze.** No new methodology, features, scorers, dashboards or eval
  tooling while evidence is collected, beyond regression tests,
  pre-registration and minimal R2 analysis. Defer the Song Blueprint, five user
  jobs, structured Song Package, `take_check` loop, and metrics dashboard/
  outcomes ledger. Product shape through 6.0: focused German-first Suno Skill;
  revisit optional Blueprint only afterward.
- **OS and host tiers.** Windows official; Linux/macOS core best effort
  (experimental) once green, labelled by `doctor.py`; optional tools
  Windows-only. Two-host ≥95% load gate stays open without a second named host;
  never claim two hosts verified.
- **Privacy and consent.** Every optional install, including DEEP `gruut`,
  needs an explicit yes after naming tool, pinned lock, venv and network. Fix
  the feedback template and missing label; redact private data from current
  files unless consent is recorded. History was refreshed on 2026-12-22 and
  current references were remapped; no further history rewrite without
  separate approval. New commits use the GitHub no-reply author address.
- **Release: one 5.25.0 trust/hardening beta patch, plus a 5.25.1
  installability fix-forward.** Skip 5.26/5.27 milestone numbers; 6.0 only
  after the gates. `v5.25.0` is never moved (RELEASE.md section 7); the
  published tag stays as released and 5.25.1 ships the frontmatter fix. Signed
  tags if a key is available; no history rewrite runs without separate owner
  approval. Non-beta promotion requires all P0 audit items, measured two-host
  load rates and a completed blind round.

## Open questions

1. **Depth vs maintenance.** More genre cards help writers; each card is also a
   maintenance and accuracy liability. Add only genres that can be described in
   six concrete production terms. Research note 2026-12-19:
   `docs/genre-expansion-research.md` (recommends keeping genres inside Taktwerk
   as curated family references, not a separate skill project; owner decision
   pending).
2. **Evaluation.** The blind protocol lives in `.github/eval/BLIND-TEST.md`, the
   pilot runner in `.github/eval/pilot/` and the craft-suite runner in
   `.github/eval/suite/`. The W01/W02 pilot ran on 2026-12-11 and came back
   even overall; the rhyme comparison is unverified because only arm A was
   crosschecked. The 36 W03–W14 slots were captured on 2026-12-18
   (`suite/samples/2026-12-18/`); the original-run limits (W11 missing-draft
   prompt, four unassisted slots, `W14-2` contaminated) remain recorded. Prompt
   v2 and a 12-slot rerun from a packaged install are done
   (`suite/samples/2026-12-18-rerun/`): W11 is evaluated, but W13/W14 had
   two clean samples each and four rerun slots ran unassisted. A 2026-12-19
   follow-up (`suite/samples/2026-12-19/`) loaded `W13-2` (W13 now three clean
   skill-loaded samples across versions) while `W14-2` ran unassisted again
   (W14 remains at two clean, one clean v2). Next: independent native German
   listeners and any further clean slots needed, not re-running successful
   unassisted samples.
   No superiority or native-perfect claim is justified before those exist.
3. **Language expansion.** Spanish, French or Portuguese would widen the market,
   but each needs its own prosody, slop list and pronunciation notes. Only add
   one after a native speaker tests it.
4. **Delivery/energy anchors are editorial.** The hard/soft words of the
   low/medium/high energy table in `delivery.md` and the 1-5 hardness anchors
   in `suno.md` are labelled practice/judgement; no controlled render test
   shows that a cue, pocket map or contraction changes a take. Judge them on
   listener evidence, not on the checker (which cannot hear pocket, breath or
   emotion).

## Next moves

Gates, freeze and stop point are in "Next session — open items", the claims
ledger above and Decisions. 5.25.0 and 5.25.1 are released; priority order:

1. Freeze 10–12 real outputs from the released 5.25.1 skill, then recruit 3
   independent native German speakers (minimum tier 2, never owner + one;
   read-aloud/rap primary, page-only labelled separately).
2. Run full R2 (30–40 briefs × 3–6 listeners, cluster-aware primary); publish
   whatever it says; drop "better songs" if null.
3. Run the pre-registered human-listened render study (3–4 packages × 2–3
   generations); report all takes and separate lyric-caused from model-added
   defects.
4. Run the native-labelled 30–50 line checker precision/recall study.
5. Measure load rate on a second named host (two-host ≥95% gate); only
   OpenCode is testable now.
6. Only after those gates: decide promotion/beta label, optional Song
   Blueprint and the 6.0 product shape. Keep the QUICK path lean and add no
   features or eval tooling beyond the freeze.

Historical sequence and protocols live in `QUALITY-TODO.md`, `RELEASE.md` and
`.github/eval/BLIND-TEST.md`.

## Suno evidence

**v6.1 stacking runs (reported; details in `docs/v6-1-chorus-stacking.md`).**
On 2026-12-17/18 own tests, stripped/hardened packages moved a v6.1 batch from
0/10 to 4/10 fully clean, while the same packages on v6 were 10/10 clean
(combined-package result, not a per-word law; the v6 control was not reproduced
later). A controlled 2026-12-18 follow-up spent 70 credits on 14 takes and gave
1/14 clean by Suno `audio-listen`; a human listening pass heard stadium/crowd
yelling in the first 12 takes; a stripped diagnostic batch gave 1/2 clean by
`audio-listen`. No prompt trick guarantees a clean v6.1 lead. None of these is
an independent ear-checked performance verdict.

First baseline, 2026-12-09, Free plan, `v6-mini`, 90 BPM, the 16-line German rap
verse in `examples/example-de-rap-16.txt`, two takes from one generation
(10 credits). Judged by Suno's own listening agent, not a native ear.

| Take | Duration | Lines | Rushing | German | BPM | Ad-libs |
|---|---|---|---|---|---|---|
| A | 53.6 s | 16 written; lines 5–8 dropped | 9, 10, 12 | native | 92.4 | no |
| B | 65.6 s | all 16 | none | native | 91.9 | yes |

**Verdict: bar adherence is take-dependent.** One take held all 16, the other
dropped four and rushed three. Judge two takes and never promise 16/16.

Keeper takes were streamed from the Free plan; no trial downloads were used.
The take links stay in the local working notes, not in this public repo.

**Deutschpop cross-check,** same day, 112 BPM, full song, two takes (143 s /
139 s). Take A, by the listening agent: hook 5/5, verse scene 5/5, chorus lift
5/5, native German, structure followed, final chorus lands around 2:00. Take B
not listened to.

**Full-song render, 2026-12-10, Free, `v6-mini`, `Kaliber`, two pairs (20
credits):** the first pair turned the four-line hook into a sung chorus. Free
rejected the advanced package (`negative_style`, sliders, forced vocal gender)
with `feature_not_on_plan`; the plain retry worked. The second pair, with
`[Hook: spoken, full beat]` and `spoken hook` in Style, kept one dry male voice
but the hook stayed restrained. The writing fix was the oil-on-hands image and
`Sein Zettel bleibt hier`, not another render. Free is a sketch; v6 plus Exclude
is the test. Links stay in the local working notes.

**Free-plan finding:** the MCP rejects `negative_style` with
`feature_not_on_plan` on the Free plan; sending it with sliders and forced vocal
gender gets the same refusal. Retry plain; the style prompt and header have to
carry the exclusions.

**Matched premium pair, 2026-12-14 (`Zwei Mieter - Noir`, v6, 86 BPM,
owner-supplied MP3s):** take 1 244.8 s / 342 beats, take 2 251.8 s / 354 beats;
vocal activity 73.8 % / 72.6 %. Demucs `htdemucs` vocal stem, Whisper
`large-v3-turbo` (German, beam 5, VAD), word-level alignment: 94.4 % / 95.5 % of
lyric words matched, no section missing. A Descript transcript of the same takes
scored 98.6 % / 96.1 %. Take 2 is 7 s longer with 2 s more vocal and 5 s more
instrumental. **Resolved by the owner's ear (2026-12-14):** „und ich wohn
dazwischen“ is present at the end of both hooks in take 2, so Descript's
omission was segmentation. The same listen confirms two distinct voices in take
2; whether the Style prompt or the persona names in the section headers caused
the duet is unverified. This is one pair, not a rule; method and limits are
recorded in `QUALITY-TODO.md`.

**Still pending:** compound rushing under stress; `ch`, `r` and final devoicing;
parenthetical ad-libs; `[Verse]` vs `[Strophe]`; dialect tags; three verses at
90 BPM; era names in Style; `[End]` and `[Final Chorus]`; 8-bar hook repetition;
the length at which German rushes; v6-wild vs v6; numbers and years.

**Pronunciation sheet:** stress inside compounds, short/long vowels, ich- vs
ach-Laut, German `r`, final devoicing, endings not swallowed, ad-libs not
covering the lead. Score intelligibility, phonetics and prosody separately; do
not reduce them to "sounds native".

**Rule:** same lyrics and beat conditions for any model comparison. Different
conditions produce an anecdote, not a result.

## Known limits

- Suno ships fast; the UI wins over this repo. Model access and download
  entitlements were rechecked on 2026-12-11. The credits and rights help pages
  have older edit dates and differing wording; recheck account terms and
  entitlements before making a purchase or rights decision.
- The 21k-track catalog evidence is engagement metadata, not a controlled
  study. Keep it labelled as a starting range.
- The parenthesis check is a keyword heuristic (`spoken`, `guitar solo`, `x2`).
  A direction phrased with words outside the list gets through; a backing
  vocal that contains one of them gets a false warning. Read the line aloud.
- The `jobs.json` validator checks package consistency and lyric mechanics. It
  cannot verify that a source file's claims are true or that a style prompt will
  render as written.
- The checker's syllable count is a spelling heuristic (listed vowel pairs,
  doubled long vowels, a short hiatus/loanword list; `Ruine`, `Museum`,
  `beenden`, `Familie`, `Money`, `Ocean` fixed in 5.25.0), and its umlaut,
  calque, stock-phrase, contextual risk-word and number checks are short-list
  spot checks that still miss variants and can flag innocent lines. Treat
  outliers as prompts to read the line aloud. `--rap` belongs only to
  `check_song.py`; `rhyme_lab.py` and `flow_check.py` reject unknown options
  with exit 2.
- `rhyme_lab.py` is orthographic by default and cannot know lexical stress.
  IPA mode anchors at a marked stress when a backend supplies it; unmarked stress
  is reported as unknown. Shared stems, productive suffixes and compound
  elements are labelled echo hints (`stem`, `suffix`, `element`), not `exact`.
  Neither mode hears a performance, final devoicing, accent variation or the
  rapper's chosen emphasis. It is a candidate finder, never a verdict.
- The checker reads UTF-8 and falls back to Windows-1252 with a warning; UTF-16
  is rejected. Older Notepad files work, UTF-16 exports do not.
- `doctor.py` reports what the host has, not what the host allows. The agent's
  shell permission is decided by the client.
- The audio take check is an estimate. Beat tracking can double or halve the
  tempo; the transcript is a model output and can mishear a line. Use it to pick
  a take, not to certify one.
- eSpeak NG is a system binary, not a Python package. The wizard prints the
  install command; the Windows MSI needs an interactive elevation prompt. The
  portable `--espeak-portable` path extracts and hash-checks the MSI without
  admin, but the extracted CLI is not used; only the DLL phonemizer path is
  tested.
- Slider starting points and genre reliability are reported practice, not a
  controlled test. Do not present them as Suno guarantees.
- The second reader can share the writer's blind spots, especially on stress,
  rhyme and pronunciation. It catches over-explanation and stock detail, not a
  take. Do not present two models agreeing as proof.
- `check_song.py --facts` checks number-token presence in supplied source text;
  it does not associate a token with a claim or verify the source itself.
- Flow profiles are editorial density starting points, not established
  genre-wide syllable rates. `flow_check.py` warns above and below the chosen
  target; a line above a target may be delivered cleanly with subdivisions,
  syncopation or a longer allocation, and a line below it may still be hard to
  perform if its stresses and consonants fight the beat.
- Trigger evals are manual and model-dependent. Only OpenCode has recorded
  load/behaviour runs (rerun: 8/12 loaded, 4 unassisted); any other client is a
  tester report, not a quality gate, and the two-host ≥95% load gate remains
  open. Record the agent and model with every result. A naked `format only` on
  a six-line draft is skipped as a micro-task; the phrase `format this lyric
  for Suno` loads reliably.
- The dated user-facing register of known issues and evidence limits is
  `references/known-issues.md`, mirrored in the `SKILL.md` top warning block;
  `scripts/doctor.py` prints its checked date. Keep it updated when a model,
  picker, limit or evidence status changes.

## Working commands

```sh
git clone https://github.com/mettbrot0815/taktwerk.git
pre-commit install
python skills/taktwerk/scripts/doctor.py
python skills/taktwerk/scripts/setup_tools.py --dry-run --all
python skills/taktwerk/scripts/setup_tools.py --all
```

Verification commands: `RELEASE.md` section 3 (canonical list).

Update protocol and review checklist: `AGENTS.md`.
