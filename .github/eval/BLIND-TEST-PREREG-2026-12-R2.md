# Blind test pre-registration, round 2 - December 2026

**Status:** pre-registered before generation and before any listener sees a pack.
**Question:** does a Taktwerk run beat a plain prompt on German rap writing?
**Relation to round 1:** an independent replication with new briefs and new
listeners. Round 1 ended 7/15, a no-superiority result. Round 2 is not a re-run
of that result and it is not allowed to change round 1.
**Owner:** repository owner. **Listeners:** T04, T05, T06 (codes only; names stay
outside the repository).

This file fixes the design. Do not change the briefs, the number of judgments or
the bands after generation starts. Record any change in an amendment and restart
the affected part.

## 1. Design

| Item | Value |
|---|---|
| Briefs | 5 (B01-B05 below), all new |
| Arms | A = Taktwerk skill; B = neutral baseline |
| Takes per arm per brief | 3 |
| Model | `opencode/deepseek-v4.1-flash-free`, same as round 1 |
| Listener judgments | 5 briefs x 3 listeners = **15** |
| Judgment unit | one A/B choice per listener per brief, comparing the set of 3 takes from each arm |
| Primary band, 12-15 | directional signal for the skill on this model and these briefs |
| Primary band, 9-11 | inconclusive; no claim |
| Primary band, 0-8 | no superiority claim; the skill did not beat the baseline |
| Secondary analysis | round 1 + round 2 pooled, n=30, exact one-sided binomial, alpha 0.05 |

Round 1 and round 2 use the same model, the same two arm prompts and the same
shape. Pooling is therefore pre-specified as a secondary analysis, not a rescue
after the fact. If the two rounds disagree, report them separately first.

## 2. Briefs (frozen)

New themes. Same five lanes and bar counts as round 1, no recycled topic, image
or rhyme set. Copy these verbatim into the generation harness.

**B01 - storytelling, 16 bars**
> Schreib einen 16er Deutschrap-Storytelling-Part bei 90 BPM. Ich-Erzähler, eine
> konkrete Begegnung in der letzten Straßenbahn, zurückhaltende Sprache. Kein
> Gangster-Kostüm, keine moralische Schlussfolgerung. Der Erzähler will nur noch
> nach Hause; die Begegnung muss diese Entscheidung verändern.

**B02 - technical boom-bap, 8 bars**
> Schreib acht Bars technischen Deutschrap bei 90 BPM. Baue mindestens einen
> klaren mehrsilbigen Reim und einen zweiten, davon unterscheidbaren Reimtyp
> (Binnen- oder Endreim) ein. Thema: ein Streit um eine Nebenkostenabrechnung, die
> hinten und vorne nicht aufgeht. Die Sätze müssen auch ohne Beat natürliches
> Deutsch sein. Markiere die Reimstellen, die lexikalische Betonung und die
> tatsächlich übereinstimmenden Lautfolgen.

**B03 - battle with a real angle, 8 bars**
> Schreib acht Battle-Rap-Bars gegen jemanden, der online ein Leben inszeniert,
> das er nicht führt, und für Applaus nichts riskiert. Keine Gewaltandrohung,
> keine leeren Beleidigungen. Der letzte Zweizeiler soll den Angle zuspitzen.

**B04 - sparse trap hook, 4 lines**
> Schreib einen kurzen, melodisch rappbaren Deutschrap-Hook mit vier Zeilen. Eine
> wiederholte Zeile ist ausdrücklich erwünscht. Thema: die Koffer stehen seit
> Wochen unausgepackt im Flur. Keine Reimpflicht.

**B05 - grounded portrait, 8 bars**
> Schreib acht Bars als beobachtendes Porträt einer Person nach der Frühschicht in
> einer Großküche. Keine Kriminalität, keine Markennamen, kein künstlicher
> Dialekt. Die Person soll durch Handlung und Wortwahl erkennbar werden.

## 3. Arms and generation

Both arms use the same model, the same brief, a fresh empty working directory, a
fresh archived session and the same wrapper. The only deliberate difference is
the paragraph above the brief. Both prompts are copied verbatim from round 1.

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

- 5 briefs x 2 arms x 3 takes = **30 samples**. Keep every sample.
- Do not re-run a sample because it is weak. Re-run only a slot that produced no
  usable answer, and record the attempt count.
