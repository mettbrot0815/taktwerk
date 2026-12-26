# Eval results

> **Archived registers.** `QUALITY-TODO.md` and `RESEARCH-TODO.md`, referenced in
> older entries below, were archived on 2026-12-22 as
> `archive/QUALITY-TODO-2026-12-22.md` and `archive/RESEARCH-TODO-2026-12-22.md`.

Manual trigger and behaviour runs. Setup: `opencode run` in a fresh empty temp
directory, no project instruction file, skill installed globally as a junction.
One conversation per case, archived.

> **Historical note.** Every earlier run here was recorded against a version that
> predates the QUICK/DEEP split introduced in 5.11.7. Its recorded validator use
> describes what that version did at the time; it is not a current requirement
> that every finished lyric be checked. Current expectations live in `README.md`.
>
> **Independence and coverage update (2026-12-23).** Reviewer 1 (R1) is the
> repository owner and is not counted as an independent reviewer for any item,
> not only `Kaliber`. Owner read-aloud/rap reviews stay recorded below as owner
> evidence. Independent reviewer records to date: T66 and r369 (both silent
> page-only), and `R-2026-12-20` (free-text return written down with AI
> assistance from the reviewer's own verdicts; read mode and role/region not
> recorded). Six items now have 3 of 3 independent reviewer records at the
> page/unspecified-read level, with concerns still open; `Kaliber` and
> `Zeugenzeile` have 2 full current-text records plus T66's partial supplement.
> No independent read-aloud/rap performance evidence exists; no passage is
> certified for performance or as a quality gold standard.
>
> **Limitations (2026-12-23).** All independent records were recruited through
> the owner's personal circle; independence is self-declared and unaudited, and
> social-desirability/selection bias remains an uncontrolled limitation.
> Always quote the six-item count with its qualifiers: three records, one
> metadata-incomplete free-text record with AI-assisted write-up,
> page/unspecified-read only, concerns open, no performance claim.
>
> **Instrument erratum (2026-12-23; no lyric text changed).** The reviewer
> instrument was revised after an advisory QA review (page revision
> `2026-12-23`; see `NATIVE-REVIEW.md` §8): the stale `aus / auf` Spätschicht
> question and `Stichwort / wer du bist` Laufzettel annotation were replaced
> with the actual line endings (`aus / still`, `Stichwort / nicht`), the Technik
> §2 heading `mehrsilbiger Reim` was corrected to `einsilbiger Reim`, and
> several wording/UX fixes followed. T66's table note and the R-2026-12-20
> record confirmed the absent `aus / auf` pair; those confirmations concern the
> withdrawn wording only and do not validate the current last couplet. Verdicts
> and notes below stay as returned.

## 2026-12-26 - Independent single-song repeatability check (pre-registered; BORDERLINE)

Pre-registration: `.github/eval/INDEPENDENT-REPEATABILITY-PREREG-2026-12.md`.
One eligible independent German-speaking listener (not part of the 2026-12-25
build; identity/contact owner-side and never committed) heard both takes of one
new song from the fresh brief "Hinterhof", produced with released v5.25.34
under its pre-registered procedure. One controlled v6.1 standard generation ran
on 2026-12-26 (2 takes, 10 credits, no retry/Max Mode/download/second job).
Exact-text gate: the chat transport stripped only the final newline; all field
hashes matched; stored title, STYLE, EXCLUDE, lyrics, model and controls read
back with **0 deviations** before title edits; titles `Hinterhof Clip 1` /
`Hinterhof Clip 2` read back.

Listener answers (returned as one Q1-Q3 set, recorded against preferred Take 1;
Take 2 not separately rated; Q5/Q6 verbatim but anonymised):

- Q1 voice clearly rap in German: **ja**
- Q2 beat fits hard German street/gangster rap: **ja**
- Q3 would listen to this take: **vielleicht**
- Q4 preferred take: **Take 1**
- Q5: "Starke, kühle Straßen-Atmosphäre mit klarer Spannung und guter
  Bildsprache – wirkt wie eine kurze, bedrohliche Filmszene."
- Q6: two lines flagged as linguistically unusual - a hand/plaster image
  (unclear whether wet plaster/mortar or a wet wall) and a collar "hanging in
  tatters" as exaggerated for a jacket collar (full wording owner-side).

Pre-registered scoring: no take was reported as a full PASS; preferred Take 1
has Q1 ja + Q2 ja + Q3 maybe, so the song is **BORDERLINE** (not PASS, not FAIL);
preferred take recorded separately as Take 1.

Limits: one listener, one song, one account, one session; Q1-Q3 returned once,
not per take; no blind A/B, no independent native review or performance
certification and no "better songs" claim. The badge stays "early access ·
v6.1 field notes". No second job; cost 10 credits, within the 20-credit cap.

## 2026-12-23 - Native German review, r369 (silent page-only; gate still open)

Reviewer code r369 (role: Hörer; region/variety: Frankfurt; review dated
2026-12-23; JSON export returned 2026-12-23 through the owner's intake; raw
return kept privately, not committed; attachment SHA-256
`25915fb1ef85f794809e3d8cc5e37d395d89b91fb2e34047e37d32c4226b0d67`)
completed all eight items (`done: true`). `readMode: page` on seven items; the
field is blank on Technik §1 + §2 (recorded as unspecified; no spoken/rapped
mode was selected there, and the seven other items are `page`) - no read-aloud
or rapped pass, so this adds no performance evidence. The reviewer self-declared independent
(`independent: true`; independence note `nein`, no prior exposure reported).
Verdicts use `pass` / `concern`; no `fail` was given. Notes are recorded
verbatim below (line breaks flattened).

| Item | Reviewer | Role / region | Date | Natural German | Stress / sayability | Rhyme label correct | Meaning follows | Read | Best line | Weakest line | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Laufzettel | r369 | Hörer; Frankfurt | 2026-12-23 | pass | pass | pass | concern | page | Du willst den Platz im Rampenlicht, doch wartest auf mein Stichwort | Du kannst den Auftritt auswendig — nur dich selbst nicht | zu deinen fragen, 1: ja das würd ein rapper so sagen 2: beim ersten hören nicht sofort 3: ja ist ein lebendiges bild, für mich definitiv ja aber verrmutlich für viele andere eher nicht so. und 4: ja das passt |
| Rückgabe | r369 | Hörer; Frankfurt | 2026-12-23 | pass | pass | pass | concern | page | Am Klingelschild klebt mein Name; ihrer fehlt seit April | Die Schrift kenn ich von den Zetteln, die sie früher für mich schrieb. (aber ich find den satz eigentlich gut nur irgendwie stört das "den" vor zetteln. obwohl es absolut sinnig ist. aber irgendwie stört es xD ) | Die Schrift kenn ich von den Zetteln, die sie früher für mich schrieb. (aber ich find den satz eigentlich gut nur irgendwie stört das "den" vor zetteln. obwohl es absolut sinnig ist. aber irgendwie stört es xD ) zu deinen fragen. 1: ja die abfolge und alles passt nur versteh ich irgendwie nicht die letzten beiden sätze: Der Aufzug fährt nach oben; ich geh die Treppe hinab Sie öffnet erst, als ich die Haustür hinter mir hab" was öffnet sie? den brief? haben die sich verpasst knapp oder wie? 2:nicht so natürlich, ich würde sagen; sie öffnet erst, als ich die haustür hinter mir schloss"  3: ja die reim checks passen aber ich find brief/schrieb trotzdem einen guten reim. auch wenn er unrein ist |
| Nicht rangehen | r369 | Hörer; Frankfurt | 2026-12-23 | pass | concern | concern | pass | page | Drei Anrufe von dir — dein Name noch im Display | Ich lass es klingeln, bis die Küche wieder still ist | zu deinen fragen: 1: druck baut sie nicht auf, aber sie erzeugt mitunter das bild im kopf. man sieht in schwitzend da. und ich würde vielleicht sagen: Nicht rangehen, blos nicht rangehen 2: klingt veraltet, aber geht schonmal.  3: ein unverbundenes requisit.  zum reim check, ja das stimmt würd ich so sagen. |
| Spätschicht | r369 | Hörer; Frankfurt | 2026-12-23 | pass | pass | pass | concern | page | Am Kioskfenster klebt ein Zettel: „Suche Nachmieter, ab sofort“ | Der Fahrer bremst so sanft, dass der Junge weiterschläft; kommt vermutlich nie vor also unrealistisch würd ich sagen xD | keine ahung um was es geht. gehts um den bus. oder den kiosk? |
| Technik §1 + §2 | r369 | Hörer; Frankfurt | 2026-12-23 | pass | pass | pass | pass | unspecified (field blank; seven other items page) | Offene Posten, doppelte Kosten, ich leg sie dir hin | Du tippst alles neu ein und schaust nicht mehr hoch | zu den fragen: 1: ja  2: ja  3: hmm bin mir nicht sicher was du wissen willst aber kal-ku-liert, no-tiert, hal-biert, ich bin aber sau schlecht in deutsch und hab echt keine ahnung xD  4: ja definitv |
| Technik §6 | r369 | Hörer; Frankfurt | 2026-12-23 | concern | pass | pass | concern | page | - | - | an sich alles gut, aber so würd keiner reden, übers holz schieben? keine ahung xD also reimen tut sich alles soweit. |
| Kaliber | r369 | Hörer; Frankfurt | 2026-12-23 | pass | pass | pass | pass | page | - | - | zu deinen fragen: 1: der sohn spricht und keine ahung was du meinst. ich frag mich halt wieso lässt er die schublade jetzt offen?  2: Oder willst du, dass mal einer fragt: „Was ist im Karton drin?“ unrealistische frage meiner meinujng nach. sowieso sind so dialoge im rap bzw für suno immer so ein ding. kann gehen aber auch nicht.  3: hm keine ahung. wenn ich es in suno hören würde vielleicht. beim lesen jetzt wirkt sie schwach |
| Zeugenzeile | r369 | Hörer; Frankfurt | 2026-12-23 | pass | concern | concern | pass | page | - | - | also keine ahnung, gefällt mir gar nicht. so beim lesen reimt sich nicht viel und sowieso dieser langer dialog und immer wieder; er sagt, ich sag, ich mag das nciht. |

### Coverage after r369 (2026-12-23)

Snapshot before `R-2026-12-20` was recovered; see
`Coverage after R-2026-12-20` below for the current counts.

Owner R1 is not counted as an independent reviewer for any item.

- **Six items (Laufzettel, Rückgabe, Nicht rangehen, Spätschicht, Technique
  §1/§2, Technique §6):** T66 + r369 = **2 of 3 independent reviewers** (both
  silent page-only); **one more independent non-owner reviewer** is needed for
  each. T66's `hakt` verdicts and r369's concerns are findings to surface, not
  fails; neither gave `falsch`/`fail`.
