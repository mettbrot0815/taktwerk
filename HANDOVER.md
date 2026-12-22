# Handover

State of the project, decisions and what to do next. Read this first when
picking the work back up. Detailed history, closed audits and old backlogs live
under `archive/` (see the last section).

## What this is

A standalone songwriting product, packaged as an Agent Skill: a method, genre
recipes, Suno v6-family references and a stdlib text checker. Suno only, by
design. It is not a feature of any band, album, game or agency project.

- Repo: https://github.com/mettbrot0815/taktwerk
- Layout (2026-12-22): the installable skill lives in `skills/taktwerk/`
  (`SKILL.md`, `references/`, shipped `scripts/`, `tools/`, `BETA.md`, license).
  Maintainer scripts (`scripts/`), `examples/`, `.github/`, `docs/`, this file
  and `archive/` stay at the repository root and are not installed.
- Version: 5.25.6, on `main` (STYLE tuning-claim warning and A=432 Hz
  post-shift guidance; tag/release pending owner approval) over 5.25.5,
  released on `main` (annotated tag `v5.25.5`, pre-release GitHub Release
  `Taktwerk 5.25.5 (beta)` with asset `taktwerk-beta-5.25.5.zip`, 361,764
  bytes, SHA-256
  `eecc217bfd119c154a710f68205692f7e3d1ce3e684778c13f24fba88ea5ad35`);
  second-reader partial-reply recovery for issue #200. Over 5.25.4, released
  on `main` (`v5.25.4`, beta zip 361,328 bytes, SHA-256
  `b33dca434ead0f2a3826c10c3d4f727606668f57c392704d83d5968ab7f9f625`);
  update-check manifest hash in 5.25.3 and title-warning wording fix in 5.25.4.
  Prior release `v5.25.2` (`0ad89fe`, beta zip 358,739 bytes, SHA-256
  `e990f79ce76b02b1e52f619023f4c89da57cd972ac833c1754582f4576967163`).
- License: text CC BY 4.0, code MIT.

## Current state (2026-12-22)

- **History author/committer emails rewritten (2026-12-22).** Owner-approved
  rewrites replaced personal author/committer email metadata with the GitHub
  no-reply address on every commit, branch and tag (names preserved); a
  follow-up cleanup also fixed GitHub web-merge commits authored with the
  account's primary address. SHAs were remapped in docs, eval records and
  GitHub Releases. Local commits use no-reply globally and repo-locally; enable
  "Keep my email addresses private" in GitHub settings before web/API merges.
  Old objects stay cached on GitHub until the owner's GitHub Support purge
  completes.
- **CI (`.github/workflows/validate.yml`)** requires `checks (windows-latest)`,
  `optional-tools`, `portability (ubuntu-latest)` and `secret-scan` on PRs
  (ruleset `Protect main`). macOS portability runs on `main` pushes and
  `workflow_dispatch` as best effort / experimental because hosted macOS
  runners often queue and cancel. Pip wheels are cached (lock files and
  `.github/ci-requirements.txt`); optional tools install with `--no-compile`.
- **Install layout:** Skills CLI installs only `skills/taktwerk/` (42 files);
  `scripts/package_beta.py` builds the 43-entry beta zip (adds `INSTALL.txt`,
  renames `BETA-README.md` to `README.md`).
- **Update check:** `check_update.py` compares `metadata.version`, `SKILL.md`
  text and `metadata.manifest_sha256` (SHA-256 of the other shipped files) in
  one read-only GET. `--manifest` prints the hash after shipped-file edits;
  `--self-test` fails when it is stale. `validate_skill.py` checks a present
  manifest field, including in extracted beta packages.
- **Checker scope:** mechanics and short-list spot checks only; no rhyme
  analysis, no native-ear certification. Title mentions are reported as a
  statistic, not warned (title placement is craft guidance in `craft.md` /
  `rap.md`).
- **Freeze:** no new methodology, features, scorers, dashboards or eval tooling
  beyond regression tests, pre-registration and minimal round-2 analysis.
  Future tags/releases, history rewrites, credit spend or recruitment need
  owner approval.

## Claims and evidence ledger

