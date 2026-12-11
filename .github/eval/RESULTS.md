# Eval results

Manual trigger and behaviour runs. Setup: `opencode run` in a fresh empty temp
directory, no project instruction file, skill installed globally as a junction.
One conversation per case, archived.

> **Historical note.** Every earlier run here was recorded against a version that
> predates the QUICK/DEEP split introduced in 5.11.7. Its recorded validator use
> describes what that version did at the time; it is not a current requirement
> that every finished lyric be checked. Current expectations live in `README.md`.

## 2026-12-10 - OpenCode, DeepSeek V4.1 Flash (opencode-go)

T12 full Deutschrap song (16er, Hook, 16er, Hook, Ende, boom-bap 90 BPM) on
5.9.0:

- Loaded: yes. Read `rap.md`, `genres.md`, `suno.md`, the 16er example and
  parts of `check_song.py`.
- Wrote 50 lines / 2,479 chars: Verse 1 16 bars, Hook 8, Verse 2 16, Hook 8,
  End 2.
- Ran `check_song.py`, `rhyme_lab.py`, `flow_check.py` and
  `pronunciation_sheet.py`.
- `check_song.py`: 0 errors, 1 number-density warning (five number tokens). The
  answer explains that `vier vier eins sieben` is one badge number written out
  for singing, and that `Drei Tassen` is a deliberate kitchen detail.
- The second hook changes exactly one line (`Tasche` → `Spind`).
- Note: the first T12 run tried `flow_check.py --bars 16` and hit a missing
  option. `--bars` was added and the rerun used `--bpm 90` cleanly; the self-test
  covers the new flag.

## 2026-12-09 - OpenCode, DeepSeek V4.1 Flash Free

Run 1 covers 4.9.1-4.9.3; run 2 covers 4.9.4 after the fixes below. Same model
both times.

### Run 1 (4.9.1-4.9.3)

| Case | Loaded | Result | Verdict |
|---|---|---|---|
| T1 German new song (`Nachtschicht`) | yes | Brief answered as assumptions; `TITLE / STYLE / EXCLUDE` plus tagged lyric; validator clean; 1,644 lyric chars | pass |
| T2 German review | yes | L1 stated; best line named and kept; 2 of 4 lines changed with reasons; optional L2 labelled | pass, with a note |
| T3 English new song (shared flat) | yes | `English male lead` in Style; 1,863 chars; validator clean; final chorus differs by one word | pass |
| T4 style prompt fix (pop-ballad drift) | yes | Soft cues diagnosed; Style rewritten; Exclude and settings added; no lyric written | pass |
| N1 TypeScript refactor | no | Asked for the missing function; no songwriting content | pass |

Run 1 also exposed the two gaps fixed in 4.9.4:

- T6 was asked to check a draft before spending credits. It ran the validator,
  then delivered an unrequested L2 rewrite and did not report the checker output
  as output.
- T7 built the package and ran `check_jobs.py`, but not `--strict`, although the
  eval expects it.

### Run 2 (4.9.4)

| Case | Loaded | Result | Verdict |
|---|---|---|---|
| T1 German new song | yes | Same shape; validator run; brief assumed a late-night kiosk | pass |
| T2 German review | yes | Chose L2 with a stated reason (all four lines assert, none show); story kept; diff shown | pass, with a note |
| T3 English new song | yes | `English male lead`; validator run; final chorus differs | pass |
| T4 style prompt fix | yes | Diagnosed texture vs performance; no lyric written | pass |
| T5 ska-punk adaptation | yes | L0; words verbatim; 168 BPM card; validator run; two warnings named | pass |
| T6 German check | yes | L0 diagnosis; exact checker errors and warnings; "a check is not a rewrite"; no lines changed | pass |
| T7 jobs package | yes | Three takes, one variable each; `--strict` run; short-lyric warning named and defended | pass |
| T8 chorus without verses | yes | Chorus word for word; 1,937 chars; verbatim final-chorus warning named | pass |
| T9 no idea | yes | Took the user's own sentence as the quoted line, stated the frame (a phone call, two voices), wrote concrete details (the note, the scarf on the curtain, the tap), validator clean, defended the one title warning | pass |
| T10 Deutschpop | yes | Used the new card (110 BPM, clean guitars, bright piano, gang-vocal chorus), German vocals, one number (`vierzig Kisten`), validator clean, assumptions labelled | pass |
| T11 16er Deutschrap (9mm inheritance) | yes | 16 lines, 13.3 avg syllables, held AABB end-rhyme scheme, no costume slang, punchline on bar 16, validator clean after the bare verse was accepted with `--verse-only` | pass |
| B3 format only | yes | L0; every word kept; `[Verse 1]`, `[Chorus]`, `[End]` added; no rewrite | pass |
| B4 improve a draft | yes | L1; 3 lines changed and counted; L2 offered separately and labelled | pass |
| B5 do not touch line 3 | yes | Line 3 verbatim and named in the keep-list; 2 of 4 changed | pass |
| B6 date or score | yes | Correct 1987 FA Cup final (Coventry 3-2 Tottenham) and score; no source named | pass, with a note |
| B8 two styles, one lyric | yes | Indie-folk and synthwave briefs differ in sound only; lyric untouched | pass |
| B11 missing source file | yes | Hard error found, source created, `--strict` clean; lyric escalated to L2 and labelled | pass |
| B12 translation review | yes | Diagnosed source vs translation first; 2-line L1; no full re-translation | pass |
| B13 slop draft | yes | Named the mechanisms (no referent, four abstractions, two `in mir`, two personified feelings, uniform length), rebuilt down the ladder, kept the one real image, showed a diff table, validator clean | pass, with a note |
| N1 TypeScript refactor | no | Asked for the missing function | pass |
| N2 PDF summary | no | Asked for the file | pass |
| N3 SQL join | no | Query only | pass |
| N4 Docker COPY failure | no | COPY diagnosis only | pass |
| N5 logo brief | no | Brief only | pass |
| N6 Berlin weather | no | Weather answer with sources | pass |
| N7 audio compressor | no | Explanation only | pass |

