# Native German review packet

Instructions and a recording form for the independent native review that the
German rap examples still lack. Nothing in this file is a result. It is the
packet a reviewer works through, so that a later `RESULTS.md` entry can name a
person, a date and a verdict instead of an assumption.

## 1. What this review can and cannot certify

What it can establish, if three independent reviewers agree:

- Whether a line is idiomatic spoken German for its stated register and variety.
- Whether the intended lexical stress is the stress a native speaker actually
  puts on the word.
- Whether a claimed rhyme, assonance or non-rhyme label is correct in ordinary
  pronunciation.
- Whether the explanation of a line matches what a listener hears.

What it cannot establish, even with three reviewers:

- Beat fit, pocket, breath and timing. Those need a read at the stated BPM and,
  ideally, a recorded performance. A page-only review is labelled page-only.
- That the skill reliably produces this quality. That is the evaluation suite's
  job (`.github/eval/GERMAN-RAP-QUALITY.md`), not this packet's.
- That any passage is "the best" German rap. The packet asks for defects and
  disagreements, not a ranking.

## 2. Reviewers

Minimum three independent reviewers. Independence means they did not write or
edit the passages, did not see how they were generated, and do not review each
other's sheets before submitting. The repository owner is not an independent
reviewer for any owner-authored or owner-edited item in this repository; owner
read-aloud/rap reviews are recorded separately as owner evidence and never
count toward the three independent reviewers. An independent reviewer must be
outside the writing/editing process. Any mix of these roles is acceptable;
record the role. A reviewer may cover one short quick pack (§3) instead of all
eight items; the minimum of three independent reviewer records applies **per
item**, not per person across the whole packet.

1. An active German rap listener who can judge scene, register and costume.
2. A German-language writer, rapper or editor.
3. A native German speaker outside the writing process.

DACH variety matters. Record where the reviewer is from and which variety they
judge in. A line that is wrong in one variety may be right in another; that is a
finding, not a tie-breaker.

Do not invent a reviewer, a name, a credential or a verdict. An unfilled row is
the correct state until a real person fills it.

## 3. Materials

Give the reviewer these files, unchanged, without the generation history:

| File | What to review | Items |
|---|---|---|
| `.github/eval/fixtures/rap-examples.md` | Four complete 8-bar passages and their craft notes | Battle `Laufzettel`, storytelling `Rückgabe`, trap `Nicht rangehen`, street `Spätschicht` |
| `.github/eval/fixtures/rap-technique-examples.md` §1, §2, §6 | Rhyme and stress annotations, and the technical boom-bap passage | Rhyme labels, stress sketches, the `-gerechnet` and `Posten/Kosten` rulings |
| `examples/example-de.txt` | Full song `Kaliber` | Idiom, hook, final image |
| `examples/example-de-rap-16.txt` | 16-bar `Zeugenzeile` render fixture | Idiom and end-rhyme design, not render behaviour |

Do not give the reviewer `.github/eval/fixtures/rap-examples-audit.md` or
`rap-fixture-audit.md` first. Those files contain the maintainer's own diagnosis
and would anchor the answer. Compare afterwards.

**Remote handout:** `docs/native-review.html`
(`https://mettbrot0815.github.io/taktwerk/native-review.html`) is generated from
the current fixture/example texts by `.github/eval/human/make_native_review.py`.
It presents the same eight items in a short local form: one read-mode choice
(still/laut/gerappt), four quick verdicts (natural German, stress/flow,
rhyme/annotations, sense) and one note per text. The detailed questions and
annotation checks sit in a collapsed help block; progress saving and
JSON/text export stay local. CI checks the generated copy with `--check` and
`--self-test`. Do not send `RESULTS.md` or the audit files before submission
either.

**Quick packs (2026-12-23, one text or two short texts each, ca. 3–5 minutes).**
A reviewer does not have to read all eight items in one sitting. The same
generator builds five standalone pages with the same v2 export schema,
reviewer fields, read-mode choice, four verdicts and optional note:

| Pack | Page | Items | Approx. |
|---|---|---|---|
| A | `native-review-quick-a.html` | Laufzettel + Rückgabe | 3 min |
| B | `native-review-quick-b.html` | Nicht rangehen + Spätschicht | 3 min |
| C | `native-review-quick-c.html` | Technik §1 + §2 and §6 | 4 min |
| D | `native-review-quick-d.html` | Kaliber | 4–5 min |
| E | `native-review-quick-e.html` | Zeugenzeile | 3–4 min |

