# Anti-slop

Load this before any L1–L3 pass, and whenever a draft "sounds like AI" but you
cannot say why.

A banned-word list is the weakest form of this advice. Remove `Herz` and the
model writes `Seele`. Remove both and it writes `das Leuchten in mir`. The words
were never the problem.

**The principle.** Language models are trained on large collections of text and
can reuse high-frequency phrases, familiar metaphors and common structural
patterns, especially when the brief gives them little to constrain. That tendency
is not a precise definition of "slop", and originality is not the same as
randomness. Here, slop is a craft judgement: a line feels interchangeable,
unearned or detached from the speaker. The repair is not to ban words but to add
a **referent** (what the line points to), a **cost** (what the speaker risks or
loses) and a **break** (a choice this particular speaker would make).

**Examples are patterns, not material.** Never reuse a prop, image, phrase or
line from this file (or from an earlier draft in this conversation) in a lyric.
Every repair takes its concrete nouns and actions from the user's brief or the
speaker's world; placeholders in brackets show where they go.

**These are low-specificity patterns, not proof of AI authorship.** A human can
write every one of them, and a model can write a good line with a familiar
metaphor. The question is whether the line does its job, not who typed it.

That is checkable without a lexicon. Six tests, in this order.

For false-shine vocabulary and the one-lift discipline, see `wortschatz.md`;
for voice directions that sound natural rather than generic, see `stimmen.md`.

## Contents

The six tests · The mechanisms · The repair ladder · What is not slop · The usual
suspects — examples, not a ban · Suno-specific tells · The check before handoff · Where
this comes from

## 1. The six tests

1. **Referent.** Ask what the line points to: a place, object, action, memory,
   person or specific thought. Not every lyric needs a literal prop; an abstract
   line can work when its point of view, consequence or wording makes it specific.
   If the line could belong unchanged to any speaker, inspect it.
2. **Cost.** What does the singer lose, pay, or fail to do? A feeling without a
   cost is free, and free feelings are the raw material of slop.
3. **Substitution.** Swap the addressee or the situation for another one. If the
   line still works unchanged, it says nothing about either.
4. **Explanation.** Delete the line after every image. If nothing is lost, that
   line was explaining the image, and the image was carrying the scene alone.
5. **Mouth.** Say it out loud at the intended pace. Mark where you naturally
   stress, breathe and connect sounds; note only the collisions or awkward
   articulations that actually occur. A line that speaks easily is a success,
   not a defect to invent.
6. **Symmetry.** Notice repeated line lengths, stanza shapes and closed couplets,
   then ask whether the pattern serves the music or meaning. Deliberate symmetry
   can be powerful; unexplained uniformity is only a prompt to inspect.

These tests can surface low-specificity writing, translated phrasing and
mechanical repetition. They do not detect AI authorship, and they do not
distinguish human from machine text on their own.

## 2. The mechanisms

Each is a symptom, not a sin. Name the mechanism, then run the test.

### Abstraction stacking

```
Die Leere in mir schreit nach Bedeutung
```

Three abstractions and a verb that only works because none of them is real.
*Test:* referent. Name the room, the hour, the object.
*Repair:* one object per abstraction. `Die Leere` becomes what is actually
missing from the room.

### The genitive metaphor

```
der Sturm der Gefühle
das Feuer der Sehnsucht
der Käfig der Erinnerung
```

A common route into generic pathos: two abstractions can be joined without
showing who acts or what changes. It is not inherently wrong; a precise
genitive metaphor can be vivid when the image has a clear job.
*Test:* turn it into a sentence with a verb. `Das Feuer der Sehnsucht` — what
burns, and where? If the answer is another abstraction, cut it.
*Repair:* keep one noun, make it physical, and give it an owner or a place.
`das Feuer der Sehnsucht` → `Sie hat sein Feuerzeug in der Schublade gelassen`.

### The `in mir` reflex

```
tief in mir
da ist etwas in mir
ein Loch in mir
```

Inwardness with no content. The preposition promises an interior and delivers a
pronoun.
*Test:* replace `in mir` with the place the singer actually is. If the line dies,
it had no place.
*Repair:* give the interior an address — a place and a time (`[Ort] um [Uhrzeit]`),
not a body part. Only go inside the body when it is literal.