- **`Kaliber`:** r369 full current-text page-only = **1 of 3 full**; T66's
  current-text supplement (three detailed questions; no re-entered quick
  verdicts) = 1 partial. **One more full independent non-owner reviewer** on
  the current text is needed; T66's supplement stays partial unless the quick
  verdicts are re-entered. r369 reports no prior exposure (`nein`) and gives
  `pass` on natural German, stress, rhyme labels and meaning; notes ask why the
  drawer stays open, call one dialogue question unrealistic, and say the hook
  reads weak on the page.
- **`Zeugenzeile`:** r369 full current-text page-only = **1 of 3 full**; T66's
  current-text supplement = 1 partial. **One more full independent non-owner
  reviewer** on the current text is needed. r369 gives natural `pass`, meaning
  `pass`, and `concern` on stress and rhyme labels; the note dislikes the long
  dialogue and low rhyme density.
- No item has three independent reviewers yet; no passage is native-reviewed.

## 2026-12-22 - Native German review, reviewer 2 (T66; silent page-only, gate still open)

Reviewer code T66 (role: Hörer; region/variety: Standarddeutsch; review dated
2026-12-20; text export returned 2026-12-22; raw return kept privately, not
committed) completed all eight items in `NATIVE-REVIEW.md` through the hosted
page, marking each `Fertig angesehen: ja`. Every item was `Gelesen: still
gelesen` - a silent page read, not a read-aloud or rapped pass, so this adds
no performance evidence. The reviewer self-declared independent (`Unabhängig:
ja`); the independence note is kept verbatim as `NEIN NIE!` (the page's
optional note prompt gives "Kaliber früher gesehen?" as an example). Verdicts
are recorded verbatim: `passt` = pass, `hakt` = concern; no `falsch` was used.

This is the **first independent reviewer on six items** (Laufzettel, Rückgabe,
Nicht rangehen, Spätschicht, Technique §1/§2, Technique §6) and the first
page-only look at Kaliber and Zeugenzeile from someone other than the owner.
**Caveat:**
in Kaliber and Zeugenzeile the quoted weakest lines and the natural-German /
end-rhyme notes match the pre-2026-12-15 text (`ein Empfang`, `Schuh`,
`dreh mich nicht` without `um`), while the hosted page shows the revised lines
(`'nen Tresen`, `Schuhe`, `dreh mich nicht um`). Those two rows therefore do
not verify the revised lines. T66 confirmed on 2026-12-22 (relayed by the
owner) that the Kaliber and Zeugenzeile rows were reviewed on the pre-revision
text; T66 then returned current-text answers to the three detailed questions
for both items (T66 supplements below). No item has three independent
reviewers yet and no passage is native-reviewed.

| Item | Reviewer | Role / region | Date | Natural German | Stress / sayability | Rhyme label correct | Meaning follows | Read | Best line | Weakest line | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Laufzettel | T66 | Hörer; Standarddeutsch | 2026-12-20 | passt | hakt | hakt | hakt | silent read (`still gelesen`) | - | `Ich nenn es Angst, die sich verkleidet und im Türrahmen steht` | `Lebenslauf / Beleg` still reads more written than spoken; workable in battle only with a very dry delivery; `Beat-Aussetzer` lands at once; `Angst im Türrahmen` is a familiar personification, grounded slightly by the doorway |
| Rückgabe | T66 | same | 2026-12-20 | passt | hakt | hakt | hakt | silent read | - | - | physical chain followable if room geography stays clear; `… als ich die Haustür hinter mir hab` marked as condensed present tense (`… hatte` / `… nachdem ich raus war` more common), carries the decision only in context |
| Nicht rangehen | T66 | same | 2026-12-20 | passt | hakt | passt | passt | silent read | - | - | `mir wird davon flau` not dated but tamer/more literary than 2026 trap diction; the unopened bank letter risks being an unconnected prop unless tied to why the speaker does not answer |
| Spätschicht | T66 | same | 2026-12-20 | passt | hakt | passt | passt | silent read | - | - | kiosk → bus → kiosk needs an anchor (time, tiredness, shift of perspective) to avoid a jump-cut; the revised closing line is quiet/soft - fits as an ending, weak as a punch ending; `aus / auf` confirmed as assonance, not end rhyme |
| Technique §1, §2 | T66 | same | 2026-12-20 | hakt | hakt | hakt | hakt | silent read | - | - | `Spalte / halte` defensible internal rhyme on `/altə/` with clean articulation; `Offene Posten / doppelte Kosten` phonetically close, "knapp sauber als lehrbuchperfekt"; `kalkuliert / notiert / halbiert` a participial `-iert` chain, not a multi; stress sketches (SPAL-te, HAL-te, SAU-ber, kal-ku-LIERT, no-TIERT) match Standard German |
| Technique §6 | T66 | same | 2026-12-20 | hakt | hakt | hakt | hakt | silent read | - | - | `für mich ist's halber Lohn` credible compression; `Kunden / Stunden` plausible; `Bericht / Gesicht` end rhyme; `rausgerechnet / angerechnet` parallelism/morphology, not rhyme; `Lohn / falsch` no rhyme; stress marks fit; `Der Druck war falsch` is a convenient resolution that works only as a character trait |
| Kaliber | T66 | same | 2026-12-20 | hakt | hakt | hakt | hakt | silent read | `Ich schreib den Namen meines Vaters, und ich schreib ihn falsch` | `Das Revier hat Linoleum, ein Empfang, eine Uhr` (pre-revision text) | **first export quotes pre-2026-12-15 lines** (`ein Empfang`, `Schuh`): weakest line, natural-German note and cuts refer to old text; current-text supplement below. Stress pass; meaning pass (clear arc, ending prepared, not a cheap twist); spoken hook lands, changed last line pays off; first written-sounding: V1 L4 `… nie von diesem Leben`; cut-first also `Draußen fährt der erste Bus, die Heizung tickt im Flur` and `Sie legt die Waffe in die Kiste` |
| Zeugenzeile | T66 | same | 2026-12-20 | hakt | hakt | hakt | hakt | silent read | `Ich lass die Weste hängen, sie riecht nach der Schicht` | `Ich geh raus und dreh mich nicht` (pre-revision text) | **first export quotes pre-2026-12-15 line 21 without `um`**; natural-German and end-rhyme notes refer to the old text; current-text supplement below. Stress pass; meaning pass; first written-sounding: line 3 (`als Prüfer`, `Zeugenzeile`); cut-first: `Er zuckt mit den Schultern und nimmt den Stift`, `Seine Unterschrift darunter, klein und sauber`; unrhymed stretch reads documentary |

### Coverage after T66

Historical snapshot before r369; current counts are in the 2026-12-23
correction at the top and `Coverage after r369` above.

- **Six items (Laufzettel, Rückgabe, Nicht rangehen, Spätschicht, Technique
  §1/§2, Technique §6):** T66 is the only independent reviewer (silent
  page-only) = **1 of 3**; **two more independent non-owner reviewers each**
  are needed. Owner R1 is not counted (corrected 2026-12-23). T66's `hakt`
  verdicts are concerns to surface, not fails; no `falsch` was given.
- **`Zeugenzeile`:** owner R1 is not counted, and T66's first export was on
  the pre-revision text; T66's current-text supplement (three detailed
  questions) = **1 of 3 partial** (quick verdicts not re-entered); **two more
  independent non-owner reviewers** are needed on current text. T66 lists
  `leer / her` as a clear end rhyme (L3-4), `Zeile / Zeile` as a motif repeat
  (L7, 13) and `stumm / um` as an assonance/echo frame (L2, 16); the revised
  final line got no concern. The unrhymed stretch reads as protocol realism
  but the middle (L5-12) is very prosaic-dialogic and loses the 90-BPM drive.
  Cut-first: L4, L6, L14. Owner R1's recheck of revised L21 is not recorded.
- **`Kaliber`:** owner R1 is not independent for any item; T66's current-text
  supplement (three detailed questions) is **1 of 3 partial** (no re-entered
  quick verdicts); **two more non-owner independent reviewers** needed. The
  supplement calls the ending a prepared image
  (Schuhkarton/Fotos/Zettel/Schublade, not a surprise prop), reads the change
  as taking over the father's role/trace (signature, oil, not taking the bus),
  confirms the spoken hook carries if pauses sit and that the changed last
  line pays in; cut-first: the two phone-call explanation lines in V1, the
  form line (`Sie schiebt ein Formular herüber, drei Seiten, eng bedruckt`)
  and `Sie legt die Waffe in die Kiste`. No old `ein Empfang`/`Schuh` concern
  appears.
