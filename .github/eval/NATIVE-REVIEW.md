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

Two limitations apply to every record in this packet:

- **Page-only reads are page views.** A page-only return certifies nothing about
  beat fit, breath, timing or delivery. On the page, "Betonung / Sprechbarkeit"
  means word stress and sayability only.
- **Recruitment and independence.** All independent records so far were
  recruited through the owner's personal circle. Independence is self-declared
  and unaudited; social-desirability and selection bias remain uncontrolled
  limitations.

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
finding, not a tie-breaker. Record role, region/variety and read mode for every
item; the page warns before export if reviewer code, role, region, independence
or a done item's read mode is missing (export stays possible, blanks stay
visible and must be recorded as not recorded, never inferred silently).

Reviewers judge in their own words. AI may help only to write down or format
the reviewer's own verdicts, and the reviewer declares this in the export
(`writeUpHelp`). AI-generated opinions, LLM judges, TTS and synthetic voices do
not count as reviewer evidence. Do not review each other's sheets before
submitting.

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
(still/laut/gerappt), four quick verdicts (natural German, stress/sayability,
rhyme label or rhyme design, sense) and one note per text. Each verdict offers
`passt` / `hakt` / `falsch` / `weiß nicht` (`uncertain`) so a reviewer can stay
neutral instead of guessing. Passages show line numbers; "Reime &
Annotationen" reads "Reimklang / -design (keine Annotation)" on items without
formal rhyme annotations. The detailed questions and annotation checks sit in
a collapsed help block; progress saving and JSON/text export stay local. The
primary **"Antworten teilen / senden"** button opens the device share sheet
(Web Share API) when available so the reviewer can hand the answer text to
their mail, chat or Discord app; cancelling sends nothing, and if sharing is
unavailable or fails the button falls back to copying the answer text (the
separate copy and JSON download stay available). Answers leave the browser
only when the reviewer chooses a destination. The export JSON keeps the v2
schema and adds `pack` (`full` or `a`–`g`), `pageRevision` (`2026-12-29-r5` for
the current revision; earlier revisions were `2026-12-29-r4` pack G/UX,
`2026-12-23-r3` pack layout, `2026-12-23-r2` questionnaire and `2026-12-23`
errata) and reviewer
`writeUpHelp`; the
export confirms missing metadata or a blank read mode before downloading and
the filename includes the pack. CI checks the generated copy with `--check`
and `--self-test`. Do not send `RESULTS.md` or the audit files before
submission either.

**Quick packs (A–F from 2026-12-23; G added 2026-12-29; ca. 3–8 minutes).**
A reviewer does not have to read all eight items in one sitting. The same
generator builds seven standalone pages with the same v2 export schema,
reviewer fields, read-mode choice, four verdicts and optional note:

| Pack | Page | Items | Approx. |
|---|---|---|---|
| A | `native-review-quick-a.html` | Laufzettel + Rückgabe | 3 min |
| B | `native-review-quick-b.html` | Nicht rangehen + Spätschicht | 3 min |
| C | `native-review-quick-c.html` | Technik §1 + §2 | 3 min |
| D | `native-review-quick-d.html` | Kaliber | 4–5 min |
| E | `native-review-quick-e.html` | Zeugenzeile | 3–4 min |
| F | `native-review-quick-f.html` | Technik §6 | 3 min |
| G | `native-review-quick-g.html` | Kaliber + Zeugenzeile (die zwei offenen Texte, ein Formular) | 7–8 min |

Hosted URLs use the same base:
`https://mettbrot0815.github.io/taktwerk/native-review-quick-a.html` (etc.).
**Current priority (2026-12-29, pack revision r4): send pack G to a new independent
native reviewer.** One reviewer completing G supplies a full current-text
record for both Kaliber and Zeugenzeile from a single export, closing both
remaining gaps without opening D and E separately. The texts and questions are
unchanged from r3; this is a pack-layout + reviewer-UX revision only. Pack G
also pre-suggests a reviewer code (e.g. `G1`), offers role/region suggestions,
auto-marks an item done once "Wie gelesen?" plus all four verdicts are set, and
now leads with "Antworten teilen / senden" (device share sheet) with copy/JSON
fallback. Existing A–F links and old returns remain valid.
Send one pack link per person; a pack export counts only for the items it
contains. Every item still needs three independent reviewer records, and every
return is labelled by read mode (`still` page / `laut` spoken / `gerappt`
rapped); a page-only return never becomes a performance claim. The full
eight-item page stays available for reviewers willing to do the whole packet.
Quick packs close individual fixture rows only; they do not satisfy the
`HANDOVER.md` quality gate (10–12 fixed current-skill outputs, human
read-aloud/rap primary), and AI/LLM/TTS inputs never count toward coverage.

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
- Is `mir wird davon flau` something this speaker would say in 2026, or does
  it sound too soft/set for the trap register?
- Is the unopened bank letter a second pressure point or an unrelated prop?

**Spätschicht (street portrait)**
- Does the camera movement (kiosk → bus → kiosk) read as one scene?
- Is `Über dem Kiosk brennt noch Licht, die Straße bleibt still` a real closing
  image or too quiet/soft a fade after the concrete observations?
- Do the last two line endings `aus` / `still` form a rhyme or an assonance, or
  neither?

**Technique annotations**
- Is `Spalte / halte` a defensible two-syllable internal rhyme on `/altə/`?
- Are `Offene Posten / doppelte Kosten` a clean two-syllable internal rhyme on
  `[ɔstn̩]` (both short open /ɔ/), not a non-rhyme? (Corrected 2026-12-15 from
  the earlier false non-rhyme claim.)
