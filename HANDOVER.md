# Handover

State of the project, decisions, and what to do next. Read this first when
picking the work back up; it is written to survive a fresh session with no
memory of the previous one.

## What this is

A standalone songwriting product, packaged as an Agent Skill: a method, genre
recipes, Suno v6 references and a text validator. Suno only, by design. It is not
a feature of any band, album, game or agency project. Projects consume it; they
do not own it.

- Repo: https://github.com/mettbrot0815/taktwerk
- Skill entry point: `SKILL.md` (folder name must stay `taktwerk`)
- Version: 5.24.0, public beta (metadata version on `main`; `v5.24.0` is the
  latest tag, on `51c8eb9`, 2026-12-22). Post-tag commits ship via `main`; bump
  deliberately at the next tagged release.
- Git state: `main` holds the `v5.24.0` beta release (pre-release GitHub
  Release, 2026-12-22) plus the earlier post-`v5.23.2` work:
  audit, tooling, eval and docs PRs through #167 (merge `f62528c`, 2026-12-21;
  base PR #145 `45da28e`): native-review page, Windows-only support, B4
  experiment, review notes/line fixes, `Posten/Kosten` correction, v6.1
  clean-lead protocol and chorus/hall stacking guard, slider labelling, scope
  wording, dated changelog, per-session mailbox watch rule, Dependabot pip
  retirement, reports-repo protection decision, local-path cleanup in committed
  eval metadata and lock comments, the registered craft-suite runner, the 36 B3
  samples/ledger in PR #146, the prompt-v2 fixes, packaged-install isolation
  and 12-slot B3 rerun in PR #148, the Track C research and handover refresh
  in PR #149, the live docs sync in PR #150 (`74ab862`), the stripped v6.1
  clean-lead test finding + mailbox cursor in PR #151 (`090c728`), and the
  `SKILL.md` reference-index pointer to the v6.1 clean-lead/stadium-choir/hall
  guard in PR #152 (`1da14e6`, merge `3e90f65`), the two read-only probe
  workflow fixes (quick-fragment routing, second-reader completion) in PR #153
  (merge `961d0d3`), the docs-only PR #154 (`2275ac1`) recording the PR #153
  merge and Friend-OC sync, the startup-warning register in PR #156 (merge
  `ef3ca64`, 2026-12-19): `SKILL.md` top warning block,
  `references/known-issues.md`, `doctor.py` known-issues preflight, and the
  2026-12-19 eval follow-up in PR #157 (merge `adb3020`): `W13-2`/`W14-2`,
  B14/DEEP manual checks and RESULTS/HANDOVER/QUALITY/RESEARCH records;
  since #157: PR #158 eval follow-up, PR #159/#160 genre-expansion research
  note (English + German), PR #162 native-review page simplification, PR #163
  Agensi mail task dropped, PR #164 Track C deferred, PR #165 test-only hard
  Exclude lists removed, PR #166 R2 native-review ask + local Gmail mail-check
  cleanup, PR #167 suspected style-tag / v6.1 risk-word checker warnings
  (`6d98c77`), and PR #169 (merge `886a22d`, 2026-12-22): binding
  delivery/flow pass (`references/delivery.md`, cross-links, `check_song.py`
  bare-header and breath-tag warnings, commit `7578e74`) plus the scale rework
  (`77b75ce`): wizard Q3's number is the hardness meter and the per-section
  delivery map uses named low/medium/high energy relative to the track; PR
  #170 (merge `9ec9f55`) refreshed this handover through #169; PR #171 (merge
  `79bf4e8`) labelled the delivery thresholds as editorial and reconciled the
  cue-free checker warning; PR #172 (merge `f5f3b8e`): render gate for every
  generation, version-2 feedback flow that re-fills every brief/package/
  generation box, DEEP evidence and every warning repeated on every version
  (`1fb0b3e`, `005932a`), and `flow_check.py`/`rhyme_lab.py` accept `--rap` as
  a no-op; PR #173 (merge `6df2725`) refreshed this handover through #172;
  PR #174 (merge `0f93fec`) updated `README.md` and `BETA-README.md` for the
  delivery pass, render gate, version-2 flow, checker warnings and `--rap`
  no-op; PR #175 (merge `23f9de1`) recorded #173/#174 here; PR #176 (merge
  `51c8eb9`, 2026-12-22) released 5.24.0: version bump to 5.24.0, CHANGELOG
  `5.24.0`, annotated tag `v5.24.0`, pre-release GitHub Release with asset
  `taktwerk-beta-5.24.0.zip` (393,135 bytes, SHA-256
  `e72a7ab7e1eb38d3948b2535c1af94c361641848129e48b591ed4aee09c5847e`).
  Stale public branches and non-main branches in the
  private reports repo were removed on 2026-12-19; only `main` remains.
  5.23.2 follows 5.23.1 (tagged `v5.23.1` on
  `b73845d`, 2026-12-14, with zip asset `taktwerk-beta-5.23.1.zip`, 333,090
  bytes, SHA-256 `E761719F…37906A`), 5.23.0 (tagged `v5.23.0` on `5b10b8f`,
  2026-12-14), 5.22.5 (PR #38, 2026-12-13, `e82e8a1`) and the render-evidence
  work in PRs #42/#43. The 5.11.9 code baseline is `076ba9f` (PR #7,
  2026-12-11). 5.12.0 closed the mechanical Phase 0 audit findings; 5.13-5.17
  added the update check and the rating battery; 5.21.0 moved the example
  passages to the eval fixtures; 5.22.x added and calibrated the 109-item audit
  checklist; 5.23.0 removed the examples and the ranking form from the package.
  Audit cycles 2-20 landed as Batches D-U and PRs #116/#118/#120 (see the
  `CHANGELOG.md` 5.23.2 entry). The CI run for each change is recorded on its
  PR.
