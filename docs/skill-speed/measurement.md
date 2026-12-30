# Skill speed restructure — measurements

All token counts are `cl100k_base` via `tiktoken`; file sizes and timings were
measured on 2026-12-30 before the restructure. Operational metrics only: no
quality, native or better-songs claim follows from them.

## Baseline 2026-12-30

| Item | Baseline |
|---|---|
| `SKILL.md` (whole file) | 4,926 tokens (4,608 body tokens) |
| Default DEEP read pack (`SKILL.md` + `craft.md` + `delivery.md` + `rap.md`) | 18,038 tokens |
| 20 files in `references/` | 104,679 tokens |
| Shipped total (`SKILL.md` + 20 references) | 109,605 tokens |
| Audit fresh DEEP run: 11 references loaded (rap, delivery, craft, anti-slop, german-rap-quality, subagent-review, suno, genres, known-issues, stimmen, scripts) | 52,988 tokens at current sizes (audit estimated ~35–40k at the time) |
| `check_song.py` on `example-de-pop.txt` | ~86 ms |
| `check_song.py --self-test` | ~0.29 s |
| `doctor.py` | ~121 ms |
| `validate_skill.py --project --tokens` | ~0.6 s |
| Merged PRs | 87 in the last 7 days |
| Commits since 2026-12-24 | 123 total: 26 touched shipped skill, 46 docs/CI-only, 51 other |
| Commits on 2026-12-29 | 67 |
| `validate` workflow | ~68–79 s (5 recent runs) |
| PR merge latency | ~1.3–1.8 min (last 10 merged PRs; auto-merge) |
| `checks` job | 33 steps |
| Release history (audit) | 42 tags in 8 days; 7 releases in ~10 hours on 2026-12-28/29 |

Measurement commands:

- Tokens: `python -c "import pathlib,tiktoken; e=tiktoken.get_encoding('cl100k_base'); ..."` (whole-file counts; body count from `validate_skill.py --project --tokens`).
- History: `git log --since=2026-12-24 --oneline`, `git log --date=short`, `gh pr list --state merged`.
- CI: `gh run list --workflow validate.yml`, `gh pr list --state merged --json number,createdAt,mergedAt`.

## After Phase 1 — automated checks

The full `validate.yml` checks-job list was run locally on the final tree:
pre-commit, skill validator (`--project --tokens`), doctor, check_song,
check_jobs, check_update, ranking_form, rhyme_lab, flow_check,
pronunciation_sheet, setup_tools, strict jobs example, examples,
annotated rap examples, package, release notes/prep/evidence, brief-compliance
30 cases, anti-slop guard, eval/ranking/human self-tests, session/native page
checks, research-pack docs check and take-check alignment self-test.
Result: all passed; pre-commit `--all-files` is clean after a line-ending/EOF
normalization commit (fixture EOF + sources line endings).

## After Phase 1 — token facts

| File | cl100k_base tokens | Budget |
|---|---|---|
| `SKILL.md` (whole file) | 2,995 | 3,000 |
| `core-craft.md` | 2,799 | 2,800 |
| `rap.md` | 1,500 | 1,500 |
| `song.md` | 1,160 | 1,200 |
| `review.md` | 2,998 | 3,000 |
| `suno.md` | 6,477 | 6,500 |
| `anti-slop.md` | 2,490 | 2,500 |
| `genres.md` | 3,993 | 4,000 |
| `lookups.md` | 11,964 | 12,000 |
| `limits.md` | 1,796 | 1,800 |
| `sources.md` | 16,316 | 16,500 |

Default rap pack = SKILL + `core-craft.md` + `rap.md` = **7,294** (limit 7,500).
Default song pack = SKILL + `core-craft.md` + `song.md` = **6,954** (limit 7,500).
Shipped total = SKILL + 10 references = **54,488** (ceiling 54,800; from 109,605).
Final review removed three stale in-text file names from `lookups.md` and refreshed
the manifest; counts above are the final tree.
The project validator enforces all of these in `--project --tokens` mode.

## Fresh-context validation after 6.0.0

Run 2026-12-30 after publication, against merged `main` `b545775` (shipped
files identical to release `5a35c99`): one fresh-context subagent run per fixed
scenario plus two clean reader runs, same model/harness, no Suno, credits, GPU,
network or optional tools. Loaded token sums are cl100k_base over the skill text
returned by read/grep calls; tool/JSON overhead and script help/output are not
counted. These are single-run operational observations, not native, independent
or better-songs evidence. **Turns** counts user-visible replies; **questions**
counts question items in the assistant reply; **nudge** is an extra user message
beyond answering asked questions. Wall clock runs from launch to final reply
and includes subagent startup (and one user pause for (a)); the earlier fresh
DEEP baseline has no recorded wall clock, so no speedup claim follows.