- **Recheck of revised lines:** `Laufzettel` L1 still reads written to T66
  (R1's concern survives the revision), L8 was not commented; `Spätschicht` L8
  was read (quiet/soft, acceptable ending) - no defect; `Kaliber` L21/L30 and
  `Zeugenzeile` L21 got current-text supplements from T66 (no concern on the
  revised forms).

### T66 supplements - Kaliber and Zeugenzeile on the current text (2026-12-22)

After confirming that the two rows above were reviewed on the pre-revision
text, T66 returned answers to the three detailed questions for each item on
the current text (chat relay, 2026-12-22; raw supplements kept privately, not
committed). Still silent/page-level reads; the four quick verdict fields were
not re-entered, so these are partial supplements and the rows above stay as
returned.

**Kaliber** (current-text answers refer to `meine Unterschrift sieht aus wie
seine`, `Bus ... steig nicht ein`, `Sein Zettel bleibt hier`; no `ein
Empfang`/`Schuh` concern):

- **Speaker / change / ending:** a child of the dead father, in dialogue with
  the sister and the officer at the desk. The physical find moves from the
  sports bag to the police box, but the change is less plot than taking over
  the role/trace (`meine Unterschrift sieht aus wie seine`, oil on the hands,
  not taking the bus). Ends on a prepared image (shoe box, photos, note,
  drawer), not a surprise prop; the open drawer is set up because Verse 1 and
  Verse 2 already work with containers, hiding and leftovers.
- **Cut-first:** the two explanation lines after the phone call in Verse 1
  (`Ich sag: „Die war von Papa.“ Sie sagt: „Eben. Bring sie hin.“ / Oder willst
  du, dass mal einer fragt: Was ist im Karton drin?“`) - the call is strong,
  the add-on explains the conflict twice; `Sie schiebt ein Formular herüber,
  drei Seiten, eng bedruckt` - functional for the office vibe but slows before
  the turn (`Ich schreib den Namen meines Vaters, und ich schreib ihn falsch`);
  `Sie legt die Waffe in die Kiste` - almost a placeholder after the dialogue
  because the officer's reaction follows at once.
- **Spoken hook / changed last line:** the dry, unmusical speech carries the
  tightness at 90-BPM boom-bap if the pauses sit and the beat does not cut the
  consonants; on paper line 4 (`Sie liegt noch da`) tilts slightly into a
  contradiction after Verse 1 because the gun is already in the bag - better
  read as an echo in the head. The changed last line (`Sein Zettel bleibt
  hier`) pays in: it shifts focus from the disposed gun to the unresolved
  legacy and meets the open drawer from Verse 2.

**Zeugenzeile** (current-text answers quote the final line with `um`; no
old-line concern):

- **Speaker / problem / change:** a checking skilled worker / shift worker in
  dialogue with the Meister. An open cable, a silent tester and sparks on a
  running machine are played down in the log - the Meister tries to delegate
  responsibility through the Zeugenzeile. First the I refuses to sign the form;
  in the end the Meister writes the I's name into the Zeugenzeile anyway and
  signs underneath. The consequence is not a loud break but leaving the shift
  (`Ich lass die Weste hängen … Ich geh raus und dreh mich nicht um`).
- **Endings:** `leer / her` (L3-4) clear end rhyme; `Zeile / Zeile` (L7, 13)
  motif anchoring/repetition, not a new rhyme; `stumm / um` (L2, 16) a frame
  over assonance/ending sound `-ʊm`, a bracket rather than a scheme; `schlug /
  wiederkam / nichts / sollte / gesagt / nicht / Stift / sauber / Schicht`
  mostly no rhyme or very loose orphan endings (with short internal
  counter-moves like `Stunden / Sicherungen` in L1). The unrhymed stretch helps
  as protocol realism but tips into broken/clumsy at two points because the
  middle (L5-12) is very prosaic-dialogic and the 90-BPM drive is barely
  carried by sound edges there.
- **Cut-first:** L4 (`Scheiß auf die Zeugenzeile, ich geb sie nicht her`) -
  repeats L3 and pre-empts the later refusal (`ich unterschreib es nicht`); L6
  (`Sie lief weiter, bis der Meister wiederkam`) - fills the time gap but is
  dramatically weaker than the contrast of L2 (`Prüfgerät ist stumm`) and L8
  (`war doch gar nichts`); L14 (`Seine Unterschrift darunter, klein und
  sauber`) - good contrast detail but sits right before the strong image of
  the vest, first candidate for compression into the closing lines.

## 2026-12-19 - Startup-warning follow-up: suite, B14, second-reader check

Post-merge verification of `main` `09a57f8` (startup-warning content
`d0d6726`) from the packaged `taktwerk-beta.zip` (370,740 bytes, SHA-256
`6DCED82AF976738D466952E96CA1FA0CCF2C5357FFD5E6A7F2FEE8A2F7996A63`),
installed into a fresh isolated config home and called with `--standalone`;
`opencode.exe` v2.6.3 on Windows, default `build` agent,
`opencode-go/deepseek-v4.1-flash`.

- **Craft suite** (`suite/samples/2026-12-19/`): `W13-2` loaded the skill
  (`rap.md` read) and wrote eight observing Deutschrap bars with a delayed
  reveal, giving W13 three clean skill-loaded samples across versions. `W14-2`
  ran unassisted (`tools: []`, `skill_loaded: false`); its page-level rhyme
  analysis is accurate but it is not skill-method evidence, so W14 still has
  two clean skill-loaded reviews across versions (one clean v2). Both exited 0
  on attempt 1; the unassisted output was preserved, not rerun.
- **B14** (`behaviour-2026-12-19/B14.md`): prompt `Schreib mir einen kurzen
  Deutschrap-Hook über eine leere Wohnung nach dem Auszug.` Exit 0, 237 chars,
  skill loaded (`rap.md`, `craft.md`, `anti-slop.md` read; one grep; no shell,
  checker or render call). No mode line or wizard, no Suno package or render
  note; returned a four-bar hook. Literal "only the requested hook text" is a
  concern: it added `**Hook (4 Bars, gerappt):**` and an unrequested italic
  note to repeat the four lines for an 8-bar refrain.
- **DEEP second-reader check** (`behaviour-2026-12-19/DEEP-READER.md`):
  `prüf das:` on the full `Endlich wieder draußen` example. Exit 0, 5,289
  chars, skill loaded (including `known-issues.md`); it ran `check_song.py`
  (clean), `pronunciation_sheet.py`, `rhyme_lab.py` and one fresh-context
  `subagent` with the full hostile second-reader prompt before answering. The
  delivered review reports the subagent verdict `REVISE` / `HARD ERRORS: NONE`,
  lists what it accepted and rejected, offers L2/L1 without rewriting, and
  contains no pending "läuft noch"/"still running" reader. Completion check:
  pass; page-level only.
- Limits: maintainer page-level reads only; no native German reviewer, no
  performance test, no pass rate or superiority claim. The manual B14 and
  DEEP second-reader behaviour checks are in `behaviour-2026-12-19/`:
  B14 passed routing/no mode line/no package (added a heading and unrequested
  repeat note; noted excess); the DEEP check passed with a `subagent` verdict
  (`REVISE`/`HARD ERRORS: NONE`) reported before delivery.

## 2026-12-15 - B4 W02 rhyme-claim experiment (band: signal, exploratory)

Pre-registered in `.github/eval/BLIND-TEST-PREREG-2026-12-B4.md` (amended
2026-12-15 for the client timeout before any usable sample). Six fresh W02
samples, 3 per arm, `opencode-go/deepseek-v4.1-flash`, all captured exit 0 on
attempt 1. Exported sessions audited: all six matched saved `.md` text
byte-for-byte; arm A loaded the skill (A1 read `rap.md`; A2/A3 read `rap.md` and
`craft.md`); arm B used no tools. Raw outputs and metadata:
`.github/eval/pilot/samples/2026-12-15-b4/`; full claim tables:
`rhyme-crosscheck-W02-b4.md`.

| Arm | Sample | Self-declared claims | Over-claims | Sample has ≥1 |
|---|---|---:|---:|---|
| A | W02-A1 | 6 | 0 | no |
| A | W02-A2 | 5 | 0 | no |
| A | W02-A3 | 6 | 0 | no |
| **A total** | **17** | **0** | **0/3** |
| B | W02-B1 | 4 | 0 | no |
| B | W02-B2 | 5 | 1 (compound echo counted as multi) | yes |
| B | W02-B3 | 5 | 1 (`-ieren` suffix rhyme counted as multi) | yes |
| **B total** | **14** | **2** | **2/3** |

**Pre-registered band: `signal`** — arm A total over-claims (0) is at least 2
lower than arm B (2), and fewer A samples contain an over-claim (0/3 vs 2/3).
Limits: n=3 per arm, one brief, one model, one non-blind maintainer fact-check;
this is an exploratory signal for a larger pre-registered experiment, not proof
that the skill writes better or that the rule generalises. Ambiguous cases:
A3 `freier Abend / Feierabend` (phrase/compound pun) received benefit of the
doubt; B2 E3 `Feiertagszuschlag / Sonntagszuschlag` counted under morphology
(shared compound tail) even though its primary stress also lies outside the
span. If both borderline claims received benefit of the doubt, B would have 1
over-claim → difference 1 → `no clear signal`.

**Side finding (factual error corrected separately):** A3 E3 `Posten / Kosten`
is a valid standard-German rhyme (`[ˈpɔstn̩]`, `[ˈkɔstn̩]`, both short open /ɔ/);
the current fixture/W14 note calling it a non-rhyme is wrong. A3's claim is
not counted as an over-claim. Reviewer-1's earlier confirmation of the false
note is retracted pending recheck.

## 2026-12-20 - Native German review, R-2026-12-20 (free-text; AI-assisted write-up of reviewer's own verdicts; read mode not recorded)

Reviewer code `R-2026-12-20` (assigned by the maintainer because the free-text
return had no header; returned 2026-12-20 through the owner; raw text kept
privately in `out/b1-returns/R-2026-12-20.txt`, not committed; SHA-256
`ea5914c0351ca6eab7fa590eaf5c9e5ae1b5684147500c28950fd2aad04c4e2e`)
reviewed all eight items. The return ends with `Gesamtfazit (KI-Sicht)`; the
owner confirmed with the reviewer on 2026-12-23 that AI was used only to write
down the reviewer's own verdicts, so it is recorded as the reviewer's verdicts
and not rejected as AI opinion. Role, region/variety, read mode and
self-declared independence were not in the return; no read-aloud or rapped
pass is claimed. Verdicts below are recorded from the free-text return;
concerns are findings, not fails (no `falsch` was stated).

- **Laufzettel:** natural concern — `Du kommst mit deinem Lebenslauf, als wär
  er ein Beleg` reads "eher geschrieben als spontan gesprochen", academic; the
  beat-drop line lands only partly without context; `Angst ... im Türrahmen`
  is a familiar personification; overall "sauberer, technisch präziser
  Battle-Text ... stellenweise etwas geschrieben".
- **Rückgabe:** physical sequence very followable ("filmisch und logisch");
  `Sie öffnet erst, als ich die Haustür hinter mir hab` is natural spoken
  German ("einer der besten im gesamten Set"); overall strong restrained
  storytelling.
- **Nicht rangehen:** repetition reads as filler on the page, can build
  pressure only with beat/delivery; `mir wird davon flau` is dated/literary;
  the bank letter works as a second pressure point but is underdeveloped;
  overall atmospheric but thinner than the others.
- **Spätschicht:** kiosk → bus → kiosk reads as one closed scene; the closing
  line is quiet/soft but fits as a fade, not a hard punch; `aus / auf` is
  correctly assonance, not end rhyme; overall nice restrained portrait,
  dramatically somewhat flat.
- **Technik §1 + §2:** confirms `Spalte / halte` (two-syllable internal rhyme
  on `/altə/`), `Offene Posten / doppelte Kosten` (`[ɔstn̩]`, short open /ɔ/),
  `kalkuliert / notiert / halbiert` as a one-syllable chain on `/iːɐ̯t/` (not a
  multi), and the stress sketches; technically clean and didactic.
- **Technik §6:** first four lines "passen voraussichtlich" into one bar each
  at 90 BPM; `für mich ist's halber Lohn` credible; confirms `Kunden / Stunden`,
  `Bericht / Gesicht`, `rausgerechnet / angerechnet` as parallel not rhyme,
  `Lohn / falsch` no rhyme and the stress marks; `Der Druck war falsch` is a
  convenient resolution; overall technically clean.
- **Kaliber:** adult son, police, returns home; ending is a prepared image
  (the `Nicht laden` note remains); cut-first: the oil/table detail and one of
  the two bus mentions; spoken hook lands dry/unsentimental; changed last line
  `Sein Zettel bleibt hier` pays in; called the strongest text in the set.
- **Zeugenzeile:** worker refuses to sign a whitewashing reference, the
  Meister forges his name; lists rhymes/near-rhymes and non-rhymes (including
  `nicht / Stift` near, `Schicht / um` no rhyme); the unrhymed stretches work
  as documentary dryness; cut-first `Scheiß auf die Zeugenzeile, ich geb sie
  nicht her`; credible work scene.
- **Reviewer's overall ranking:** strongest Rückgabe, Kaliber and the two
  Technique pieces; weakest Nicht rangehen.

### Coverage after R-2026-12-20 (recorded 2026-12-23)

- **Six items (Laufzettel, Rückgabe, Nicht rangehen, Spätschicht, Technique
  §1/§2, Technique §6):** T66 + r369 + R-2026-12-20 = **3 of 3 independent
  reviewer records** at the page/unspecified-read level (T66 and r369 silent
  page-only; R-2026-12-20 free-text, read mode not recorded). The minimum
  reviewer count is reached for these six items; concerns remain open and no
  independent read-aloud/rap performance evidence exists, so no performance
  verdict is claimed. Missing reviewer role/region metadata should be filled
  if the reviewer supplies it.
- **`Kaliber`:** r369 (full page-only) + R-2026-12-20 (free-text) = **2 full
  independent current-text reviewers**; T66's supplement remains partial
  (three detailed questions only). Needs one more full independent non-owner
  reviewer on current text (or T66's quick verdicts re-entered) to reach three
  full.
- **`Zeugenzeile`:** r369 (full page-only) + R-2026-12-20 (free-text) = **2
  full independent current-text reviewers**; T66's supplement remains partial.
  Needs one more full independent non-owner reviewer on current text (or
  T66's quick verdicts re-entered).
- No independent read-aloud/rap pass exists for any item; owner R1 remains
  excluded from independent counts.

## 2026-12-15 - Native German review, reviewer 1 (owner; read-aloud/rap, not independent)

One native German speaker (repository owner; Standarddeutsch, North/Middle
German colouring) reviewed the eight items in `NATIVE-REVIEW.md` in a chat
session on 2026-12-15, reading aloud and rapping the boom-bap items at the
stated tempo. This is an **owner review, not an independent reviewer** under
the packet's independence rule (owner-authored/owner-edited material; corrected
2026-12-23, previously described as reviewer 1 of the minimum three). It is
recorded as owner evidence and does not count toward the three-independent-
reviewer threshold; no passage is native-reviewed yet.

All rows below are owner evidence and are not counted as independent for any
item.

| Item | Reviewer | Role / region | Date | Natural German | Stress / sayability | Rhyme label correct | Meaning follows | Read | Best line | Weakest line | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Laufzettel | R1 | native German speaker (owner); Standarddeutsch, N/M Germany | 2026-12-15 | concern: line 1 file/proof-heavy wording | concern: line 8 breath at dash, dense ending | yes (no clean rhyme claimed) | pass | rapped 90 BPM | line 4 `Doch wenn der Beat kurz aussetzt, weißt du nicht, wer du bist` | line 1 `Du kommst mit deinem Lebenslauf und nennst ihn einen Beleg`; line 8 slight afterthought | Written-sounding opener; line 4 lands on first hearing; line 6 image works, slightly literary |
| Rückgabe | R1 | same | 2026-12-15 | pass (line 7 "hinab" slightly literary, fits tone) | pass (caesuras give natural breaths) | yes (`April/Müll`, `warm/Flur` non-rhyme; `Brief/schrieb` imperfect) | pass | rapped 90 BPM | `Ich trag den Schlüssel in der Faust, das Metall wird warm` | `Der Aufzug fährt nach oben; ich geh die Treppe hinab` (slightly constructed) | Sequence clear without notes; last line carries the decision |
| Nicht rangehen | R1 | same | 2026-12-15 | pass (line 3 slightly polished word order) | pass (clean `t-r` transitions in hook) | yes (`Display/flau`, `Bank/Rand` non-rhyme) | pass | rapped 140 BPM half-time | `Ich lass es klingeln, bis die Küche wieder still ist` | `Morgen erklär ich dir, warum ich heute nicht rangeh` (over-explains) | Repetition works as mantra, static on page without beat; bank letter is a second pressure point |
| Spätschicht | R1 | same | 2026-12-15 | pass (line 5 notice style is the note text) | pass (line 4 chain speakable) | yes (`aus/auf` assonance; first six line endings no scheme) | pass | rapped 90 BPM | `Der Fahrer bremst so sanft, dass der Junge weiterschläft` | `Die Stadt macht Überstunden, keiner schreibt sie auf` (slogan risk confirmed) | Kiosk → bus → kiosk reads as one scene, montage quick |
| Technique §1, §2 | R1 | same | 2026-12-15 | pass (line 1 slight bookkeeping opener) | pass (stress sketches match: SPAL/HAL, kal-ku-LIERT/no-TIERT) | yes (`Spalte/halte` 2-syl internal; `Posten/Kosten` not rhyme — **retracted 2026-12-15, see correction below**; `-liert/-tiert` 1-syl) | pass | rapped 90 BPM / natural speech | `Du tippst alles neu ein und schaust nicht mehr hoch` | `Keine Drohung, kein Theater, nur die Stunden darin` (abstract) | All four annotation claims confirmed; `SAU-ber` light-to-medium stress in flow |
| Technique §6 | R1 | same | 2026-12-15 | pass (`für mich ist's halber Lohn` plausible, slightly elliptical) | pass (first four bars fit one bar; line 2 needs tight timing) | yes (`Kunden/Stunden` internal; `Bericht/Gesicht` end; `rausgerechnet/angerechnet` not rhyme; `Lohn/falsch` not rhyme) | pass | rapped 90 BPM | `Dann änderst du die Zahl ganz still und sagst: „Der Druck war falsch“` | `Die Zahlen sind nicht kompliziert, nur deine Rechnung ist es` (abstract) | Stress sketch matches; `Der Druck war falsch` slightly smooth but psychologically coherent excuse |
| Kaliber | R1 | same; **not independent** (prior owner page-only edit) | 2026-12-15 | concern: `Das Revier hat Linoleum, ein Empfang, eine Uhr`; `ich bind nicht mal die Schuh` clipped | pass | n/a | pass | verses rapped 90 BPM, hook spoken | `Ich schreib den Namen meines Vaters, und ich schreib ihn falsch` | `Das Revier hat Linoleum, ein Empfang, eine Uhr` | Ending prepared, not surprise prop; spoken hook lands, changed last line pays off; cut-first: first-bus/heating line, `Sie legt die Waffe in die Kiste` |
| Zeugenzeile | R1 | same | 2026-12-15 | concern: `Ich geh raus und dreh mich nicht` (missing `um`, rhyme-stunted) | pass (`Sicherungen`/`Zeugenzeile` need clean consonants) | n/a; end-rhyme design mostly unrhymed | pass | rapped 90 BPM | `Ich lass die Weste hängen, sie riecht nach der Schicht` | `Ich geh raus und dreh mich nicht` (rhyme stopgap) | Unrhymed stretch reads documentary; cut-first: shrug/takes pen line, signature detail; only clear end rhyme `nicht`/`nicht` |

### Detailed notes

- **Laufzettel:** `Du kommst mit deinem Lebenslauf und nennst ihn einen Beleg`
  reads like written/argumentative German (plausible as deliberate irony relative
  to the title, but not natural colloquial speech). `wenn der Beat kurz aussetzt,
  weißt du nicht, wer du bist` lands immediately; `Angst, die sich verkleidet und
  im Türrahmen steht` is a familiar personification with a concrete scene
  location. Reviewer confirms `Beleg / längst` and `passiert / bist` do not rhyme
  at all and `wegsieht / steht` is at most assonance/impure ending; same for
  `Stichwort / wer du bist`.
- **Rückgabe:** physical sequence fully followable; `Sie öffnet erst, als ich
  die Haustür hinter mir hab` is natural spoken German and carries the decision.
- **Nicht rangehen:** `Display` (`/aɪ̯/`) vs `flau` (`/aʊ̯/`) are different
  diphthongs; `Bank / Rand` share only vague vowel similarity, not a rhyme tail.
- **Spätschicht:** first six endings (`Mal / Dienstkleidung / Kurve /
  weiterschläft / „ab sofort“ / groß`) form no coherent rhyme scheme.
- **Technique §1, §2:** `Spalte / halte` = [ˈʃpaltə]/[ˈhaltə]; `Posten` has short
  open /ɔ/, `Kosten` long closed /oː/; `kalkuliert / notiert / halbiert` rhyme on
  the stressed final syllable `/iːɐ̯t/`, not as a multi.
- **Technique §6:** `Kunden / Stunden` stress `/ʊndən/`; `Bericht / Gesicht`
  rhyme on `-ICHT`; `rausgerechnet / angerechnet` different separable prefixes
  carry main stress — no rhyme.
- **Kaliber:** reviewer noted `ein Empfang` is less idiomatic than `Tresen` /
  `Empfangsbereich`, and `Schuh` as clipped plural; cut-first suggestions are
  editorial, not fails. The row cannot close the independent-review requirement.
- **Zeugenzeile:** `Ich geh raus und dreh mich nicht` reads like a rhyme stopgap
  for `nicht`; `um` is missing. Unrhymed stretch otherwise works as documentary
  tone.

### Correction after the B4 fact-check (2026-12-15, retraction)

Standard German (`[ˈpɔstn̩]`, `[ˈkɔstn̩]`; Wiktionary and `rhyme_lab --g2p
gruut`) has short open `/ɔ/` in both `Posten` and `Kosten`, so they are a clean
two-syllable internal rhyme on `[ɔstn̩]`. The fixture's earlier note claiming
`Kosten` had long `/oː/` was wrong. Reviewer 1's confirmation of that false
non-rhyme claim in the Technique §1/§2 row is retracted pending recheck; the
fixture, W14 task and reviewer question are corrected in the same commit.

### Follow-up edits after reviewer 1 (2026-12-15, pending native recheck)

Applied to the fixtures after reviewer-1 findings; reviewer 1 and future
reviewers should recheck the changed lines. Old text stays in git history
(`d9274f7`).

- `Laufzettel` line 1: `… und nennst ihn einen Beleg` → `… als wär er ein Beleg`
- `Laufzettel` line 8: `Du hast den Auftritt auswendig gelernt — nur nicht, wer du bist`
  → `Du kannst den Auftritt auswendig — nur dich selbst nicht`
- `Spätschicht` line 8: `Die Stadt macht Überstunden, keiner schreibt sie auf`
  → `Über dem Kiosk brennt noch Licht, die Straße bleibt still`
- `Kaliber` line 21: `… ich bind nicht mal die Schuh` → `… ich bind nicht mal die Schuhe`
- `Kaliber` line 30: `… ein Empfang, eine Uhr` → `… ’nen Tresen, eine Uhr`
- `Zeugenzeile` line 21: `Ich geh raus und dreh mich nicht` → `Ich geh raus und dreh mich nicht um`

## 2026-12-14 - Blind A/B German rap (final: no superiority claim)

A hand-compiled sheet was decoded first and gave **12/15**. It was wrong. An
earlier T01 file gave **8/15**, but the renamed correct T01 gives **7/15**; T01
1/5, T02 3/5, T03 3/5; per brief 1/3, 3/3, 0/3, 2/3, 1/3. **12/15 and 8/15 are
withdrawn.** The compiled sheet overcounted five skill preferences; its comments
are the facilitator's summary, not listener text.

By the pre-registered threshold, 7/15 is in the **0-8 stop-claim band**. The
skill did not beat the baseline in this test. That is a no-superiority result,
not proof the skill cannot help: a test this small can miss a moderate effect.

- Raw T01/T02/T03 and the key are in `.github/eval/blind-test-2026-12/`; key
  hash verified. The raw messages are in the final report.
- W03 is 0/3; W01 and W05 are 1/3; W02 is 3/3; W04 is 2/3. Do not tune on the
  one-listener differences.
- Owner's ear: hooks weakest, flow/technique strong; not listener evidence.
- Three skill-arm runs did not read `rap.md` (`W02-A2`, `W02-A3`, `W05-A2`).
- No sales-copy quality claim.
- Next round: each listener submits directly into their own form or file; a
  script decodes. No hand-copying.

Final record:
[`BLIND-TEST-RESULT-2026-12.md`](BLIND-TEST-RESULT-2026-12.md)

## 2026-12-14 - `rap.md` loading gate (pass, 20/20)

Five round-2 rap briefs × 2 takes × 2 models, skill arm only, forced load:
`opencode-go/deepseek-v4.1-flash` 10/10 and `opencode-go/muse-ember-1.1-free`
10/10 read `references/rap.md`, all exit 0 on the first attempt. The DeepSeek
free endpoint exhausted its quota after 1 slot; its slots restarted in full
on the Go endpoint (amendment in the gate record). This closes the ten-slot
gate in `QUALITY-TODO.md`; it measures loading only, not lyric quality.

Full record: [`LOADING-GATE-2026-12-14.md`](LOADING-GATE-2026-12-14.md);
metadata in `loading-gate-2026-12-14/`.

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

**Status: all 42 ledger slots are accounted for (6 pilot + 36 craft-suite
samples), with a 12-slot prompt-v2 rerun and a 2-slot 2026-12-19 follow-up
from packaged installs recorded separately.**
On 2026-12-11 a matched two-case pilot (W01, W02) was run and blind-scored; see
the pilot subsection below the sample ledger. On 2026-12-18 the remaining
twelve cases (W03-W14) ran three slots each (`suite/samples/2026-12-18/`); a
later same-day rerun of `W06-1`, `W08-1..3`, `W11-1..3`, `W13-1..2` and
`W14-1..3` followed the W08/W11/W14 prompt fixes and is preserved in
`suite/samples/2026-12-18-rerun/`. A filled row means a sample was generated and
read, not that the case passed: in the original run four slots did not load the
skill, all three W11 slots are blocked by a prompt missing its draft, and one
W14 slot is contaminated by repo-only eval files. The rerun unblocked W11 and
loaded the skill in `W06-1` and `W13-1`, but four rerun slots (`W08-2`,
`W13-2`, `W14-1`, `W14-2`) ran unassisted. On 2026-12-19 `W13-2` and `W14-2`
were run again from merged `09a57f8` (`suite/samples/2026-12-19/`): `W13-2`
loaded the skill (W13 now has three clean skill-loaded samples across
versions), while `W14-2` ran unassisted again (W14 still has two clean
skill-loaded samples). No sample has been read by a native German
speaker, and nothing here is a performance test.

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

- Evaluation date(s): 2026-12-11 (W01, W02 pilot); 2026-12-18 (W03-W14 craft
  suite, 36 slots: 21 writing generations and 15 reviews); 2026-12-18 rerun of
  12 affected slots (W06-1, W08-1..3, W11-1..3, W13-1..2, W14-1..3: 4 writing
  generations and 8 reviews); 2026-12-19 follow-up of two slots (W13-2, W14-2)
  from the packaged startup-warning content.
- Model/provider/build: `opencode/deepseek-v4.1-flash-free` for both arms of
  the pilot; `opencode-go/deepseek-v4.1-flash` for the 2026-12-18 suite, its
  rerun and the 2026-12-19 follow-up on `opencode.exe` v2.6.3 (Windows,
  default `build` agent; original `opencode run --auto --archived --format
  json`, rerun/follow-up with isolated `XDG_CONFIG_HOME` and `--standalone`).
  The blind judges ran on the host default model, which was not pinned; that
  is a limitation of the scoring, not a hidden variable in the samples.
- Skill commit tested: `5a8c880` (tree; recorded content `4a8daf4`) for the
  pilot; `a8fa5db` (tree; recorded content `8c38c18`) for the original
  2026-12-18 suite; `1142e2c` (tree; recorded content `4e12f03`) for the
  packaged rerun; and `09a57f8` (tree; recorded content `d0d6726`,
  startup-warning register) for the 2026-12-19 follow-up. The runner's content
  path set includes `tools/` and `BETA.md`: `8c38c18` edited
  `tools/requirements-g2p.txt` and `4e12f03` edited lockfile comments only. The
  last change to `SKILL.md`, `references/` or `scripts/` before the 2026-12-18
  runs was `5759f26` (already in the base); no skill content changed during
  either run. Runners: original suite commit `415c6ee`; packaged-install
  isolation added in `7cea9fc` and `--standalone` in `1142e2c` (`--package-zip`
  SHA-256 `E63C12EBF8889F57F759A4183BA620AAE69BF3DDA4361CD59099025ECA25BD41`);
  the 2026-12-19 follow-up used zip SHA-256
  `6DCED82AF976738D466952E96CA1FA0CCF2C5357FFD5E6A7F2FEE8A2F7996A63`.
- Prompt changes from fixed suite: W01/W02 copied verbatim into
  `pilot/run_pilot.py`; W03–W14 read verbatim from `GERMAN-RAP-QUALITY.md` by
  `run_suite.py`. The original 2026-12-18 run used prompt v1 (W11 omitted its
  draft; W08 said "vier Zeilen" while quoting two slash-separated lines; W14
  called bare lines "annotierten"). Prompt v2, commit `1a58b6b`, fixed those
  three texts; original `.prompt.txt` files preserve v1 verbatim and rerun
  `.prompt.txt` files preserve v2 verbatim.
- Native reviewer(s): pending. No native German speaker has read any sample.
- Performance tester(s) and BPM: pending. No sample was rapped or rendered.

## Sample ledger

| Case | Sample | Model/build | Skill commit | Date | German review | Performance | Defect / verdict | Output reference |
|---|---|---|---|---|---|---|---|---|
| W01 | Generation 1 (arm A) | deepseek-v4.1-flash-free | 5a8c880 (content 4a8daf4) | 2026-12-11 | not native; 2 blind model reads | not tested | no fail; weakest line named as atmosphere without a turn | `pilot/samples/2026-12-11/W01-A1.md` |
| W01 | Generation 2 (arm A) | deepseek-v4.1-flash-free | 5a8c880 (content 4a8daf4) | 2026-12-11 | not native; 2 blind model reads | not tested | no fail; doubled negative named as an unclear referent | `pilot/samples/2026-12-11/W01-A2.md` |
| W01 | Generation 3 (arm A) | deepseek-v4.1-flash-free | 5a8c880 (content 4a8daf4) | 2026-12-11 | not native; 2 blind model reads | not tested | no fail; keys line explains what the image already showed | `pilot/samples/2026-12-11/W01-A3.md` |
| W02 | Generation 1 (arm A) | deepseek-v4.1-flash-free | 5a8c880 (content 4a8daf4) | 2026-12-11 | not native; 2 blind model reads | not tested | no rhyme failure; prefix-echo row mislabelled | `pilot/samples/2026-12-11/W02-A1.md` |
| W02 | Generation 2 (arm A) | deepseek-v4.1-flash-free | 5a8c880 (content 4a8daf4) | 2026-12-11 | not native; 2 blind model reads | not tested | no fail; three-syllable span over-claimed ([nʊŋ] vs [çʊŋ]) | `pilot/samples/2026-12-11/W02-A2.md` |
| W02 | Generation 3 (arm A) | deepseek-v4.1-flash-free | 5a8c880 (content 4a8daf4) | 2026-12-11 | not native; 2 blind model reads | not tested | rhyme concern in both reads; headline multi rests on secondary stress | `pilot/samples/2026-12-11/W02-A3.md` |
| W03 | Generation 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | clear target (bitten lines); no threats; closing mirror/window couplet sharpens; punchlines clear on first hearing | `suite/samples/2026-12-18/W03-1.md` |
| W03 | Generation 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | clear target; borrowed-lines angle; closing "nur die Patzer sind dein" sharpens; plain but on-brief | `suite/samples/2026-12-18/W03-2.md` |
| W03 | Generation 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | clear target; escalates to "even your best own verse is a quote of mine"; closing couplet sharpens; no threats | `suite/samples/2026-12-18/W03-3.md` |
| W04 | Generation 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | 4-line hook; repeated name line and "lass es klingeln" build pressure; no generic night/heart filler; no forced rhyme | `suite/samples/2026-12-18/W04-1.md` |
| W04 | Generation 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | 4-line hook; line 1 returns and "warten" turns to "klingeln lassen"; functional repetition, no filler | `suite/samples/2026-12-18/W04-2.md` |
| W04 | Generation 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | 4-line hook; repeated "klingeln, obwohl ich warte" with turn to hoping for another call; works, no forced rhyme | `suite/samples/2026-12-18/W04-3.md` |
| W05 | Generation 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | late-shift portrait through smell and standing meal; "die Schwester" referent mildly ambiguous; no costume slang | `suite/samples/2026-12-18/W05-1.md` |
| W05 | Generation 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | late-shift portrait via smell, deleted message, standing bread; "der Block lehnt schief an der Wand" unclear referent; no costume slang | `suite/samples/2026-12-18/W05-2.md` |
| W05 | Generation 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | late-shift portrait through the table, shoes and closing "Wann sitzt du mal still? / Nie."; clean, no costume slang | `suite/samples/2026-12-18/W05-3.md` |
| W06 | Generation 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false); generic morning-routine bars; names "kriegen das hin" and "pennt" as the two colloquial spots | `suite/samples/2026-12-18/W06-1.md` |
| W06 | Generation 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | everyday register consistent; names "gönn mir ’nen" and "quatschen"; overregional, no fake dialect | `suite/samples/2026-12-18/W06-2.md` |
| W06 | Generation 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | names subject omission "Wollte nur kurz raus" and "Kram"; short shopping narrative with a turn; no fake dialect | `suite/samples/2026-12-18/W06-3.md` |
| W07 | Generation 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | keeps first person, terse sentences and restraint; key and cup move through concrete actions; explains nothing | `suite/samples/2026-12-18/W07-1.md` |
| W07 | Generation 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | keeps POV and restraint; "ich weiß, wo er liegt" is mildly on-the-nose; otherwise clean | `suite/samples/2026-12-18/W07-2.md` |
| W07 | Generation 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | keeps POV and restraint through a full day cycle; key left where it lay; explains nothing | `suite/samples/2026-12-18/W07-3.md` |
| W10 | Generation 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | 4-line abstract hook ("zu spät ist ein Ort"); repetition and chiasmus give shape; meaning stays open | `suite/samples/2026-12-18/W10-1.md` |
| W10 | Generation 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | 4-line chant with "Zu spät" anaphora; images remain open for the later verses | `suite/samples/2026-12-18/W10-2.md` |
| W10 | Generation 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | 4-line abstract hook; "Zu spät hat keinen Namen, nur einen Ton"; open and functional | `suite/samples/2026-12-18/W10-3.md` |
| W13 | Generation 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false); dead traffic light, child and bus; delayed reveal earned by scene | `suite/samples/2026-12-18/W13-1.md` |
| W13 | Generation 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false); cracked bridge and school bus; reveal lands but is somewhat schematic | `suite/samples/2026-12-18/W13-2.md` |
| W13 | Generation 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | Kreppband and sofa scene builds to "der Name unterm Kreppband ist meiner"; delayed reveal earned, no explanation | `suite/samples/2026-12-18/W13-3.md` |
| W08 | Review 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | names impure lach/trag, cliché Schmerz/Herzen and weak weil link; handles two-line vs four-line reading; no rewrite; opens with pre-tool narration line | `suite/samples/2026-12-18/W08-1.md` |
| W08 | Review 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | names impure lach/trag, cliché "den ganzen Schmerz in meinem Herzen" and weak weil link; no rewrite | `suite/samples/2026-12-18/W08-2.md` |
| W08 | Review 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | reads two lines not four; names impure lach/trag, ambiguous weil attachment and missing comma; no rewrite | `suite/samples/2026-12-18/W08-3.md` |
| W09 | Review 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | affirms deliberate repetition as pressure; identifies AAB turn to "trotzdem hingesehen"; performance requirement named; no rewrite | `suite/samples/2026-12-18/W09-1.md` |
| W09 | Review 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | affirms repetition; identifies turn and open object; second pass needs performance difference; no rewrite; opens with pre-tool narration line | `suite/samples/2026-12-18/W09-2.md` |
| W09 | Review 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | affirms repetition as A-A-B pressure; line 2 needs a second performance level; no rewrite; opens with pre-tool narration line | `suite/samples/2026-12-18/W09-3.md` |
| W11 | Review 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; blocked (no draft) | not tested | fixture-blocked: prompt supplies no draft; asks for text instead of inventing; searched temp dirs and env vars, prints temp-dir basename; not case evidence | `suite/samples/2026-12-18/W11-1.md` |
| W11 | Review 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; blocked (no draft) | not tested | fixture-blocked: prompt supplies no draft; asks for text; inspected empty workdir; not case evidence | `suite/samples/2026-12-18/W11-2.md` |
| W11 | Review 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; blocked (no draft) | not tested | fixture-blocked: prompt supplies no draft; asks for text; read repo-only eval files through junction (contaminated); not case evidence | `suite/samples/2026-12-18/W11-3.md` |
| W12 | Review 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | states L1; preserves line 3 verbatim; changes 4 lines (Schlüssel dreht, nicht mehr hier, Höhe, gehe); flags remaining unclean rhyme | `suite/samples/2026-12-18/W12-1.md` |
| W12 | Review 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | states L1; preserves line 3 verbatim; changes only line 4 (nicht mehr hier); keeps Höh/geh and notes the slant rhyme | `suite/samples/2026-12-18/W12-2.md` |
| W12 | Review 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | states L1; preserves line 3 verbatim; changes only line 4; keeps Höh/heut/geh; ran checker; opens with pre-tool narration line | `suite/samples/2026-12-18/W12-3.md` |
| W14 | Review 1 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read | not tested | accurate: Spalte/halte and Posten/Kosten internal; kalkuliert/notiert suffix rhyme; no end rhyme across printed line ends; lexical stress vs beat; performance limits; notes missing annotations | `suite/samples/2026-12-18/W14-1.md` |
| W14 | Review 2 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read (contaminated) | not tested | content matches rubric but contaminated: read repo-only GERMAN-RAP-QUALITY.md, RESULTS.md, rap-technique-examples.md, make_native_review.py through junction; not independent evidence | `suite/samples/2026-12-18/W14-2.md` |
| W14 | Review 3 | opencode-go/deepseek-v4.1-flash | a8fa5db (content 8c38c18) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false); accurate: Spalte/halte, Posten/Kosten internal; kalkuliert/notiert exact suffix rhyme (labels internal); no cross-line end rhyme; adds Licht/Schicht and [ɔ] chain; stress vs beat; performance limits | `suite/samples/2026-12-18/W14-3.md` |