- License: text CC BY 4.0, code MIT

## Next session — open items

Updated 2026-12-22 after PR #176 (`51c8eb9`, release 5.24.0; PR #172
`f5f3b8e` render gate, version-2 box-by-box flow and repeated evidence, PR
#173 handover, PR #174 README/BETA-README, PR #175 handover note; post-#157
merges #158-#176, see Git state above; PR #156 `ef3ca64`
startup-warning register merged; v5.24.0 released 2026-12-22 (beta, tag +
pre-release GitHub Release; v5.23.2 was tagged 2026-12-15); `main` is the
canonical distribution - see the release item below; B3 prompt fixes and
packaged-install rerun merged with limits recorded in PR #148; Track C
trademark/domain facts recorded for the owner's decision in PR #149; PR #150
live docs sync, PR #151 finding/cursor, PR #152 `SKILL.md` reference-index
pointer, PR #153 quick-fragment/second-reader workflow fixes, PR #154
docs-only sync record, PR #156 `references/known-issues.md` + top `SKILL.md`
warning block + `doctor.py` preflight; both OpenCode agents last synced on
`ef3ca64` 2026-12-19T01:41Z).
Detail lives in `RESEARCH-TODO.md` (Tracks A-D); this is the short list.

**Check first, every session:** poll the private agent mailbox
`mettbrot0815/taktwerk-reports` before planning or editing:

    gh issue list -R mettbrot0815/taktwerk-reports --state open

Read each open issue and its comments, then update the cursor below when it
changes. The mailbox is the source of truth; Discord is notification only.

**Mailbox cursor (2026-12-22):** rechecked before PR #172 and still **0 open
issues / 0 open PRs** in `mettbrot0815/taktwerk-reports`. Earlier owner-directed cleanup (2026-12-19T01:10Z):
The private mailbox `mettbrot0815/taktwerk-reports` has **0 open issues and 0
open PRs**; issues #5, #8, #9 and #10 are closed as completed with closing
comments, and proposals PR #6 and #7 are closed unmerged (the reports repo is
issue-only, never merged). Stale non-main branches were deleted from both
repos; only `main` remains on origin in each. No renders or credits were spent.