### Personified abstraction

```
Die Angst kriecht die Wände hoch
Die Sehnsucht zieht mich durch die Stadt
```

Personification can be vivid and intentional. It becomes generic when the
feeling performs a stock action and the speaker's point of view disappears.
*Test:* who is doing it? If the answer is a feeling, there is no scene.
*Repair:* give the action to a person or an object. `Die Angst kriecht` →
`[Figur] steht [wo] und [was sie tut]`.

### Machine symmetry

```
four stanzas, four lines each, every line 7–9 syllables,
every couplet closed, every question answered in the next line
```

Uniformity can be a model habit, a deliberate form or a human choice. It is not
a fingerprint of authorship. Inspect whether the pattern creates momentum or
whether every line carries the same weight without a reason.
*Test:* compare line lengths, stresses and phrase shapes. A narrow syllable
spread is only a prompt; a chorus or chant may need exact repetition.
*Repair:* one short line, one long line, one unclosed couplet — put the break
where the meaning turns. `check_song.py` warns on a metrically flat verse.

### The explaining line

```
Der Zug fährt ohne mich
Und das heißt, ich bin allein
```

The second line tells the listener what the first already showed. It is the model
making sure you got it.
*Test:* delete the line after the image. If the song still works, keep it deleted.
*Repair:* replace the explanation with a consequence. `Ich bin allein` →
`Ich kaufe eine Fahrkarte für morgen`.

### The rhyme-driven metaphor

```
Und zähl die Paletten, bis der Morgen es wagt
```

The morning is personified to finish a rhyme with `Plan sagt`. Nothing is at
stake, nothing follows, and the image has no referent: the rhyme chose the line.
It is the most common way a draft looks poetic and says nothing.
*Test:* replace the rhyme word with a natural, non-rhyming alternative. If the
image no longer has a reason to exist — nothing is observed, revealed or changed
— the rhyme was writing the line. Do not just delete the word; that breaks the
grammar of almost any sentence.
*Repair:* keep the action, drop the metaphor: `Und zähl die Paletten, bis die
Frühschicht kommt`.

### Pathos inflation

```
Ewigkeit, Schicksal, Universum, unendlich
```

for a Tuesday afternoon. The vocabulary is larger than the occasion, so nothing
lands; big words are cheap and specificity is expensive.
*Test:* would this person say it out loud, in this situation, to this person?
*Repair:* shrink the word, not the feeling. `für immer` → `bis die Schicht
anfängt`, if that is the actual promise.

### The universal address

```
Du
wir
zusammen
```

with nobody named and no membership. A `du` that could be anyone is nobody; a
`wir` with no group is a slogan.
*Test:* substitution. Put another person in the line. If it still works, the line
was about no one.
*Repair:* one detail that only fits this person or this group — a name, a habit,
a shared object, an argument nobody else had.

### Adjective as payload

```
kaputt
leer
schön
```

doing the work of the line. The adjective is the conclusion; the line skips the
evidence.
*Test:* delete the adjective. If the line means the same, the adjective was
decoration; if it means nothing, the line had no evidence.
*Repair:* the thing that made you choose the adjective. `[Raum] ist leer` →
`[Gegenstand] bleibt in [Raum] stehen`.

### Register collision

```
In der heutigen Zeit
Insgesamt lässt sich festhalten
```

in a punk song, Abitur-Lyrik in a Schlager, lowercase Instapoesie in a folk song.
The speaker changes mid-song, so the song stops being sung by one person.
*Test:* who is speaking, and would they use this word? Read the line in their
voice.
*Repair:* say it the way that person would, even if it is clumsier.

### Stock specifics

```
2 a.m. shop, coffee going cold, hoodie that smells of someone,
charger left behind, rain on the windshield
```

Concrete but not specific — the average of "specific". They are the model's idea
of detail.
*Test:* could this line be in a thousand other songs? Then it is a prop.
*Repair:* the true detail from the user's life, or one derived from this
character's job, body or habit.

## 3. The repair ladder

Never rewrite from the abstraction. Go down the ladder until you hit something
you can point at.