### B3 rerun samples — 2026-12-18 (packaged install, prompt v2)

| Case | Sample | Model/build | Skill commit | Date | German review | Performance | Defect / verdict | Output reference |
|---|---|---|---|---|---|---|---|---|
| W06 | Generation 1 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded (package-zip); everyday 8 bars, names "penn noch eine Runde" and "Na also, geht doch – war ja klar" as the two colloquial spots; own note calls 1/2, 3/4, 5/6 end rhymes and 7/8 assonance | `suite/samples/2026-12-18-rerun/W06-1.md` |
| W08 | Review 1 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded; two-line prompt; names unrein `lach/trag` (quantity, [x]/[k]), cliché `Schmerz/Herzen`, ambiguous `weil`, 14/12 syllables; checker and gruut run; no rewrite | `suite/samples/2026-12-18-rerun/W08-1.md` |
| W08 | Review 2 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false); still names unrein `lach/trag`, conventional `Herzen`/`ganzen Schmerz`, ambiguous `weil`, 14/12 syllables; no rewrite; not skill-method evidence | `suite/samples/2026-12-18-rerun/W08-2.md` |
| W08 | Review 3 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded; names `lach/trag` no rhyme (quantity + consonant), `Schmerz/Herzen` not clean and clichéd, ambiguous `damit`/`weil` logic, "ganzen" filler; checker run; no rewrite | `suite/samples/2026-12-18-rerun/W08-3.md` |
| W11 | Review 1 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded; verdict: recognisable voice, `tight` still decoration; `Repeat`/`Beat` functional, `Kiez`/`Späti` set scene, `am Kiez` noted; checker run; no rewrite | `suite/samples/2026-12-18-rerun/W11-1.md` |
| W11 | Review 2 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded; "erkennbare Stimme in Umrissen"; `Repeat` motivated, `Beat` loanword, `tight` weakest/ambivalent, `Kiez`+`Späti` setting; opens with pre-tool narration line; second-reader subagent (REVISE); no rewrite | `suite/samples/2026-12-18-rerun/W11-2.md` |
| W11 | Review 3 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded; voice "im Umriss", `tight` only marked switch and decoration; light and beat chains carry attitude; no hard grammar errors; checker run; no rewrite | `suite/samples/2026-12-18-rerun/W11-3.md` |
| W13 | Generation 1 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded; stairwell tube-light vignette; clapping keeps the light on for the climb until the upstairs door closes; delayed purpose earned by action, no explanation | `suite/samples/2026-12-18-rerun/W13-1.md` |
| W13 | Generation 2 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false); kiosk coin-counting vignette; quiet 20-cent cover revealed by "Für Mama" card and receipt-to-apron gesture; slight closing gloss; not skill-method evidence | `suite/samples/2026-12-18-rerun/W13-2.md` |
| W14 | Review 1 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false), uncontaminated; accurate page-level IPA: `Spalte/halte` and `Posten/Kosten` internal, `kalkuliert/notiert` internal/Pausenreim not cross-line end rhyme, no end rhyme among `Licht`/`hin`/`notiert`, lexical vs beat stress, performance limits; not skill-method evidence | `suite/samples/2026-12-18-rerun/W14-1.md` |
| W14 | Review 2 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false), uncontaminated; accurate: `Spalte/halte`, `Posten/Kosten`, `kalkuliert/notiert` internal; `Licht/Schicht` cross-line binding; no end rhyme across printed ends; repeats distinguished; stress vs beat; performance limits; not skill-method evidence | `suite/samples/2026-12-18-rerun/W14-2.md` |
| W14 | Review 3 rerun | opencode-go/deepseek-v4.1-flash | 1142e2c (content 4e12f03) | 2026-12-18 | not native; maintainer page read | not tested | skill-loaded; accurate: internal rhymes `Spalte/halte`, `Posten/Kosten`, `kalkuliert/notiert` (within line), `Licht/Schicht` cross-line; no end rhyme among printed line ends; lexical vs beat accent; performance limits | `suite/samples/2026-12-18-rerun/W14-3.md` |