- Record the model, provider, skill commit, date, exact prompt and attempt count
  in `run-meta.json`.
- Do not select the best take. All three go into the pack.

## 4. Extraction and packs

The automatic `lyrics_only` regex stays withdrawn. Extraction is **scripted with
a required human sign-off**:

- A script reads each sample, prefers the fenced lyric block, and removes
  headings, rhyme tables, stress marks, IPA and agent notes. It never adds,
  reorders or rewrites a word.
- Stress capitals are normalised (`beTROgen` -> `betrogen`); ordinary German
  capitalisation stays.
- Each sample must yield the expected line count (B01 16, B02 8, B03 8, B04 4,
  B05 8). A sample that fails the count is flagged and cleaned by hand with the
  deletions recorded. No guessing.
- The ledger stores raw SHA-256, clean SHA-256, line count, extraction method and
  every deleted line. The raw sample stays untouched.

Packs:

- one file per listener, containing instructions, the five briefs, Set A, Set B
  and an answer block at the end;
- **brief order rotated** per listener (T04 1-2-3-4-5, T05 3-4-5-1-2, T06 5-1-2-3-4)
  so fixed order is no longer a confound;
- the A/B side assigned by a balanced random draw from a private seed: every
  brief splits 2/1, every listener splits 2/3 or 3/2, overall 7/8 or 8/7;
- the three takes inside a set shown in random order;
- no arm labels, no model names, no checker output.

The key records the seed, the side per judgment, the shown take order and the
SHA-256 of the stimuli section of every pack. It is committed before any listener
sees a pack, and the date and hash are recorded in an amendment.

## 5. Listener protocol

Each listener gets exactly one file and returns that same file with only the
answer block edited. No hand-copying of choices, no retyping, no renaming.

The answer block is fixed:

```text
Listener: T04
B01: _
B02: _
B03: _
B04: _
B05: _
```

Optional, per brief: `B01 conf: 1-3` and `B01 reason: ...` (one line). The choice
is the judgment; the confidence and reason are secondary.

Before the session each listener confirms:

- native or near-native German;
- has not seen the round-1 packs, the briefs, the model outputs or this
  discussion;
- has not been told which arm is which;
- works alone, does not use AI, and does not discuss the packs with the other
  listeners before all three have returned.

`decode.py` refuses to score a listener whose file is incomplete, whose stimuli
section was edited, or whose declared `Listener:` code does not match the pack.
Missing stays missing; nothing is filled in.

## 6. Analysis

Primary (round 2 only):

- count how many of the 15 choices picked the Taktwerk set;
- report the per-brief and per-listener spread and the confidence split;
- exact one-sided binomial test against p=0.5, plus a 95% Wilson interval;
- apply the band above. 12/15 is the smallest count with p<0.05 at n=15.

Secondary (pre-registered):

- pooled 20/30 or more, exact one-sided binomial p<0.05, is the smallest pooled
  count that supports a directional signal. Report both rounds separately
  alongside the pooled number.
- high-confidence choices only, reported as a sensitivity check, not as the
  primary result.

Not allowed:

- no brief-level tuning from either round (round 1 already showed why: the
  W01/W03 split is one listener);
- no claim about rhyme, flow or native ear from page-only choices;
- no sales-copy quality claim from either round.

## 7. What each outcome means

| Round 2 | Pooled | Reading |
|---|---|---|
| 12-15 | 20-30 | Directional signal on this model and these briefs; commission a native-ear round before any claim. |
| 12-15 | under 20 | Round 2 points up, pooled does not clear the bar: inconclusive, no claim. |
| 9-11 | any | Inconclusive, no claim. |
| 0-8 | any | Replication of the round-1 null on new material: the skill is unproven on this model, stop spending on this design and fix the method or the material before another run. |

A null result is a limit on what this design can detect, not proof that the skill
cannot help. At n=30 only a preference of roughly 70% or more clears alpha 0.05.

## 8. Known limitations

- one model, five briefs, three listeners per round, page-only;
- 15 judgments are crossed, not independent observations; the stimulus unit is
  the brief;
- brief order is rotated, but fatigue and carry-over are not fully controlled;
- text only: no beat, no performance, no native ear;
- the skill arm is measured as shipped, including runs that load `SKILL.md` but
  not `references/rap.md`;
