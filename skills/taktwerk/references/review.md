# Reviewing and reworking text

Use this when the user hands you lyrics, a draft, a translation or a finished
song. The job is diagnosis first, then the smallest edit that fixes the cause.
Never replace a lyric silently, and never pass a rewrite off as a polish.

## Contents

Read once without editing · Diagnose in this order · Levels in practice · Show the diff
· Keep-list · German review traps · English review traps · Translation and machine-
written text · Hand back

## 1. Read once without editing

Read the whole text before touching a line. Note:

- **The song job:** story, toast, rant, character piece, joke, lament?
- **The frame:** who sings, to whom, in what room, at what hour?
- **The best line:** the one that already sounds true. It anchors the rewrite.
- **The first break:** frame, structure, hook, idiomatic language, meaning,
  rhyme, prosody/performance, then mechanics. In German rap, an elegant rhyme
  does not compensate for a phrase no speaker would use. Check the delivery
  pass too: flat pocket/energy, no breath, emotion only as a label, or absent
  natural contractions in a casual voice (`delivery.md`).

Ask at most three questions, and only when the answer changes the edit:

1. Which lines are off-limits, or must survive verbatim?
2. Is the story true, or is it a character?
3. Is this a polish (L1), a section rewrite (L2), or a new lyric (L3)?

If the request already answers these, do not interview. State the level you
chose and start.

**A check is not a rewrite.** `Prüf`, `check`, `proofread` or "before I spend
credits" asks for a verdict, not a new lyric. Run the validator, name every
error, name every warning with a reason, and stop. Offer the level you would
use in one sentence; do not rewrite a line until the user says yes.

## 2. Diagnose in this order

Fix the highest layer first. Editing words while the frame is wrong wastes both
passes.

1. **Song job and frame.** A chorus cannot fix a song that does not know what it
   is for.
2. **Structure.** Verse/chorus contrast, hook placement, final-chorus payoff,
   total length, `[End]`.
3. **Hook and scene.** Is there a repeatable line, image or turn? Does the
   chorus invite participation rather than merely summarise the plot?
4. **German idiom.** Case, verb government, collocations, word order, particles,
   register, dialect, `du`/`Sie`, and intentional code-switching.
5. **Rhyme and meaning.** Check the sound from the last stressed nucleus, then
   ask whether the line still says what the speaker means. Do not trade idiom
   for a perfect rhyme.
6. **Prosody, delivery and performance.** Lexical stress, phrase focus,
   subdivision, pocket variation, emphasis, breath, natural contractions,
   consonant clusters and the actual beat; a text-only check is provisional
   (`delivery.md`).
7. **Suno mechanics.** Tags, cues, parentheses, limits, `[End]`.

`craft.md` §9 has the revision protocol; `craft-lookup.md` §10 has the symptom table. This file is
the worked version.

## 3. Levels in practice

| Level | You may change | You must keep |
|---|---|---|
| **L0** | tags, order, breath gaps, line breaks | every word |
| **L1** | filler, grammar, stress, weak rhyme, calque | story, images, most lines |
| **L2** | whole specified sections | frame, best lines, hook concept |
| **L3** | everything | the brief, and only the brief |

### L0 — formatting only

```text
- [Refrain]
+ [Chorus]
  Ich hab das Licht noch brennen sehen
```

Every word kept. L0 also covers: removing `(whispered)` directions, numbering
verses, adding `[End]`, splitting a wall of text into sections, and moving a
cue out of the lyric into the header.

Say what you touched: `L0 — tags and line breaks only. Words unchanged.`

### L1 — line polish, story intact

German:

```text
- Ich hab wirklich oft an dich gedacht
+ Ich hab oft an dich gedacht
  (filler; the line scans without it)

- Das ist, warum ich noch hier bleib
+ Deshalb bleib ich noch hier
  (calque; German wants the adverb, not "Das ist, warum")
```

English:

```text
- Never have I felt this way before
+ I never felt like this before
  (stiff inversion; spoken order)

- I really don't know what I'm supposed to do
+ I don't know what I'm supposed to do
  (filler out; the line still scans)
```

An L1 pass that rewrites every line is an L3 pass in disguise. Count the lines
you changed and say the number.

### L2 — rewrite a named section

Keep the frame, the best lines and the hook idea. Rewrite only the sections the
user named, or the one section the diagnosis proved is broken.

The bracketed slots are placeholders from the brief, not lines to copy.

German, verse 1 — same absence, concrete scene:

```text
before
[abstract claim: how empty it is without you]
[abstract claim: how cold and alone the speaker feels]

after
[a concrete object of yours still sits where it was]
[what about it is visibly changing]
[a small action the speaker takes]
[what the speaker does with it, or cannot do]
```

English, chorus — same claim, no abstract summary:

```text
before
[abstract claim about emptiness]
[abstract claim about not knowing what to do]

after
[a detail of yours still where you left it]
[what is visibly changing about it]
[a small action the speaker takes]
[the turn or consequence of that action]
```

L2 keeps the hook concept but may change the hook wording. Say so explicitly if
it does.

### L3 — new lyric from the same brief

No line diff. You get a new text, plus a short note:

- what survived: title, frame, one image, one fact;
- what you dropped and why;
- the brief you wrote from.

