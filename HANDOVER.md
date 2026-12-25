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
  (`SKILL.md`, `references/`, shipped `scripts/`, `tools/`, `TESTING.md`, license).
  Maintainer scripts (`scripts/`), `examples/`, `.github/`, `docs/`, this file
  and `archive/` stay at the repository root and are not installed.
- Version: 5.25.33, released on `main` 2026-12-25 (commit `352d165`, annotated
  tag `v5.25.33`; release workflow `51860390742` passed; asset
  `taktwerk-5.25.33.zip` 383,919 bytes, SHA-256
  `bcae4c2f982bf7dde24b625487d2b90e669e0a9b0c89f5fa58d80db1c52b91e1`;
  `SHA256SUMS` matched, build attestation verified; isolated pinned
  `npx skills add`: 1 skill, 43 files, v5.25.33): hard-rap palette field notes
  and exact-text delivery lessons from paid v6.1 standard renders, plus the
  field-tested README/Field notes update. No checker or script logic changed;
  details below.
- Previous: 5.25.32, released on `main` 2026-12-25 (commit `6f14afb`, annotated
  tag `v5.25.32`; release workflow passed; asset 382,245 bytes, SHA-256
  `3e9317a143b6c052bb50a91b053862b6d640c876ff61a5777a12b98b01e77d6e`;
  `SHA256SUMS` + attestation verified; isolated pinned `npx skills add`:
  1 skill, 43 files, v5.25.32): model default policy v6.1 unless the user
  explicitly requests another model, plus hard street / gangster-rap prompt
  guidance.