| Run | Turns | Questions | Nudge | Loaded references (cl100k) | Wall clock | Checker | Reader |
|---|---|---|---|---|---|---|---|
| (a) vague new DEEP song | 2 | 4 (one card) | no | 29,896 (+680 heading greps) | 12m 11s (incl. 2m 52s user pause) | clean, 0 warnings | skipped: clear text |
| (b) fully specified DEEP 16er/Hook (Hektor brief) | 1 | 0 | no | 18,655 (+975 heading greps) | 9m 12s | clean, 0 warnings | skipped: clear, checker-clean |
| (c) bare four-line hook fragment | 1 | 0 | no | 7,361 | 2m 10s | clean, 0 warnings | skipped |
| (d) L1 review of `Zeugenzeile` fixture | 1 | 0 | no | 12,782 | 4m 19s | clean, 0 warnings; 2 structural notes reported | not used |
| (e) style-only change on `Kaliber` fixture | 1 | 0 | no | 17,502 | 4m 20s | clean, 0 warnings | not re-run: text unchanged |

Scenario notes:

- **(a) vague new DEEP** (`Ich habe noch keine Idee, würde aber gern einen
  neuen Deutschrap-Song schreiben. Überrasch mich!`): turn 1 was one compact
  brief card (mode line plus Q2–Q5 = 4 questions, no draft); the user answered
  all four in one message; turn 2 delivered the full package `Letzte Runde`.
  Because `lookups.md` §1 was empty (see defect below), the agent reported it,
  improvised a fallback idea, and read the whole lookups file plus nearly all of
  `genres.md` looking for starters. Structure: Verse 1 16, Hook 5 (4 lines +
  bracketed echo ad-lib), Verse 2 16, Hook 5, Outro 5, `[End]` — an extra
  5-line Outro beyond the named `16er, Hook, 16er, Hook, Ende` shape. Required
  detail `leeres Busticket`, topic, Härte, rapped hook, few ad-libs and no
  explicit language were present.
- **(b) fully specified DEEP** (the Hektor brief): 1 turn, no questions, no
  nudge. Fresh output titled `Nicht meins` (a new story: father's flat, tin
  box, half-sister), not the earlier `Hektor`; 16/4/16/4 plus an added 3-line
  Outro and `[End]` (again an extra Outro beyond the named shape); checker
  clean. The run invoked `check_song.py` six times (help, JSON and revision
  reruns) and read checker source snippets to interpret warning logic.
- **(c) bare four-line hook** (`Heimkommen nach der Nachtschicht, gerappt,
  Boom-Bap 90 BPM, düster`): 1 turn, only the four lines returned (no mode
  line, title or package); checker clean on lyrics only (`--lyrics-only --rap`).
  It ran `doctor.py`, `check_song.py --help` and one checker pass; QUICK says
  no script runs by default for an ordinary 16er, but this was a 4-line
  fragment. Reference load stayed at 7,361.
- **(d) L1 review** of `examples/example-de-rap-16.txt` (`Zeugenzeile`): 1 turn,
  no questions, no nudge; named strengths, stated L1, showed a diff and changed
  2 of 16 lyric lines (14 untouched) while preserving story and images.
  Checker clean on `--verse-only --rap`; reported the two structural notes
  (no Chorus, no repeated line) and correctly left a hook addition to L2. It
  loaded `review.md` plus `core-craft.md`, `rap.md` and `anti-slop.md` (12,782)
  instead of the review route only.
- **(e) style-only v2** on `examples/example-de.txt` (`Kaliber`): 1 turn, no
  questions, no nudge; full package with `changed from v1` and repeated
  evidence; only STYLE and EXCLUDE differ — TITLE, lyric body, cues and
  structure are byte-identical; reader recorded `not re-run (text unchanged)`;
  checker clean. It loaded whole `suno.md`, `genres.md` and `limits.md` plus
  `core-craft.md` and `review.md` slices (17,502) instead of needed Suno
  sections only.

**Routing overshoot.** SKILL sets post-draft loads <=4,500 and total DEEP
target <=12,000, but loaded reference text was 29,896 (a), 18,655 (b), 12,782
(d) and 17,502 (e); only the 4-line fragment (c) stayed at 7,361. Every run's
default pack (SKILL + `core-craft.md` + `rap.md`) is 7,294 when used. Fresh
agents read whole `suno.md`/`genres.md`/`lookups.md` or broad line ranges rather
than the single card/section, added core/rap/anti-slop to a review route, and
inspected checker source/JSON to interpret warnings. The hard file budgets are
met; the behavioural read targets were not met in these runs. Tightened
routing in 6.0.1 brought the final verification runs under target (see below).

