# Lyric audit checklist

A review instrument, not a verdict. It finds **locatable defects**; it cannot
tell you whether a line is good, whether the hook lands, or whether the flow sits
on the beat. Those need an ear.

Use it as an **optional** diagnostic for a full audit or benchmark, or paste it
into any model with one lyric. It is not required for a normal DEEP song. Every
item has a concrete test, so the model does not invent its own standard. Report
each item as `PASS`, `FAIL` (with bar and quoted words) or `N/A`; never a score.

Three tiers:

- **B - blocker.** Objective or near-objective. A FAIL stops the render.
- **M - major.** Craft. A FAIL is a rewrite candidate; the writer decides.
- **E - ear.** The model only asks the question; a human answers.

Labels: items are craft practice unless the text says otherwise. Nothing here
certifies native idiom, rhyme or performance.

## Contents

- Context the audit needs
- Common misreadings
- A. Package and length
- B. Structure
- C. German naturalness
- D. Prosody, stress and flow
- E. Rhyme
- F. Image, meaning and voice
- G. Hook
- H. Slop and cliché
- I. Claims and rights
- How to report
- Calibration - 2026-12-13

## Context the audit needs

Some items cannot be judged from the lyric alone. Ask for the missing piece, or
mark the item N/A - never guess:

- **Package:** title (A6), style (A7, A9, B7-B9), exclude (A8).
- **Brief:** requested range (A2), section order and line count (A11, A12), hook
  repeats and structure (B1-B6), hook/title match and final turn (G5-G7).
- **Music:** tempo and genre (D9, D10, E15), intended rhyme scheme (E8), and
  the writer's intended delivery map where one exists (D17–D20).

**The brief overrides a craft default.** If it explicitly asks for something this
list would otherwise flag - a verbatim final chorus, an unrhymed pre-chorus, a
long line, a labelled near rhyme - mark PASS and add a note. The list supplies
defaults; the brief is the spec.

## Common misreadings

- Tags are single-bracket: `[Verse]`. There is no `[/Verse]`, and no closing tag of any kind.
- "At least one concrete detail" tests presence, not count. Two or three images are fine.
- D3 and D4 are genre-aware: strict in rap, relative to the melody in sung genres.
- E4 applies only to a line presented as a rhyme. If it is not, N/A.
- The brief overrides a default: a turn it names is planned, not "new information".
- N/A is always available. A guess is worse than N/A.

## A. Package and length

| ID | Tier | Check | Test |
|---|---|---|---|
| A1 | B | Lyrics fit the field | Count characters of the lyrics block, tags and line breaks included. FAIL above 5,000. |
| A2 | B | The requested range is met | If the user named a range (for example 4,000-5,000), the count sits inside it. FAIL outside. |
| A3 | M | `[End]` is present | Search the block for `[End]`; a missing tag is a warning, not a render blocker. |
| A4 | B | Section tags are well formed | Each tag sits on its own line in single brackets, `[Verse]`. Suno has no closing-tag syntax: do not expect `[/Verse]`. |
| A5 | B | No commentary inside the lyric | No prose, notes, translations or stage directions between tags. Parentheses are **sung**, not interpreted: a cue in `(...)` is a FAIL; move it into a bracketed header. |
| A6 | B | Title fits | At most 80 characters, one line. |
| A7 | B | Style fits | At most 1,000 characters. |
| A8 | B | Exclude fits | At most 1,000 characters. |
| A9 | M | Style carries no negations | Search Style for `no`, `not`, `ohne`, `kein`. Move to Exclude. |
| A10 | M | Language switches are intentional | Any switch has a reason in the brief or voice; otherwise treat it as a rewrite candidate. |
| A11 | M | Section order matches the brief | Compare the tag sequence with what was asked. |
| A12 | M | Line count matches the stated shape | If the handback says 3 x 12 + 3 x 4, count the lines. Allow +/- 2. |

## B. Structure

| ID | Tier | Check | Test |
|---|---|---|---|
| B1 | M | Hook repeats verbatim | Compare hook occurrences word for word. |
| B2 | M | The final hook changes only where intended | Diff the last hook against the first. |
| B3 | M | Verses are consistent in length | Compare bars per verse. FAIL above a 4-bar spread. |
| B4 | M | No section runs long | Any section over 24 bars needs a stated reason. |
| B5 | M | The bridge earns its place | It changes the argument or the scene. If it only repeats, FAIL. |
| B6 | M | Intro and outro stay short | Each under 8 bars unless the brief says otherwise. |
| B7 | M | One lead genre in Style | Count genre names. Two is a blend, three is mush. |
| B8 | M | Tempo appears once | One BPM figure, no competing ranges. |
| B9 | M | Vocal type appears once | One lead description; no contradictions. |
| B10 | E | Does the structure serve the song? | Ask; do not answer. |