Do not call it a rewrite. If the user asked for "improve", L3 is the wrong
default.

**A fragment is not a level.** Four lines on their own are too thin to polish,
so the four lines get L2 treatment and the song around them is new material. Say
it that way: `L2 on your four lines, new material around them`. Do not label it
L3 — L3 replaces the concept, and here the concept is what you kept.

## 4. Show the diff

Use this shape for L0–L2:

```text
L1 — verse 1 and chorus. Story kept; 5 of 16 lines changed.
KEPT: "Die Wohnung bleibt zu still" — best line, untouched.
- old line
+ new line
  (why: filler / stress / calque / rhyme-first / image)
WHY NOT MORE: verse 2 already has two concrete details and a clean turn.
```

Rules:

- One `old → new → why` per changed line. No unexplained edits.
- Mark deletions and additions; do not paste a whole new lyric and call it a diff.
- Name the lines you kept, especially the best one.
- If you changed the hook, the level is at least L2. Say it.
- If you fixed grammar but kept an intentional roughness, say that too.

## 5. Keep-list

Never change without asking:

- names, dates, places and facts the user supplied;
- dialect, slang, profanity and deliberate misspellings that carry voice;
- a hook or title the user is attached to;
- lines marked off-limits;
- the ending, if the user wrote it as a punchline.

Roughness is not automatically a defect. A line that is grammatically wrong but
singable and in character may be the best line in the song.

## 6. German review traps

- **Transliterated umlauts as house style.** Restore `schön`, `Straße`, `für`.
  Keep transliteration only as a one-word performance repair.
- **Calques.** `Das ist, warum ich hier bin` → `Deshalb bin ich hier`;
  `Ich bin gut` as an answer to "how are you" → `Mir geht es gut`. Rewrite the
  phrase, not the whole verse.
- **False friends.** `bekommen` is receive, not become (`werden`); `Handy` is a
  mobile phone, not handy (`praktisch`); `Ich bin heiß` means sexually aroused
  or enthusiastic, not warm (`Mir ist heiß`). Check the meaning before you fix
  the grammar.
- **`Sinn machen`.** Colloquial, not wrong; `Sinn ergeben` or `sinnvoll sein` is
  the written form. Its Anglicism status is disputed, so do not mark it as an
  error in dialogue.
- **Verb position and inversion.** German main clauses normally use V2 and
  subordinate clauses often place the finite verb at the end. Poetic inversion
  and ellipsis can work, but if the order exists only to reach the rhyme, read it
  aloud and rewrite it unless the speaker's voice clearly earns the deviation.
- **`du`/`Sie` mixing.** Pick one register unless the switch is a deliberate
  insult or distance.
- **Dialect as costume.** One regional word can land; a whole verse of it needs
  a reason and a native ear.
- **Stress.** Keep lexical stress recognisable. Separable prefixes carry stress
  (`ich STEIG hier EIN`), but may sit offbeat when the displacement is deliberate.
  Suffixes often have weak or secondary stress; check the actual word, not a
  blanket suffix list.
- **Compounds.** A long compound on fast notes is a prompt to test articulation,
  breath and subdivision, not an automatic error. Unpack it only when the phrase
  actually fights the pocket.

## 7. English review traps

- Filler adverbs: `really`, `very`, `truly`, `somehow`, `just`.
- Abstract summaries where a scene belongs: `empty`, `lost`, `broken`.
- Inversions written only for the rhyme: `Never have I...`, `Dark was the...`.
- Slop pairs: `neon/echoes/ghosts`, `fire/desire`, `heart/start`.
- Mixed spelling: pick UK or US and keep it.
- Contractions that fight the meter; expand only where the stress needs it.

## 8. Translation and machine-written text

**A translation** can fail in two places: the source is weak, or the translation
is literal. Diagnose which before editing. At L1, fix calques and word order; do
not re-translate the whole lyric. If it reads like a translation of a
translation, rewrite natively at L2 and keep the meaning, not the syntax.

**Machine-written text** gets the humanize pass in `craft.md` §9: keep the idea,
keep the good lines, remove clichés, add concrete detail, simplify the hook,
break predictable rhymes, fix prosody, strip junk. L3 only if the user asks for
it.

## 9. Hand back

On a DEEP task (a new full song or a review), an optional fresh-context second
reader (`subagent-review.md`) can give line numbers and a verdict, never a
rewrite. Run it when the text is uncertain or risky, when the user asks, or
before a paid render; a good, clear text may skip it with `second reader
skipped: <reason>`. If you run it, wait for its verdict before delivery; if no
verdict arrives, work through the diagnosis order in §2 and the keep-list in §5
yourself and disclose the skip. In a QUICK pass — and in DEEP without a reader —
do that diagnosis yourself, and say which one you did.

- Level and scope in one line.
- The best line that survived.
- The diff list, or the L3 keep/drop note.
- The revised text in paste-ready `TITLE / STYLE / EXCLUDE / lyrics` form if it
  is going to Suno; clean reader copy otherwise.
- Validator result, when a check was part of the task. Use
  `check_song.py --lyrics-only` while the text has no title or style, and the
  full check once it does.
- One line on what you did not change, and why.
- At most three prioritized fixes. More than three and the writer cannot tell
  which one matters; list the rest as optional.