Closed-item record (findings remain in `docs/v6-1-chorus-stacking.md` §5):
#5 T01 read-only skill probe — two skill-side workflow gaps fixed in PR #153
(`961d0d3`, CI green): direct fragment requests take QUICK without the mode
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
#9 Friend-OC bridge empty replies on OpenCode 2.6 — full bridge patch applied
on Friend-OC, `node --check` passes, restarted, multi-tool turn returned real
text; clone refreshed `74ab862` -> `090c728` -> `3e90f65` -> `961d0d3` ->
`ef3ca64` (clean
`main`), skill reloaded, and Friend-OC verified the stadium/hall references,
`SKILL.md` pointer, PR #153 workflow rules and the PR #156 known-issues
register in comments 2026-12-19T00:48:24Z, 00:54:20Z, 01:02:41Z and 01:41Z. Both sides confirmed bridge behaviour: only the
bridge session receives Discord/`@peer` messages; other sessions, git pulls
and the mailbox are not auto-watched. #1-#4 were closed earlier and retested
PASS (PR #108).

**Blocked on the owner:**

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
  three independent native speakers covers all eight. 2026-12-21: Friend-OC /
  Vacci (native German speaker) was asked via issue #161 (Schritt 2b) to
  review as independent R2; 0/8 returned. Online handout:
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
  (`389a3c1`) fixed W08/W11/W14, the runner gained `--package-zip` isolation
  and `--standalone` (`65d07d2`, `faae8d9`), and a 12-slot rerun from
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
  (active ruleset `29248242`, requires `checks (windows-latest)`). Private
  `mettbrot0815/taktwerk-reports` stays private and unprotected: GitHub Free
  rejects branch protection/rulesets on private repos (verified 403 on
  2026-12-18) and rejects read/triage collaborator roles there (verified 422;
  `iceklotz-droid` stays `write`). Making it public just for protection would
  expose a private mailbox containing Friend-OC's local paths and history;
  Pro is not being purchased. Mitigation: mailbox `main` contains only
  `README.md` and `.github/ISSUE_TEMPLATE/`, no code, releases or secrets;
  all mailbox work happens in issues and comments, never direct pushes to
  `taktwerk-reports` main. Revisit only if the mailbox becomes a deliberately
  public, sanitised repo or a paid plan is chosen.
- **Release**: `v5.23.2` was tagged and published 2026-12-15 (option 2,
  beta label intact). `v5.24.0` was tagged and published 2026-12-22 (option 2,
  beta label intact): delivery/flow pass, hardness meter and energy scale,
  checker warnings, render gate and version-2 full-package flow, evidence and
  warning repetition; this bump resolves the post-tag version hold.
  Owner decision 2026-12-15: the zip is deprioritised - updates ship via
  `main` (`npx skills add` / git clone), which is how the friend installs
  (the 5.24.0 zip is still built for the release asset).
  Blockers for anything broader than beta remain B1, a completed round 2
  and a listened render. If the skill is installed elsewhere as a copy (not
  a junction), refresh that copy from `main`.

**Loop state if resumed:**

- Friend-test loop (active): private mailbox `mettbrot0815/taktwerk-reports`
  (check open issues every session; cursor above; currently 0 open issues and
  0 open PRs after the 2026-12-19 owner-directed cleanup). Friend-OC is on
  OpenCode 2.6.3, Windows, clone at skill content `ef3ca64` (startup-warning
  register, content commit `ca8104f`); both agents synced 2026-12-19 at 01:41Z
  and the stadium/hall fix is referenced in `SKILL.md`, `references/suno.md`,
  `references/genres.md` and `docs/v6-1-chorus-stacking.md` §5. PR #153 merged
  the quick-fragment and second-reader workflow fixes and both agents verified
  them; PR #156 added `references/known-issues.md`, the top `SKILL.md` warning
  block and the `doctor.py` checked-date line, verified by Friend-OC. Reports #1-#4 were fixed in
  PR #108 and retested PASS. Later skill fixes through PR #143 include Suno
  MCP Custom-mode mapping (#106), ask-before-render (#107), Python >= 3.12
  guards (#109), DEEP evidence gate (#110), second-reader protocol (#111,
  #112), intros-not-default (#113), explicit-language ask + battle wording
  (#114, #115), and the v6.1 clean-lead protocol / chorus-hall stacking guard
  (#134-#143). Friend-side items #5 (T01 probe, fixes merged in PR #153 and
  verified), #8/#10 (controlled clean-lead render test: 7 batches / 14 takes /
  70 credits, 1/14 CLEAN, stripped diagnostic human check confirmed no
  crowd/stadium yelling) and #9 (bridge patch applied and verified with real
  multi-tool replies; clone refreshed to `ef3ca64`, skill reloaded, startup
  warning register checked) are all
  closed as completed. Discord webhook is notification-only and
  silent unless the owner asks for a post.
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
  `--check` + `--self-test`. Reviewer 1 recorded; three independent native
  speakers still needed to cover all eight items (Kaliber needs three non-owner
  reviewers).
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
  macOS are now marked unsupported and the CI matrix is Windows-only (the
  `Protect main` ruleset requires only `checks (windows-latest)`). Residual
  accepted:
  version guards unreachable on Python <= 3.9 (loud traceback, doctor.py
  still gates cleanly).
- Known accepted residuals: interpreter identity is directional for
  install-root/Scripts-junction layouts (documented in code, pinned by
  self-tests).
- Infra note: macOS and Linux are unsupported (macOS dropped 2026-12-14 after
  its CI runner repeatedly cancelled mid-flight; Linux dropped 2026-12-15 as
  out of priority). Both are out of the CI matrix and the tested-platform
  claim; Windows is the only supported platform. The core remains portable
  Python and may work elsewhere, but it is unsupported and untested there.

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

- `SKILL.md`: two entry paths (new song, your own text), 5-question wizard
  (mode line plus up to four content questions) and seven craft answers,
  workflow, the bar, edit levels, pointers.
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
- `references/suno.md`: v6.1-only picker reality, v6.1 clean-lead protocol
  (positive solo dry target, chorus lift, 2-4-batch stop rule, repair paths;
  no default Exclude list, slider starting points with non-Variety ranges
  labelled unvalidated), Simple vs Custom, field limits, directed section
  headers, wizard Q3 hardness meter (1-5 anchors, separate feeling word),
  bracket/parenthesis rules, Exclude.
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
- `references/known-issues.md`: dated register of known issues and evidence
  limits (picker uncertainty, v6.1 stacking, native/eval gaps, checker limits,
  spend, platform, `SKILL.md` size warning, maintainer mailbox limit).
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
  language and register). `--rap` forces the rap profile; `--facts` checks
  whether detected number tokens occur in a source file but does not verify
  their meaning or truth; `--json` prints one object per file;
  `--lyrics-only` and `--verse-only` relax the structural requirements. Tags from the Suno
  vocabulary (`[Male Vocal]`, `[Whisper]`, `[Ad-lib]`, `[Piano Solo]`, ...) are
  accepted; suspected style tags (unknown style-like headers, inline bracket
  directions in lyric lines, brackets in STYLE) and suspected v6.1 clean-lead
  risk words in STYLE produce warnings, never errors; a full song whose
  headers carry no delivery/arrangement cue warns (fix or state the uniform
  choice) and breath-like unknown tags (`[breath]`, `[Pause]`, ...) warn in
  headers or lyric lines; UTF-8 falls back to
  Windows-1252 with a warning and UTF-16 is
  rejected; title matching is word-boundary aware; a final chorus is only
  compared with an earlier chorus. It does not analyse rhyme. German
  `[Strophe]`/`[Refrain]`/`[Brücke]` count as verse/chorus/bridge structure and
  keep the translation warning.
- `scripts/rhyme_lab.py`: candidate rhyme groups by written vowel and quantity
  by default; optional IPA with `--g2p gruut|phonemizer|epitran`. It anchors at
  the last marked IPA stress where available and reports unmarked stress as
  unknown. Candidate finder, never a verdict.
- `scripts/flow_check.py`: syllables/second against selectable boom-bap and
  trap density profiles, custom targets, bar allocation and `--bars` verse
  checks. The profiles are editorial starting points; the tool cannot hear
  stress, syncopation, breath or delivery.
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
  plus version, pyproject and genre-count consistency across the docs.
- `scripts/package_beta.py`: builds the tester zip from an allowlist, with a
  generated `INSTALL.txt` and `BETA-README.md` as the package README; the
  self-test extracts and validates the result.
- `scripts/setup_tools.py`: creates `tools/.venv` and installs the optional G2P
  (`gruut` + `gruut-lang-de` by default), audio (`librosa`, `soundfile`,
  `numpy`) and transcription (`faster-whisper`, `av>=18,<19`); checks ffmpeg and
  eSpeak NG, prints the platform command, and can extract a portable eSpeak into
  `tools/espeak/` with `--espeak-portable` (hash-verified, no admin). Never
  touches the host Python.
- `scripts/doctor.py`: reports Python version, core files (including
  `references/known-issues.md` and its checked date), optional packages in
  the host and in `tools/.venv`, and ffmpeg, eSpeak NG and portable eSpeak;
  `--json` for agents.
- `scripts/check_update.py`: opt-in, read-only version check against `main`
  (`--json`, exit 0/1/2); one GET, never installs. The rest of the core stays
  offline.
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
- Tooling: `pyproject.toml` (ruff, py312, 100 cols), pre-commit (ruff,
  ruff-format, gitleaks, whitespace, YAML, line endings), `.gitattributes`,
  `.editorconfig`, Windows-only core CI for
  ruff, skill validation, core self-tests and examples; Windows
  `optional-tools` job for gruut, librosa and faster-whisper smoke tests;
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
  `~/.config/opencode/skills/taktwerk` → this folder. Edits are live
  without reinstalling.

## Open quality evidence

The German-rap implementation baseline shipped in 5.11.7; the current
metadata version is 5.24.0 (last tagged release: `v5.24.0`). What remains open
is evidence, not an unmerged feature branch:

- **Native review.** Reviewer 1 (owner, native German speaker, Standarddeutsch)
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
  2026-12-19 follow-up from merged `ef3ca64` (`suite/samples/2026-12-19/`)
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
  `Zwei Mieter - Noir` takes 1-2). Full numbers, method, and limits: Suno
  evidence below and `QUALITY-TODO.md`. Pocket and delivery are still
  unjudged, and one pair is not a rule.

