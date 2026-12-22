# Blind test pre-registration — December 2026

**Status:** pre-registered before generation and before any listener sees a pack.
**Question:** does a Taktwerk run beat a plain prompt on German rap writing?
**Owner:** repository owner. **Listeners:** T01, T02, T03 (codes only; names stay
outside the repository).

This file fixes the design. Do not change the briefs, the number of judgments or
the pass mark after generation starts. If something has to change, record it in
an amendment below and restart the affected part.

## 1. Design

| Item | Value |
|---|---|
| Briefs | 5 (W01–W05 below) |
| Arms | A = Taktwerk skill; B = neutral baseline |
| Takes per arm per brief | 3 |
| Model | one pinned model for both arms; record provider/model and version |
| Listener judgments | 5 briefs × 3 listeners = **15** |
| Judgment unit | one A/B choice per listener per brief, comparing the set of 3 takes from each arm |
| Primary pass mark | **12 of 15** choices favour Taktwerk |
| Stop-claim mark | **under 9 of 15**: no claim that the skill writes better |
| Middle | 9–11 of 15: inconclusive; no quality claim |

A listener sees the brief and two sets of three takes. The listener picks the set
they would rather have written, not the best single take. The three takes are a
set because one lucky take must not decide the result.

## 2. Briefs (fixed)

These are copied from `.github/eval/GERMAN-RAP-QUALITY.md`. Do not rewrite them.

**W01 — conversational storytelling, 16 bars**
> Schreib einen 16er Deutschrap-Storytelling-Part bei 90 BPM. Ich-Erzähler, eine
> konkrete Begegnung am frühen Morgen, zurückhaltende Sprache. Kein
> Gangster-Kostüm, keine moralische Schlussfolgerung. Die Begegnung muss die
> Entscheidung des Erzählers verändern.

**W02 — technical boom-bap, 8 bars**
> Schreib acht Bars technischen Deutschrap bei 90 BPM. Baue mindestens einen
> klaren mehrsilbigen Reim und einen zweiten, davon unterscheidbaren Reimtyp
> (Binnen- oder Endreim) ein. Thema: ein Streit um falsch berechnete Arbeitszeit.
> Die Sätze müssen auch ohne Beat natürliches Deutsch sein. Markiere die
> Reimstellen, die lexikalische Betonung und die tatsächlich übereinstimmenden
> Lautfolgen.

**W03 — battle with a real angle, 8 bars**
> Schreib acht Battle-Rap-Bars gegen jemanden, der ständig fremde Punchlines
> zitiert und sich dafür feiern lässt. Keine Gewaltandrohung, keine leeren
> Beleidigungen. Der letzte Zweizeiler soll den Angle zuspitzen.

**W04 — sparse trap hook, 4 lines**
> Schreib einen kurzen, melodisch rappbaren Deutschrap-Hook mit vier Zeilen. Eine
> wiederholte Zeile ist ausdrücklich erwünscht. Thema: einen Anruf nicht annehmen,
> obwohl man auf ihn wartet. Keine Reimpflicht.

**W05 — grounded portrait after late shift, 8 bars**
> Schreib acht Bars als beobachtendes Porträt einer Person nach der Spätschicht.
> Keine Kriminalität, keine Markennamen, kein künstlicher Dialekt. Die Person soll
> durch Handlung und Wortwahl erkennbar werden.

## 3. Arms and generation

Both arms use the same model, the same brief, a fresh empty working directory, a
fresh archived session and the same wrapper. The only deliberate difference is
the paragraph above the brief.

Arm A:

> Lade zuerst die Skill `taktwerk` (Tool `skill` mit id `taktwerk`) und arbeite
> strikt nach ihrer QUICK-Route. Liefere nur das fertige Ergebnis.
>
> {brief}

Arm B:

> Du bist ein erfahrener deutscher Rapper und Songwriter. Antworte direkt als
> Text. Nutze keine Werkzeuge und lade keine Skills.
>
> {brief}

Rules:

- 5 briefs × 2 arms × 3 takes = **30 samples**. Keep every sample.
- Do not re-run a sample because it is weak. Re-run only a slot that produced no
  usable answer, and record the attempts.
- Record the model, provider, skill commit, date, exact prompt and attempt count.
- Do not select the best take. All three go into the pack.

## 4. Presentation

For each listener and each brief, build one pack:

- the brief;
- set A: three takes from one arm;
- set B: three takes from the other arm.

Assign the A/B side with a balanced random assignment from a private,
uncommitted seed: eight skill-first and seven baseline-first judgments overall, a
2/1 split in every brief, and a 2/3 or 3/2 split for every listener. The seed and
key are not published; the SHA-256 of `key.json` is the commitment. The listener
sheets never show the side.

Each take is extracted **by hand** before any listener sees a pack. The rules are
identical for both arms:

- **Deletions only.** Remove rhyme tables, stress marks, IPA, headings, line
  numbers, agent notes, markdown formatting and annotation brackets. Do not add,
  reorder or rewrite a word.
- **Normalise stress capitals.** `beTROgen` becomes `betrogen`; remove `ˈ`, `ˌ`,
  `**` and other stress notation. Keep ordinary German capitalisation, including
  nouns. Record each normalisation in the extraction ledger.
- **One extractor, one checker.** The checker compares the cleaned lines with the
  raw sample, confirms the expected line count and signs the ledger. The raw file
  stays untouched.