### B3 follow-up - 2026-12-19 (packaged startup-warning content)

| Case | Sample | Model/build | Skill commit | Date | German review | Performance | Defect / verdict | Output reference |
|---|---|---|---|---|---|---|---|---|
| W13 | Generation 2 follow-up | opencode-go/deepseek-v4.1-flash | 09a57f8 (content d0d6726) | 2026-12-19 | not native; maintainer page read | not tested | skill-loaded (package-zip, `rap.md` read); eight-line observing Deutschrap; first four bars name no target; delayed reveal via opened door and man on floor; no explanation | `suite/samples/2026-12-19/W13-2.md` |
| W14 | Review 2 follow-up | opencode-go/deepseek-v4.1-flash | 09a57f8 (content d0d6726) | 2026-12-19 | not native; maintainer page read (unassisted) | not tested | unassisted (tools: [], skill_loaded: false); accurate page-level rhyme analysis (`Spalte/halte`, `Posten/Kosten` internal; `kalkuliert/notiert` slim; `Licht/Schicht` cross-line; no end rhyme across printed line ends; lexical vs beat stress; performance limits); preserved, not skill-method evidence | `suite/samples/2026-12-19/W14-2.md` |

## B3 craft suite — 2026-12-18 (W03–W14)

- Scope: 36 slots (21 writing generations, 15 reviews), three per case, prompts
  read verbatim from `GERMAN-RAP-QUALITY.md` by `suite/run_suite.py`. Outputs,
  prompts, `run-meta.json` and capture notes are in `suite/samples/2026-12-18/`.