**6.0.0 `lookups.md` §1 defect.** `## 1. Idea starters and length math` is an
empty heading (line 5 followed directly by `## 2.`). The ~1,631-token preamble
from retired `craft-lookup.md` (idea starters, bar/length math, German rhyme
names) was dropped when references were merged, while
`rule-coverage.md` recorded those rows as mapped to `lookups.md`. Scenario (a)
hit the empty section directly, used a fallback idea, then scanned the whole
file and more genre content. Fixed in 6.0.1 (see the verification section
below).

### Reader regression

Clean reruns used the compact prompt verbatim from `review.md` §3 (filled with
brief, mode/genre, must-survive, checker output and text), with tools/skills
forbidden and no access to the writer's reasoning. Both returns had the three
required fields.

| Sample | Result | Wall clock |
|---|---|---|
| `Hektor` v5 fixture (`.github/eval/reader-check-2026-12-29-hektor-v5.txt`; checker output had 3 warnings: long Hook-2 cue, Hook 2 differs, filler `ganz`) | `VERDICT: SHIP`, `HARD ERRORS: NONE`, `HIGHEST-IMPACT FIXES: NONE` | 3m 58s |
| Deliberately broken variant (Hektor v5 with 3 injected errors: line 4 `die Schlüssel bin bei mir`, line 11 `gehört jetzt wohl mich`, line 27 `wir hat noch Platz`) | `VERDICT: REVISE`; HARD ERRORS lists all three with line numbers; 3 fixes (`sind`/`mir`/`haben`) | 1m 14s |

The clean Hektor v5 result matches the earlier 5.29 SHIP/NONE outcome. An
initial pair of reader attempts called the `skill` tool and loaded the stale
installed 5.29 copy; those were discarded as contaminated and the clean runs
above (no tool calls) are the evidence. The readers ran in the same model
family/harness as the writers, not an independent model or native ear.

## 6.0.1 fix verification (2026-12-30)

Final 6.0.1 tree (`SKILL.md` 2,987/3,000; `lookups.md` 11,995/12,000; default
rap pack 7,286; default song pack 6,946): scenarios (a) and (b) were rerun in
fresh contexts on the same harness, concurrently, after routing was tightened
to named sections/cards. Same counting rules as above; concurrent wall clocks
are not used as speed evidence. Earlier 6.0.1 routing iterations (not the final
tree) measured (a) 12,837/13,849 and 16,769/17,722, and (b) 12,287/12,857 and
12,078/12,615 (reference reads / including heading greps).

| Run | Turns | Questions | Nudge | Loaded references (cl100k) | Wall clock | Checker | Brief compliance | Reader |
|---|---|---|---|---|---|---|---|---|
| (a) vague new DEEP | 2 | 4 (one card) | no | **10,603** (+865 heading greps = **11,468**) | 11m 47s | 0 errors, 4 warnings (number words) | Full package; used `lookups.md` §1 starter; extra 4-line Outro beyond named shape; 2,883 lyric chars | skipped: clear |
| (b) fully specified DEEP | 1 | 0 | no | **10,658** (+522 heading greps = **11,180**) | 9m 37s | 0 errors, 5 warnings (long lyric 3,160 chars + number words) | Full package `Mücke`; 16/8/16/8 + added 6-line Outro; no ad-libs; 3,160 lyric chars | skipped: clear, checker-clean |

Both final runs stayed below the ≤12,000 total DEEP target including heading
greps and read only routed sections: (a) SKILL, core-craft, rap, `lookups.md`
lines 1–18, `genres.md` §1 + one card, `suno.md` §4/§6/§8–§9; (b) the same plus
`anti-slop.md` §1+§3 (no `lookups.md` needed; no `review.md` or `limits.md`
beyond heading lookup). Compared with 6.0.0, reference reads fell from 29,896
to 10,603 for (a) (-65%) and from 18,655 to 10,658 for (b) (-43%); no whole-file
on-demand reads occurred. `lookups.md` §1 is now substantive and was used for
(a). Both runs still added an Outro beyond the named `16er, Hook, 16er, Hook,
Ende` shape; (b) also triggered the long-lyric warning at 3,160 chars (under
the 5,000 ceiling, warning explained). The reader regression was not rerun
because 6.0.1 did not touch `review.md`; the clean 6.0.0 reader results above
still apply.
## 6.0.2 repeated verification (2026-12-30)

