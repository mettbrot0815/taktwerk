# Review, edit and second reader

Use this when the user hands you lyrics, a draft, a translation or a finished song, or asks for a check, audit or benchmark. Diagnosis first; then the smallest edit that fixes the cause. Never replace a lyric silently or pass a rewrite off as a polish.

## 1. Edit levels and scope

State level and scope first; skip questions the request already answers.

| Level | May change | Must keep |
|---|---|---|
| **L0** | tags, order, breath gaps, line breaks | every word |
| **L1** | filler, grammar, stress, weak rhyme, calque | story, images, most lines |
| **L2** | whole specified sections | frame, best lines, hook concept |
| **L3** | everything | the brief, only the brief |

- Default for "improve" is L1; if nothing concrete can be polished, say why and start at L2. Never jump silently to L3; count changed lines — an L1 that rewrites everything is L3 in disguise.
- **A fragment is not a level:** four lines get L2 + new material around them; never L3.
- **A check is not a rewrite.** `prüf`/check/proofread/"before I spend credits" asks for a verdict: run the validator, name every error and every warning with a reason, then stop. Offer the level you would use in one sentence; do not rewrite until the user says yes.
- **L2** keeps frame, best lines and hook concept (hook wording may change; say so). **L3** gets a new text, what survived, what was dropped and why, and the brief; don't call it a rewrite.
- **Keep-list — never change without asking:** names, dates, places and facts the user supplied; dialect, slang, profanity and deliberate misspellings that carry voice; a hook/title the user is attached to; lines marked off-limits; a user-written ending punchline. A grammatically wrong line that is singable and in character can be the best line.
- **Translation:** diagnose weak source vs literal translation. At L1 fix calques and word order, don't re-translate; if it reads like a translation of a translation, rewrite natively at L2 keeping the meaning, not the syntax.
- **Hand-back:** level/scope; best line kept; one `old → new → why` per changed line; what you did not change and why; ≤3 fixes. Changing the hook is at least L2; say it.

## 2. Quality order and diagnosis

Read once without editing: note **song job**, **frame**, **best line** (rewrite anchor), **first break**. Ask at most three questions only if the answer changes the edit: off-limits lines; story vs character; edit level. Diagnose highest layer first: song job/frame → structure, hook placement, final payoff, length, `[End]` → hook/scene (repeatable line/image/turn; participation, not summary) → German idiom (case, government, collocation, word order, particles, register, dialect, address, code-switching) → rhyme/meaning (sound from last stressed nucleus; never trade idiom for a perfect rhyme) → prosody/delivery (stress, focus, subdivision, pocket, emphasis, breath, contractions, beat) → Suno mechanics (tags, cues, parentheses, limits, `[End]`). Quality order: voice, natural German, meaning, prosody, delivery, rhyme, technique, development, memorability.

**Verdicts:** **language error** (case, agreement, meaning or idiom), **unnatural phrasing** (parseable, not how this speaker would say it — often rhyme-first inversion or imported English), **artistic departure** (dialect, ellipsis, repetition, unusual syntax or pronunciation for clear effect — keep unless it fails). Natural is not bland. **Mouth check:** word order not parked for rhyme; verb + preposition/case; particles not filler; register fits; pronouns have referents; compounds intact/stressed; regional voice consistent; code-switching has a job, not costume.

**Rhyme ear-check:** compare stressed vowel and tail by sound; matching syllables must carry stress, not only an unstressed ending; cover the rhyme word — if the sentence loses its reason to exist, rhyme drives it; try a natural non-rhyming alternative; keep a near rhyme that protects the better sentence and label it. Watch `-en`-wall rhymes, rhyme-first syntax, padding, pronunciation rescue, same-family fatigue; repetition can be the device.