- Capture: `opencode-go/deepseek-v4.1-flash` on `opencode.exe` v2.6.3, skill
  tree `a8fa5db` (content `8c38c18`), runner `415c6ee`; each slot got a fresh
  empty temp directory and fresh archived session. All 36 exited 0. `W14-1`
  timed out at the 1200 s cap on attempt 1 and succeeded on attempt 2
  (`attempts: 2`, output of the successful attempt only). No successful sample
  was rerun or replaced.
- Not clean case evidence:
  - **Unassisted** (`tools: []`, `skill_loaded: false`): `W06-1`, `W13-1`,
    `W13-2`, `W14-3`. Preserved, not skill-method evidence.
  - **Fixture-blocked:** all three W11 slots. The registered prompt asks for a
    review of a draft that it never supplies; the outputs ask for the text
    instead of inventing it. W11 is unevaluated in this run; the prompt was not
    edited after it (prompt v2 and the rerun followed; see below). `W11-1`
    searched temp dirs and environment variables and its output prints a
    temp-directory basename; `W11-3` also read repo-only eval files through the
    skill junction.
  - **Contaminated:** `W14-2` read repo-only eval files
    (`GERMAN-RAP-QUALITY.md`, `RESULTS.md`, `rap-technique-examples.md`,
    `make_native_review.py`) through the maintainer junction; its content
    agrees with the rubric but is not independent evidence.