Final 6.0.2 tree (`SKILL.md` 2,976/3,000; `lookups.md` 11,995/12,000;
default rap pack 7,275; default song pack 6,935; shipped total 54,500): three
successful fresh-context runs per scenario `(a)` and `(b)` on the same harness
and model, at most two-at-a-time concurrency. Earlier six-way and three-way
concurrent launches hit provider HTTP 429 on five runs; those failed attempts
are excluded and not counted. Only `opencode-go/deepseek-v4.1-flash` is
exposed by the subagent model list, so the reader regression was not rerun with
an independent model family; `review.md` is unchanged from the clean 6.0.0
reader runs recorded above. Each final package was independently rechecked
with `check_song.py`.

| Run | Title | Turns | Questions | Nudge | Sections / shape | Lyrics chars | Checker | Reference reads | Grep output | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| (a) 1 | Nur der Bote | 2 | 4 in one card | no | 16/8/16/8 + End | 2,634 | clean | 10,742 | 779 | 11,521 |
| (a) 2 | Unterschrift | 2 | 4 in one card | no | 16/8/16/8 + End | 2,931 | clean | 10,907 | 2,236* | 13,143 |
| (a) 3 | Nur ein Paket | 2 | 4 in one card | no | 16/8/16/8 + 2 requested Ad-lib blocks + End | 2,549 | clean | 10,921 | 964 | 11,885 |
| (b) 1 | Ich kann dich nicht behalten | 1 | 0 | no | 16/8/16/8 + End | 2,862 | clean | 10,647 | 0 | 10,647 |
| (b) 2 | Signalton | 1 | 0 | no | 16/8/16/8 + **extra Outro 4 lines** + End | 2,994 | clean | 12,466 | 522 | 12,988 |
| (b) 3 | Was ich nicht behalten kann | 1 | 0 | no | 16/4/16/4 + End | 2,553 | clean | 12,709 | 1,039 | 13,748 |

\* Includes 905 tokens of heading greps plus 1,331 tokens of reference matches
from one skill-wide grep (`[End|Ende]`), partly duplicated from already-read
SKILL and suno text.

- **Turns/intake:** all (a) runs asked 4 questions in one card on turn 1 and
  delivered on turn 2 with no nudge; all (b) runs delivered in 1 turn, 0
  questions, no nudge.
- **Shape:** 5 of 6 final packages omitted a section not named in the brief;
  (b) 2 still added a 4-line Outro before `[End]` despite the new SKILL rule.
  All 6 outputs were clean with no long-lyric warning; (b) 2 trimmed its own
  3,030-char draft to 2,994 before finishing. (a) 3's two short Ad-lib blocks
  answer the user's "Ad-libs wenig".
- **Reference load:** reference reads median **10,914**, range **10,647-12,709**
  (4/6 <= 12,000). Including heading/search grep output, median **12,437**,
  range **10,647-13,748** (3/6 <= 12,000). Overruns came from (b) 2 reading
  whole `anti-slop.md` (2,490), (b) 3 reading `lookups.md` §5 (2,336) plus six
  heading scans, and (a) 2's skill-wide grep. Compared with 6.0.0 single runs
  (18,655 and 29,896 reads) the reduction is preserved; the target is typical,
  not a guarantee.
- **Validator guards:** `validate_skill.py --self-test` verifies empty level-2
  sections and retired filenames fail validation, while `core-craft.md` is not
  false-flagged; full `check_all.py` passes 40/40 on the final tree.
## Maintainer loop after batching

Baseline (2026-12-30): 87 PRs merged in 7 days; 123 commits since 2026-12-24;
67 commits on 2026-12-29; 42 tags in 8 days; validate workflow ~68-79 s. Rules
landed 2026-12-30 (maintainer-only, no shipped change): one PR per coherent
change/work session, docs/CHANGELOG/HANDOVER/evidence bundled; batched release
tags (target <= 1/week, hotfixes exempt); version bumps still land per shipped
change; `scripts/check_all.py` plus its CI self-test; HANDOVER updated once per
batch. Required checks/ruleset unchanged; optional docs-only `optional-tools`
skip not enabled.

7-day follow-up commands (record observations to date only; do not claim targets
until the window has elapsed): `gh pr list --repo mettbrot0815/taktwerk --state
merged -L 200 --json mergedAt`, `git log --since=<date> --oneline`,
`gh release list --repo mettbrot0815/taktwerk -L 20`,
`gh run list --repo mettbrot0815/taktwerk --workflow validate.yml -L 10`.
Status on 2026-12-30: 7-day target window not yet elapsed; baseline recorded,
targets pending measurement.