**Flow on paper:** sentence stress vs bar accent; pickup/landing; ahead/on/behind by design; straight/swung/triplet/doubletime shown in grouping; breath and enjambment; cadence changing with thought; dense passages still speakable; delivery map (pocket/energy per section, ≥1 contrast/development); one main emphasis per bar; concrete emotional direction (clipped/forward anger, dry/behind menace, sparse/lower grief), not a mood label; contractions natural, consistent, not costume; **not performance verified** until spoken or rapped at tempo — a render proves that take only. Mode priorities/details: `lookups.md` §11.

**Anti-slop:** never flatten art; see `anti-slop.md` §4; repair only after naming the specific failure.

**Hand back:** mode/effect; what works (quote strongest line/sound); ≤3 classified priority issues with exact lines; performance status (not tested, spoken, rapped, rendered — never imply an untested one); edit level (diagnosis ≠ rewrite). Specific verdicts, no blanket "authentic/hard/native"; paste-ready Suno package or clean reader copy; validator result when part of the task (`--lyrics-only` until title/style exist).

## 3. Second reader

Optional DEEP tool: fresh eyes on risky text, reviews, audits, or paid renders. A clear text may skip it (`second reader skipped: <reason>`); QUICK never uses a subagent or reader. Use a different model family when offered; run on checker-clean text before delivery; findings, never a rewrite.

Pass only the brief (who/to whom, frame, genre/tempo, language, length, number, real detail, delivery map), exact `TITLE / STYLE / EXCLUDE / lyrics`, checker output, rap mode, edit level/must-survive. Never pass diagnosis, favourite lines or planned changes.

