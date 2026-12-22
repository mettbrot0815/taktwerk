# Research and tooling TODO

Queue for work that is not part of the German-rap lyric pass. Order agreed on
2026-12-14: **A → B → C**. D and E were added the same day after a full sweep of
unchecked items, stale status files and the release artifacts.

Status key: `[x]` done and recorded; `[~]` in progress; `[ ]` not started.
An item is done when its stated evidence exists, not when the idea is written
down.

## 2026-12-14 audit hardening - ordered execution list

Source: full-repo audit at `388f9df` (branch `eval/blind-test-round2`), findings
reproduced locally unless noted. **Status 2026-12-14: Phases 0-8 implemented**
(see Done notes per phase; the only deferred half is 6.4's label scoring,
which waits for Track B6). This order preempted Tracks A-D until Phase 2 was
done. Reason: Tracks A and B produce evidence (render checks,
native review, blind tests). Evidence produced through a pipeline that can
fabricate, drop, or mislabel judgments is worse than no evidence. Inside a
phase, items are in dependency order; do not skip ahead.

### Phase 0 - Stop the line: round-2 blinding

- [x] **0.1 Establish distribution status.** Were the current T04-T06 packs
      already shown to any listener? Record the answer with date. Everything
      below depends on it. Done 2026-12-14: owner confirmed no pack had been sent.
- [x] **0.2 Rotate the seed.** The first seed was committed in
      `.github/eval/BLIND-TEST-PREREG-2026-12-R2.md` and
      `.github/eval/blind-test-2026-12-r2/PROVENANCE.md`, and rebuilding from it
      reproduces the exact A/B mapping (verified). In
      `.github/eval/pilot/r2/make_packs.py`: remove `print(f"seed {seed}")`,
      widen the draw from `secrets.randbelow(1_000_000_000)` to 128 bits, keep
      the seed out of every tracked file and terminal log. Rebuild packs and
      key, replace `out/blind-test-r2/send/`, update `KEY.sha256`, and record an
      amendment that contains the new hash only - never the new seed.
      Done 2026-12-14: rebuilt twice before distribution while the builder
      gained ledger enforcement; final commitment `12FDB5E8...421D60F`. The
      new seed is printed nowhere.
- [x] **0.3 Re-verify the rebuilt packs.** Dry-run `decode.py` on synthetic
      full-file and answer-only replies; confirm the key hash commitment changed
      and the old packs are gone from `send/`.
      Done 2026-12-14: synthetic all-B replies decoded 15/15 against the new
      hash; `send/` refreshed from the rebuilt packs.
- [x] **0.4 Not triggered.** 0.1 established the packs were not shown, so no
      disclosure or rerun was needed. Original item: if shown, add a disclosure
      amendment and treat round 2 as compromised.
- [x] **0.5 Legacy default seeds.** Make `--seed` required in
      `.github/eval/pilot/make_blind.py` (default `20261211`) and
      `.github/eval/ranking/make_pairs_pack.py` (default `13`), mirroring
      `make_ab_packs.py`. A documented default seed is a public answer key.
- **Done when:** the seed that built the distributed packs appears in no tracked
  file, no commit message, and no log excerpt; only its key hash is committed.

### Phase 1 - Scorer validation (the evidence boundary)

Files: `.github/eval/ranking/score_rankings.py`,
`.github/eval/human/rhyme-gold/score_rhyme_gold.py` and `check_rhyme_set.py`.

- [x] **1.1 Schema-validate at load.** Dict root; `pack`/`tester` strings;
      `order: list[str]`; `topics`/`ratings`/`cuts` dicts of dicts; `pairs` list
      of dicts. Today a top-level list, `"ratings":{"a":5}`, or `"cuts":"abc"`
      raises an uncaught traceback; `main` catches only `OSError/ValueError`.
- [x] **1.2 Cross-check pack and key.** Require `results pack == pack["id"] ==
      key["pack"]` and `set(order) == pack item ids`. Today fabricated items
      score cleanly and a wrong key silently inverts the arms.
- [x] **1.3 Pair-vote integrity.** Per tester: unique pair ids, choice in
      `{a,b,tie}`. Today duplicate pairs double-count and invalid choices
      vanish from the total without a warning. Validate key pair arms are
      exactly `{left,right}`; a tied majority must report `tie`, not whichever
      file came first.
- [x] **1.4 Numeric ranges.** Ratings/topics: finite numbers in the form's
      range (1-5). Today `true` counts as 1, `999` passes, `NaN` poisons a
      mean, and cut `index: true` is accepted as line 2. Emit per-metric counts
      or stop reporting one global `n`.
- [x] **1.5 Rhyme-gold loaders.** Open CSVs as `utf-8-sig` (an Excel BOM today
      returns `{}` labels); reject duplicate ids, id-less rows, and unknown
      `confidence`/`line_end_ok` values; only the *default* adjudication path
      may be absent - an explicit missing `--adjudication` path must error.
- [x] **1.6 Output injection.** One shared `write_csv` (the two copies are
      byte-identical today): prefix cells starting with `= + - @` tab/CR/LF
      with `'`. Strip newlines/control chars from tester and pack names in
      `summary.md` headers. Research basis below.
- [x] **1.7 Loader-level tests.** The current self-tests build dicts in memory
      and never touch `load_results` or the CSV loaders. Add tests for every
      trigger in 1.1-1.6 and wire them into CI's eval self-test step.
- Done 2026-12-14: loader/cross-check/CSV tests pass in-cluster self-tests; real 2026-12-13 tester export still loads and scores.
- **Done when:** every trigger above produces `error: <file>: <reason>` with
  exit 1, and a clean fabricated-items/wrong-key case is refused.

### Phase 2 - Round-2 pipeline honesty

Files: `.github/eval/pilot/r2/extract.py`, `make_packs.py`, `r2lib.py`,
`decode.py`, `merge.py`; `.github/eval/pilot/merge_meta.py`, `run_pilot.py`.