| Claim | Status | Gate / next evidence |
|---|---|---|
| Positioning: "a careful, opinionated workflow" | Adopted; honest current position | Keep unless listener evidence; no outcome claim implied |
| "Better songs" / superiority over a baseline | Not shown: blind A/B round 1 7/15, inside the pre-registered 0–8 stop-claim band; round 2 not run | Full R2: 30–40 briefs × 3–6 listeners, pre-registered cluster-aware primary analysis; publish regardless; drop "better songs" if null |
| Clean lead on v6.1 / stacking protocol | Not guaranteed: 4/10 clean vs v6 10/10 by `audio-listen` is a lead, not a result (earlier v6 takes not human-checked; later human pass heard crowd in 12/12 takes `audio-listen` passed); follow-up 1/14 clean (70 credits, 14 takes); stripped diagnostic 1/2 | Pre-registered human-listened render study: 3–4 packages × 2–3 generations; report all takes; separate lyric-caused from model-added defects; disclose stacking limitation; clean-rate gate before "clean lead on v6.1" |
| Native naturalness / German quality | Not certified: only owner + one silent page reader on unshipped fixtures | 3 independent native German speakers on 10–12 fixed real current-skill outputs; minimum lower tier 2 independent natives, never owner + one; read-aloud/rap primary, page-only labelled separately; stop counting fixture reviews |
| Checker precision / recall | Not measured; self-tests and audit probes only; public claims narrowed to short-list spot checks | Native-labelled 30–50 line checker precision/recall study |
| Two-host loading | Not measured: only OpenCode recorded (rerun 8/12 loaded, 4 unassisted; W14-2 unassisted twice) | Second named host load rate; ≥95% two-host load gate; never claim two hosts before it |
| OS support | Windows official; Linux best-effort core required in CI; macOS best-effort/experimental on main/manual only; optional tools Windows-only | Keep tier labels; do not claim tested parity or make macOS required until the runner queue is reliable |
| Privacy and consent | Current tracked files genericized; 2026-12-22 history rewrites removed personal author/committer emails on all refs (latest cleanup `84af316`/`01936e4`/`5bbdc67`); public feedback template warns | Consent before naming anyone; no further history rewrite without separate approval; explicit yes before every optional install including DEEP gruut; GitHub Support purge ticket status with the owner; enable GitHub private-email setting before web merges |
| Install path (`npx skills add`) | `skills/taktwerk/` layout verified: Skills CLI 1.12.1 installs 1 skill (42 files, no `.github`, handover, examples or maintainer scripts) | Keep the layout and validator checks; post-publish check after each release |
| Release package | 5.25.5 released (`v5.25.5`, beta zip 361,764 bytes, SHA-256 `eecc217bfd119c154a710f68205692f7e3d1ce3e684778c13f24fba88ea5ad35`); prior `v5.25.4` (361,328 bytes) and `v5.25.2` (358,739 bytes) | Signed tags only when a key exists; record each asset's SHA-256 |
| Non-beta promotion / beta label | Not ready; beta label intact | All audit P0 items, measured load rate and completed blind round first |

## Open work and owner actions

1. **Releases 5.25.4 and 5.25.5 done (2026-12-22):** annotated tags and
   pre-release GitHub Releases with beta zips (asset SHA-256 matches);
   post-publish `npx skills add` check passed (1 skill, 42 files, version
   5.25.5). The next skill-content change bumps to 5.25.7. GitHub web/API
   merge commits are authored with the account's primary email unless "Keep my
   email addresses private" is enabled in GitHub settings; enable that or merge
   locally before using web merges again.
2. **GitHub Support purge:** owner checks the support portal/email, records
   the ticket number locally (never in this repo), and updates the request
   with the latest first-changed commits and PR refs from the metadata
   rewrites. The local draft lives outside git in
   `taktwerk-business/reviews/skill-audits/`.
3. **Evidence gates:** blind round 2, native review (Kaliber needs 2 more
   non-owner reviewers; Zeugenzeile 1 more; T66's current-text supplements are
   partial), human-listened render study, native-labelled checker study and a
   second-host load measurement. Vacci (owner's friend, Suno Pro user) was
   asked for no-credit Suno UI checks and an optional human-listened v6 vs
   v6.1 test; no reply as of 2026-12-22.
4. **Audit-09 P2 leftovers:** status-doc collapse done (this page); manifest
   hash done (5.25.3); Linux required check done; eval-records archive done
   (frozen run samples and blind-test/behaviour/loading-gate outputs moved to
   `mettbrot0815/taktwerk-eval-records`; harness, fixtures and `RESULTS.md`
   stay here); macOS required and dropping "experimental" wait for stable
   runners and evidence.
5. **Local audits/records:** audit files, probes and trackers stay outside git
   under `taktwerk-business/reviews/skill-audits/`; `study/` stays gitignored.
6. **5.25.5 released (issue #200):** a truncated DEEP second-reader reply;
   `subagent-review.md` and `SKILL.md` now retry once for `VERDICT`/`HARD
   ERRORS`/`FIRST THREE FIXES` before falling back, with explicit `second
   reader skipped: truncated response` disclosure.
7. **5.25.6 merged; tag/release pending owner approval (tuning claims):**
   `tuned to A=432 Hz` in STYLE is not a tuning control (third-party
   reported); `check_song.py` warns on tuning claims in STYLE, and docs give
   the post shift (~-31.8 cents; Studio Clip Pitch on Premier/Platinum or
   DAW). Next version: 5.25.7.

## Working commands

```sh
git clone https://github.com/mettbrot0815/taktwerk.git
pre-commit install
python skills/taktwerk/scripts/doctor.py
python skills/taktwerk/scripts/setup_tools.py --dry-run --all
python skills/taktwerk/scripts/setup_tools.py --all
```

- Canonical verification list: `RELEASE.md` section 3.
- Refresh the shipped-files hash after editing anything else under
  `skills/taktwerk/`: `python skills/taktwerk/scripts/check_update.py --manifest`
  then paste it into `metadata.manifest_sha256` in `SKILL.md`.
- Build the beta zip: `python scripts/package_beta.py`.
- Update protocol, review checklist and learning rules: `AGENTS.md`.

## Archive

- `archive/HANDOVER-2026-12-22.md` — full previous handover: history, decision
  log, detailed Suno evidence, known limits, closed audit notes and owner
  process notes.
- `archive/QUALITY-TODO-2026-12-22.md` — historical German-rap quality audit
  and remaining evidence gaps.
- `archive/RESEARCH-TODO-2026-12-22.md` — archived tooling, evidence,
  commercial and release-debt backlog.
- `archive/RELEASE-READINESS-2026-12-22.md` — superseded 5.11.9 readiness
  report (historical).
- Live process and history stay at the root: `RELEASE.md` (checklist),
  `AGENTS.md` (contributor rules), `CHANGELOG.md` (release history),
  `skills/taktwerk/references/known-issues.md` (shipped user-facing limits).