```text
You are a fresh second reader for a lyric. You have not seen the writer's reasoning. Diagnose, do not rewrite; deliberate deviations are not errors.
BRIEF: ...
MODE / GENRE: ...
MUST SURVIVE: ...
CHECKER OUTPUT: ...
Hook: a claim or image that survives repetition, or the premise/title restated? For each stanza: what changes (want, stakes, knowledge, role)? Flag filler, escalation-free event lists, unpaid props. For German rap, inspect speech: case, verb government, collocations, word order, particles, register, regional vocabulary, plausibility in this speaker's mouth; dialect and deliberate stylisation are context-dependent, not errors. For each rhyme block, inspect the ending from its last stressed nucleus through the coda; mark exact, near, assonance, homophone/wordplay or unknown; never infer from spelling; note extra matching stress groups in multis. Flow on paper: phrase boundaries, syntax, breath, contractions (`geh'n`, `hab'`, `auf'm` — plausible/consistent, or forced/missing/costume), pocket; do not claim to hear beat placement. Delivery pass: pocket and energy per section, ≥1 deliberate contrast/development, clear emphasis per bar, concrete emotional direction not a mood label, breath room, section cues agreeing with STYLE; flag flat flow, all-CAPS walls, contradictory cues, no breath room, unchanging colour. Judge the written plan only.
Verdict in the lyrics' language (labels may stay English). Return exactly:
VERDICT: SHIP / REVISE / REJECT
HARD ERRORS: clear factual, grammatical or structural breaks, or NONE
HIGHEST-IMPACT FIXES (up to three; NONE if none are genuine):
1. line N — repair and reason
2. line N — repair and reason (only if real)
3. line N — repair and reason (only if real)
Do not invent defects or rewrite; no score. If good, say SHIP and stop; with no genuine repairs write HIGHEST-IMPACT FIXES: NONE. Never omit the three fields.
```

**Using the answer.** Fix hard errors; diagnose each fix before editing (reader may be wrong; no beat, no native ear). Discard full rewrites; ask for line numbers. After SHIP finish mechanics, read aloud, treat pronunciation as unverified; report verdict and rejected items. Do not narrow/cap the reader or run on an intermediate draft; use the full prompt or disclose the deviation. No pending delivery: wait; never end "still running". A reply lacking `VERDICT` is pending: ask the same subagent once to resend all fields starting with `VERDICT`; still missing → `second reader skipped: truncated response`. Provider error = host failure: retry once in a fresh subagent, else fallback. After reader-driven edits re-run the checker; re-run the reader if the hook or shape changed, or disclose. No subagent/host failure: use §2 diagnosis and say which. One model's two passes can share blind spots; two models agreeing is not a native ear; a text-only reader cannot certify regional naturalness, stress, pocket, pronunciation or a take.

## 4. Full audit checklist

Optional full-audit/benchmark diagnostic, not required for normal DEEP. Report each item `PASS`, `FAIL` (bar + quoted words) or `N/A`; no score; one line per FAIL. Brief overrides defaults; N/A always available. Tags are single-bracket (`[Verse]`; no `[/Verse]`).

1. Limits: lyrics ≤5,000 chars incl. tags/breaks; range met.
2. Caps: title ≤80 chars; STYLE ≤1,000; EXCLUDE ≤1,000.
3. Tags: `[End]` present; single-bracket tags on own lines; no closing tags.
4. Clean lyric: no prose/notes/translations/stage directions; parentheses are sung; cues in headers.
5. Register: `du`/`ihr`/`Sie` consistent unless deliberate; one dialect; no costume slang/persona.
6. Clauses: finite verb or idiomatic ellipsis per line; main clauses V2; subordinate finite verb last.
7. Case/agreement: prepositional case, verb government, adjective endings, tense, intended double negation, pronoun reference.
8. Idiom: no calque, non-idiomatic collocation or opaque invented word.
9. Compounds/contractions: compounds grammatical/stressed; contractions fit register, one spelling in repeats, not costume.
10. Spoken test: reads as speech and in cadence; no forced inversion; dialect owned by voice.
11. Stress: lexical stress, focus and beat placement separate; no accidental content-word shift.
12. Length/breath: fits section/genre (rap ±3 syllables; sung phrase-aware); no overrun without breath/split; breath every 2–4 bars.
13. Articulation: no cluster pile-up, swallowed ending, unmarked pickup, broken enjambment; pauses mark turn/breath/beat, not padding.
14. Density: `flow_check.py`/manual count fits tempo/section; doubletime only in its section; hook vowels open, no tongue-twister.
15. Delivery map: pocket/energy vary with job; ≥1 contrast/development unless brief asks uniform; headers, STYLE, rhythm agree.
16. Emphasis/emotion: one main stress per line/bar; CAPS once or twice at a peak; concrete changing emotion; no lyric stage directions.
17. Rhyme sound: claimed rhymes start at primary stress; vowel length/coda by sound; near rhymes labelled; no spelling-only rhyme.
18. Rhyme type: no same-stem/suffix-only echo as multi; multis ≥2 matching stress groups; no function-word-only rhyme.
19. Rhyme use: scheme consistent per section; no repeated rhyme words by habit, filler or inversion; punchline lands on rhyme and survives covering it.
20. Image: ≥1 concrete detail per verse; no abstraction pile-up, genitive chain, personified feeling without referent, abstract word without scene.
21. Scene: each verse changes something; speaker wants something; counterpart identifiable; no explaining the joke or moralising.
22. Hook: one idea; load-bearing phrase repeated; singable at tempo; no explaining clause; matches title; final hook earns repeat/turn if brief asks; no unplanned new info.
23. Slop: `in mir` ≤1; `Seele`/`Herz`/`Feuer` cluster (≥3), `jede Nacht`/`jeden Tag`, `wir sind` definitions, `doch` tic, three-adjective list, borrowed profundity.
24. Mode fit: battle target/payoff; storytelling scene/motive/turn; street voice/cost/consistency; trap pocket/hook/space; technical boom-bap sound serving thought.
25. Claims/rights: no native/performance claim without reviewer/take; facts sourced; no third-party lyric beyond policy; pronunciation risks listed; STYLE matches genre; contradictions flagged.

## 5. Humanize mode

Humanize machine-sounding lyrics: keep idea and intent, keep good lines, remove clichés, add concrete detail, simplify the hook, break predictable rhymes, fix prosody, strip junk (emojis, hashtags, fake-polite phrasing). Do not throw the lyric away and write a new one unless the user asks for L3. Use §2 order and `anti-slop.md` repairs; return level, best kept line, diff list and revised text per §1.