- [x] **2.1 Extraction must not trim-to-count.** `trim_preamble` deletes a
      genuine first lyric line ending in `:` while keeping trailing prose, and
      still marks the row `ok`. Wrong counts flag for a deletions-only override;
      pick the first qualifying fence, not the longest. Record every inline
      transformation (number stripping, stress normalisation) in the ledger;
      flag standalone stressed-caps tokens (`VERGESSEN`) and annotation-like
      lines for override instead of silently keeping the latter.
- [x] **2.2 Override validation.** Reject overrides with blank lines, fence or
      heading lines, or the `## Deine Antwort` header - today all three pass
      extraction and break packs or decode later.
- [x] **2.3 Enforce the ledger in `make_packs.py`.** Require `--ledger`; refuse
      unless `signed_off` and every clean file's SHA-256 matches; verify the
      briefs file content against the committed copy. Today neither is checked.
- [x] **2.4 Answer classification by content, not header count.** An
      answer-only reply *with* the heading must be answer-only; a full file with
      a duplicate heading must hard-error even under `--allow-answer-only`.
      Record duplicate `conf:` lines as problems, downgrade conf-format issues
      to warnings, accept reason continuation lines, and copy reasons into the
      decode result rows.
- [x] **2.5 Decode robustness.** Validate the key schema up front (a raw
      `build_key` output without `"packs"` today raises `KeyError`); require
      the submissions path to be a directory; surface unknown declared
      listeners (e.g. `T99`, lowercase `t05`) instead of silently ignoring or
      reporting a bare "missing".
- [x] **2.6 Provenance merges fail closed.** `merge.py`: `skill_loaded` must
      match the arm, model must be consistent, case/arm/run must match the
      folder tag, missing `.prompt.txt`/`.jsonl` is a problem (exit 1).
      `merge_meta.py`: refuse to overwrite an existing `run-meta.json` with an
      empty merge; duplicate differing tags are an error. `run_pilot.py`:
      validate `--only` tags and `--attempts >= 1`, return 1 when any row
      failed, guard `parse_events` against non-dict `part`/non-string `text`,
      catch `OSError` per attempt.
- [x] **2.7 Fix the prereg answer-block example** (`W01...` codes that the
      parser rejects) to `B01...B05` by amendment - documentation correction,
      design unchanged.
- [x] **2.8 Tests for `run_pilot.py`, `r2/make_packs.py`, `r2/merge.py`.** None
      exist and none run in CI. Cover `parse_events`, tag validation, merge
      provenance checks, and the classification triggers in 2.4.
- **Done when:** each trigger in 2.1-2.6 fails loudly with a named file/reason,
  and the r2 self-tests in CI cover them.
  Done 2026-12-14: all triggers covered by self-tests (extract, decode
  classification both directions, ledger tamper/unsigned refusal, merge
  provenance, typo-root overwrite refusal, unknown-tag exit 2). Clean sample
  hashes are unchanged by the extraction rewrite (verified against the
  previous ledger); the ledger was rebuilt and re-signed.

### Phase 3 - Core validator correctness

Files: `scripts/check_song.py`, `scripts/check_jobs.py`,
`scripts/pronunciation_sheet.py`, `scripts/doctor.py`,
`scripts/check_update.py`, `scripts/validate_skill.py`,
`tools/audio/take_check.py`.

- [x] **3.1 Duplicate/wrapped fields are errors.** A second `TITLE:`/`STYLE:`/
      `EXCLUDE:` line silently overwrites the first and steals lyric lines;
      a wrapped STYLE loses its second line into the lyrics (`check_song.py`
      `parse`). Error on duplicates with line numbers; define multi-line STYLE
      or reject it explicitly.
- [x] **3.2 Number tokens.** `einhundert`/`zweihundert` produce no token (the
      `--facts` check never sees them); `1.000` becomes `1` and `000`. Add
      hundred-compounds and thousand-separator normalisation.
- [x] **3.3 Package escape is an error.** `check_jobs.py` warns but still reads
      a `source` that leaves the package folder (including via symlink) and
      exits 0 non-strict. Error and return before reading.
- [x] **3.4 One exit-code contract.** `pronunciation_sheet.py` exits 0 on a
      missing file; `doctor.py`/`check_update.py` traceback when `SKILL.md` is
      missing (check_update promises exit 2); `take_check.py` tracebacks on
      corrupt audio and reports success when its self-test dependency is
      missing. Missing/unreadable input = one-line stderr error, exit 1;
      usage = exit 2.
- [x] **3.5 Size cap in `read_text`.** Reject files over a stated cap (lyrics
      and jobs are far below 5 MiB) with the existing save-as-UTF-8 style error,
      instead of loading unbounded bytes into every checker. Cap or skip
      symlinks in `rhyme_lab --index` recursion.
- [x] **3.6 `validate_skill` honesty.** The version search falls back to the
      whole file when frontmatter is unclosed, masking a missing
      `metadata.version`; referenced-file checks cover only `SKILL.md`, not
      `references/*.md`. Search frontmatter only, check references' file links
      too, and add the missing `--self-test` with broken-fixture cases (wrong
      folder name, missing version, genre-count mismatch, XML in description).
- [x] **3.7 `doctor.py` completeness.** Its `CORE` list omits files its own
      `commands` list tells the user to run (`package_beta.py`). Either the
      list or the commands are wrong; make them agree.
- **Done when:** each trigger above is a named error with the documented exit
  code, and `validate_skill.py --self-test` runs in CI like every other script.
  Done 2026-12-14 in 5.23.1: duplicate/inside/continued fields, hundred and
  thousand-separator tokens, package escape, exit codes (pronunciation missing
  file exits 1; corrupt audio is a one-line error), 5 MiB read cap, symlink-free
  index walk, and the new validator self-test (frontmatter-only version,
  XML description, project-mode reference links, genre-count mismatch) pass.
  Note: reference-link checking is project-mode only, because shipped
  references legitimately name repo-only examples (package self-test caught
  this).

### Phase 4 - Pack and form builders

Files: `.github/eval/ranking/make_pack.py`, `make_pairs_pack.py`,
`.github/eval/pilot/make_ab_packs.py`, `make_blind.py`, `scripts/ranking_form.py`.