## C. German naturalness

| ID | Tier | Check | Test |
|---|---|---|---|
| C1 | M | Every line has a finite verb, or a deliberate ellipsis | Locate the verb. If missing, is the ellipsis idiomatic? |
| C2 | M | Main clauses keep the verb in second position | Read the clause; a non-finite verb in slot two is a FAIL. |
| C3 | M | Subordinate clauses put the finite verb last | Check every `weil`, `dass`, `wenn`, `obwohl`. |
| C4 | M | Prepositional case is correct | For each preposition, name the case it governs and check the article. |
| C5 | M | Verb government is correct | Check the preposition or case each verb requires. |
| C6 | M | No English calques | Translate the line back to English; if it is English word order, FAIL. |
| C7 | M | Collocations are idiomatic | Ask whether a native speaker would say it in this register. |
| C8 | M | Address form stays consistent | `du`, `ihr`, `Sie` do not mix without a reason. |
| C9 | M | No accidental dialect mix | Regional forms match one region, or the brief. |
| C10 | M | Compounds are grammatical | Check linking elements (`-s-`, `-n-`) and gender. A case or adjective-ending error belongs to C4 or C15, not here. |
| C11 | M | No double negation unless intended | Count negations per clause. |
| C12 | M | Pronouns have one referent | For each `er`, `sie`, `es`, name the noun. |
| C13 | M | Tense is consistent | Mark the tense of each verb; note intentional shifts. |
| C14 | M | No dangling participle | The participle's subject must be the clause subject. |
| C15 | M | Adjective endings agree | Check case, number and gender. |
| C16 | M | No opaque invented words | Coined words or compounds must stay intelligible in context; FAIL only when the meaning is obscured. |
| C17 | M | Contractions match register | `hab`, `is`, `nem` only where the register allows. |
| C18 | M | No abstraction pile-up | Count abstract nouns per line. More than one without a referent is a FAIL. |
| C19 | M | No genitive metaphor chain | Look for `der X des Y` used as an image without a scene. |
| C20 | M | Sentence length varies | Mark lines over 15 words. Three in a row is a FAIL. |
| C21 | M | Spoken contractions are natural and consistent | List every elided form (`geh'n`, `hab'`, `auf'm`, `'nen`); it must fit the speaker and register, be spelled one way in every repeat, and not be stacked as dialect costume or used only to save a syllable. Written-full forms in a casual voice are a rewrite candidate. |

## D. Prosody, stress and flow

| ID | Tier | Check | Test |
|---|---|---|---|
| D1 | M | Stress falls where the word wants it | Mark the primary stress; compare word stress, sentence focus and beat placement separately. |
| D2 | M | No accidental stress shift | Read aloud; a shifted stress on a content word is a FAIL. |
| D3 | M | Line length is stable within its genre | In rap, syllables per line stay within +/-3 inside a section. In sung genres, compare against the melody phrase, not the line: variation that follows the tune is not a defect. |
| D4 | M | No line outruns its section | Compare each line with the section's median; 30% longer needs a breath mark or a split. In rap at 90 BPM or faster, also flag any line over 60 characters. Do not apply the 60-character figure to slow sung genres. |
| D5 | M | Breath points exist | Find a breath every 2-4 bars. |
| D6 | M | No consonant pile-up at tempo | Say the line at the target BPM; clusters that slow it are a FAIL. |
| D7 | M | Pickups are intentional | A line starting before the beat must be marked or obvious. |
| D8 | M | No swallowed endings | Say the line; endings that disappear are a FAIL. |
| D9 | M | Syllables per bar suit the tempo | Run `flow_check.py` or count manually against the BPM. |
| D10 | M | No doubletime outside a doubletime section | Compare syllable density with the section's stated feel. |
| D11 | M | Hook vowels are open | Check the stressed vowel of the hook's key words. |
| D12 | M | Hook has no tongue-twister | Say the hook twice at tempo. |
| D13 | M | Pauses are not padding | Every pause must mark a turn, a breath or a beat. |
| D14 | E | Do line ends land on the beat? | Ask; only a recorded take answers — the page cannot show it. |
| D15 | M | Enjambment does not break meaning | Read across the line break; if the sense stalls, FAIL. |
| D16 | E | Does it sit on the beat? | Ask; only a recorded take answers. |
| D17 | M | Delivery varies with the section's job | Mark pocket and energy (low / medium / high) per section. Whole song at one pocket/energy with no deliberate contrast or development is a FAIL unless the brief asks for it. |
| D18 | M | The delivery map is realized, not just labelled | Compare each section's pocket/energy with its header cue, STYLE and written rhythm (line length, rests, stress). Contradictory cues, bare headers across a changing song, or a label with no textual support is a FAIL. |
| D19 | M | Emphasis marks the meaning, not a wall | Find the main stressed word per line/bar. CAPS is used at a peak (once or twice), not throughout; a rest, short line or changed final line does the emphasis where CAPS would be shouting. Confused focus or constant shouting is a FAIL. |
| D20 | E | Does emotion arrive in the voice? | Ask; only a listener can say whether the intended feeling reached a take. |