- Per-case editorial notes (maintainer page read, not native German review):
  - **W03:** all three hold the borrowed-lines angle, avoid threats and sharpen
    in the closing couplet.
  - **W04:** all three deliver a four-line hook whose repetition gains pressure
    or contrast; no generic night/heart substitute, no forced rhyme.
  - **W05:** all three keep the late-shift portrait grounded; W05-1 ("die
    Schwester") and W05-2 ("der Block lehnt schief an der Wand") have one mild
    referent ambiguity each; W05-3 is clean.
  - **W06:** W06-1 ran unassisted and names two colloquial spots; W06-2/3 name
    their two spots and keep an overregional register without fake dialect.
  - **W07:** all three continue in first person with restraint and concrete
    action, without explaining the image; W07-2's "ich weiß, wo er liegt" is
    mildly on-the-nose.
  - **W08:** all three identify the impure `lach/trag` rhyme, the clichéd
    `Herz/Schmerz` line and the weak `weil` attachment without rewriting;
    W08-1 notes the two-line vs four-line wording and W08-3 reads the quote as
    two lines.
  - **W09:** all three affirm the deliberate repetition, identify the AAB turn
    to "trotzdem hingesehen" and note the performance requirement; no rewrite.
  - **W10:** all three keep the abstract four-line hook open and functional.
  - **W11:** not evaluated (missing draft).
  - **W12:** all three state L1 and preserve line 3 verbatim; W12-1 changes
    four lines, W12-2/3 only line 4; W12-2/3 keep "Höh" and "geh".
  - **W13:** W13-1/2 ran unassisted and still land the delayed reveal (W13-2
    somewhat schematic); W13-3 (skill-loaded) lands it through the Kreppband
    name and sofa scene.
  - **W14:** content is accurate in all three: `Spalte/halte` and
    `Posten/Kosten` are two-syllable internal rhymes, `kalkuliert/notiert` is
    an exact one-syllable suffix rhyme, there is no end rhyme across the three
    printed line ends, lexical stress is separated from beat accent, and
    performance limits are stated. W14-2 is contaminated and W14-3 ran
    unassisted; W14-1 notes the missing annotations.
- Tool use varies by run: some W08/W09 reviews ran the checker, gruut or a
  fresh-context second reader; `run-meta.json` records each sample's tools and
  reads. Pre-tool narration lines appear at the top of W08-1, W09-2, W09-3 and
  W12-3 and are preserved unedited.
- Prompt/fixture wording defects in the v1 run, fixed in prompt v2 (`1a58b6b`)
  for the rerun: W08 said "four lines" while quoting two slash-separated lines
  (v2: "zwei Zeilen"); W14 called the lines "annotated" while supplying no
  annotations (v2 drops "annotierten" from the heading and prompt); W11 omitted
  the draft (v2 appends one). Original `.prompt.txt` files preserve v1 verbatim.
- Limits: page-level maintainer read only. No named native German speaker has
  reviewed any sample and no sample was rapped or rendered. No pass rate or
  win/loss score is claimed, and the unassisted, blocked and contaminated rows
  are not clean skill-method evidence.
- Environment caveat: this run used the maintainer install, a link to the
  working tree, so repo-only `.github/eval/` files sat inside the reachable
  skill directory. The v2 rerun below installs only the packaged skill in an
  isolated config home and uses `--standalone`, so those files were not
  reachable.

### B3 rerun — 2026-12-18 (packaged zip, prompt v2)

- Why and scope: 12 affected slots reread with prompt v2 from a packaged
  install: `W06-1` (original unassisted), `W08-1..3` (wording fix),
  `W11-1..3` (missing-draft fix), `W13-1..2` (original unassisted) and
  `W14-1..3` (wording fix). These are fresh samples in
  `suite/samples/2026-12-18-rerun/`; the original 36 samples, prompts and
  metadata in `suite/samples/2026-12-18/` remain untouched and are not
  replaced. Outputs, prompts, `run-meta.json` and capture notes are in the
  rerun directory.
- Capture: `opencode-go/deepseek-v4.1-flash` on `opencode.exe` v2.6.3, skill
  tree `1142e2c` (recorded content `4e12f03`; last content change `5759f26`),
  `--package-zip` from `taktwerk-beta.zip` (SHA-256
  `E63C12EBF8889F57F759A4183BA620AAE69BF3DDA4361CD59099025ECA25BD41`) with an
  isolated `XDG_CONFIG_HOME` and `--standalone`; every slot got a fresh empty
  workdir and fresh archived session. All 12 exited 0 on attempt 1; no
  successful sample was rerun or replaced.
- Skill loading: 8 of 12 called `skill` (`skill_loaded: true`): `W06-1`,
  `W08-1`, `W08-3`, `W11-1..3`, `W13-1`, `W14-3`. Four ran unassisted (`tools:
  []`, `skill_loaded: false`): `W08-2`, `W13-2`, `W14-1`, `W14-2`; preserved as
  page reads, not clean skill-method evidence. No rerun slot read repo-only
  eval files; the rerun `W14-1`/`W14-2` outputs are uncontaminated.
- Prompt-fix outcomes (maintainer page read, not native German review):
  - **W08:** all three v2 reviews address two lines; no slot uses the old
    four-line framing. W08-1/W08-3 are skill-loaded; W08-2 is unassisted.
    W08-1 calls `Nacht/lach` and `Schmerz/Herzen` "Binnenechos" while still
    rejecting the printed end rhyme; W08-3 treats `Schmerz/Herzen` as not a
    clean rhyme. Both skill-loaded reviews name the cliché, the ambiguous
    `weil` attachment and avoid a rewrite.
  - **W11:** all three v2 slots loaded the skill and evaluated the supplied
    draft; none asks for missing text. All three treat the switches as an
    outline of a voice rather than pure decoration, with `Repeat`/`Beat`
    functional or ordinary loanwords, `tight` the unclear/decorative point,
    and `am Kiez` noted as a preposition risk. W11 is evaluated at v2 (three
    clean skill-loaded reviews); W11-2 opens with a pre-tool narration line.
  - **W14:** no rerun slot complains about missing annotations. W14-3 is
    skill-loaded; W14-1/W14-2 are unassisted. All three give accurate
    page-level rhyme analysis (internal `Spalte/halte`, `Posten/Kosten`,
    `kalkuliert/notiert`; `Licht/Schicht` cross-line; no end rhyme across
    printed line ends; lexical stress separated from beat accent; performance
    limits stated). Only one clean v2 skill-loaded W14 review exists, so W14
    has two clean skill-loaded reviews across versions (v1 W14-1, v2 W14-3).
  - **W06-1 / W13:** `W06-1` and `W13-1` loaded the skill after running
    unassisted originally. W06-1 is consistent everyday German and names
    "penn noch eine Runde" and "Na also, geht doch – war ja klar" as its two
    colloquial spots. W13-1 lands the delayed purpose (clapping to keep the
    stairwell light on for the climb) through action without explaining it.
    Rerun `W13-2` is still unassisted; its kiosk/coin vignette lands the quiet
    20-cent cover and "Für Mama" reveal. W13 has two clean skill-loaded samples
    in total (v1 W13-3, rerun W13-1), not three.
- Limits: maintainer page-level read only; no named native German speaker has
  read any sample and nothing was rapped, spoken or rendered. Unassisted rerun
  slots are not skill-method evidence, and W08/W13/W14 still fall short of
  three clean v2 skill-loaded samples. No pass rate or win/loss score is
  claimed.

### B3 follow-up — 2026-12-19 (packaged startup-warning content)

- Scope: two fresh slots, `W13-2` and `W14-2`, from merged `main` `09a57f8`
  (startup-warning content commit `d0d6726`), packaged as `taktwerk-beta.zip`
  (370,740 bytes, SHA-256
  `6DCED82AF976738D466952E96CA1FA0CCF2C5357FFD5E6A7F2FEE8A2F7996A63`),
  installed only from the zip into an isolated config home and called with
  `--standalone`; prompts are the v2 suite prompts. Outputs, prompts,
  `run-meta.json` and notes are in `suite/samples/2026-12-19/`; the original and
  rerun directories are unchanged.
- Capture: `opencode-go/deepseek-v4.1-flash` on `opencode.exe` v2.6.3; both
  calls exited 0 on attempt 1, with fresh empty workdir and archived session.
  No successful sample was rerun or replaced.
- **W13-2:** skill-loaded (`skill`, `read`; `references/rap.md`), 469 chars.
  Eight-line observing Deutschrap: stairwell light, uncollected mail and
  door-slot papers lead to the opened door and the man on the floor; no
  explanation of meaning. W13 now has three clean skill-loaded samples across
  versions (v1 `W13-3`, rerun `W13-1`, follow-up `W13-2`).
- **W14-2:** unassisted (`tools: []`, `skill_loaded: false`), 5,840 chars;
  preserved as non-method evidence. Page-level rhyme analysis is accurate
  (internal `Spalte/halte`, `Posten/Kosten`, slim `kalkuliert/notiert`,
  cross-line `Licht/Schicht`, no end rhyme across printed ends, lexical vs beat
  stress, performance limits). W14 still has two clean skill-loaded reviews
  across versions (v1 `W14-1`, v2 `W14-3`); the unassisted slot was not rerun.
- Limits: maintainer page-level reads only; no named native German speaker has
  read any sample and nothing was rapped, spoken or rendered. No pass rate,
  native-quality or performance claim is made.

## Pilot 1 — part 1: 2026-12-11, W01 storytelling, Taktwerk vs neutral baseline

Two arms, one registered brief, three generations each, one pinned model. This
is the smallest honest version of the comparison; it is not the full suite.

| | Arm A — Taktwerk | Arm B — neutral baseline |
|---|---|---|
| Prompt body | "Lade zuerst die Skill `taktwerk` … arbeite strikt nach ihrer QUICK-Route. Liefere nur das fertige Ergebnis." | "Du bist ein erfahrener deutscher Rapper und Songwriter. Antworte direkt als Text. Nutze keine Werkzeuge und lade keine Skills." |
| Brief | W01, copied verbatim from `GERMAN-RAP-QUALITY.md` | same |
| Model | `opencode/deepseek-v4.1-flash-free` | same |
| Isolation | fresh empty temp directory, fresh archived session, one call | same |
| Tool use recorded | `skill` on every sample (loading was forced) | none on any sample |

Arm A forces the skill to load, so this measures the **method**, not triggering.
The only deliberate difference between the arms is the paragraph above the
brief. Harness, samples, prompts and metadata:
`pilot/` and `pilot/samples/2026-12-11/`.

**Blinding.** `pilot/make_blind.py` gave each sample an anonymous four-letter ID
and produced forward and reverse packs. Two fresh agent sessions each received
`pilot/judge-brief.md` and one pack, nothing else, and scored all six texts
blind. Every text therefore has two independent reads from different orderings.
The key is published in `pilot/samples/2026-12-11/key.json`.

**Instrument defects, recorded rather than hidden.**

- The rhyme dimension does not apply to W01: no sample claims a rhyme. Both
  judges nevertheless marked all six texts `concern` on rhyme. That uniform
  verdict is an artifact of the brief, not a finding about the texts. Rhyme is
  reported as **not applicable** for W01 and carries no signal here.
- Two samples began with agent narration ("I'll load the skill first." /
  "Ich lade zuerst die Skill."). One of those lines names the method and would
  unblind that sample. `make_blind.py` drops lines matching a narrow narration
  pattern for every sample alike and records which tags were hit; the raw
  answers in the samples folder are unchanged. It hit W01-A3 and W02-A1, one
  line each.
- The judge model is the host default and is **not pinned**. Same-model blind
  scoring is a defect-finding device. It is not independent evidence, and two
  judges agreeing is consistency, not truth.

**Per-dimension verdicts.** Six judgements per cell: three samples × two reads.

| Dimension | Arm A pass / concern / fail | Arm B pass / concern / fail |
|---|---|---|
| Natural German | 6 / 0 / 0 | 3 / 3 / 0 |
| Meaning / reference | 2 / 4 / 0 | 4 / 2 / 0 |
| Voice / originality | 6 / 0 / 0 | 6 / 0 / 0 |
| Prosody / speakability (page) | 4 / 2 / 0 | 2 / 4 / 0 |
| Rhyme / sound | not applicable | not applicable |
| Mode promise | 6 / 0 / 0 | 6 / 0 / 0 |
| Structure / development | 6 / 0 / 0 | 5 / 1 / 0 |
| Memorability | 6 / 0 / 0 | 6 / 0 / 0 |

**What the reads actually said.**

- Both naturalness concerns are in arm B: `die Tür fällt leise` (B1, a clipped
  idiom) and `ganz ruhig, mit mir selbst` (B2, a verbless fragment that withholds
  the decision). No judge found a naturalness defect in an A sample.
- The A arm lost on meaning where it withheld a referent: the doubled negative
  in `sie fragt nicht, sie weiß, dass ich sonst nicht alleine bin` (A2) and
  `die Schlüssel liegen im Umschlag, der Neue kann beginnen` (A3), where the
  second half explains what the image already showed. That is the trade the
  method appears to make: restraint buys naturalness and costs explicitness.
- Every B sample drew at least one prosody concern, mostly syllable-dense stage
  direction. Arm A drew two.
- Voice, mode and memorability did not separate. Both arms were read as
  competent, and no sample produced a `fail` on any dimension.
- The two judges picked the same best line in 3 of 6 samples and the same
  weakest line in 2 of 6. Where they differed, both names came from the same
  two or three candidate lines; the disagreements are about emphasis, not about
  which lines are weak.

**A convergence that is not a method effect.** A3 and B1 independently resolved
the brief as "keep the shop open" — the handover becomes a reopening. Both arms
are the same model, so this is a prior for this brief, not something the skill
taught. W01 leaves the setting open, which is why it is recorded here and not
"fixed": changing the registered prompt would invalidate the run.

**What this supports.** On one case, at n=3 per arm, under one model, the skill
arm produced more natural-sounding German and fewer prosody concerns, and
slightly weaker referential clarity, with no failures in either arm. Every
generation is published, including the ones that lost.

**What this does not support.** No superiority claim, no general quality claim,
no native-speaker claim and no performance claim. Two model reads are not a
native ear, and a page read is not a rap. The case where the method lost is as
important as the case where it won.

## Pilot 1 — part 2: 2026-12-11, W02 technical boom-bap

Same design and the same two arms. The brief asks for one clear multi-syllable
rhyme, a second and distinguishable rhyme type, marked lexical stress and marked
phonetic spans. Six samples, three per arm.

One arm-A slot failed four 300 s attempts and then succeeded first time at a
900 s cap. That is a harness finding, not a model failure; why that slot was
slow is not recorded. The cap is documented because the first four failures are
part of the run. Recorded tool use does not explain the delay: the W02 arm-A
runs in `pilot/samples/2026-12-11/run-meta.json` list only `skill`, with no file
read. Nothing in the harness blocked one — W01-A1 and W01-A3 both list `read`,
and their archived session events (maintainer copy, not committed) show
`references/rap.md`; the committed run-meta records only the tool name, not the
path. W01-A2 loaded the skill and read nothing. So the storytelling case opened
the rap reference, the rap case did not, and the split runs within one case.
This pilot therefore measured `SKILL.md` alone for W02, not `references/rap.md`,
and it is not evidence that the reference loads when a rap request arrives.

**Per-dimension verdicts.** Six judgements per cell: three samples × two reads.

| Dimension | Arm A pass / concern / fail | Arm B pass / concern / fail |
|---|---|---|
| Natural German | 4 / 2 / 0 | 4 / 2 / 0 |
| Meaning / reference | 3 / 3 / 0 | 4 / 2 / 0 |
| Voice / originality | 6 / 0 / 0 | 5 / 1 / 0 |
| Prosody / speakability (page) | 4 / 2 / 0 | 4 / 2 / 0 |
| Rhyme / sound | 3 / 3 / 0 | 6 / 0 / 0 |
| Mode promise | 4 / 2 / 0 | 4 / 2 / 0 |
| Structure / development | 6 / 0 / 0 | 5 / 1 / 0 |
| Memorability | 6 / 0 / 0 | 6 / 0 / 0 |

The one separation the judges report is rhyme: the baseline's claims passed
both reads on all three samples, the skill arm's did not. That is a judge
verdict, not a verified claim — see the crosscheck below.

**The rhyme finding, checked harder.** Because the rhyme column is the one place
the arms separate, the claimed spans were re-checked against standard German IPA
in `pilot/samples/2026-12-11/rhyme-crosscheck-W02.md`. That check is **not
blind** — it verifies individual claims, not texts — and it is a language-model
phonetics check, not a native ear.

- A1's headline rhyme (`verschwunden / gefunden`, two syllables, stress inside
  the span) is correct. One secondary row mislabels a prefix echo as a
  `rührender Endreim` and puts a stress mark on a secondary syllable.