- [x] **4.1 `make_pack.validate` rejects corrupting packs.** Duplicate pair
      ids, ids containing `:` (the form splits cut attributes on `:`), missing
      pack `id`, non-string lines, and `pairs: null` (today a crash) must be
      validation errors. `len(pack["items"])` after writing files also crashes
      pairs-only packs - move the summary inside the try.
- [x] **4.2 Fence binding.** Bound the example-fence search at the next heading;
      today a missing fence silently puts the next example's lyric under the
      wrong label and validation passes.
- [x] **4.3 Payload escaping.** Replace only `</` today; a lyric containing
      `<!--<script>` puts the JSON block into the script-data double-escaped
      state and kills the form. Escape `<` as `\u003c` in the payload.
- [x] **4.4 Keys never ship with forms.** `make_pairs_pack.py` writes `key.json`
      into the distributable folder (same pattern in `make_ab_packs.py` and
      `make_blind.py` defaults). Require an explicit `--key-out` outside it.
- [x] **4.5 `make_ab_packs` fence breakout.** A clean lyric containing a fence
      line injects fake Set headings into every sheet. Reject fence/heading
      lines in clean texts; dedupe the tripled missing-tag error.
- [x] **4.6 `make_blind` honesty.** The narration filter misses
      “I'll load the Taktwerk skill first” and skill-naming headings; a
      narration-only sample yields an empty labelled pack; rerunning into a
      stale `--out` leaves old packs beside a fresh key. Widen the filter
      (recorded as deletions), skip+flag empty-after-strip samples, refuse a
      non-empty output folder.
- [x] **4.7 `ranking_form.py` truth.** Docstring claims the beta zip ships a
      ready form; the packager asserts it ships neither the form nor this
      script. `locate()` tries the builder before the existing `dist/` form, so
      the `dist` branch is unreachable and `--out` is ignored when a prebuilt
      form exists; each build leaks a temp directory. Fix precedence, honour
      `--out`, correct the docstring/error advice to the git-checkout reality.
- **Done when:** each builder either refuses a corrupting input by name or
  produces a form that renders and scores correctly in a smoke test.

### Phase 5 - Supply chain and reproducibility

Files: `scripts/setup_tools.py`, `tools/audio/requirements*.txt`,
`.github/workflows/validate.yml`, `.pre-commit-config.yaml`,
`.github/dependabot.yml`.

- [x] **5.1 One pinned dependency set.** `setup_tools.PACKAGES`, the two
      requirements files, and CI's inline `pip install` are three copies of
      open `>=` ranges. Replace with one lockfile with hashes
      (`pip install --require-hashes`) used by setup and CI; add a `pip`
      ecosystem entry to Dependabot (currently GitHub Actions only).
      Research basis below.
- [x] **5.2 Confirm before downloading.** The eSpeak portable block runs before
      the `--yes`/prompt gate: a refused install has already downloaded and
      extracted an MSI. Move the gate first; replace `urlretrieve` (no timeout,
      no cap) with a timed, size-capped streaming download, hash-checked before
      `msiexec` as today.
- [x] **5.3 Explicit flags win.** `--all --g2p phonemizer` silently installs
      gruut instead. Either honour the explicit `--g2p` or refuse the
      combination with a message.
- [x] **5.4 Pin actions and hooks by SHA.** `actions/checkout@v7`,
      `actions/setup-python@v7`, and the pre-commit `rev:` tags are mutable.
      Pin full commit SHAs with the version as a comment; add
      `persist-credentials: false` to checkout. Dependabot already covers
      actions (majors deliberately manual).
- [x] **5.5 Secret scan in CI.** gitleaks runs only via local pre-commit; a
      secret pushed through the web UI bypasses it. Add a SHA-pinned gitleaks
      job. Full-history scan is currently clean (verified 2026-12-14).
- [x] **5.6 Keep the verified pins.** The `av>=18,<19` cap is correct today
      (faster-whisper 1.2.1 passes `metadata_errors`, removed in PyAV 19;
      recheck when faster-whisper 1.2.2+ ships). The eSpeak MSI SHA-256 pin is
      correct; keep both, with their reasons in comments.
- **Done when:** a fresh `--all` install and CI resolve to identical, hash-
  verified versions, and no download happens before consent.
  Done 2026-12-14: per-group hashed locks in `tools/locks/` (uv universal,
  Python 3.12) generated from exact direct pins; a real `--all --yes` install
  and a fresh-venv `--dry-run --require-hashes` both pass; actions/hooks
  pinned by SHA (checkout v7.0.1 `3d3c42e`, setup-python v7.1.0 `6d4fd22`,
  gitleaks-action v2.3.9 `ff98106`); gitleaks job added; Dependabot covers
  pip. The beta zip ships the locks and direct pins.

### Phase 6 - Rhyme tool alignment with the skill's own rule

Files: `scripts/rhyme_lab.py`, `SKILL.md` rap minimum, branches
`fix/rhyme-gold-and-echo` and `feat/rhyme-g2p`. Depends on Track B6 for final
scoring; the tool/report fix itself does not.

- [x] **6.1 Use or delete `compare()`.** It is called only by the self-test;
      `report()` groups by vowel+length alone, so `Haus/Laub` and
      `Licht/Stift` print as one group. Group by compare verdict and show it.
- [x] **6.2 Primary-stress anchor for claimed spans.** IPA mode anchors at the
      last stress mark (primary *or* secondary) and groups them together,
      while `SKILL.md`'s rap minimum requires primary-stress anchoring and
      naming secondary matches as weaker. Separate the groups and label the
      anchor level in text and JSON output. This is Track B4's tool half.
- [x] **6.3 Backend honesty.** Epitran output has no stress marks; the fallback
      to the last vowel is labelled `unknown` - keep that, and list epitran in
      the backend lists in `SKILL.md`/`README.md`/`BETA.md` (currently omitted
      although supported).