## E. Rhyme

| ID | Tier | Check | Test |
|---|---|---|---|
| E1 | M | Every claimed rhyme starts at primary stress | Mark the stress; a match beginning on secondary stress is weaker and must be labelled. |
| E2 | M | No same-stem match counted as a multi | `Berechnung / Verrechnung` is an echo, not a multi. |
| E3 | M | No suffix-only match counted | `argumentieren / dokumentieren` is an echo. |
| E4 | M | Near rhymes are labelled | Only for lines positioned as a rhyme. If the pair is not presented as one, N/A — do not invent a rhyme claim. |
| E5 | M | No spelling-only rhyme | Check the sounds, not the letters. |
| E6 | M | Vowel length matches for a perfect rhyme | Long against short is a near rhyme. |
| E7 | M | Coda matches for a perfect rhyme | The sounds after the stressed vowel must agree. |
| E8 | M | The scheme is consistent within a section | Mark the scheme; an unannounced break is a FAIL. |
| E9 | M | Rhyme words are not repeated by habit | List rhyme words and distance; a repeat is fine as a deliberate device, otherwise a rewrite candidate. |
| E10 | M | No filler to reach a rhyme | Any word that exists only for the ending is a FAIL. |
| E11 | M | No inverted syntax for a rhyme | Reorder the line; if the natural order loses the rhyme, FAIL. |
| E12 | M | The punchline lands on the rhyme | Mark the punch word; it should be the rhyme word. |
| E13 | M | Multis are real spans | Check two or more matching stress groups, not one plus filler. |
| E14 | M | No rhyme on function words only | `und / rund` alone is not a rhyme worth claiming. |
| E15 | M | Density suits the genre | Compare with the genre card's expectation. |

## F. Image, meaning and voice

| ID | Tier | Check | Test |
|---|---|---|---|
| F1 | M | Every image has a referent | Name what the image points at. |
| F2 | M | At least one concrete detail per verse | Presence, not count: two or three images are fine. Verses only; do not apply this item to a chorus. |
| F3 | M | No abstraction without a scene | Each abstract noun needs a place, object or action. |
| F4 | M | No personified feelings | `die Angst schreit` needs a reason beyond decoration. |
| F5 | M | No free-floating `Freiheit`, `Schmerz`, `Liebe` | Name the object or the scene. |
| F6 | M | Each verse changes something | State what changed. |
| F7 | M | The speaker wants something | Name the objective. |
| F8 | M | The counterpart is identifiable | Name who is addressed. |
| F9 | M | No line explains the joke | Delete it; if nothing is lost, FAIL. |
| F10 | M | No moralising | The line shows; it does not instruct. |
| F11 | M | No costume slang | Every slang word must be one this speaker would use. |
| F12 | M | No borrowed persona | The voice is this character, not an artist impression. |

## G. Hook

| ID | Tier | Check | Test |
|---|---|---|---|
| G1 | M | The hook carries one idea | Summarise it in one sentence. |
| G2 | M | The hook repeats a load-bearing phrase | Name the phrase and what it carries. |
| G3 | M | The hook is singable at tempo | Say it twice at the BPM. |
| G4 | M | The hook does not explain | Check for clauses that justify rather than state. |
| G5 | M | The hook words match the title | Compare; near-match is allowed. |
| G6 | M | The final hook escalates or earns its repeat | State what is added or turned. A verbatim repeat is a craft choice: FAIL only if it adds nothing and the brief asked for a turn. |
| G7 | M | No unplanned information in the last hook | A turn the brief names is not new information. FAIL only additions the brief did not ask for. |
| G8 | M | Hook length is 4-8 bars | Count. |

## H. Slop and cliché