Hosted URLs use the same base:
`https://mettbrot0815.github.io/taktwerk/native-review-quick-a.html` (etc.).
Send one pack link per person; a pack export counts only for the items it
contains. Every item still needs three independent reviewer records, and every
return is labelled by read mode (`still` page / `laut` spoken / `gerappt`
rapped); a page-only return never becomes a performance claim. The full
eight-item page stays available for reviewers willing to do the whole packet.

## 4. Procedure per item

1. **Silent read.** No notes yet. Say whether you know who is speaking and what
   changes.
2. **Read aloud at a natural speaking pace.** Mark the first line that sounds
   written rather than spoken.
3. **Rap it at the stated tempo** (90 BPM for the boom-bap items, 140 BPM
   half-time for the trap item). Mark where you run out of breath, where you
   move a stress to make it fit, and whether the rhyme still lands.
4. **Check the annotations last.** For every claimed rhyme, say the pair aloud
   and state whether the stressed vowel and everything after it correspond.
   Correct the label if it is wrong.
5. **Mark one best and one weakest line** with the reason. A reason like "sounds
   off" is not usable; name the word and the problem.

## 5. Questions to answer per item

These are the points the maintainers are least sure about. Answer them directly.

**Laufzettel (battle)**
- Is `Du kommst mit deinem Lebenslauf, als wär er ein Beleg` a sentence a
  rapper would say, or does it still read as written German?
- Does `wenn der Beat kurz aussetzt, weißt du nicht, wer du bist` land on first
  hearing, or does it need the craft note?
- Is `Angst, die sich verkleidet und im Türrahmen steht` a live image or a
  familiar personification?

**Rückgabe (storytelling)**
- Is the physical sequence (nameplate, key, footsteps, letter, stairs) followable
  without the craft note?
- Is `Sie öffnet erst, als ich die Haustür hinter mir hab` a natural spoken
  sentence, and does it carry the decision?
- Are `April / Müll` and `warm / Flur` correctly called non-rhymes, and
  `Brief / schrieb` correctly called imperfect?

**Nicht rangehen (trap)**
- Does the repetition build pressure, or does it read as filler on the page?
- Is `mir wird davon flau` something this speaker would say in 2026, or is it
  dated?
- Is the unopened bank letter a second pressure point or an unrelated prop?

**Spätschicht (street portrait)**
- Does the camera movement (kiosk → bus → kiosk) read as one scene?
- Is `Über dem Kiosk brennt noch Licht, die Straße bleibt still` a real closing
  image or too quiet/soft a fade after the concrete observations?
- Is `aus / auf` correctly labelled assonance rather than end rhyme?

**Technique annotations**
- Is `Spalte / halte` a defensible two-syllable internal rhyme on `/altə/`?
- Are `Offene Posten / doppelte Kosten` a clean two-syllable internal rhyme on
  `[ɔstn̩]` (both short open /ɔ/), not a non-rhyme? (Corrected 2026-12-15 from
  the earlier false non-rhyme claim.)
- Is `kalkuliert / notiert` correctly called a one-syllable rhyme?
- Is the refusal to count `rausgerechnet / angerechnet` as a rhyme correct,
  given that the stress falls on different prefixes?
- Do the capitalised stress sketches match where you actually put the stress?

**Kaliber and Zeugenzeile**
- Which lines would you cut first, and why?
- Does `Kaliber` end on an image that has been prepared, or on a surprise prop?

## 6. Recording form

Copy one row per item per reviewer. Use `pass`, `concern` or `fail` for each
dimension; add the exact line.

| Item | Reviewer | Role / region | Date | Natural German | Stress / sayability | Rhyme label correct | Meaning follows | Read | Best line | Weakest line | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Laufzettel | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |
| Rückgabe | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |
| Nicht rangehen | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |
| Spätschicht | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |
| Technique §1, §2 | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |
| Technique §6 | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |
| Kaliber | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |
| Zeugenzeile | — | — | — | — | — | — | — | page / spoken / rapped | — | — | — |

## 7. How the result is recorded

- Write the verdicts into `.github/eval/RESULTS.md` under a dated native-review
  heading, with reviewer role and region but without private contact data.
- Report disagreement as disagreement. Two reviewers passing a line and one
  failing it is not a pass; it is a finding with a line reference.
- Any line that a reviewer fails on natural German goes back to
  `.github/eval/fixtures/rap-examples.md` for a rewrite, and the rewrite is re-reviewed. Do
  not fix the annotation to match a bad line.
- Count only independent non-owner reviewers toward the threshold; keep owner
  read-aloud/rap evidence separate and label it as owner evidence.
- Only after three independent reviewers have returned verdicts may a passage
  be described as native-reviewed, and only for the dimensions actually
  covered. A page-only review never becomes a performance claim.

