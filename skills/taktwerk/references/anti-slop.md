# Anti-slop

Load before any L1–L3 pass, and whenever a draft "sounds like AI" but you cannot say why.

A banned-word list is the weakest form of this advice: remove `Herz` and the model writes `Seele`; remove both and it writes `das Leuchten in mir`. The words were never the problem. Models reuse high-frequency phrases, metaphors and structures; the brief's constraint matters. Slop here is a craft judgement: a line feels interchangeable, unearned or detached from the speaker. Repair by adding a **referent** (what it points to), a **cost** (what the speaker risks or loses) and a **break** (a choice this speaker would make). **Examples are patterns, not material:** never reuse a prop, image, phrase or line from this file (or an earlier draft) in a lyric; take nouns and actions from the brief or the speaker's world. These are low-specificity patterns, not proof of AI authorship: humans write them too, and models write good lines with familiar metaphors. Ask whether the line does its job, not who typed it.

## 1. The six tests

1. **Referent** — what does it point to? An abstract line works when its POV, consequence or wording is specific; if it fits any speaker unchanged, inspect.
2. **Cost** — what does the singer lose, pay or fail to do? Free feelings are slop's raw material.
3. **Substitution** — swap addressee or situation; if it still works, it says nothing about either.
4. **Explanation** — delete the line after every image; if nothing is lost, it was explaining the image.
5. **Mouth** — say it at intended pace; note real collisions only; an easy-speaking line is a success, not a defect to invent.
6. **Symmetry** — repeated lengths/shapes/couplets can serve the music; unexplained uniformity is a prompt to inspect.

These tests surface low-specificity, translated phrasing and mechanical repetition; they do not detect AI authorship.

## 2. The mechanisms

Each is a symptom, not a sin. Name it, then run the test.

- **Abstraction stacking** — `Die Leere in mir schreit nach Bedeutung`: abstractions + a verb that works only because none is real. *Referent:* name room, hour, object; one object per abstraction; `Die Leere` becomes what is actually missing.
- **Genitive metaphor** — `der Sturm der Gefühle`, `das Feuer der Sehnsucht`. *Test:* turn it into a sentence with a verb; if the answer is another abstraction, cut. *Repair:* keep one physical noun with an owner/place (`das Feuer der Sehnsucht` → `Sie hat sein Feuerzeug in der Schublade gelassen`).
- **The `in mir` reflex** — `tief in mir`, `ein Loch in mir`: inwardness with no content. *Test:* replace `in mir` with the place the singer is; if the line dies, it had no place. *Repair:* give the interior an address (place + time), not a body part.
- **Personified abstraction** — `Die Angst kriecht die Wände hoch`: vivid when intentional, generic when a feeling does a stock action and the POV disappears. *Test:* who acts? If a feeling, no scene. *Repair:* give the action to a person/object.
- **Machine symmetry** — uniform stanzas/lengths/closed couplets. Not an authorship fingerprint. *Repair:* one short line, one long line, one unclosed couplet at the turn; `check_song.py` warns on metrically flat verse.
- **The explaining line** — `Der Zug fährt ohne mich / Und das heißt, ich bin allein`. *Test:* delete it; if the song works, keep it deleted. *Repair:* replace with a consequence (`Ich kaufe eine Fahrkarte für morgen`).
- **The rhyme-driven metaphor** — `Und zähl die Paletten, bis der Morgen es wagt` (to rhyme with `Plan sagt`): personification with no referent. *Test:* replace the rhyme word with a natural non-rhyming alternative; if nothing is observed, revealed or changed, rhyme wrote the line. *Repair:* keep the action, drop the metaphor (`bis die Frühschicht kommt`).
- **Pathos inflation** — `Ewigkeit`, `Schicksal`, `Universum` for a Tuesday. *Test:* would this person say it aloud, here, to this person? *Repair:* shrink the word, not the feeling (`für immer` → `bis die Schicht anfängt`).
- **Universal address** — `Du`, `wir`, `zusammen` with nobody named. *Test:* substitute another person; if it still works, it was about no one. *Repair:* one detail only this person/group fits.
- **Adjective as payload** — `kaputt`, `leer`, `schön` doing the line's work; the adjective is the conclusion and skips evidence. *Test:* delete it — same meaning = decoration; no meaning = no evidence. *Repair:* the thing that made you choose it (`[Raum] ist leer` → `[Gegenstand] bleibt in [Raum] stehen`).
- **Register collision** — `In der heutigen Zeit`, `Insgesamt lässt sich festhalten` in punk; Abitur-Lyrik in Schlager; Instapoesie in folk. *Test:* who speaks, and would they use this word? *Repair:* say it their way, even if clumsier.
- **Stock specifics** — 2 a.m. shop, cold coffee, hoodie, charger, rain on the windshield: concrete but not specific. *Test:* could it be in a thousand other songs? *Repair:* the true detail from the user's life or this character's job, body or habit.