- Previous: 5.25.31, released on `main` (2026-12-24: transliterated umlaut
  stems from scenario findings + install-tag docs refresh; annotated tag
  `v5.25.31`; asset `taktwerk-5.25.31.zip`, 379,592 bytes, SHA-256
  `c3818fab5d2b88af8854bd945d36fe290cf2b66e7b86f0550af7a578550e6238`,
  `SHA256SUMS` + build attestation; post-publish `npx skills add` isolated
  install: 1 skill, 43 files, version 5.25.31, no forbidden files. Previous
  5.25.30 released 2026-12-24: verse-length imbalance warning in
  `check_song.py`; asset `taktwerk-5.25.30.zip`, 379,536 bytes, SHA-256
  `7aea6352bfd0a40ebf1b05f9c952332601d55c9e52ef354a284aeeab37ad845a`.
  Previous 5.25.29 released 2026-12-24: trim `SKILL.md` headroom to 4,499
  cl100k tokens; asset `taktwerk-5.25.29.zip`, 379,102 bytes, SHA-256
  `50386a1b84fa2aaba79a353e5d797d1a13475984ad5e935a82128110b2fa5f78`.
  Previous 5.25.28 released 2026-12-24: duplicate-verse warning in
  `check_song.py`; asset `taktwerk-5.25.28.zip`, 379,450 bytes, SHA-256
  `4bf96a5fbf436b5ec2951950c794817f08d7dea81c33fb0455bb5b467fb9a308`.
  Previous 5.25.27 released 2026-12-24: scope/docs alignment from overnight
  audit; asset `taktwerk-5.25.27.zip`, 379,223 bytes, SHA-256
  `17b20cd0fd48b4d926a2536993b6299dd49f63936cbd5f3f3e5fbc436ef94024`.
  Previous 5.25.26 released 2026-12-24: German-rap scope clarification; asset
  `taktwerk-5.25.26.zip`, 379,217 bytes, SHA-256
  `01119e2ced327ac2f1296a315b735bb1958fa42514ddca64f2ac816c307ff3df`.
  Previous 5.25.25 released 2026-12-24: scenario-test fixes - empty lyric
  section warning, `[Chorus]/[Hook]` wording, EXCLUDE scope; asset
  `taktwerk-5.25.25.zip`, 379,150 bytes, SHA-256
  `f13c5b9826e7097165ee63b55d61acdd98e009df2a946dd017b079bf14a41b44`.
  Previous 5.25.24 released 2026-12-24: placeholder/template QA guard in
  `check_song.py` + docs; asset `taktwerk-5.25.24.zip`, 378,898 bytes,
  SHA-256 `e5b1bebc2d0dfd8c28051a6cfbfbc63c54272dbbb3a9b360107d8425c4b250fa`.
  Previous 5.25.23 released 2026-12-24: E2E follow-up - positive vocal
  descriptor, concrete EXCLUDE terms, fill menu brackets, style-reference rap
  QA targets; asset `taktwerk-5.25.23.zip`, 377,865 bytes, SHA-256
  `eab94099f045366cb67467a3ea08cead0370000fb3e35b181ed377f608db745e`.
  Previous 5.25.22 released 2026-12-24: optional scene-fitting style bundles
  in wizard Q3 with plain-German `Stimmung: Gefühl & Energie` label, no bare
  `[mood]` placeholder/meter; asset `taktwerk-5.25.22.zip`, 377,506 bytes,
  SHA-256 `3b6d9832e20afbf0296d7edf82a5d4ca47b2c3a4a8658754586552bfab156fbf`.
  Previous 5.25.21 released 2026-12-24: no-default tuning-claim rule,
  historical-filler warning, official v6.1 bracket-cue source; asset
  `taktwerk-5.25.21.zip`, 376,232 bytes, SHA-256
  `f06411f99506ee2e773661d9b18c4e14c6154272246649d0fec95e7a478a8a76`.
  Previous 5.25.20 released 2026-12-24: OpenCode V2 session/reload update
  guidance added; asset `taktwerk-5.25.20.zip`, 376,035 bytes, SHA-256
  `8316df61781c4a65516fc4115a0d3b965fb592824435b86b9bd4d7fb12092f78`.
  Previous 5.25.19 released 2026-12-24: public-record Exclude practice/reports
  added beyond the official minimum; asset `taktwerk-5.25.19.zip`, 374,927
  bytes, SHA-256
  `0ccc967777f934c9982f537801c9675edab0731b5159a260b7c5c6e8ae44c149`.
  Previous 5.25.18 released 2026-12-24: official Suno Exclude wording
  clarified - no official term list, free-text field; asset
  `taktwerk-5.25.18.zip`, 374,237 bytes, SHA-256
  `36471194e584fd7d822e17c70f0b11264d5b6c3bb3f1ee858a124fa0951f9bfa`.
  Previous 5.25.17 released 2026-12-24: release workflow package-entry count
  fixed for
  44 entries, includes 5.25.14-5.25.16 anti-example-reuse, style-reference
  technique profile and no-copy gate; asset `taktwerk-5.25.17.zip`, 373,839
  bytes, SHA-256
  `b3affba3820c458e4863d9c7a8f141d37591dc671c496ab9538b3c1d2c319717`. Tag
  `v5.25.16` stopped at the assertion before publishing; previous release
  5.25.13 on `main` (2026-12-23 hardening/docs; annotated tag `v5.25.13`;
  asset `taktwerk-5.25.13.zip`, 370,611 bytes, SHA-256
  `8c1ccf81653d859423b9127ce1a9370961c5f0d6cc62cf732b653c1f1bed24e7`).
  Previous 5.25.12 on `main` (release provenance and `check_update.py --ref`;
  annotated tag `v5.25.12`, asset `taktwerk-5.25.12.zip`, 370,389 bytes,
  CI-built SHA-256
  `2fad4f89d0db272fe9ed9a5ede0bb52619c238e74ea63fcefab5d1d22aa4b3e6`, plus
  `SHA256SUMS` and build attestation, verified 2026-12-23).
  Previous 5.25.11 on `main` (master-audit Week 1 fixes; annotated tag
  `v5.25.11`, asset `taktwerk-5.25.11.zip`, 369,631 bytes, SHA-256
  `92858dc4d4e8dc2e41862975396b18f244198ab771449ee854ec5545f35a87a2`).
  Previous 5.25.10 on `main` (known-issues native-status truth correction;
  annotated tag `v5.25.10`, GitHub Release `Taktwerk 5.25.10` with asset
  `taktwerk-5.25.10.zip`, 367,037 bytes, SHA-256
  `690a2d927c21a72b47027fde852da3b400d112129b28ee385f74fe075a020004`).
  Previous 5.25.9 on `main` (annotated tag `v5.25.9`, GitHub Release
  `Taktwerk 5.25.9` with asset `taktwerk-5.25.9.zip`, 366,899 bytes, SHA-256
  `e6171335402edbb0cbaa2107ac04b3fa2302a3189f3efcdf9c9506b7f8cfa0ec`).
  Previous 5.25.8 on `main` (annotated tag `v5.25.8`, GitHub Release
  `Taktwerk 5.25.8` with asset `taktwerk-5.25.8.zip`, 364,490 bytes, SHA-256
  `7b239199018a09113289cbe97153924ee601574b3a25f3acc366e290352749d2`);
  Suno Premier read-only UI/MCP check: v6 still in picker and `allowed_models`,
  Max Mode info label "Costs 2x credits per song" (no price on Create button),
  field limits confirmed, Studio Semitones field accepts `-0.32` while Cents
  field flips `-32` to `+0.32`. Previous 5.25.7 released (`v5.25.7`, asset
  `taktwerk-5.25.7.zip`, 363,696 bytes, SHA-256
  `7168477f9923378fac8e28818fec69bbd7b084d667767803bd7bfb137497039a`);
  beta-label removal from active docs/scripts and release metadata. Prior
  releases: 5.25.6 (`v5.25.6`, 363,667 bytes, STYLE tuning-claim warning and
  A=432 Hz post-shift guidance), 5.25.5 (`v5.25.5`, 361,764 bytes), 5.25.4
  (`v5.25.4`, 361,328 bytes), 5.25.3 (manifest hash), 5.25.2 (`0ad89fe`,
  358,739 bytes).
- License: text CC BY 4.0, code MIT.

## Current state (2026-12-25)

- **Hard-rap palette field notes (5.25.33, current).** Paid v6.1 standard
  renders produced one ear-approved dark boom-bap song (two takes accepted) and
  exposed two production-palette failures: a trap/808/bell prompt rejected as
  too electronic; an organ-heavy "organic" retry heard as not electronic, with
  good gangster rap but a less gangster, "funny" beat. A darker boom-bap +
  low-strings direction without organ then ear-approved the sound. `genres.md`
  gains **"Pick a palette, not a costume box"** and replaces the stale "no
  controlled v6.1 gangster-rap test" boundary with this low-confidence field
  record (one listener, one account, no A/B). `known-issues.md` records the
  `audio-listen` / human disagreement and the exact-text delivery lesson: a
  clean mechanics check does not catch transcription typos, so a byte-level
  copy check is required before paid calls. New anonymous `docs/field-notes-v6.1.md`;
  README gains a Status field-tested badge, a Field notes section and link.
  No checker/script logic changed. **This is field practice, not proof of
  better songs, a guaranteed hit, or native-reviewer certification.**
- **GitHub presence rework (docs-only; included in 5.25.33).** Refreshed
  `docs/brand/banner.png` (same brand palette, updated German-rap focus);
  added `docs/assets/pipeline.png` (brief → write → check → package) and
  `docs/assets/checker-output.png` (actual `example-de.txt` checker output).
  Restructured `README.md`: visual hero, capability table, honest-limits
  callout, quick start, collapsed install/checker/tools/modes/repo-map
  details, release verification and feedback. Repository description and
  topics refreshed. Root docs/assets only: no shipped skill file, checker,
  evidence claim or package content changed; the 5.25.33 changelog records it.
- **Model default and hard-rap guidance (5.25.32, released).** v6.1 is the default on
  paid plans; change only on the user's explicit request. `suno.md`,
  `known-issues.md`, `suno-workflows.md` and `SKILL.md` updated; `v6` is a
  legacy control only when explicitly requested and listed. `genres.md`
  Deutschrap gains boom-bap/trap hard street / gangster-rap starting points
  and cautions on label stacking, polish/singer cues, and melodic delivery
  drift; `sources.md` records the community evidence boundaries. No checker
  logic changes.
- **Transliterated-umlaut stems (5.25.31, released).**
  `check_song.py` now catches `Buendel`, `haette`, `wuenschte`, `koennte`,
  `muesste`; install-tag examples point at `v5.25.31`.
- **Verse-length warning (5.25.30, released).** `check_song.py` warns
  when one verse is at least twice as long as another and 4+ lines apart.
- **SKILL.md headroom trim (5.25.29, released).** `SKILL.md` trimmed
  to 4,499 cl100k tokens (321 lines); validator warning gone, all rules kept.
- **Duplicate-verse guard (5.25.28, released).** `check_song.py`
  warns when two verse sections repeat identical lyrics; warning only.
- **Scope/docs alignment (5.25.27, released).** Description, intro,
  README and TESTING share text aligned to German rap focus; English words
  inside German lyrics okay; English-language song only on explicit request.
  Known-issues date 2026-12-24; README install examples 5.25.26.
- **German-rap scope (5.25.26, released).** `SKILL.md` states German
  rap is the home turf; English words inside German lyrics are fine; do not
  switch to an English-language song unless explicitly asked. Scenario log in
  owner-side research notes; CR7z reference optional only.
- **Scenario-test fixes (5.25.25, released).** `check_song.py` warns
  on empty lyric sections and names `[Chorus]/[Hook]` in the repeat warning;
  `suno.md` restricts EXCLUDE to sound/style/vocal elements (no story
  constraints or forbidden-motif lists).
- **Placeholder/template QA guard (5.25.24, released).**
  `check_song.py` warns on bracketed tokens in STYLE/EXCLUDE, template phrases
  (`Gefühl & Energie`, `Szenen-Grund`, `freitext`, `template`) and `Stimmung:`
  meta labels; only lyrics may carry bracket section cues; warning-only.
- **E2E follow-up (5.25.23, released).** Positive vocal descriptor
  required for vocal songs (never `no vocals` in STYLE), EXCLUDE concrete terms
  or omitted, menu brackets must be filled with real scene words, and
  style-reference rap QA targets (syllables/bar, >=2 end-rhyme pairs) as
  editorial checks only.
- **Wizard scene-fitting style menu (5.25.22, released).** Q3 may
  offer 2-3 optional A/B/C bundles matching the scene, each starting with a
  plain-German human label `Stimmung: Gefühl & Energie` (optional scene
  reason), then technical tags, always with a free-text path; no bare
  last-slot `[mood]` placeholder and no numeric mood meter. In STYLE the
  feeling/energy is translated to concrete words after genre + tempo; skip
  when genre is given or it crowds the question.
- **No default tuning claim (5.25.21, released).** Tuning keywords
  (`tuned to A=432 Hz`, `440 Hz`, `concert pitch`) are only included when the
  user explicitly asks; never a house rule for every STYLE. Old test filler in
  `docs/v6-1-chorus-stacking.md` carries a historical warning. Official v6.1
  bracket production-cue source added to `sources.md`.
- **Session update guidance (5.25.20, released).** `known-issues.md`,
  `TESTING.md`, `PACKAGE-README.md` and `sources.md` explain OpenCode V2 skill
  reload/session behavior (`/reload` / `opencode reload`, per-step skill list,
  on-disk references, old context persists; start a new session or reset
  bridge sessions after updating).
- **Exclude clarification (5.25.18/5.25.19, released).** `suno.md` §8
  and `sources.md` record that Suno publishes no official Exclude term list or
  controlled vocabulary (help 3161921 + 2024-09-19 release note, checked
  2026-12-24); Exclude is free text and concrete community term lists are
  practice, not official. 5.25.19 adds labelled community practice/reports
  (2-5 terms as a working default, comma-separated plain terms, steer not
  guarantee, one change per round) and the official Music Glossary as
  vocabulary-only.
- **Reference-example leakage fix (5.25.14-5.25.17, released).** Shipped
  examples no longer carry kitchen/coffee/Flur motifs; concrete repairs use
  bracketed placeholders, and `SKILL.md` forbids reusing reference props, lines
  or stock formulas from earlier drafts. `references/style-reference.md` turns
  a named artist/song into a technique profile without lyric ingestion or
  quoting; 5.25.16 adds a No-copy gate (schema-level fields, banned leaks,
  transient 5-gram/rhyme/hook audit, artist-name check). Motivated by a free
  flash model copying `anti-slop.md` examples as fallback imagery and
  repeating its own prior turns.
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
- **Install layout:** Skills CLI installs only `skills/taktwerk/` (43 files);
  `scripts/package.py` builds the 44-entry package zip (adds `INSTALL.txt`,
  renames `PACKAGE-README.md` to `README.md`).
- **Update check:** `check_update.py` compares `metadata.version`, `SKILL.md`
  text and `metadata.manifest_sha256` (SHA-256 of the other shipped files) in
  one read-only GET. `--manifest` prints the hash after shipped-file edits;
  `--self-test` fails when it is stale. `validate_skill.py` checks a present
  manifest field, including in extracted packages.
- **Checker scope:** mechanics and short-list spot checks only; no rhyme
  analysis, no native-ear certification. Title mentions are reported as a
  statistic, not warned (title placement is craft guidance in `craft.md` /
  `rap.md`).
- **Freeze:** no new methodology, features, scorers, dashboards or eval tooling
  beyond regression tests, pre-registration and minimal round-2 analysis.
  Releases are approved for this agent from 2026-12-22; history rewrites,
  credit spend or recruitment still need owner approval.

## Claims and evidence ledger

| Claim | Status | Gate / next evidence |
|---|---|---|
| Positioning: "a careful, opinionated workflow" | Adopted; honest current position | Keep unless listener evidence; no outcome claim implied |
| Hard-rap palette field notes (5.25.33) | Low-confidence own-run practice: one listener approved both takes of one boom-bap song; trap/bell rejected as too electronic; organ-heavy beat heard as "funny"/less gangster despite good rap; no-organ boom-bap + low strings ear-approved; `audio-listen` misnamed the organ beat as trap/digital | Independent listener replication on fresh songs before any "validated recipe" or outcome claim; keep practice label and one-listener caveat |
| "Better songs" / superiority over a baseline | Not shown: blind A/B round 1 7/15 (QUICK arm, pre-5.25.8), inside the pre-registered 0–8 stop-claim band; round 2 not run | R2 pre-registration: 5 briefs × 3 listeners = 15 judgments, pooled secondary n=30; complete and publish regardless. A larger 30–40-brief cluster-aware trial needs separate pre-registration; drop "better songs" if null |
| Clean lead on v6.1 / stacking protocol | Not guaranteed: 4/10 clean vs v6 10/10 by `audio-listen` is a lead, not a result (earlier v6 takes not human-checked; later human pass heard crowd in 12/12 takes `audio-listen` passed); follow-up 1/14 clean (70 credits, 14 takes); stripped diagnostic 1/2 | Pre-registered human-listened render study: 3–4 packages × 2–3 generations; report all takes; separate lyric-caused from model-added defects; disclose stacking limitation; clean-rate gate before "clean lead on v6.1"; design and gate fixed in `.github/eval/RENDER-STUDY-PREREG-2026-12.md` |
| Native naturalness / German quality | Not certified: owner read-aloud/rap evidence (not independent) plus independent page/unspecified-read records T66, r369 and R-2026-12-20 (free-text, AI-assisted write-up of own verdicts; role/region/read mode missing) on unshipped fixtures; six items at 3 of 3 independent records with open concerns, Kaliber/Zeugenzeile at 2 full + T66 partial; no independent read-aloud/rap pass yet; owner reports no further independent reviewers available (2026-12-23), so the fixture packet is at its ceiling; TTS/LLM/owner re-reads cannot substitute | 3 independent non-owner native German speakers on 10–12 fixed real current-skill outputs; minimum lower tier 2 independent natives, never owner + one; read-aloud/rap primary, page-only labelled separately; stop counting fixture reviews; needs new human reviewers |
| Checker precision / recall | Not measured; self-tests and audit probes only; public claims narrowed to short-list spot checks | Native-labelled 30-50 line checker precision/recall study; design fixed in `.github/eval/CHECKER-STUDY-PREREG-2026-12.md` |
| Two-host loading | Not measured: only OpenCode recorded (rerun 8/12 loaded, 4 unassisted; W14-2 unassisted twice) | Second named host load rate; ≥95% two-host load gate; never claim two hosts before it |
| OS support | Windows official; Linux best-effort core required in CI; macOS best-effort/experimental on main/manual only; optional tools Windows-only | Keep tier labels; do not claim tested parity or make macOS required until the runner queue is reliable |
| Privacy and consent | Current tracked files genericized; 2026-12-22 history rewrites removed personal author/committer emails on all refs (latest cleanup `84af316`/`01936e4`/`5bbdc67`); public feedback template warns | Consent before naming anyone; no further history rewrite without separate approval; explicit yes before every optional install including DEEP gruut; GitHub Support purge ticket status with the owner; enable GitHub private-email setting before web merges |
| Install path (`npx skills add`) | `skills/taktwerk/` layout verified: Skills CLI 1.12.1 installs 1 skill (43 files, no `.github`, handover, examples or maintainer scripts) | Keep the layout and validator checks; post-publish check after each release |
| Release package | 5.25.33 latest release (`v5.25.33`, package zip 383,919 bytes, SHA-256 `bcae4c2f982bf7dde24b625487d2b90e669e0a9b0c89f5fa58d80db1c52b91e1`, `SHA256SUMS` matched + build attestation verified, release workflow passed, isolated pinned `npx skills add` installed 1 skill / 43 files / v5.25.33); prior `v5.25.32` (382,245 bytes, SHA-256 `3e9317a143b6c052bb50a91b053862b6d640c876ff61a5777a12b98b01e77d6e`, verified); prior `v5.25.31` (379,592 bytes, SHA-256 `c3818fab5d2b88af8854bd945d36fe290cf2b66e7b86f0550af7a578550e6238`, verified); prior `v5.25.30` (379,536 bytes, SHA-256 `7aea6352bfd0a40ebf1b05f9c952332601d55c9e52ef354a284aeeab37ad845a`), `v5.25.29` (379,102 bytes, SHA-256 `50386a1b84fa2aaba79a353e5d797d1a13475984ad5e935a82128110b2fa5f78`), `v5.25.28` (379,450 bytes, SHA-256 `4bf96a5fbf436b5ec2951950c794817f08d7dea81c33fb0455bb5b467fb9a308`), `v5.25.27` (379,223 bytes, SHA-256 `17b20cd0fd48b4d926a2536993b6299dd49f63936cbd5f3f3e5fbc436ef94024`), `v5.25.26` (379,217 bytes, SHA-256 `01119e2ced327ac2f1296a315b735bb1958fa42514ddca64f2ac816c307ff3df`), `v5.25.25` (379,150 bytes, SHA-256 `f13c5b9826e7097165ee63b55d61acdd98e009df2a946dd017b079bf14a41b44`), `v5.25.24` (378,898 bytes, SHA-256 `e5b1bebc2d0dfd8c28051a6cfbfbc63c54272dbbb3a9b360107d8425c4b250fa`), `v5.25.23` (377,865 bytes, SHA-256 `eab94099f045366cb67467a3ea08cead0370000fb3e35b181ed377f608db745e`), `v5.25.22` (377,506 bytes, SHA-256 `3b6d9832e20afbf0296d7edf82a5d4ca47b2c3a4a8658754586552bfab156fbf`), `v5.25.21` (376,232 bytes, SHA-256 `f06411f99506ee2e773661d9b18c4e14c6154272246649d0fec95e7a478a8a76`), `v5.25.20` (376,035 bytes, SHA-256 `8316df61781c4a65516fc4115a0d3b965fb592824435b86b9bd4d7fb12092f78`), `v5.25.19` (374,927 bytes, SHA-256 `0ccc967777f934c9982f537801c9675edab0731b5159a260b7c5c6e8ae44c149`), `v5.25.18` (374,237 bytes, SHA-256 `36471194e584fd7d822e17c70f0b11264d5b6c3bb3f1ee858a124fa0951f9bfa`), `v5.25.17` (373,839 bytes, SHA-256 `b3affba3820c458e4863d9c7a8f141d37591dc671c496ab9538b3c1d2c319717`), `v5.25.13` (370,611 bytes, SHA-256 `8c1ccf81653d859423b9127ce1a9370961c5f0d6cc62cf732b653c1f1bed24e7`), `v5.25.12` (370,389 bytes, SHA-256 `2fad4f89d0db272fe9ed9a5ede0bb52619c238e74ea63fcefab5d1d22aa4b3e6`), `v5.25.11` (369,631 bytes, SHA-256 `92858dc4d4e8dc2e41862975396b18f244198ab771449ee854ec5545f35a87a2`), `v5.25.10` (367,037 bytes, SHA-256 `690a2d927c21a72b47027fde852da3b400d112129b28ee385f74fe075a020004`), `v5.25.9` (366,899 bytes), `v5.25.8` (364,490 bytes), `v5.25.7` (363,696 bytes), `v5.25.6` (363,667 bytes), `v5.25.5` (361,764 bytes) and `v5.25.4` (361,328 bytes) | Signed tags only when a key exists; record each asset's SHA-256 and verify the attestation |
| Public-release readiness | Early-access workflow, not a certified hit engine | Can be offered as a careful method + mechanics checker + field notes with explicit limits; "better songs", guaranteed results, native certification and measured checker precision remain gated; no unresolved release blockers for this patch release |

## Master-audit follow-up (2026-12-23)

Weeks 1-3 of the audit plan shipped in 5.25.11-5.25.13 (checker contracts,
moderation/stacking guidance, token headroom, session-page crash, release
attestation, `check_update --ref`, hardening docs/CI, `flow_check` bounds).
Still blocked on owner/evidence: second-host loading test has a pre-registered
packet but no second host CLI is installed; native read-aloud/rap and
render/checker studies remain unrun (require new independent humans and
explicit credit approval). Claims freeze unchanged.

## Open work and owner actions

1. **Releases 5.25.4 through 5.25.10 done (2026-12-22/23):** annotated tags
   and GitHub Releases with package zips (asset SHA-256 matches); post-publish
   `npx skills add` check passed (1 skill, 42 files, version 5.25.10, no
   `.github`/handover/examples/maintainer scripts). The next skill-content
   change bumps to 5.25.11. Repo visibility stays public (owner decision
   2026-12-23; private fork/business docs stay outside the public repo).
   GitHub web/API merge commits are
   authored with the account's primary email unless "Keep my email addresses
   private" is enabled in GitHub settings; enable that or merge locally before
   using web merges again.
2. **GitHub Support purge:** owner checks the support portal/email, records
   the ticket number locally (never in this repo), and updates the request
   with the latest first-changed commits and PR refs from the metadata
   rewrites. The local draft lives outside git in
   `taktwerk-business/reviews/skill-audits/`.
3. **Evidence gates:** blind round 2, native review (owner R1 is not
   independent for any item; independent records so far are T66 and r369
   (silent page-only) and R-2026-12-20 (free-text own verdicts, AI-assisted
   write-up, role/region/read mode missing); six items are at 3 of 3
   independent records at page/unspecified-read level with open concerns,
   Kaliber/Zeugenzeile at 2 full + T66 partial; those two still need one more
   full independent non-owner reviewer, preferably read aloud/rapped; no
   independent read-aloud/rap pass exists; owner reports no further
   independent reviewers available, so the fixture packet is closed at this
   ceiling); instrument erratum 2026-12-23 (page revision `2026-12-23`) fixed
   stale reviewer questions/annotations and added export guards/qualifiers;
   questionnaire revision `2026-12-23-r2` split compound questions, removed
   jargon from question text and added a neutral `weiß nicht` (`uncertain`)
   verdict button; pack layout revision `2026-12-23-r3` split quick pack C into
   C (Technik §1 + §2) and F (Technik §6); existing human returns are
   unchanged. Human-listened render study, native-labelled checker study and a second-host
   load measurement remain open; designs for the first two are pre-registered
   in `.github/eval/RENDER-STUDY-PREREG-2026-12.md` and
   `.github/eval/CHECKER-STUDY-PREREG-2026-12.md` (not run; need owner
   approval, listeners/labellers and credits). The owner's friend (Suno Pro/Premier tester)
   completed the no-credit read-only Suno UI/MCP check on 2026-12-22; the
   optional human-listened v6 vs v6.1 test was not run (needs explicit credit
   approval).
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
7. **5.25.6 released (tuning claims):** `tuned to A=432 Hz` in STYLE is not
   a tuning control (third-party reported); `check_song.py` warns on tuning
   claims in STYLE, and docs give the post shift (~-31.8 cents; Studio Clip
   Pitch on Premier/Platinum or DAW). The tester was sent a combined Discord DM
   prompt (bridge repair + read-only Suno Pro questions); his local bridge was
   not running yet.
8. **5.25.7 released (beta-label removal):** active docs/scripts/issue
   template say unfinished project and carry no beta product label;
   `TESTING.md`, `PACKAGE-README.md`, `scripts/package.py` and
   `dist/taktwerk-<version>.zip` replace the old beta names; historical
   archive/changelog and factual Suno MCP (beta) references keep their wording.
9. **5.25.8 released (friend's Premier Suno UI/MCP check, 2026-12-22):**
   `allowed_models`/picker still included `v6`, `v6-mini`, `v6-wild`, `v6.1`,
   `v6.1-wild`; Max Mode info label "Costs 2x credits per song" (Create button
   shows no price); Custom labeled Advanced, Lyrics 0/5000, Styles 0/1000,
   Exclude maxlength 1000 (no counter); Edit Lyrics button shows no version/
   credit text; Replace Section shows selected 30 s range without "10–30 s"
   label; Studio Pitch accepts `-0.32` in Semitones field (shows -32 cents),
   Cents field turns `-32` into `+0.32`. `suno.md`, `known-issues.md`,
   `suno-workflows.md`, `sources.md`, README updated; manifest refreshed; no
   credits spent or renders made. Next version: 5.25.11.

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
- Build the package zip: `python scripts/package.py`.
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