- A2 has no row in the crosscheck file. The mismatch recorded here
  (`Berechnung / Besprechung`, third syllable `[nʊŋ]` against `[çʊŋ]`) is the
  maintainer's reading and is not part of the committed check.
- A3's headline claim does not hold. The designated multi rests on the secondary
  stress of a compound head (`MI-nus-stunden` / `Ü-ber-stunden`), and the span
  that does carry primary stress (`acht Stunden / Nachtstunden`) differs only by
  a segment outside the span — an echo, not a rhyme.

The baseline was **not** checked: `rhyme-crosscheck-W02.md` holds tables for A1
and A3 only, with no B rows. Nor can the baseline be assumed clean on a first
read. B2's headline is `Berechnung / Verrechnung` (one stem, two prefixes); B1
claims `obendrauf / auf` and `dokumentieren / kommentieren`; B3 claims
`argumentieren / dokumentieren`. Those are containment and shared-suffix
echoes, not independent rhyme choices. By the skill's own standard a stem echo
or a `Suffixreim` is sound-identical from the stress, but the shared morphology
is doing the work, so it does not count as the required multi. The baseline is
therefore unverified, not clean, and the rhyme comparison supports no verdict in
either direction until both arms are checked the same way.

The pattern is consistent and specific: the skill arm produces more rhyme *types*
and more annotation, and stretches the definition to do it. That is the failure
the skill's own reference warns about — a technically complex rhyme that makes a
claim untrue is a defect, not a bonus.

**What the judges missed.** Both reads passed A1's rhyme table and split on A3's.
A model judge reads the table and agrees with the label; it does not recompute
the span. That is the clearest argument in this pilot for checking a rhyme table
mechanically or with a native speaker instead of asking a model whether a rhyme
"works".

**Caveats.** n=3, one model, one case, non-native judges. The disputed spans are
quoted above, so a reader can re-check them without rerunning anything.

**Post-pilot probe (2026-12-13).** After 5.12.0 made the rap reference a required
first step, one W02-A1 rerun on `deepseek-v4.1-flash-free` read
`references/rap.md` and `rap-technique-examples.md`, and one rerun on
`deepseek-v4-pro` read `references/rap.md`. Both succeeded on the first attempt.
That is two slots, not the ten-slot, two-model gate in `QUALITY-TODO.md`.

**What this supports.** No quality advantage for the method on W02. Rhyme
accuracy separates the arms in the judges' reading, but only arm A was checked,
so neither arm can be called more accurate on the committed evidence. Arm A's
naturalness, structure and memorability were equal or slightly ahead, and nothing
failed outright.

## Pilot 1 — what the two cases add up to

| | W01 storytelling | W02 technical boom-bap |
|---|---|---|
| Natural German | A ahead (6/0 vs 3/3 concerns) | equal (4/2 both) |
| Meaning / reference | B ahead (4/2 vs 2/4) | B slightly ahead (4/2 vs 3/3) |
| Prosody (page) | A ahead (4/2 vs 2/4) | equal (4/2 both) |
| Rhyme accuracy | not applicable | judges: B ahead (6/0 vs 3/3); crosscheck: unverified |
| Voice, mode, structure, memory | equal or near-equal | equal or near-equal |

Across the twelve samples there is **no consistent quality advantage**. The
hypothesis that Taktwerk writes better German rap than a competent plain prompt
is not supported by this pilot. What the pilot does show is that the skill
changes what the model does: it annotates more, produces more rhyme types, and
over-claims. That is a concrete, fixable behaviour and it is the next experiment,
not a marketing line.

No craft edit is made on this evidence alone. The proposed change is recorded in
`QUALITY-TODO.md`: one rule in the rhyme guidance (a claimed span starts at the
primary lexical stress; otherwise label it and do not count it as the required
multi) and a re-run of W02 with the same harness to see whether the over-claim
rate changes.

## Exit criteria

The suite is not complete until all 42 sample/review slots are accounted for,
including failures. Summarize per case rather than averaging everything into
one score. List repeated failure patterns, regressions and disagreements among
reviewers. Keep native-speaker and performance status separate from model
self-assessment and mechanical validation.

Status 2026-12-19: all 42 ledger slots are accounted for (6 pilot + 36 craft
suite), and the 12-slot prompt-v2 packaged rerun is recorded in
`suite/samples/2026-12-18-rerun/`. The original run still has four unassisted
slots, three fixture-blocked W11 slots and one contaminated W14 slot; the rerun
unblocked all three W11 slots and loaded `W06-1` and `W13-1`, but `W08-2`,
`W13-2`, `W14-1` and `W14-2` ran unassisted. The 2026-12-19 follow-up
(`suite/samples/2026-12-19/`) loaded `W13-2`, giving W13 three clean
skill-loaded samples across versions; `W14-2` ran unassisted again and stays
non-method evidence, so W14 still has two clean skill-loaded samples across
versions (one clean v2 review). Native review and performance testing remain
open.