## 3. The repair ladder

Never rewrite from the abstraction; descend until you hit something you can point at: **occasion** (when, where, who, what was said) → **object** (the one thing carrying the scene) → **cost** (what it took, prevents, who pays) → **mouth** (fragment, dialect, swear, pause this person uses) → **cut** (delete the explaining line) → **break** (one asymmetry: two-word line, missing rhyme, extra bar).

Worked example: the four-line sample above (four abstractions, one genitive metaphor, one `in mir`, uniform length, no referent) → ladder: Sunday, the flat after someone moved out, marks where furniture stood, the deposit and the marks that stay, mouth `Die Löcher sind noch da.`, cut, two-word-line break. Fill brackets from the brief; the last line is one the average would not write.

## 4. What is not slop

Over-correction fails too: a lyric avoiding every abstraction becomes an object list with no argument. **Plain words** (`Haus`, `Regen`, `Montag`) are concrete, not slop. **Repetition** is not slop when it is the hook or form; what the checker flags is *semantic* repetition, the same meaning in new words. **A cliché can be furniture** when the song knows it — irony, a character's mouth, a genre that runs on them. **Genre conventions are not slop:** Schlager's direct address, big feeling, simple rhyme and title hook need fresh images inside the convention, not distance. **One abstraction is allowed** when a concrete stanza earned it. **Dialect and error are not slop:** a wrong word that belongs to the speaker beats a right word that belongs to no one. **Profanity is not slop** when it belongs to the speaker and carries a cost; it is slop when it replaces the image or arrives on every line.

The average is not the target: lyrics got simpler and more repetitive 1970–2020 across five genres (353,320 songs; Parada-Cabaleiro et al., 2024) — market description, not recipe; concreteness fell mid-1960s–1990s and rose again (Choi & Downie, 2019). The Songkorpus (15,000+ German pop lyrics) is research data, never a line source. Sources: `sources.md`.

## 5. The usual suspects — examples, not a ban

These fire often enough to list. **None of them is forbidden:** `Feuer` is fine when something is burning, and slop when it means passion.

- **German essay slop:** `In der heutigen Welt`, `Es ist wichtig zu beachten`, `Insgesamt lässt sich festhalten`, `spielt eine wichtige Rolle`, `darüber hinaus`, `nicht nur …, sondern auch`, `vielfältige Möglichkeiten`, `auf das nächste Level heben`.
- **Tourism slop:** `atemberaubend`, `im Herzen von`, `einzigartige Atmosphäre`, `Tauchen Sie ein in`.
- **German lyric slop:** `das brennende Herz`, `die Seele schreit`, `Regen wie Tränen`, `Herz/Schmerz`, `Flammen/Asche`, `Sturm/Herz`, `Ewigkeit/Augenblick`, `für immer`, `niemals`, `gegen den Strom`, `aus der Asche`, `bis zum Ende`.
- **English dead images:** neon anything, shadows, echoes, whispers in the dark, shattered soul, endless night, fading memories, drowning in tears, dancing in the rain, ghosts of you, fire within, walls around the heart, ocean and waves as emotion, crimson or velvet plus an abstract noun.
- **Dead openings/moves:** `In a world where`, `I never thought I'd`, `They say that`, `Somewhere tonight`; the list of three abstractions, the rhetorical question nobody asked, the final line that explains the song.
- **Filler:** `irgendwie`, `vielleicht`, `eigentlich`, `ganz`, `wirklich`, `halt` (as a crutch), `einfach` (as punctuation); `just`, `really`, `somehow`, `very`.

## 6. Suno-specific tells

**Every line end-stopped, no breath:** add a comma or short line. **Final chorus identical when a turn is needed:** change one line or the last two words; verbatim is valid when chosen. **Filler syllables** (`oh-oh`, `na na`): write the line. **Over-regular syllable counts:** machine symmetry. **Perfect diction in a genre that needs dirt:** ask for `raw close-mic vocal` or `gritty dry lead` in Style, not misspelled words; keep `live`, `off-mic` and room/reverb words out for a clean lead — on v6.1 they invite hall/choir stacks (`suno.md`). **Every pronoun present, nothing named:** universal address again.

## 7. The check before handoff

Point at the line; if your finger hits nothing, rewrite it. Delete the line after the best image and reread: if the song does not miss it, it was explaining itself.

## 8. Where this comes from

Synthesis, not quotation; the German sources are practitioner guides/one encyclopaedia article, not controlled studies. Sources and confidence: `sources.md`.