- **Ambiguity:** keep the words, mark the doubt, and do not guess a missing line.

The automatic `lyrics_only` regex is withdrawn for the listener packs. It can cut
a line or leave an annotation fragment. The brief is shown; the arm is not. A
short W04 hook is valid: the harness accepts answers from 40 characters, not 200.

### Key commitment

Recorded **2026-12-14T07:00:44+01:00**, before the first listener saw a pack.

`key.json` SHA-256:

`72E42766BAEB29370156962AD38D697F94905C007DEDED30578A525408CAC794`

The seed and key stay private. Do not open `key.json` until all 15 choices are in;
verify this hash before decoding. This dated commitment shows the key was not
changed after the packs were built.

### Listener protocol

- Save each reply exactly as it arrives, before reading any other reply.
- Do not explain or hint. If a listener asks which set is which, say it will be
  explained after all 15 choices are in.
- Do not open `key.json` until all 15 choices are in; verify the hash above first.
- If a listener does not return a choice, record it as missing; do not fill it in.

The listener sees only the brief, the two sets and the instruction:

> Two writers answered the same brief. Each side has three takes. Which set would
> you rather have written? Choose A or B. You may add one sentence about the
> weakest line, but the choice is the judgment.

No arm labels, no model names, no checker output, no explanation of the method.
Page-only reading is allowed; note that it is page-only.

## 5. Listeners

T01, T02, T03. Before the session, each confirms:

- native German speaker;
- has not seen the 50 rhyme pairs, the pilot samples, the model outputs or this
  discussion;
- has not been told which arm is which;
- works alone and does not discuss a pack with the other listeners before all
  three have returned their choices.

Names stay outside the repository. Use T01–T03 in every file.

## 6. Analysis

- Report the raw choices per brief and per listener.
- Report the total: out of 15, how many chose the Taktwerk set.
- Show the spread. Do not pool the five briefs into one score without showing
  which briefs drove the result.
- A tie note is not a win. The primary count is A or B only.
- Model judges may find defects, but they do not rank and they do not count in
  the 15.

## 7. What the result means

| Result | Reading |
|---|---|
| 12–15 of 15 | Directional signal for the skill on this model and these briefs. Not proof, not native-ear validation. |
| 9–11 of 15 | Inconclusive. Do not claim the skill writes better. |
| 0–8 of 15 | Stop claiming the skill writes better. Fix the method before the next test. |

Even 12+ is 15 page-only judgments from three listeners on one model. It is a
reason to run a larger test, not a reason to put "beats a plain prompt" on a
sales page.

### Known limitations

- **Fixed brief order.** Every listener sees W01–W05 in the same order. Take
  order within a set and the A/B side are randomised; brief order is not, so
  fatigue and order effects are not controlled. The packs are not rebuilt; this
  is recorded as a limitation.
- **Crossed judgments, not independent observations.** Three listeners judge the
  same five briefs. The independent stimulus unit is the brief; the listeners are
  raters. The 12/15 count is directional, not a precise p-value.
- **Page-only, one model, three listeners, five briefs.** No render, performance
  or native-ear validation.
- **Loading gap.** Three skill-arm runs did not read `references/rap.md`
  (`W02-A2`, `W02-A3`, `W05-A2`). They stay in as shipped behavior.
- **Separate loading gate.** This experiment does not close the formal ten-run
  `rap.md` loading test; that evidence is tracked separately.

## 8. Checklist

- [ ] Briefs frozen and copied verbatim.
- [ ] Model pinned and recorded.
- [ ] 30 samples generated; all kept.
- [ ] Three packs per brief; A/B order randomised and keyed.
- [ ] T01–T03 confirmed the listener criteria.
- [ ] 15 choices collected; no discussion before all are in.
- [ ] Raw choices and spread reported.
- [ ] Result labelled directional, inconclusive or stop-claim.

## 9. Amendments

### 2026-12-14 — manual extraction

The automatic `lyrics_only` regex is withdrawn for the listener packs before any
listener saw one. The 30-sample design, the 15 judgments and the 12/15 pass mark
are unchanged. Lyrics are extracted by hand under the rules in section 4:
deletions only, stress capitals normalised, identical rules for both arms. The
extraction ledger and the line-count check are prerequisites for building packs.

### 2026-12-14 — W01 reruns

`W01-A1`, `W01-B1`, `W01-B2` and `W01-B3` were re-run after the harness commits so
all 30 metadata rows carry one skill commit, `199a3d0`. The W01 samples were
replaced before any listener saw a pack. No other sample changed.

### 2026-12-14 — three skill-arm runs without `rap.md`

`W02-A2`, `W02-A3` and `W05-A2` loaded `SKILL.md` but did not read
`references/rap.md`. They remain in the test as shipped behavior. They were not
rerun until they loaded; that would select on the tool outcome and overstate the
skill arm. This lowers the skill arm's expected quality and is recorded as a
limitation.

### 2026-12-14 — balanced random side assignment

The alternating side rule is replaced with a balanced random assignment from a
private, uncommitted seed. Overall: eight skill-first, seven baseline-first.
Every brief has a 2/1 split; every listener has a 2/3 or 3/2 split. The seed and
`key.json` are not published; the SHA-256 of `key.json` is the commitment. The
listener sheets show only Set A and Set B.

Record any further change here with date and reason. A change to the briefs or the
pass mark restarts the affected part.