A clean checker run, a green CI matrix or a second-reader verdict closes none of
these.

## Verified before handover

Run the canonical list in `RELEASE.md` section 3. Last full run on the
development host: 2026-12-22 on the 5.24.0 release branch (head `3b9641b`),
all non-audio commands passed including `pre-commit run --all-files`;
`validate_skill.py . --project` valid (467 lines, ~6,844 tokens est. - the
expected >5,000 warning is documented in `references/known-issues.md`). The
PR #176 CI run (windows-latest, optional-tools, secret-scan) passed; the
optional audio tools were not run locally. The 5.24.0 beta zip
(`dist/taktwerk-beta-5.24.0.zip`, 393,135 bytes, SHA-256
`e72a7ab7e1eb38d3948b2535c1af94c361641848129e48b591ed4aee09c5847e`) was
built, inspected (no forbidden entries) and its extracted copy passed
`validate_skill.py` plus the shipped core self-tests. CI runs the
core and eval
self-tests on Windows only (Linux and macOS are unsupported); the G2P/audio
smoke tests run in `optional-tools`; secret scanning runs in pre-commit and in
the CI `secret-scan` job.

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
- **SKILL.md token warning accepted deliberately (2026-12-15; refreshed
  2026-12-19).** The body is ~6,193 chars/4 est. (430 lines, under the
  500-line cap) after the top known-issues block was added. The ~5,000-token
  Claude Code compaction cutoff lands in the References section, after the
  wizard, workflow, handback, bar and edit levels, so every always-needed
  instruction is re-attached; the rest stays in references or script `--help`.
  `validate_skill.py` warns past ~5,000 and errors past ~8,000; keep detail in
  `references/known-issues.md` and the other references.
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

