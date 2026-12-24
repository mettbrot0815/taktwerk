# Style reference

Load this when the user names a rapper, song, album or scene as a style model
("sound like X", "flow like this song", "use these lyrics as reference").
This file turns a reference into a **technique profile**, not a quote bank.

## Rights and boundaries

- Never store, commit or paste third-party lyrics into the skill, repo,
  fixtures or the answer. Treat supplied lyrics as transient analysis input.
- Keep any private analysis corpus in a gitignored scratch folder, never in
  the shipped skill. Public repo rules allow at most two bars quoted for
  criticism, with source and third-party notice; those bars stay outside the
  CC BY grant.
- If rights are unproven, do not ingest the lyrics as a reusable reference.
  Offer the technique-profile route instead. Own, explicitly licensed or
  public-domain texts can be used as agreed, but stay out of the shipped skill.
- Style is not impersonation or a borrowed persona. Suno treats well-known
  artist names as a moderation risk; translate the sound into era, instrument,
  vocal, flow and production traits (`genres.md`).
- Do not reproduce full lyrics from memory. If no sample is supplied, ask for
  two or three songs or a few observable features; otherwise use `genres.md`
  and label the result as a genre starting point.
- Two or three songs are the minimum for a profile; with one song, call it a
  sketch and say so. With only titles or links and no rights-cleared text,
  do not ingest lyrics: use public metadata, interviews or technique
  descriptions, ask for 2-3 songs' observable features, or fall back to the
  `genres.md` starting point.

## How to read the reference

Read only what the user supplies or what you may read transiently. Mark
observations Fact (in the text/audio), Practice (craft convention) or
Judgement (taste). Keep counts approximate and call them estimates, not
measurements. Use these axes:

1. **Bar and line shape** - bars per section, syllables per bar range and
   spread, line breaks, enjambment, one-line vs multi-bar phrases, density
   contrast between sections.
2. **Flow and stress** - where stressed syllables land in the bar, on-beat vs
   laid-back or rushed pocket, syncopation, pickups, pauses and breath gaps,
   ad-lib answers, energy curve within a verse.
3. **Rhyme architecture** - end-rhyme density, share of multi-syllable and
   internal rhymes, chains vs couplets vs unrhymed bars, near-rhyme policy,
   wordplay types (compound split, homophone, suffix echo), hook repetition.
4. **Imagery mechanics** - referent families (work, street, money, family,
   place, time, body, object), sensory channels, metaphor construction,
   personification, how cost or risk shows, what stays unexplained, recurring
   motifs and their function (not their wording).
5. **Register and syntax** - address (ich/du/wir), stance, sentence length,
   fragments, word order, contractions, dialect or borrowings, profanity
   level, code-switching, how direct the statement is.
6. **Structure and hook** - verse length, hook type (sung, spoken, chant),
   placement and repetition, pre-hook or bridge turns, opening move and final
   move, how the last line lands.

Separate **what the reference does** from **what it says**. Never turn a
memorable line into a template; note the mechanism, not the wording.

## Output: the technique profile

Return a compact profile the user can reuse for future drafts (max ~250 words).
The brackets are placeholders; fill them without quoting lyrics:

```text
REFERENCE PROFILE - [reference, no lyrics quoted]
Samples used: [what was supplied or read; date]
1 Bar shape: [range + density contrast]
2 Flow: [pocket, stress, pauses, ad-libs]
3 Rhyme: [architecture + wordplay types]
4 Imagery: [referent families + mechanisms, no quoted lines]
5 Register: [address, syntax, profanity, dialect]
6 Structure: [hook and turn pattern]
7 Do / avoid: [3-5 concrete craft commands]
Limits: [what was not observable or is judgement]
```

Write every row as a constraint the model can follow. Do not include reference
lines, signature phrases or artist-name prompt text.

## Apply it to a draft

- Treat the profile as a constraint layer on top of the user's brief, not as
  content: topic, scene and concrete nouns come from the brief (`SKILL.md`
  Fresh material rule).
- Check the draft for accidental copying: no line, phrase or distinctive
  image from the reference. Replace any hit with the same mechanism built
  from the user's own scene.
- If the profile conflicts with the brief (for example a laid-back pocket vs
  a battle verse), the brief wins; name the conflict.
- In STYLE, translate the profile into generic production and delivery
  descriptors and leave the artist name out (`genres.md`).
- For rap references, turn the profile into explicit task QA targets: a
  syllables-per-bar range, at least two end-rhyme pairs (or the profile's
  rhyme architecture), and a pocket/energy target. These are editorial checks
  for the draft, not `check_song.py` rules; the checker never certifies rhyme.

## No-copy gate (transient audit)

Keep every profile field schema-level: no stored rhyme-word lists, signature
phrases, line-length tables, ad-lib lists or metaphor tokens lifted from the
reference; any comparison data is transient and never saved.

Ban these copy leaks: signature phrases, hook cadence, ad-lib catchwords,
distinctive metaphor families, syntax tics and persona biography, plus 1:1
line lengths or section shapes.

If the reference text is available transiently, compare the draft against it
before delivery:

- shared word 5-grams and near-identical line spans;
- line-ending rhyme words, suffixes and homophones;
- syllables per bar and hook repetition skeleton.

Flag verbatim or deck-level overlap for rewrite. Do not flag common near
rhymes, a shared genre metaphor family, syntax register or ad-lib conventions:
those are style, not copying. Before any render or delivery, check
mechanically that the artist name is absent from STYLE and the lyrics.