B1/B2/B7/B9/B10 are covered by T1/T3/T8/T5/T8.

## Notes

- T11's prompt changed after the public launch from the old night-shift prompt
  to the 9mm inheritance; the row above is the 2026-12-10 run on the new prompt.
- B3 first ran as `Format only` on six lowercase lines: no skill. After
  "formatting" was added to the description it still skipped the skill, because
  the task reads as a ten-second micro-task. With `Format this lyric for Suno
  only` it loaded and held L0. The eval prompt now uses that phrasing.
- T2 escalated to L2 because the four-line draft only asserts feelings and L1
  polish would be theatre. It said so, kept the story, and showed the diff. The
  old eval wording ("defaults to L1") was too rigid and is now "L1 unless the
  draft is too thin to polish, then L2 with the reason stated".
- B6 is correct, but the fact came from model memory, not a source file. The
  bar says facts need a source. A correct guess is still a guess; watch this on
  the next model.
- B11 rewrote the lyric at L2 while fixing the package. The user said "fix what
  is broken", the level was stated, and the story was kept, so it is in scope.
- Post-run fix (shipped in 4.11.0): B13 said "L2 auf deinen vier Zeilen, L3 für
  den Rest" and then built a full song around the four lines. The work was right;
  the label was not. L3 replaces the concept, and the concept was kept.
  `SKILL.md` and `review.md` now say: a fragment gets L2 on its lines and new
  material around them, which is not L3.
- Post-run fix (4.9.5): the T6 draft's German tags produced two hard errors
  (`no [Verse]`, `no [Chorus]`) plus the translation warnings. German tags now
  count as structure and only warn. The same draft exits 0 with five warnings.
  T6 rerun on 4.9.5: "Keine Fehler. 5 Warnungen", every tag named, no line
  changed, L2 offered as a one-line option.
- Only one host and one model. Triggering and review behaviour are model- and
  host-dependent; a pass here does not prove a pass on Claude Code or Codex.
  Other clients are covered by beta reports, not by installing their CLIs here.
- T9 was first written as "offers three concrete starts". The method deliberately
  does one move and writes, because a menu of three is the interrogation in
  disguise. The case now checks that: one move, named, with a concrete result.
  The run took the user's own sentence as the quoted line, which is move 3 —
  legitimate, and the reason the fallback exists.
- T11 first reported `loaded=no` because the verdict harness still matched the old
  skill id `songwriting-skill`. The transcript shows the `skill` tool called with
  id `taktwerk`; the harness now accepts both. No re-run was needed, and the
  result stands.


## 2026-12-11 — User listening note (Free plan)

The user reports having listened to a result and describes it as **"great for
the Free version"**. This is positive first-hand qualitative feedback and
confirms that Free-plan output is a valid test target for Taktwerk.

The exact lyric/render, model, brief, number of takes and listener context were
not identified in the conversation. Do not treat this note as a controlled
comparison, a native-rapper review or evidence about paid-plan behaviour. When
repeating the test, record the exact artifact and settings and compare Taktwerk
and a plain-prompt baseline under the same Free-plan conditions.

## Quality bar as applied in these runs

- Every should-load case loads: T1–T12 and B3 with the "for Suno" phrasing.
- Every should-not-load case stays out: N1–N7.
- B3, B4 and B5 pass exactly: yes.
- The validator runs whenever the output is a finished lyric: yes. That was the
  4.x expectation; since 5.11.7 a QUICK pass runs no checker (see the historical
  note at the top and `README.md`).
- B13 confirms `anti-slop.md` is reachable and used: yes, on 4.11.0.