## 8. Status

- Packet prepared: 2026-12-11.
- Reviewer 1 is the repository owner (native German speaker; Standarddeutsch,
  North/Middle German colouring); owner read-aloud/rap review on 2026-12-15
  covered all eight items. It is recorded as **owner evidence, not independent**
  for any item (owner-authored/owner-edited material) and does not count toward
  the three-independent-reviewer threshold (corrected 2026-12-23).
- Independent reviewers recruited: **3 of minimum 3 records** — reviewer code
  T66 (Hörer; Standarddeutsch) returned all eight items on 2026-12-22 (review
  dated 2026-12-20), self-declared independent (`Unabhängig: ja`; note
  verbatim `NEIN NIE!`), **silent page read only** (`still gelesen`, no
  read-aloud or rap). T66 confirmed on 2026-12-22 that `Kaliber` and
  `Zeugenzeile` were first reviewed on the pre-revision text and then returned
  current-text answers to the three detailed questions for both items
  (supplements in `RESULTS.md`; partial - quick verdicts not re-entered).
  Reviewer code r369 (Hörer; Frankfurt) returned all eight items on 2026-12-23
  by JSON export (review dated 2026-12-23), self-declared independent
  (`independent: true`; note `nein`), **silent page only** (`readMode: page`
  on seven items; field blank on Technik §1 + §2), no read-aloud or rap; no
  `fail` given. `R-2026-12-20` (code assigned; free-text return dated
  2026-12-20, recovered 2026-12-23) covers all eight items; the owner
  confirmed the reviewer used AI only to write down his own verdicts; role,
  region/variety, read mode and self-declared independence were not recorded.
- Verdicts recorded: owner review, T66, r369 and R-2026-12-20; findings in
  `RESULTS.md` under the 2026-12-15, 2026-12-20, 2026-12-22 and 2026-12-23
  native-review headings, with T66 supplements for Kaliber and Zeugenzeile.
  Coverage: the six unchanged items (Laufzettel, Rückgabe, Nicht rangehen,
  Spätschicht, Technique §1/§2, Technique §6) have **3 of 3 independent
  reviewer records** at the page/unspecified-read level (T66 and r369 silent
  page-only; R-2026-12-20 free-text, read mode not recorded); concerns remain
  open. `Kaliber` and `Zeugenzeile` have r369 + R-2026-12-20 = **2 full
  current-text records** plus T66's partial supplement; each needs one more
  full independent non-owner reviewer on current text (or T66's quick verdicts
  re-entered). Owner R1 is not counted. No independent read-aloud/rap
  performance evidence exists for any item; no passage is certified for
  performance or as a quality gold standard.
- Availability ceiling (owner, 2026-12-23): no further independent native
  reviewers are available for now. The fixture packet is closed at this level:
  six items have 3 of 3 independent page/unspecified-read records with open
  concerns; `Kaliber` and `Zeugenzeile` have 2 full + T66 partial and stay below
  the three-full-verdict threshold; no independent read-aloud/rap evidence
  exists. TTS, synthetic voices, LLM judges and maintainer re-reads do not
  substitute for a native reader. The quality gate in `HANDOVER.md` (10–12
  fixed current-skill outputs, read-aloud/rap primary) remains unmet until new
  human reviewers exist.
- Text revisions after reviewer 1 (2026-12-15): `Laufzettel` lines 1 and 8,
  `Spätschicht` line 8, `Kaliber` lines 21 and 30, `Zeugenzeile` line 21.
  The revised lines await native recheck; `Laufzettel` line 1 still reads
  written to T66; old text stays in git history (`d9274f7`).
- Online handout ready: `docs/native-review.html` generated by
  `.github/eval/human/make_native_review.py`; CI covers `--check` and
  `--self-test`. Simplified 2026-12-20: four quick verdicts, optional
  strongest/weakest line and one note per text; detailed questions and
  annotation checks collapsed as optional help (export schema version 2).
  Fixed 2026-12-23: the reviewer-facing page is German-only; `Technik §1 + §2`
  and `Technik §6` show only the German passages (not the raw English fixture
  notes), with German rhyme claims and stress sketches in the collapsed help
  block; English Suno metadata lines are omitted and section tags translated.
  Quick packs A–E added 2026-12-23 (see §3); same texts, same schema, separate
  browser storage per pack. No fixture or lyric change.

Until section 8 changes, every passage in `.github/eval/fixtures/rap-examples.md`
and `.github/eval/fixtures/rap-technique-examples.md` stays an **editorial
candidate**. None is shipped with the skill.