| ID | Tier | Check | Test |
|---|---|---|---|
| H1 | M | `in mir` appears at most once | Count. |
| H2 | M | No `Seele` / `Herz` / `Feuer` cluster | Count within the whole text. Three or more is a FAIL. |
| H3 | M | No `jede Nacht` / `jeden Tag` filler | Search; each needs a specific content. |
| H4 | M | No `wir sind` statement lines | Search; a definition line is usually an explanation. |
| H5 | M | No `doch` at every turn | Count; more than one per section is a tic unless the repetition is deliberate. |
| H6 | M | No three-adjective list | Search for triples; each needs a reason. |
| H7 | M | No rhyme-driven nonsense | Every line must survive being read without its rhyme. |
| H8 | M | No machine-symmetry | Check for identical line lengths and closed couplets throughout. |
| H9 | M | No borrowed profundity | A quote or aphorism must be earned by the scene. |
| H10 | E | Does it sound like a person? | Ask; do not answer. |

## I. Claims and rights

| ID | Tier | Check | Test |
|---|---|---|---|
| I1 | B | No native-quality claim without a named reviewer | Search for `native`, `checked`, `verified`. |
| I2 | B | No performance claim without a recorded take | Search for `flow verified`, `sits on the beat`. |
| I3 | M | Pronunciation risks are flagged | List words with clusters, umlauts or English spelling. |
| I4 | B | Numbers and facts are sourced or removed | For each number, name the source. |
| I5 | B | No third-party lyric quoted | Check against the quotation policy: at most two bars, with source. |
| I6 | M | Style matches the lyric's genre | Compare the Style prompt with the genre card. |

## How to report

One line per FAIL, nothing else:

```text
C5 FAIL, bar 7: "wartet auf" needs "auf" + accusative, text has dative.
E10 FAIL, bar 12: "Energie" exists only to rhyme with "sie".
D4 FAIL, bar 3: 71 characters without a breath mark.
```

Then a summary of counts by tier. Do not average, do not score, do not rewrite
unless asked. One defect gets one ID: report it under the most specific item, and
do not stretch a category to fit.

## Calibration — 2026-12-13

The delivery-pass checks C21 and D17–D20 were added 2026-12-21 from the
`delivery.md` pass and have not yet been calibrated against a listener panel;
treat them as practice questions, not measured thresholds.

Three texts, one model per run, all 109 items then in the list applied (the list now has 114):

- **5,467 characters, over the field limit:** 11 FAIL, 1 of them tier B (A1).
  Beyond the length it found unrhymed couplets, a suffix-only match
  (`Fiktion / Animation`), a stem echo (`stellst / entstellst`), five `doch` in
  one verse and a 73-character line without a breath.
- **4,057 characters, approved by ear:** first run 3 FAIL, 1 tier B — a missing
  `[End]`. A second run found A3, C5 and H5: the blocker is stable, the third
  craft item varies. C5 caught a real missing preposition
  (`während euch der Nächste vorüberzieht`; Duden lists
  `an jemandem vorüberziehen`), which the first run missed. Approval by ear
  catches neither grammar nor a package omission.
- **A slow acoustic song, 1,780 characters:** 9 FAIL. Two were real (a sung
  parenthetical cue, a case error in „das graue Stahl“); three were the model
  stretching an item past its scope (F2 on a chorus, an invented rhyme claim);
  four were D4's 60-character rap threshold applied to a sung genre. The four
  misfires changed the wording, not the song: D4 is now relative to the section,
  F2 says verses only, E4 only applies to a stated rhyme, and A5 names the
  parentheses rule.
- **A synthetic indie-pop text with full context, 1,594 characters:** 2 FAIL,
  0 tier B. E10 caught a filler that restated the word before it. G7 fired on a
  final-chorus turn the brief had explicitly asked for, which changed the item:
  a briefed turn is not new information, and the brief now outranks every craft
  default in the list.

- **A 305-character indie-pop example with a full brief:** 2 FAIL, 0 real. A4
  invented a `[/Verse]` closing tag - Suno has none - and F2 counted images
  instead of checking presence. Both were wording: A4 now says the tag is
  single-bracket, F2 says at least one detail, not exactly one.
- **The same example, audited independently:** 2 FAIL, 0 tier B. It did not
  invent the closing tag (that misreading was model-specific) but it counted
  images again (item-wide) and flagged D3 on a sung verse with a 12/8 syllable
  spread (genre-blind, like D4 before it). D3 is now genre-aware, and a
  "Common misreadings" section names the traps up front.

A good-sounding text can still carry a blocker; that is the point of the list. A
finding is not a verdict on the song — A1 and A3 decide whether it renders, the
rest is a rewrite list you are free to ignore.
