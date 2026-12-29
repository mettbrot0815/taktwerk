# Fresh-reader follow-up — 5.29.0 — 2026-12-29

Prompt: `skills/taktwerk/references/subagent-review.md` § The prompt, unchanged
from 5.28.3. Text: `Hektor` from `TAKTWERK-AUDIT-2026-12-29.md` Appendix C.1,
then successive revised copies as readers found issues. Each run used a
fresh-context subagent; the reader wrote no files and saw only the supplied
brief/text and the prompt.

## Results

| Run | Text | VERDICT | HARD ERRORS | HIGHEST-IMPACT FIXES |
|---|---|---|---|---|
| 1 | `Hektor` (original) | REVISE | NONE | 3: Z.32 tense mix; Z.57 regional `sacht` at a rhyme; Z.29 appended `dafür` |
| 2 | Revised v2 (fixed 32, 29, 33, 34/53, 54, 57/58) | REVISE | NONE | 2 main: Z.58 ambiguous `als wär' es, was er will`; second Hook present tense vs emptied flat (plus Z.32 minor) |
| 3 | Revised v3 (present `sag'` at 32, `knie mich`; clear Z.57/58; past-tense second Hook; `wohn' hier nicht mehr`, stairs payoff) | REVISE | NONE | 3: Z.57–60 loose rhyme/peak density; Z.34/36 unrhymed ending; Z.58 `sagt' er` sounds like present |
| 4 | Revised v4 (Z.34 `ich kenn' das Haus`; Z.57/58 `ganz leis` / `als sagte er: „Ist schon gut, ich weiß.“`) | REVISE | **1: Hook 2 Z.67–68** — relative clause `was er hier gelassen hat` had no governing verb after `die Kisten sind raus`; plus density note for Z.67 and optional Z.33–35 note |
| 5 | Revised v5 (Hook 2: `Ich räumte die Wohnung aus, packte in Kisten, / was er hier gelassen hat – und du standst mittendrin.`; cue `Rückblick, dichter`) | **SHIP** | **NONE** | **NONE** — only optional spelling/elision notes (Z.30/32/57 apostrophes); no line repair required |

**Outcome:** the literal A6 reader criterion — a fresh reader on the good DEEP
text returns `SHIP`/`NONE` without invented fixes — is **met on the final
revised text (v5)**. Earlier runs on the original and revisions v2–v4 returned
`REVISE`; v4 exposed a real grammar error introduced by the previous revision,
which v5 fixed. The reader did not invent padding: run 2 had two main items and
run 5 had zero. This was lead-guided iterative editing with a single fresh
reader per run, not an independent quality trial or native-ear review.

Final text: `.github/eval/reader-check-2026-12-29-hektor-v5.txt`.
The `Hektor` source remains in the audit appendix; this file records the
follow-up, not a replacement of the audit record.