- [x] **6.4 Branch decision.** `fix/rhyme-gold-and-echo` is contained in
      `feat/rhyme-g2p`; land the echo/primary-stress work through one branch on
      the strength of the B6 labels, delete the other. Do not carry three
      versions of `rhyme_lab` semantics.
      Done 2026-12-14: echo detection landed here from the fix branch;
      `feat/rhyme-g2p` remains the vehicle for the gold scorer pending B6
      labels; the fix pointer is redundant (Phase 8 deletes it).
- **Done when:** tool output, skill text, and the `fix` branch agree on what a
  claimed multi is, and B4 can measure the over-claim rate against labels.
  Done 2026-12-14 (tool/skill half): groups split by stress level, report and
  JSON carry compare() relations and echo hints; epitran listed as the
  no-stress backend. Scoring against labels still waits for Track B6.

### Phase 7 - Docs truth and single-sourcing

- [x] **7.1 One verify block.** The command list exists in five drifted copies
      (`AGENTS.md`, `RELEASE.md`, `HANDOVER.md` twice, `CONTRIBUTING.md`); each
      omits a different required self-test. Keep `RELEASE.md` canonical, link
      from the others, delete ~80 duplicated lines. CI yaml stays the machine
      copy.
- [x] **7.2 Fix the clean-install step.** `RELEASE.md` says to run the example
      lyrics from inside the extracted zip; since 5.23.0 the zip ships no
      examples. Run them from the repo checkout.
- [x] **7.3 Mark `RELEASE-READINESS.md` historical** (5.11.9, superseded by the
      v5.23.0 tag) with a banner, or re-run its gate. This is Track D2 -
      do the banner now, the gate only at the next release decision (D4).
- [x] **7.4 One home for evidence status.** The same claims (no native review,
      no blind win, beta label) are retold in six files, and the Noir render
      numbers appear five times. Keep the full narrative in `QUALITY-TODO.md`;
      reduce the rest to one-line pointers. Close the overtaken checkboxes in
      `QUALITY-TODO.md` (5.11.9 section) instead of duplicating them in Track D.
- [x] **7.5 Inventory drift.** Five tree inventories disagree with each other
      and with the packager (12 repo scripts vs 9 shipped). Keep inventories in
      `README.md` and `BETA-README.md` only; fix the stale claims that
      annotated passages live in `examples/` and that only two G2P backends
      exist.
- **Done when:** a maintainer following any one file reaches the same required
  checks and the same current status.
  Done 2026-12-14: canonical verify list lives only in `RELEASE.md` §3
  (AGENTS/CONTRIBUTING/HANDOVER link to it; both HANDOVER copies removed);
  clean-install step no longer expects examples inside the zip;
  `RELEASE-READINESS.md` bannered historical; HANDOVER Noir numbers
  single-sourced to its Suno-evidence section; QUALITY-TODO 5.11.9
  checkboxes closed/pointed at D4; stale fixture-path and backend claims
  corrected.

### Phase 8 - Lean, install trust, and branch cleanup

- [x] **8.1 Unship historical audits.** `.github/eval/fixtures/rap-examples-audit.md` and
      `rap-fixture-audit.md` are labelled historical/superseded yet ship in the
      beta zip via the `references/*.md` glob. Move them beside the fixtures in
      `.github/eval/fixtures/` and exclude from the package; keep the passages
      repo-only as already decided in 5.21.0.
- [x] **8.2 Deduplicate the shipped references.** Rhyme is treated in five
      places, anti-slop in four; three bullets are verbatim between
      `genres.md` and `suno.md`. One home per rule, pointers elsewhere.
      Add Contents sections to shipped references over 100 lines that lack one
      (`audit-checklist.md` if it stays shipped).
- [x] **8.3 Bring `SKILL.md` inside its token budget by measurement, not
      lines.** Body is 416 lines but ~5,711 cl100k tokens (Agent Skills
      guidance: under 500 lines *and* under ~5,000 tokens for instructions).
      Trim the Scripts section to pointers (each script's `--help` is the
      reference) and add a token estimate to `validate_skill.py`.
- [x] **8.4 Install only through the allowlist.** `SKILL.md`'s sharing section
      says “copy the folder”; the repo folder contains `tools/.venv`
      (~16,700 files), `tools/espeak/`, `out/`, `dist/`, and `.git`. Point
      manual installs at the beta zip. Re-verify the portable DLL hash when
      present instead of trusting mere existence, and make `doctor.py` probe
      the venv without executing its interpreter.
- [x] **8.5 Delete redundant branches.** `eval/blind-test-prereg` and
      `eval/blind-test-generation` are ancestors of `eval/blind-test-round2`;
      `fix/rhyme-gold-and-echo` is an ancestor of `feat/rhyme-g2p` (decide 6.4
      first); `eval/rap-loading-test` duplicates an earlier patch. Local and
      remote pointers go; no code is lost (verified by ancestry).
- [x] **8.6 Stop tracking regenerable artifacts.** `eval/ranking/rank.html`
      (generated; the `dist/` copy already diverges), 8 of 12 committed pilot
      prompt files (4 unique contents), and decide the withdrawn
      `COMPILED-SHEET.md`: the report already carries the error narrative, so
      the raw replies can stand alone. `examples/jobs-example.json` stays until
      a generator exists - CI runs `--strict` on it.
- **Done when:** the package contains only what the skill loads, the repo tree
  matches the packager's allowlist story, and every remaining branch carries
  unique, intended work.
  Done 2026-12-14: audits moved to `.github/eval/fixtures/` (unshipped);
  `suno.md`/`genres.md` style rules single-sourced; Contents added to
  `audit-checklist.md`; `SKILL.md` trimmed to 354 lines / ~4,980 cl100k
  tokens with the 5,000 bound enforced by `validate_skill.py`; sharing
  section points at the beta zip; portable DLL hash-pinned
  (`ESPEAK_DLL_SHA256`); `doctor.py` probes the venv from the filesystem
  only; four redundant branches deleted local+remote (ancestry and identical
  patch-id verified). `rank.html` stays tracked: it is the hand-written
  template (`__PACK_JSON__` placeholder), not generated output - the
  generated copy is the ignored `dist/` file. Pilot prompt duplicates and
  the withdrawn `COMPILED-SHEET.md` stay deliberately: per-tag evidence
  completeness and the round-1 audit trail outweigh ~4 KB.

