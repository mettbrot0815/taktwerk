# Craft — lookup details

Detailed craft notes moved out of the default DEEP read set: idea starters, length math, prosody/melody, German rhyme names, registers, anti-slop detail and diagnostics.

On-demand lookup: load this file when the task needs these details. It is not part of the default DEEP read set.

### No idea yet

"Ich hab keine Idee" is not a brief, and it is not answered by a menu of ten
titles. Three moves, a minute each. Do one, not all three, then write.

1. **Five objects within reach.** Name five things on the desk, in the bag, on the
   floor. One of them has a story. Pick it, say which and why; the user will
   correct you faster than they will answer "what should the song be about".
2. **Thirty seconds before.** Take the event the song is obviously about — the
   goodbye, the fight, the diagnosis — and start thirty seconds earlier, in the
   room, before anyone says the thing. The event is not the song; the waiting is.
3. **One sentence someone said.** Ask for one real sentence with who said it and
   when. If nothing comes, take the last sentence the user wrote in this
   conversation: it is already in their voice. Then write the line that answers
   it. Two voices and a disagreement is a song; one voice describing a feeling is
   a diary entry.

After a move you have material, not a theme. Still run the wizard for a new
full song: the mode line (QUICK or DEEP) comes first, then put the move's start
into Q2 as the suggestion and ask only the unanswered content questions, one
per message. A direct fragment request (hook, verse, 16er, chorus) is QUICK
without the mode line or wizard. Settle the seven craft answers yourself. If
the user rejects every start, ask one question — `Was soll der Song nicht sein?`
— and build the frame from the answer.

### Bars, not just characters

Characters tell you what fits the page. Bars (`Takte`) tell you what fits the
music. A bar of 4/4 is four beats; at 90 BPM that is about 2.7 seconds.

In rap, one bar carries one line — that is why a verse is called a **16er**. Work
in bars first, then check the character count:

| Part | Bars | Rough length at 90 BPM | ≈ characters, German rap |
|---|---|---|---|
| Intro | 4 | 11 s | — |
| Hook / Chorus | 8 | 21 s | ~420 |
| Verse (16er) | 16 | 43 s | ~850 |
| Bridge | 4–8 | 11–21 s | ~210–420 |
| Outro | 4 | 11 s | — |