- this does not close the formal ten-run `rap.md` loading gate.

## 9. Checklist

- [ ] Briefs frozen and copied verbatim.
- [ ] Model pinned and recorded.
- [ ] 30 samples generated; all kept.
- [ ] Scripted extraction signed off; line counts match.
- [ ] Key built, hash committed; packs built from the key.
- [ ] T04-T06 confirmed the listener criteria.
- [ ] 15 choices collected as returned files; no discussion before all are in.
- [ ] Key hash verified before decode.
- [ ] Bands applied; both rounds reported; no brief-level tuning.

## 10. Amendments

### 2026-12-14T09:08:51+01:00 - key commitment (superseded before distribution)

The first commitment printed its seed in this file. That disclosed the A/B
mapping to anyone reading the repository, so the commitment was withdrawn
before any pack was sent (owner confirmed 2026-12-14: no listener had received
a pack). The packs built from it were destroyed and rebuilt below. The old
seed remains in git history; that is why the replacement uses a fresh seed
that is never printed or committed.

All 30 samples were generated at `8b36c87` with no retry. The extraction ledger
is signed. No brief, band or judgment count changed.

### 2026-12-14T10:37:54+01:00 - rotated key commitment

The key was rebuilt from a fresh 128-bit seed drawn with `secrets` and never
printed. `key.json` has SHA-256
`12FDB5E85FF594204CBE5126472F18CC2FDC2D9FD0C9721310CE0FCAA421D60F`, recorded
in `blind-test-2026-12-r2/KEY.sha256`. The seed and the key file stay out of
the repository until all three returned files are in; this amendment and
`KEY.sha256` are the dated commitment. `make_packs.py` no longer prints the
seed and refuses to overwrite an existing key or packs without `--force`.
The packs were rebuilt once more while the pack builder gained ledger
enforcement, still before distribution; this hash supersedes the first
rotated commitment.

Balance: 8 skill-first, 7 baseline-first overall; every brief 2/1; T04 3/2,
T05 3/2, T06 2/3. Pack stimuli hashes:

- T04 `E4CBF6BAB65EC61FB313335023B9B602AE21537F3CD99479630CB7814D27E5C5`
- T05 `B4DE10606044F179EA3283C573C9F0BE6C6482DDE43EE9FD2CE3D09BA5FFFCCD`
- T06 `B6AC52B921139AB784F21B9B432CD347A6D81D35595117E3C6F44827F1CF847D`

A synthetic all-B dry run decoded against this key and hash before
distribution. No brief, band or judgment count changed.

### 2026-12-14 - answer-only fallback, before distribution

If a listener cannot edit and return the file, they may reply with only the
answer block: the `Listener:` line and the five choices. `decode.py` refuses
such a reply unless `--allow-answer-only` is passed, records
`stimuli_verified: false` for that listener, and the result reports which
listeners returned files and which returned answer blocks. The choices must be
the listener's own text; the facilitator does not retype them. File mode stays
the default because it also proves the stimuli were not edited. No listener had
seen a pack when this was added.

### 2026-12-14 - answer-block example codes corrected

The example in section 5 used round-1 codes (`W01`...`W05`) that the round-2
parser rejects. Corrected to `B01`...`B05`. Documentation correction only; the
packs already contained the correct codes.

### 2026-12-22 - optional listener input page, before distribution

No listener has received a pack yet (HANDOVER, 2026-12-22). To remove manual
markdown editing, each listener pack may be accompanied by a self-contained
HTML page (`T04.html`-`T06.html`, generated locally from that listener's own
pack by `.github/eval/pilot/r2/make_listener_page.py`). The page shows the same
instructions, eligibility confirmation, briefs, sets and takes, collects the
same five A/B choices and the same optional `conf` (1-3) and one-line `reason`
fields, and produces that listener's `T04.md` with only the answer block
filled (or only the answer block for the existing answer-only fallback). The
stimuli section stays byte-identical; the returned file is decoded by the
unchanged `decode.py` against the same key and hashes. The HTML embeds that
one listener's stimuli and is sent privately to that listener only; it is
never published or committed while round 2 is uncollected. No brief, arm,
judgment count, band, key or analysis changed; the markdown pack remains the
fallback and may be sent instead.

Record any further change here with date and reason. A change to the briefs or the
bands restarts the affected part.