1. **Occasion** — when, where, who was there, what was said.
2. **Object** — the one thing in the room that carries the scene.
3. **Cost** — what it took, what it prevents, who pays.
4. **Mouth** — the syntax this person actually uses: fragment, dialect, swear,
   pause.
5. **Cut** — delete the line that explains what you just wrote.
6. **Break** — one asymmetry: a two-word line, a missing rhyme, an extra bar.

### Worked example

Slop:

```
Die Leere in mir schreit nach Bedeutung
Ich treibe durch die Nacht ohne Ziel
Mein Herz ist ein Käfig aus Glas
Und die Sehnsucht brennt in mir
```

Four lines, four abstractions, one genitive metaphor, one `in mir`, uniform
length, no referent.

Ladder: a Sunday, the flat after someone moved out; the marks where furniture
stood; the deposit, and the marks that stay. Mouth: `Die Löcher sind noch da.`
Cut the explanation. Break with a two-word line. Fill every bracket from the
brief; this skeleton is a pattern, not lyrics.

```
[Wochentag], [was noch da ist]
[Anzahl] Stück, [wo genau]
[was fehlt] hat er mitgenommen
Nur [was bleibt] nicht
```

Same loss, no abstraction, and the last line is the one the average would not
write.

## 4. What is not slop

Over-correction is its own failure: a lyric that avoids every abstraction becomes
a list of objects with no argument.

- **Plain words are not slop.** `Haus`, `Regen`, `Montag` are concrete.
  Abstraction is the problem, not simplicity.
- **Repetition is not slop** when it is the hook or the form. A chorus repeats by
  design, and repetition is not a concession to the market: in an analysis of #1
  hits, more lexical repetition meant a faster climb to the top and better odds
  of a Top 40 debut (Nunes et al., 2015). What the checker flags is *semantic*
  repetition — the same meaning in new words — which is a machine tell, not a
  hook.
- **A cliché can be furniture** if the song knows it is one — in irony, in a
  character's mouth, or in a genre that runs on them.
- **Genre conventions are not slop.** Schlager is direct address, big feeling,
  simple rhyme and the title in the chorus; the job is fresh images inside the
  convention, not intellectual distance from it.
- **One abstraction is allowed** when a concrete stanza has earned it. The last
  line of a song may name the feeling; the first may not.
- **Dialect and error are not slop.** A wrong word that belongs to the speaker
  beats a right word that belongs to no one.
- **Profanity is not slop** when it belongs to the speaker and carries a cost.
  It is slop when it replaces the image or arrives on every line.

### The average is not the target

English-language lyrics got simpler and more repetitive between 1970 and 2020
across five genres, measured on 353,320 songs (Parada-Cabaleiro et al., 2024).
That is a description of the market, not a recipe. If you optimise for the
average you get the average, and the average is what this file exists to avoid.

Use the trend for one thing: knowing what a listener expects, so a deviation
lands. And copy the one trend that agrees with the three gates — concreteness in
popular lyrics fell from the mid-1960s to the 1990s and rose again afterwards
(Choi & Downie, 2019).

German has its own corpus, the Songkorpus: more than 15,000 German pop lyrics,
annotated, public for research and copyright-protected. It is the right tool if
we ever need German benchmarks; it is not a source of lines, and nothing from it
ships here.

## 5. The usual suspects — examples, not a ban

These fire often enough to list. None of them is forbidden: `Feuer` is fine when
something is burning, and slop when it means passion.

**German essay slop:** `In der heutigen Welt`, `Es ist wichtig zu beachten`,
`Insgesamt lässt sich festhalten`, `spielt eine wichtige Rolle`, `darüber
hinaus`, `nicht nur …, sondern auch`, `vielfältige Möglichkeiten`, `integraler
Bestandteil`, `auf das nächste Level heben`.

**Tourism slop:** `atemberaubend`, `im Herzen von`, `einzigartige Atmosphäre`,
`Tauchen Sie ein in`.