### Research basis (checked 2026-12-14)

- **CSV/formula injection:** OWASP Web Security Testing Guide, CSV Injection -
  cells starting with `=`, `+`, `-`, `@`, tab, CR, or LF may be read as
  formulas; prefixing with `'` is the standard mitigation.
  https://wstg.owasp.org/latest/11-Injection/20-CSV_Injection/
- **Action/hook pinning:** GitHub's security best practices for action authors
  and current hardening guidance recommend pinning actions to full commit SHAs;
  Dependabot can maintain the comments. `actions/checkout@v7` and
  `actions/setup-python@v7` are real current majors (July 2026), so the risk is
  mutability, not non-existence.
  https://github.blog/security/application-security/security-best-practices-for-authors-of-github-actions/
- **pip hash pinning:** `pip install --require-hashes` with a fully pinned,
  hashed lockfile refuses unpinned or tampered distributions - the standard
  reproducible-install pattern for Python supply-chain hardening.
  https://astral.sh/blog/securing-from-supply-chain-attacks
- **Skill length/structure:** Agent Skills specification - `SKILL.md` body
  under 500 lines, instructions under ~5,000 tokens recommended, references one
  level deep; Anthropic best practices add Contents sections for reference
  files over 100 lines.
  https://agentskills.io/specification ;
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- **faster-whisper/PyAV:** SYSTRAN/faster-whisper issue #1738 and the PyAV 19
  changelog - `av.open(..., metadata_errors=...)` was removed in PyAV 19 while
  faster-whisper 1.2.1 still passes it. The existing `av>=18,<19` pin is
  correct today. https://github.com/SYSTRAN/faster-whisper/issues/1738