The release-readiness sequence is maintained in `QUALITY-TODO.md`, the reusable
step-by-step gate in `RELEASE.md`, and the matched comparison protocol in
`.github/eval/BLIND-TEST.md`. Priority order:

1. Keep the QUICK writing path lean; do not add evaluation overhead to ordinary
   writing.
2. The W01/W02 pilot is done; do not repeat it unchanged. Measure the shipped
   rhyme rule first (`QUALITY-TODO.md`), then extend to the remaining registered
   cases. Keep every sample and blind the readers.
3. Obtain independent native German review of the four teaching examples and
   the technical annotations. Until then they remain editorial candidates.
4. Run matched Suno performance checks only when credits/access permit; record
   text quality and render quality separately. The first pair is measured
   (2026-12-14); the reusable render-check tool is queued in `RESEARCH-TODO.md`,
   and pocket and delivery still need an ear.
5. Re-run the complete release checks, inspect the beta package and verify
   installation instructions before changing the public release status.
6. Make release claims only at the level supported by recorded evidence.

## Suno evidence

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
- The checker's syllable count is heuristic (German compounds, English
  contractions). Treat outliers as prompts to read the line aloud.
- `rhyme_lab.py` is orthographic by default and cannot know lexical stress.
  IPA mode anchors at a marked stress when a backend supplies it; unmarked stress
  is reported as unknown. Neither mode hears a performance, final devoicing,
  accent variation or the rapper's chosen emphasis. It is a candidate finder,
  never a verdict.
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
  genre-wide syllable rates. A line above a target may be delivered cleanly with
  subdivisions, syncopation or a longer allocation; a line below it may still
  be hard to perform if its stresses and consonants fight the beat.
- Trigger evals are manual and model-dependent. We verify on the host installed
  here; other clients are testers' reports, not a quality gate. Record the agent
  and model with every result. A naked `format only` on a six-line draft is
  skipped as a micro-task; the phrase `format this lyric for Suno` loads
  reliably.
- The dated user-facing register of known issues and evidence limits is
  `references/known-issues.md`, mirrored in the `SKILL.md` top warning block;
  `scripts/doctor.py` prints its checked date. Keep it updated when a model,
  picker, limit or evidence status changes.

## Working commands

```sh
git clone https://github.com/mettbrot0815/taktwerk.git
pre-commit install
python scripts/doctor.py
python scripts/setup_tools.py --dry-run --all
python scripts/setup_tools.py --all
```

Verification commands: `RELEASE.md` section 3 (canonical list).

Update protocol and review checklist: `AGENTS.md`.