- Is `kalkuliert / notiert` correctly called a one-syllable rhyme?
- Is the refusal to count `rausgerechnet / angerechnet` as a primary-stress
  rhyme correct, given that the shared `-gerechnet` is fully pronounced and
  secondary-stressed while the main stresses fall on different prefixes?
- Do the capitalised stress sketches match where you actually put the stress?

**Kaliber and Zeugenzeile**
- Which lines would you cut first, and why?
- Does `Kaliber` end on an image that has been prepared, or on a surprise prop?

## 6. Recording form

Copy one row per item per reviewer. Use `pass`, `concern`, `fail` or
`uncertain` ("weiß nicht") for each dimension; add the exact line. Never infer
a missing value: a blank stays "not answered".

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
- Intake of returns: keep each export verbatim as received, one file per
  export; supplements stay separate; a later whole export from the same code
  replaces an earlier one only with a dated note in the entry. Missing
  metadata is recorded as not recorded and never inferred silently; an explicit
  inference (e.g. "unspecified (field blank; seven other items page)") must say
  that it is one and what it is based on.
- When quoting coverage, keep the qualifiers: three independent records, one
  metadata-incomplete free-text record with AI-assisted write-up,
  page/unspecified-read only, concerns open, no performance claim. Do not
  shorten this to "three native reviewers" or "native-reviewed".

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
- Instrument revision 2026-12-23 (page revision `2026-12-23`, **no lyric text
  changed**): (a) Spätschicht question 3 now asks about the actual last couplet
  `aus` / `still`; the former `aus / auf` pair is absent from the item and was
  withdrawn (T66's table note and the R-2026-12-20 record had confirmed that
  absent pair; r369 gave no answer on it); (b) the Laufzettel annotation now
  names the actual last couplet `Stichwort / nicht` (was `Stichwort / wer du
  bist`); (c) the Technik §2 heading is now `Ein einsilbiger Reim ...` (was
  `mehrsilbiger`, contradicting the example) and the fixture §2 heading is
  aligned; (d) the Technik §6 `-gerechnet` annotation now says full-vowel /
  secondary-stressed instead of "unbetont" (the no-primary-rhyme ruling is
  unchanged); (e) UI labels: "Betonung / Sprechbarkeit" (was "Flow"),
  unannotated items show "Reimklang / -design (keine Annotation)"; (f) export
  adds `pack`, `pageRevision`, `writeUpHelp`, the filename includes the pack,
  missing metadata or a blank read mode triggers a confirm, and passages show
  line numbers; (g) Pack C is labelled 6–8 minutes; (h) the AI write-up rule,
  the page-only limits and the owner-circle recruitment limitation are stated
  on the page and in this protocol. Existing human returns are unchanged and
  remain the records as returned; confirmations of the withdrawn `aus / auf`
  wording do not validate the current last couplet. Any question/annotation
  edit is an instrument change and is recorded as such, not as a lyric change.
- Questionnaire revision `2026-12-23-r2` (no lyric text change; page revision
  `2026-12-23-r2`): compound questions were split into single questions
  (Technik §1+§2 4→5, including the §2 pair as its own question; Technik §6
  4→6, separating rhyme annotations and stress sketches; Kaliber 3→4,
  separating speaker/change from the prepared-vs-surprise question; Zeugenzeile
  3→5, separating speaker/topic from change and rhyme perception from the
  unrhymed-stretch question). IPA/jargon removed from question text (details
  stay in the collapsed annotation block); the Nicht-rangehen "dated?" question
  now asks about register fit. The reviewer page adds a neutral `weiß nicht`
  (`uncertain`) verdict button; v2 schema-compatible (new allowed value
  `uncertain`, additive). Existing human returns and batch-1/2 prompts keep
  their earlier wording.
- Pack layout revision `2026-12-23-r3` (no lyric or question-text change;
  page revision `2026-12-23-r3`): quick pack C was split into **C** (Technik
  §1 + §2, ~3 min) and **F** (Technik §6, ~3 min), giving six quick packs
  A–F; header links and `NATIVE-REVIEW.md` §3 updated. The old two-item C
  page (6–8 min) is replaced; no quick-pack returns existed.
- Pack layout + reviewer-UX revision `2026-12-29-r4` (no lyric or
  question-text change; current repo state v5.27.1; page revision
  `2026-12-29-r4`): added quick pack **G — Kaliber + Zeugenzeile** (the two
  items that still need one full independent current-text record each) as a
  single combined form/export (~7–8 min); header links, §3 table and the
  owner-side invitation/tracker updated. Reviewer page ease-of-use changes:
  pack-specific reviewer-code placeholder (e.g. `G1`), role/region suggestion
  lists (free text still allowed), automatic "fertig" marking once read mode
  and all four verdicts are set (the manual checkbox stays available), and the
  copy-text return made primary with JSON remaining available. Existing
  returns and A–F evidence are unchanged; this adds no reviewer record or
  coverage claim.
- Reviewer-UX revision `2026-12-29-r5` (no lyric or question-text change;
  page revision `2026-12-29-r5`): added primary "Antworten teilen / senden"
  button using Web Share (`navigator.share`) where available; when sharing is
  cancelled nothing is sent, when unavailable/failed it falls back to copying
  the text; "Antworten als Text kopieren" and JSON download remain. Existing
  returns and links unchanged; no server, upload or reviewer record added.
- Coverage wording guardrail: whenever the six items' count is quoted, keep
  the qualifiers - three independent reviewer records, one metadata-incomplete
  free-text record with AI-assisted write-up, page/unspecified-read only,
  concerns open, no performance claim. Do not shorten this to "three native
  reviewers" or "native-reviewed".

Until section 8 changes, every passage in `.github/eval/fixtures/rap-examples.md`
and `.github/eval/fixtures/rap-technique-examples.md` stays an **editorial
candidate**. None is shipped with the skill.