**German lyric slop:** `das brennende Herz`, `die Seele schreit`, `Regen wie
Tränen`, `Herz/Schmerz`, `Flammen/Asche`, `Sturm/Herz`, `Ewigkeit/Augenblick`,
`Schicksal/Träume`, `für immer`, `niemals`, `gegen den Strom`, `aus der Asche`,
`mehr als nur`, `bis zum Ende`.

**English dead images:** neon anything, shadows, echoes, whispers in the dark,
shattered soul, endless night, fading memories, drowning in tears, dancing in the
rain, ghosts of you, fire within, walls around the heart, stars and
constellations, ocean and waves as emotion, crimson or velvet plus an abstract
noun.

**Dead openings:** `In a world where`, `I never thought I'd`, `They say that`,
`Somewhere tonight`.

**Dead moves:** the list of three abstractions, the rhetorical question nobody
asked, the final line that explains the song.

**Filler:** `irgendwie`, `vielleicht`, `eigentlich`, `ganz`, `wirklich`, `halt`
(as a crutch), `einfach` (as punctuation); `just`, `really`, `somehow`, `very`.

## 6. Suno-specific tells

The model sings what it is given, and it smooths everything:

- **Every line end-stopped, no breath.** Add a comma, or a short line, for air.
- **The chorus identical in the final pass when a turn is needed** → no reveal.
  Change one line or the last two words; a verbatim repeat is valid when chosen.
- **Filler syllables** (`oh-oh`, `na na`) where a line should be → write the line.
- **Over-regular syllable counts** → see machine symmetry.
- **Perfect diction in a genre that needs dirt** → ask for a dry, close, raw lead
  in Style (`raw close-mic vocal`, `gritty dry lead`), not by misspelling words.
  Keep `live`, `off-mic` and room/reverb words out when you want a clean solo
  lead; on v6.1 they can invite hall or choir stacks (`suno.md`).
- **Every pronoun present, nothing named** → the universal address again.

## 7. The check before handoff

Point at the line. If your finger hits nothing, rewrite it.

Then delete the line after the best image in the song and read it again. If the
song does not miss it, the song was explaining itself.

## 8. Where this comes from

The mechanism list is our synthesis, not a quotation. The pieces it rests on:

- AI text is uniform, semantically repetitive, and explains instead of showing —
  Korrektureule, *KI-Texte erkennen*, https://www.korrektureule.de/ki-texte-erkennen/
- AI lyrics are strung-together phrases that describe actions rather than tell a
  story — NWZ, *Chart-Hit "Movin' To The Sun"*,
  https://nwzonline.de/digital/chart-hit-movin-to-the-sun-wie-ki-musik-eine-branche-spaltet-X2GQPM73SVFYNFMFWRC3TGIYRM.html
- Instapoesie criticism: banal, generalising, sentimental, built on simple and
  widespread metaphors — Wikipedia, https://de.wikipedia.org/wiki/Instapoesie
- Standardisation and seriality make lyric texts computable — N. Penke, *Form
  und Formular*, https://doi.org/10.1007/978-3-662-64084-5_18
- The Schlager "Wortkiste" and the rule to keep the feeling but change the image
  — Evelin Vordermeier,
  https://evelinvordermeier.com/de/2025/12/03/die-kunst-schlagertexte-zu-schreiben-ohne-in-die-klischeefalle-zu-tappen/
- Schlager conventions: `Herz`, `Sterne`, `Sonne`, `Meer`, direct address, title
  in the chorus — starnewsfabrik,
  https://starnewsfabrik.de/schlager-geschichte/schlagertexte-verstehen
- Genitive metaphor and personification as school-grammar categories, with
  `der Strom des Lebens` as the stock example —
  https://zum.de/Faecher/D/BW/gym/interpretation/index_3.htm
- Strong verbs over adjectives, sensory detail, flipping a cliché instead of
  avoiding it — Songwriting Coach Fabian,
  https://songwriting-coach.de/bessere-songtexte-schreiben
- A precise situation beats a general claim — Lala Music,
  https://www.lala-music.at/beitrag/emotionale-deutsche-songtexte-ohne-klischees-schreiben

Confidence: the German sources are practitioner guides and one encyclopaedia
article, not controlled studies. Treat the mechanisms as a working method that
has to prove itself on real drafts, not as measured fact.