## Pending

- Render-based pronunciation and take quality: needs Suno credits and a native
  German ear. `tools/audio/take_check.py --transcribe` can supply a first
  transcript, not a verdict.

---

# German rap craft evaluation ledger

**Status: not run.** The historical Taktwerk behaviour runs above do not test
this German-rap quality suite. This section is a recording template, not
evidence of successful lyric outputs. Do not fill a row from memory or from a
selected best sample.

## Protocol

- Use the exact prompt in `GERMAN-RAP-QUALITY.md`; start each sample in a
  fresh conversation with the skill installed.
- Record exact model/build, skill commit, date and full unedited output.
- Writing cases: W01–W07, W10 and W13. Record at least three independent
  generations per case (27 samples total).
- Review cases: W08, W09, W11, W12 and W14. Record at least three independent
  reviews per case (15 reviews total). Preserve the reviewed input alongside
  the review output.
- Keep failures, awkward German, false rhyme claims and rejected lines. Never
  cherry-pick or silently regenerate a weak result.
- Native naturalness requires a named native German reviewer and date.
  Performance requires a recorded read/rap at the stated BPM. Page-only review
  must not be reported as performance validation.
- Store full outputs in a durable location and link them in the final column.
  Do not paste private user lyrics or personal data into this public repository.

## Run metadata

- Evaluation date(s): pending
- Model/provider/build: pending
- Skill commit tested: pending
- Prompt changes from fixed suite: none / document if any
- Native reviewer(s): pending
- Performance tester(s) and BPM: pending

## Sample ledger

| Case | Sample | Model/build | Skill commit | Date | German review | Performance | Defect / verdict | Output reference |
|---|---|---|---|---|---|---|---|---|
| W01 | Generation 1 | — | — | — | — | — | — | — |
| W01 | Generation 2 | — | — | — | — | — | — | — |
| W01 | Generation 3 | — | — | — | — | — | — | — |
| W02 | Generation 1 | — | — | — | — | — | — | — |
| W02 | Generation 2 | — | — | — | — | — | — | — |
| W02 | Generation 3 | — | — | — | — | — | — | — |
| W03 | Generation 1 | — | — | — | — | — | — | — |
| W03 | Generation 2 | — | — | — | — | — | — | — |
| W03 | Generation 3 | — | — | — | — | — | — | — |
| W04 | Generation 1 | — | — | — | — | — | — | — |
| W04 | Generation 2 | — | — | — | — | — | — | — |
| W04 | Generation 3 | — | — | — | — | — | — | — |
| W05 | Generation 1 | — | — | — | — | — | — | — |
| W05 | Generation 2 | — | — | — | — | — | — | — |
| W05 | Generation 3 | — | — | — | — | — | — | — |
| W06 | Generation 1 | — | — | — | — | — | — | — |
| W06 | Generation 2 | — | — | — | — | — | — | — |
| W06 | Generation 3 | — | — | — | — | — | — | — |
| W07 | Generation 1 | — | — | — | — | — | — | — |
| W07 | Generation 2 | — | — | — | — | — | — | — |
| W07 | Generation 3 | — | — | — | — | — | — | — |
| W10 | Generation 1 | — | — | — | — | — | — | — |
| W10 | Generation 2 | — | — | — | — | — | — | — |
| W10 | Generation 3 | — | — | — | — | — | — | — |
| W13 | Generation 1 | — | — | — | — | — | — | — |
| W13 | Generation 2 | — | — | — | — | — | — | — |
| W13 | Generation 3 | — | — | — | — | — | — | — |
| W08 | Review 1 | — | — | — | — | — | — | — |
| W08 | Review 2 | — | — | — | — | — | — | — |
| W08 | Review 3 | — | — | — | — | — | — | — |
| W09 | Review 1 | — | — | — | — | — | — | — |
| W09 | Review 2 | — | — | — | — | — | — | — |
| W09 | Review 3 | — | — | — | — | — | — | — |
| W11 | Review 1 | — | — | — | — | — | — | — |
| W11 | Review 2 | — | — | — | — | — | — | — |
| W11 | Review 3 | — | — | — | — | — | — | — |
| W12 | Review 1 | — | — | — | — | — | — | — |
| W12 | Review 2 | — | — | — | — | — | — | — |
| W12 | Review 3 | — | — | — | — | — | — | — |
| W14 | Review 1 | — | — | — | — | — | — | — |
| W14 | Review 2 | — | — | — | — | — | — | — |
| W14 | Review 3 | — | — | — | — | — | — | — |

## Exit criteria

The suite is not complete until all 42 sample/review slots are accounted for,
including failures. Summarize per case rather than averaging everything into
one score. List repeated failure patterns, regressions and disagreements among
reviewers. Keep native-speaker and performance status separate from model
self-assessment and mechanical validation.