The rap shape with an earned intro — intro, hook, verse, hook, verse, hook,
outro — is 64 bars, about 2:51 at 90 BPM; without the intro (most songs start
at the hook or Verse 1) it is 60. An intro that merely restates the premise
in fragments is dead bars: cut it and let Verse 1 or the hook open. A sung song with two verses, three choruses and a
bridge is the same length. If the user names a target ("drei Minuten", "radio
edit"), convert it to bars before writing and count as you go. The
`1,200–2,500 characters` in `SKILL.md` is that budget seen from the page side,
not a second target.

What the shape costs, measured on the examples at about 57 characters per German
rap line:

| Shape | Vocal bars | ≈ characters | In Suno |
|---|---:|---:|---|
| One 16er | 16 | ~1,000 | clean |
| 3 verses x 12 + 3 hooks x 4 | 48 | ~2,800 | clean |
| 2 verses x 16 + 3 hooks x 8 | 56 | ~3,200 | at the rushing edge |
| 3 verses x 16 + 3 hooks x 8 | 72 | ~4,100 | rushed, lines get swallowed |
| 3 verses x 16, intro, outro, full hooks | ~80 | ~4,500 | over the line; the user's call |

A request for three verses is not automatically a request for three 16s. With no
length named, write 12 bars each: that lands near 2,800 and renders cleanly. A
request for 4,000–5,000 characters is a request for the long row — legal under the
5,000 ceiling, and the renderer will compress it. Name that cost once, then write
to the number the user gave, at the middle of their range rather than the top.
Never shorten toward the default after they asked for length.

**The ceiling is 5,000 characters** — the Suno lyrics field, section tags and
line breaks included. That is roughly 850 German words, because the field counts
characters. The four example lyrics run from 1,000 characters for a 16er to
2,400 for a full song, so a 5,000-character text is about twice a normal song.
Past 3,000 the render starts rushing; the ceiling is not a target. If a draft
passes it, cut whole bars at block endings — do not shave a word from every line.

Hooks and choruses are usually 8 bars; a 4-bar chorus reads as a chant. In sung
genres a line can be half a bar and a long line can straddle two — count the
melody phrase, not the text line.

**Punchline placement.** A common rap shape saves the punchline for the last bar
of a 4- or 8-bar block and lets the rhyme help it land. That is a useful default,
not a law: a battle verse may punch inside the block, a story may delay the turn,
and trap may let the hook carry the payoff. A block that ends on filler still
spends a high-value bar.

### The German names

German coaching and every Reimlexikon use these words. Use them when the lyric is
German: the diagnosis lands, and the user can look the term up.

| German | English | Test |
|---|---|---|
| reiner Reim | perfect rhyme | stressed vowel and everything after it match: `Haus/Maus` |
| unreiner Reim | slant rhyme | same vowel, wrong quantity or tail: `Stadt/Staat` |
| Assonanz | assonance | only the vowels carry it: `Haus/Laub`; often used loosely for an unreiner Reim |
| Binnenreim | internal rhyme | the rhyme sits inside the line, not at its end |
| mehrsilbiger Reim | multisyllabic rhyme | a whole word group rhymes: `Hausaufgaben/aufgeben` |
| Paarreim | couplet | AABB |
| Kreuzreim | alternating rhyme | ABAB |
| umarmender Reim | enclosing rhyme | ABBA |

Spelling is not sound, and a Reimlexikon gives you candidates, not decisions: the
pair has to mean something. Take the ordinary word that rhymes over the exotic
one that does not. For rap, the rhyme ladder, the near-rhyme verdicts and the
bar budget are in `rap.md`.

## 5. Prosody (does it sing?)

- Preserve natural word stress in the spoken reading: `de-TER-mined`, not
  `DE-ter-mined`. A stressed syllable can become a musical peak, but it need not
  sit on the downbeat; rap uses both alignment and deliberate displacement.
  Function words (`the`, `a`, `of`, `it`) are weak by default, but contrast
  can promote them. Judge the phrase against the actual beat, not a printed grid.
- Held and high notes want open vowels (`ah`, `oh`, `a`, `o`); diphthongs
  (`ay`, `ei`) and closed vowels (`ee`, `oo`) are harder to hold.
- Fast notes punish consonant clusters (`strengths`, `sixths`) and phrases with
  no place to breathe. Leave breath room at line ends.
- Lines that share a melody usually need a compatible phrase shape and a
  similar syllable load. A difference of one or two syllables is a useful first
  diagnostic, not a limit: pickups, melisma, syncopation and subdivisions can
  carry wider differences. Equal counts can still stress differently — listen
  for where the phrase's prominence falls, not just the count.
- **Meaning vs shape:** stable sections (even lines, closed rhymes, resolving
  chords) read as certainty; unstable ones (ragged lines, open rhymes) read as
  doubt. Contradiction is a tool, not an accident.
- Genre conventions override rules: rap and some pop deliberately displace
  stress. Flag it; do not "fix" it.

**Tonbeugung** is a verse-theory term for a conflict between a word's natural
stress and a regular metre: `verGESSen` is forced towards `VERgessen`. In rap,
do not label every stress/beat mismatch an error. The rapper may re-accent a word,
shift a phrase against the beat, or let a line hover for groove or meaning. Treat
a repeated forced shift as a warning when it damages intelligibility or sounds
unintentional; the old "one may work, two often stumble" rule is an editorial
heuristic, not a linguistic threshold.

`Schwebende Betonung` is more specific than "offbeat flow": in verse delivery,
two neighbouring syllables may be given comparable prominence to negotiate a
conflict between word accent and metre. Use the term only when that is what the
take does. Name the actual issue when you flag it: `Tonbeugung in Zeile 2` is
more actionable than "the stress feels off".

The metre has its own words: `Hebung` is a prominent position, `Senkung` an
unprominent one, and an `Auftakt` precedes the first regular metrical lift. In
a regular reading the pickup usually carries weak syllables; rap can deliberately
accent a pickup or begin against the beat. Do not force the first lexical stress
onto beat 1 just to make the bar look tidy.

**Three layers, not one.** Lexical word stress (`verLIEsen`), sentence focus
(`Ich hab das NICHT gesagt`) and metrical/beat position are different things.
German linguistics distinguishes a word's stress potential from intonational
prominence; focus can also be marked by word order and context. They often
cooperate, but there is no rule that two of three must agree. Rap can displace
accents and use syncopation deliberately. The test is whether the word's lexical
stress remains audible, the sentence says what you mean, and the beat displacement
sounds intentional rather than like the word was re-stressed to save a rhyme.

**Hold the vowel, release the consonant.** German words like `Herbst`, `jetzt`,
`höchst`, `Angst`, `kämpfst`, `Pflicht`, `sprichst` and `zwölf` are not
unsingable, but they are poor on a sustained note. Put them on a short note or
before a breath, never on the held note.

**High notes want open vowels.** `a`, `ä`, `o` and `e` are easier to shape;
`i`, `ü` and `u` are possible but usually need vowel modification. Do not put a
closed vowel on the highest note unless the singer can shape it.

**`-en` is a performance choice.** In rap and fast pop the schwa reduces
(`machen` → `mach'n`); in sustained singing it may return. Write the standard
form first, then let the performance decide. Never delete the vowel just to force
a syllable count.

**Performance copy vs reader copy.** Keep two versions when spelling has to
change: the performance copy is what goes in the lyrics field, the reader copy is
clean text for the user. They should differ only in words that actually fail.

- **Respell one word, not the line.** `lyve` for the adjective `live`,
  `ree-lax` only if the model splits it wrong. Standard spelling first, always.
- **Do not transliterate umlauts as house style.** `schoen` for `schön` and
  `Strasse` for `Straße` invite English vowels back; keep the standard form and
  use transliteration only as a one-word repair when the model fails.
- **Numbers as words when they are sung.** `twenty-five`, not `25`; digits are
  read inconsistently (as a list, a date, or skipped).
- **Space or hyphenate acronyms** so they are spelled: `F B I`, `U-S-A`.
- **Hyphens force syllables** (`ev-er-y`, `Sonnen-unter-gang`) — last resort,
  performance copy only; they look wrong to a reader. If the hyphen does not fix
  a German compound, the line is too full: shorten it.
- Read the performance copy aloud once. If you stumble, the singer will.

### Melody first (Topline)

German `Prosodie` is not only stress inside the text; it is how melody and text
interlock. When the user brings a melody, a hummed phrase or a finished beat, the
words get fitted to it. Ask them to tap the rhythm or mark the stressed
syllables, then:

- **Follow the contour.** A rising phrase wants its stressed word higher, not
  lower; a falling phrase wants the resolution, not a new question.
- **Count per phrase, not per line.** One sentence can span two phrases; the
  count that matters is the one under each note group.
- **Put the remembered word on the long or high note.** A title that lands on a
  passing 16th is not the hook.
- **Hold an open vowel where the note is held** (`ah`, `oh`, `a`, `o`), and keep
  a hard final consonant off a sustained note.
- **Write to the breath.** If the phrase has no gap, the singer steals one from
  the next word.

Words plus a vocal melody over an existing track is called **Topline** in German
studios. If someone asks for a Topline, they want a singable melody line and its
text — not a poem and not a full production brief.

### Registers

German has a register for almost every institution, and each one is a word bank
the average lyric never opens. Use a register where it creates a believable
metaphor or a character — not as jargon decoration.

| Register | Words to build with |
|---|---|
| Bureaucratic | `Aktenlage`, `Frist`, `Bescheid`, `Antrag`, `Vorgang` |
| Legal | `Einspruch`, `Urteil`, `Auflage`, `Vertrag`, `Klage` |
| Medical | `Diagnose`, `Nebenwirkung`, `Befund`, `Narbe`, `Station` |
| Technical | `Spannung`, `Widerstand`, `Schaltkreis`, `Ventil`, `Druck` |
| Financial | `Mahnung`, `Sollzins`, `Rücklage`, `Abschlag`, `Konto` |
| Architectural | `Fundament`, `Fassade`, `Grundriss`, `Decke`, `Fuge` |
| Scientific | `Messwert`, `Reibung`, `Hypothese`, `Probe`, `Abweichung` |

The test: would this character know the word, and would they use it here? A
`Frist` in a love song works if the love is being administered. It fails if the
word is there to sound clever.

**Cadence** — how the line ends:

| Ending | Shape | Use |
|---|---|---|
| Masculine (stumpf) | stress on the last syllable: `Bahn`, `gehn` | punchlines, titles, hard stops |
| Feminine (klingend) | one unstressed syllable after: `MÁUer`, `TRÁUer` | softer, runs on |
| Rich (gleitend) | two unstressed syllables after: `SÍNGende` | rare as an end rhyme |

- Compare the cadence and syllable tail in performance. Different ending types
  can create a deliberate offset or an extra pickup; do not reject the pair
  without hearing the phrase.
- A pure German rhyme repeats the stressed vowel and everything after it
  (`Haus/Maus`, `gehen/sehen`). Quantity counts: `Stadt/Staat` and `Hase/Hasse`
  are not pure rhymes. German spelling also lies: `lieben/bleiben` looks like a
  rhyme and is not. Read the sound, not the letters.
- `Herz/Schmerz`, `Pein/allein`, `Feuer/teuer` are pure and exhausted. Keep
  them for irony or cabaret, not for a hook.

## 7. Anti-slop

The method lives in `references/anti-slop.md`: six tests, the mechanisms that
produce the symptoms, a repair ladder and a worked example. Load it before any
L1–L3 pass, and whenever a draft "sounds like AI" but you cannot say why.

The short version: point at what the line names, name what the singer loses,
then delete the line that explains the image. Word lists are examples there, not
a ban — `Feuer` is fine when something is burning, and slop when it means
"passion".

German sounds natural through **modal particles and small verbs**, not slang
nouns: `halt`, `eben`, `ja`, `doch`, `mal`, `ne?`, `oder?`, `quasi`, `so`. One
per couplet is plenty. Stuffing `Digga`/`Alter` reads like a German costume
written by an English speaker.

## 10. Diagnostics

| Symptom | Likely cause | Fix |
|---|---|---|
| Line sounds translated | calque, English word order, stiff genitive | rewrite natively, verb second, short clauses |
| Line sounds like AI | abstract nouns stacked, no scene | replace with one object/action |
| Metaphor sounds deep, means nothing | genitive metaphor (`das Feuer der Sehnsucht`) | turn it into a sentence with a verb, keep the physical noun |
| Every line is the same length | machine symmetry | break one line where the meaning turns |
| A line explains the line before it | the explaining line | delete it; keep the image |
| Chorus does not stick | no single hook line, too many clauses | cut to one line, repeat it |
| Verse 2 is boring | paraphrase of verse 1 | add a consequence or a new detail type |
| Song feels flat | every section at the same energy | plan the curve, add two drops |
| Rhyme sounds forced | meaning written to fit the rhyme | keep meaning, take slant rhyme |
| Sung awkwardly | stress on weak beat, closed vowel on long note | move the word or the beat |
| Too long | lines that explain | cut the explanation, keep the image |
| Rap sounds crammed | more syllables than the bar holds | cut to one line per bar, keep the punchline on the last bar |
| Stress feels forced | lexical stress is obscured, or a displacement sounds accidental | check the spoken phrase and the take; try a different subdivision, pickup or bar allocation before rewriting — do not move every stress to beat 1 |