- **Verified correct, no action:** Suno v6 field limits (style/exclude 1,000,
  lyrics 5,000 chars) match `check_song.py`'s `V6` table
  (https://docs.sunoapi.org/suno-api/generate-music); librosa `beat_track`
  with `units="time"` is the current API (https://librosa.org/doc/latest/api/generated/librosa.beat.beat_track.html).

## Track A - Render check tool

- [x] Extend `tools/audio/take_check.py` instead of adding a second script. It
      already reports duration, tempo, beat grid, lyric/bar arithmetic and an
      optional transcript. Missing: vocal separation, word-level alignment,
      vocal-active share, plain verdict.
      Done 2026-12-15: all missing pieces landed (alignment, Demucs separation
      hook and end-to-end run, vocal-active share, verdict line in text/JSON).
      Progress 2026-12-14: word-level alignment (`--align`) and Demucs
      separation hook (`--separate`, hashed lock in `tools/locks/demucs.lock`)
      implemented and smoke-tested on the Noir pair (83% tokens heard, base
      model, full mix). Vocal-active share and a demucs end-to-end run are
      still open.
      Update 2026-12-14: Demucs end-to-end exercised via its own venv
      (`tools/.venv-separate`, torch 2.2.2 + NumPy 1.26; the shared venv's
      NumPy 2.x is ABI-incompatible with torch 2.2.2). On Noir take 1 with
      the base model, separated alignment scored 75% confident tokens
      (467/622, 38 uncertain) versus 83% ungated on the full mix - separation
      artifacts hurt the smaller ASR model here, so separation is an option
      to try per take, not a default improvement. Vocal-active share added
      (0.5 s RMS windows over the separated stem, -40 dB relative threshold;
      Noir take 1 stem: 87.6%).
      Update 2026-12-14 (large model, separated): `take_check.py --separate
      --align --model large-v3-turbo --bpm 86` on both Noir takes: take 1
      585/622 lyric tokens confidently heard (94.0%, 3 uncertain, 39 extra
      heard words; vocal-active share 88%), take 2 579/622 (93.1%, 4
      uncertain, 46 extra; vocal-active share 86%). Against the recorded
      reference pipeline (94.4% / 95.5% Whisper word match, see HANDOVER.md)
      that is -0.4 and -2.4 percentage points - inside the +/-3 point
      tolerance stated here, with the counting differences named: this tool
      counts low-confidence tokens as uncertain, not matched.
- [x] Decide the interface on top of the existing script, e.g.
      `take_check.py take.mp3 --lyric song.txt --separate --align [--json]`.
      One file, one report, no config. Done 2026-12-14 as written there.
- [x] Port the validated pipeline: Demucs `htdemucs --two-stems=vocals` →
      faster-whisper `large-v3-turbo` (German, beam 5, VAD) → word-level
      alignment against the lyric → per-line match and missing/extra words.
      Done 2026-12-15: alignment + reporting landed and Demucs end-to-end was
      exercised 2026-12-14 on both Noir takes at the large model (see the
      progress note above).
- [x] Report duration, estimated tempo and beats, vocal-active share, mean
      word match, per-line misses, and a verdict line that names the limit.
      Done 2026-12-15: text and JSON reports now carry a `verdict` line that
      points at lines below full match or states the measurement-only limit;
      vocal-active share and per-line misses are in. Never a quality verdict.
- [x] Fix the default `--model tiny` (`take_check.py`). `tiny` hallucinated in a
      loop on sung German over a beat; the default is now `base`, transcription
      uses beam 5 plus VAD, and docstring and README say why (2026-12-14).
- [x] Decide whether take comparison (`--compare other.mp3`) is in scope or a
      second call. Default: out, keep the first version single-file.
      Decided 2026-12-14: out of scope for v1. Compare two takes by running
      the tool twice and diffing the JSON reports.
- [x] Add `tools/audio/README.md` notes for install, model download and the
      honest limit: ASR output is a heuristic, not a verdict on pronunciation,
      mix or pocket. Done 2026-12-14 with the alignment/separation flags.
- [x] Add a model-free `--self-test` path for alignment and report shape, and
      state that ASR is skipped. Done 2026-12-14: `--self-test-align` runs the
      alignment/report asserts without librosa or any model download.
- [x] Reproduce the recorded numbers on the `Zwei Mieter — Noir` pair within a
      stated tolerance, and record the run. Done 2026-12-14 with a stated
      tolerance of +/-3 percentage points on confident word match: take 1
      94.0% and take 2 93.1% against the recorded 94.4% / 95.5% (see the
      progress note above for uncertain/extra counts).

Constraints: optional tool under `tools/`, never required by the core, no
network beyond the first model download, no CI job. Missing packages fail with
the install line, not a traceback.

Open question: the Descript cross-check cannot be automated; one ASR pass is
what the tool reports, and it says so.

## Track B - Evidence: native review and evaluation

- [~] **B1 Native reviewer.** Name one native German rapper or listener, with
      date, and record what they reviewed: which passages, read aloud or rapped,
      findings. Send `.github/eval/NATIVE-REVIEW.md` and agree terms (paid,
      credit, barter) before sending text. Record findings as one person's
      judgement, not as validation of the skill. This closes the gate in
      `QUALITY-TODO.md` and the fixture release condition.
      Progress 2026-12-15: reviewer 1 (native German speaker, owner;
      Standarddeutsch, North/Middle German colouring) completed all eight
      items, read aloud/rapped at stated BPM. Independent except `Kaliber`
      (prior page-only edit). Findings recorded in `RESULTS.md`; hosted
      handout `docs/native-review.html` generated and CI-checked. Minimum
      three independent reviewers per item not reached: the other seven items
      need two more, `Kaliber` needs three independent non-owner reviewers;
      recruiting three independent native speakers covers all eight.
      Progress 2026-12-21: a native German contact was invited through a
      private channel as independent reviewer R2 (issue #161, step 2b); 0/8
      returned.
      Progress 2026-12-22: reviewer code T66 (Hörer, Standarddeutsch; review
      dated 2026-12-20) returned all eight items via the hosted page; silent
      read only (`still gelesen`), self-declared independent (`Unabhängig: ja`,
      note verbatim `NEIN NIE!`). Findings in `RESULTS.md`. Six items now have
      R1 + T66 (one more independent reviewer each); T66 confirmed (2026-12-22)
      that `Zeugenzeile` and `Kaliber` were reviewed on the pre-2026-12-15
      text, so the revised lines are not rechecked (re-review on the current
      page requested). Later 2026-12-22: T66 returned current-text
      supplements for both items (three detailed questions each, no re-entered
      quick verdicts). `Kaliber`: ending is a prepared image, not a surprise
      prop; spoken hook lands and the changed last line pays in; current-text
      reviewer 1/3 non-owner (partial), two more non-owner reviewers needed;
      the old `ein Empfang`/`Schuh` concern is no longer raised. `Zeugenzeile`:
      2/3 independent on current text (R1 + T66), one more independent needed;
      revised final line (`... um`) listed as `stumm / um` echo with no
      concern; unrhymed middle loses 90-BPM drive. `Laufzettel` L1 still reads
      written to T66. No passage native-reviewed yet.
- [ ] **B2 Fixture repairs after B1.** `.github/eval/fixtures/rap-fixture-audit.md` lists
      `Kaliber`'s `trotzdem` hook, the `kein Wort in seinem Leben` filler, the
      unrhymed sister-call stretch, and `Laufzettel`'s missing end rhyme. Each
      rewrite waits for a native reader of the changed lines. Reviewer-1
      findings (2026-12-15) add `Kaliber` `Das Revier hat Linoleum, ein Empfang,
      eine Uhr` and `ich bind nicht mal die Schuh`, `Zeugenzeile` `Ich geh raus
      und dreh mich nicht` (missing `um`), and the `Laufzettel` opening/line-8
      notes; recheck changed lines with the same reviewer(s). Also corrected
      2026-12-15 after B4 fact-check: `Posten / Kosten` is a valid rhyme on
      `[ɔstn̩]` (both short open /ɔ/), so the §1 note, table and W14 task were
      wrong and are fixed; reviewer-1 confirmation retracted pending recheck.
      Progress 2026-12-15: those flagged lines were revised in the fixtures
      (`Laufzettel` 1/8, `Spätschicht` 8, `Kaliber` 21/30, `Zeugenzeile` 21)
      and recorded in `RESULTS.md`; native recheck pending.
- [~] **B3 Evaluation ledger.** Run 2026-12-18: all 36 slots for W03-W14
      captured (21 generations, 15 reviews) in
      `.github/eval/suite/samples/2026-12-18/` with prompts, metadata and
      outputs; with the 2026-12-11 W01/W02 pilot all 42 ledger slots are
      accounted for and `.github/eval/RESULTS.md` carries per-sample editorial
      notes. Original run limits: `W06-1`, `W13-1`, `W13-2` and `W14-3` ran
      unassisted (`skill_loaded: false`); the W11 v1 prompt omitted its draft so
      all three W11 slots are blocked; `W14-2` read repo-only eval files through
      the maintainer junction (contaminated); W08 said "four lines" while
      quoting two lines and W14 called bare lines "annotated". Follow-up done
      2026-12-18: prompt v2 commit `1a58b6b` fixed W08/W11/W14; a 12-slot rerun
      (`W06-1`, `W08-1..3`, `W11-1..3`, `W13-1..2`, `W14-1..3`) from packaged
      zip `taktwerk-beta.zip` (SHA-256 `E63C12EB...BD41`, isolated config,
      `--standalone`) is in `.github/eval/suite/samples/2026-12-18-rerun/`
      (merged PR #148); all 12 exited 0 on attempt 1, 8 loaded the skill, 4
      ran unassisted (`W08-2`, `W13-2`, `W14-1`, `W14-2`). W11 now has three
      skill-loaded reviews and W06-1/W13-1 loaded; W13 and W14 still have only
      two clean skill-loaded samples each across versions. Follow-up 2026-12-19
      on merged startup-warning content `09a57f8` (content `d0d6726`, packaged
      zip SHA-256 `6DCED82A...96A63`): `W13-2` loaded the skill and read
      `rap.md` (`.github/eval/suite/samples/2026-12-19/`), giving W13 three
      clean skill-loaded samples across versions; `W14-2` ran unassisted again
      and is preserved as non-method evidence (W14 remains at two clean
      skill-loaded samples). Manual B14 and DEEP second-reader checks are
      recorded in `.github/eval/behaviour-2026-12-19/`. B14 passed routing/no
      mode line/no package (added a four-bar heading and unrequested repeat
      note; noted excess) and the DEEP second-reader check passed (full
      `subagent` call, answer reported `REVISE`/`HARD ERRORS: NONE`, no pending
      reader). No native German
      review or performance test; no pass rate claimed. Next: independent
      native listeners; do not rerun successful unassisted slots.
- [x] **B4 Rhyme-claim experiment.** Rewrite the rule as specified in
      `QUALITY-TODO.md` (primary-stress anchor for claimed spans, echo instead
      of multi for stem/suffix-only pairs), add stress level to `rhyme_lab.py`
      output, re-run W02 with the same harness, cross-check **both** arms with
      the same script, compare over-claim rate. Do not claim improvement on this
      sample alone.
      Done 2026-12-15: pre-registered and run (W02, 3 samples per arm,
      `opencode-go/deepseek-v4.1-flash`, timeout amendment recorded before any
      usable sample). Arm A 0 over-claims/17 claims vs arm B 2/14 (2/3 samples);
      pre-registered band **signal** (exploratory n=3; not a quality claim).
      Outputs in `.github/eval/pilot/samples/2026-12-15-b4/`; side finding
      `Posten/Kosten` corrected separately.
- [x] **B5 W02 loading gap.** Ten rap slots across two models, every
      `run-meta.json` lists `references/rap.md` under `reads`. Two of ten probes
      passed on 2026-12-13; that is not the gate.
      Done 2026-12-14: 20/20 (10 per model, DeepSeek Go flash + Muse Ember),
      all first attempts. Record: `.github/eval/LOADING-GATE-2026-12-14.md`.
- [ ] **B6 Human validation sessions.** Kit is ready in `.github/eval/human/`;
      nothing run. Three sessions, ~2 h total: ranking (4-6 people), rhyme
      labels (2 + adjudicator), blind A/B (3). Needs tester codes, consent and
      payment agreed, then results scored into `RESULTS.md`.
- [x] **B7 Ranking data consistency - resolved 2026-12-14 by marking the run
      unusable.** The scored summary (`out/ranking-live/summary.md`, pack
      `examples-2026-12-13`, single tester `t01`) ranks `nicht-rangehen` #1
      while rating it 1/1/1/1 (mean 1.0, the lowest), with `rho=+0.62`; the
      scorer's own data checks flag both facts. Whether the order or the
      ratings were entered inverted cannot be settled from the file, and
      reversing either half retroactively would fabricate data. The run is
      therefore not evidence for any ranking claim and is not cited as one;
      a usable ranking needs a fresh session (B6).
- [ ] **B8 Persona labels and voice assignment.** `Zwei Mieter - Noir` take 2
      renders as a two-voice duet while the lyric uses `[Verse 1: Animus, hard]`
      style headers. One case, cause unverified: the Style prompt may have asked
      for it. Test the same lyric with plain `[Verse]` headers before writing any
      guidance about persona names assigning voices.

## Track C - Commercial (deferred 2026-12-21)

> **Deferred by owner decision 2026-12-21:** do not work on or track the
> commercial steps below until the owner brings the business topic up again.
> Nothing here is an active task or a next step; items stay as background
> record only.

- [~] DPMA and EUIPO search for `taktwerk` in classes 9, 16, 41, 42, plus the
      matching domain check. Blocks domain and brand spend.
      Research recorded 2026-12-18, no spend and no legal conclusion. Facts
      only, from a third-party tmdb.eu full-text search and web/DNS checks
      (owner/classes are anonymized on tmdb.eu without login; DPMAregister
      and EUIPO eSearch are JS-only and were not read directly), so confirm
      on the registers before any decision:
      - DPMA word mark `Taktwerk` no. 3020262670970, filed 2026-11-24, status
        "Application received", classes 9 and 42.
      - DPMA word mark `Taktwerk` no. 3020252503753, filed 2025-10-24,
        registered 2025-12-04, expires 2035-10-24, classes 16, 35 and 41
        (goods include print/stationery/teaching materials, business
        administration and education/entertainment).
      - DPMA word/figurative mark `TW TAKTWERK` no. 3020252520968, filed
        2025-11-02, registered 2026-03-31, expires 2035-11-02, classes 25, 35
        and 41.
      - Older DPMA word mark no. 3020140162334 (classes 35, 39, 41) expired
        2024-03-31, status Cancelled.
      - tmdb.eu returned only these four DPMA hits (no EUIPO, IGE or WIPO
        hits); full-text mode only, similar/trigram matches not checked.
      - Existing businesses use the name or close spellings: taktwerk GmbH
        Basel (`taktwerk.ch`; `taktwerk.com` redirects there), TaktWerk UG
        (`taktwerk.online`, mobility), Taktwerk Communications, Taktwerk
        Automation, and `takt-werk.de` (dance studio, Hildesheim).
      - Domains resolving on 2026-12-18: `taktwerk.de` (Mittwald placeholder),
        `.com` (redirects to `taktwerk.ch`), `.net` (redirects to an unrelated
        site), `.org`, `.app`, `.dev`, `.info`, `.shop`; no DNS for `.io`,
        `.me`, `.eu`, `.studio`. RDAP: `.com` first registered 2012-11-28,
        `.net` 2026-04-27, `.org` 2026-08-02, `.info` 2026-04-06.
      Owner decision still open: confirm on DPMA/EUIPO, then choose
      name/domain/brand direction; no registration or spend made.
- [ ] KYC and USt-IdNr.: deliberately unsent. Decide only when a paid listing is
      real.

## Track D - Release and docs debt

- [x] **D1 No tags, no releases - done 2026-12-14.** `v5.23.0` is an annotated
      tag on `8ea7c12`; the GitHub Release is marked pre-release and carries
      `taktwerk-beta-5.23.0.zip` (194,552 bytes, SHA-256
      `CFD298C255B8A1DAB61CF5AB1C2BFA5961EC7F2F68FA30E39DD766B273EB8AC9`).
      `RELEASE.md` option 2 (verified beta maintenance release, beta label
      intact) was chosen. `dist/` still holds one current zip plus 21 archived
      zips; the release asset is the public copy. The `npx skills add`
      re-install from `RELEASE.md` §8 was not run.
- [x] **D2 `RELEASE-READINESS.md` is stuck at 5.11.9** and its header says later
      versions must re-collect evidence. Resolved 2026-12-14: the file is
      bannered historical/superseded and points to `RELEASE.md` +
      `QUALITY-TODO.md` for later candidates (banner refreshed for the
      5.23.1 line); its 5.11.9 body stays as the period record.
- [x] **D3 `HANDOVER.md` was stale.** Refreshed 2026-12-14 for 5.23.0: release
      line, git state, `RESEARCH-TODO.md` pointer, the measured Noir pair in the
      open evidence and in the Suno section, and the resolved `tiny` default in
      the decisions.
- [x] **D5 Package scope contradiction.** 5.23.0 (PR #44) removed `examples/`,
      `ranking.html`, `ranking_form.py` and `check_rap_examples.py` from the
      package, put `tools/` Python under MIT, fixed the examples link and named
      the update GET in the privacy section. The fixtures stay in the repository.
      A rebuild from `8ea7c12` is byte-identical; zip SHA-256
      `CFD298C255B8A1DAB61CF5AB1C2BFA5961EC7F2F68FA30E39DD766B273EB8AC9`.
- [~] **D4 Beta status decision.** Decided 2026-12-14 for the maintenance
      path: `RELEASE.md` option 2 (verified beta maintenance release, beta
      label intact) was taken for both 5.23.0 and 5.23.1, each on a green CI
      run with a clean-install-tested zip. Still open: any broader public
      beta announcement or stable label - blocked on B1 (native review),
      B6/round-2 evidence and a listened render (RELEASE.md section 6);
      no label change on vibes.

## Blocked on you

- [ ] Send the round-2 listener pages (`out/blind-test-r2/send/T04.html`-
      `T06.html`, one per listener, private; generated from the `T0x.md` packs
      with `pilot/r2/make_listener_page.py --send-dir out/blind-test-r2/send`,
      never the key). Listener saves `T04.md`-style file (same pack, answer
      block only); the `.md` pack stays the fallback. Do not rebuild packs.
      Save returns verbatim; decode only after all three are in.
- [ ] Native-review details: who, when, which passages, read or rapped,
      findings. Without them B1 stays open.
- [ ] B6 testers: recruit ranking (4-6), rhyme labellers (2 + adjudicator)
      and blind A/B (3); agree consent/payment before sessions run.
- [ ] Release: `v5.23.2` tagged/published 2026-12-15, but the owner
      deprioritised the zip on 2026-12-15 — updates ship via `main`
      (`npx skills add` / git clone), which is how the friend installs.
      Metadata version still reads 5.23.2 on `main`; bump deliberately at
      the next tagged release. Broader labels remain blocked on B1, a
      completed round 2 and a listened render.

## Parked, not queued

- Commercial track (Track C): deferred by the owner 2026-12-21 until the owner
  brings the business topic up again — name/domain/trademark confirmation,
  commercial-spend go/no-go, KYC/USt-IdNr and paid-listing work. Do not propose
  as a next step.
- Language expansion (Spanish, French, Portuguese): each needs a native tester,
  prosody notes and its own slop list. No start before one exists.
- New genre cards: only if describable in six concrete production terms; each
  card is a maintenance liability. Research note 2026-12-19:
  `docs/genre-expansion-research.md` (options, evidence and recommendation;
  owner decision pending).

## Decision log

- 2026-12-14: full-repo audit at `388f9df`. The ordered hardening list above
  (Phases 0-8) preempts Tracks A-D until Phase 2 is done: evidence integrity
  first, then core correctness, supply chain, docs truth, lean cleanup. The
  round-2 seed rotation (Phase 0) blocks sending any pack.
- 2026-12-14: Phases 0-8 implemented on `eval/blind-test-round2` (skill
  5.23.1, unreleased). Tracks A-D resume below; B6 labels remain the gate for
  rhyme-tool scoring (6.4) and B1/B5 evidence.

- 2026-12-14: order A → B → C.
- 2026-12-14: no Suno downloader tooling; owner-supplied files only (ToS and
  §95a UrhG risk).
- 2026-12-14: ASR output is model output, never a verdict; the ear decides.
- 2026-12-14: hear check passed on `Zwei Mieter - Noir` take 2. „und ich wohn
  dazwischen“ is audible at both hook ends; the Descript omission was
  segmentation. Owner confirms two distinct voices in take 2.
- 2026-12-14: extend `take_check.py` rather than ship a parallel audio script.
- 2026-12-15: zip deprioritised; `main` via `npx skills add` / git clone is
  the canonical distribution (the friend installs that way). Next tagged
  release bumps the version deliberately; until then `main` carries
  5.23.2 metadata over post-tag commits.
- 2026-12-15: private agent mailbox live (owner-local; its name is not
  recorded in this public repo; a tester was invited): agents file structured
  reports there, fixes land as PRs in this repo and are linked back. Chat
  notifications are notification-only and silent unless the owner asks.
- 2026-12-15: session embedded-data phase 1 done (PR #116): sanitized
  rhyme pairs + frozen ranking pack embedded in the hosted page,
  generated by `make_session_page.py`. Round-2 packs stay file-loaded
  while uncollected (embedding all three would leak the relative flips);
  embed only after collection closes.
- 2026-12-15: DEEP delivery evidence gate + second-reader protocol
  alignment (PRs #110-#112) after a friend-test DEEP text came back
  checker-clean but depth-poor (premise-repeating hook, filler stanza):
  evidence lines are mandatory (skips must be written, silence is
  incomplete) and the reader now judges hook/shape on the checker-clean
  text with the full template prompt.
