# Genres and style prompts

Load this when you need a sound, a tempo, or a style prompt. Craft of the words
lives in `craft.md`; Suno field mechanics live in `suno.md`.

## Contents

The style prompt formula · Descriptor vocabulary · Genre cards · Choosing a BPM ·
Exclude field · Adapting an existing song to another genre

**Genre cards:**
Oi! / street punk · Hardcore punk / D-beat · Pop-punk / emo · Arena rock / stadium
anthem · Thrash / speed metal · Nu-metal · Doom / funeral doom · Post-rock · Industrial
/ NDH · Synth-pop / new wave · Deutschpop · Deutschrock · Hamburger Schule · Neue
Deutsche Welle · Eurodance / rave · Schlager · Partyschlager / Ballermann · Karneval /
Kölsche Musik · Deutschrap · Piano ballad · Boom-bap · Trap · G-funk · Horrorcore ·
Drum'n'bass · House / techno · Gabber / hardstyle · Synthwave · Lo-fi / bedroom pop ·
Outlaw country · Folk / singer-songwriter · Blues / swing · Ska / reggae · Dark cabaret
/ waltz · Cinematic / orchestral · Mittelalter-Rock

## 1. The style prompt formula

A style prompt is a recording brief, not a mood board. Fill these six slots in
this order; order matters less than coverage:

1. **Language + who sings** — `sung in German, Deutschrap`, `English male lead`,
   `no vocals`
2. **Genre + tempo** — one lead genre, then a BPM. `Oi! street punk at 168 BPM`
3. **Three to five instruments, with a role** — `distorted power chords`,
   `D-beat drums`, `picked bass`
4. **Vocal character and delivery** — `shouted male lead`, `gang backing
   vocals`, `nasal, snotty`
5. **Production / era** — `raw live mix`, `tape saturation`, `1980s gated snare`
6. **Mood or stance** — `belligerent and sarcastic`, `mournful, black humour`

Rules that hold in Suno:

- **One lead genre.** Two is a blend; three is mush. Name the hybrid
  (`folk-electronica`) instead of listing parents.
- **Concrete production beats evaluative adjectives.** `dry close-mic drums`
  steers; `amazing production` does not. Mood words (`dark`, `euphoric`) work;
  judgements (`beautiful`, `high quality`) do not.
- **Artist names are allowed as touchstones.** One or two names pin a sound fast;
  add the era, instrument and vocal trait you mean (`Fugazi-style dry guitars,
  1990s Dischord mix`), so the descriptors do the work and the name does not
  carry the whole prompt. Do not stack a list of five.
- **Negatives belong in the Exclude field**, not as "no reverb" inside Style.
- **Keep it tight.** In a public catalog of 21k Suno tracks, the median style
  prompt was 9 descriptors / ~185 characters; high-traction tracks were shorter
  than low-traction ones. 120–300 characters, 6–12 descriptors, is the working
  range. Fill to 400 only when each descriptor genuinely constrains something.
- **Repeat the section cue** you care about most in both the style prompt and the
  section header. Two signals land; one is a suggestion.
- **One hook voice unless the wall is the point.** The stacking words (`gang
  vocals`, `choir`, `layered harmonies`, `double-tracked`, `doubled`, `harmony
  stack`, `call-and-response`) next to `wide`, `hall` or `cathedral` reverb turn
  a v6.1 hook into a choir or crowd wash. Keep a single dry lead with
  `dry close-mic` and put `choir, crowd, gang vocals, stacked harmonies,
  backing vocals` in Exclude; only a card that labels the stack deliberate
  (arena rock, doom, Schlager, Karneval, cinematic, medieval rock) makes it
  the point.
- **Ad-libs belong in a section, not in Style.** Do not write `ad-libs` into
  the style string: opt in with `[Ad-lib]` or sparse parentheses where an answer
  belongs, otherwise put the stack words above in Exclude.
- **Write style vocabulary in English**, even for non-English songs; keep
  language/movement names that only exist in that language (`Oi!`, `Schlager`,
  `Chanson`) and state the language explicitly. The working style vocabulary is
  English, and a German-only style prompt is a lottery.
- **For German, name the tradition.** `sung in German, Schlager` /
  `Deutschrap` / `Neue Deutsche Welle`. Reported to steady the accent better
  than the language tag alone.
- **BPM as words or digits both work**; `168 BPM` is unambiguous.
- **For instrumentals**, say `instrumental` in Style and put `vocals, singing`
  in Exclude.

## 2. Descriptor vocabulary

Pull from these instead of inventing adjectives. Frequency in the catalog is in
brackets where it was high.

**Voice:** male/female lead, baritone, tenor, alto, raspy, breathy, nasal,
gravelly, boyish, deadpan, shouted, belted, whispered, half-spoken,
talk-singing, gang vocals, choir, layered harmonies, call-and-response,
double-tracked. The last five are a wall of voices: use one, never with
`wide`, `hall` or `cathedral` reverb on a hook unless the wall is deliberate.
A solo lead is `single male rap lead`, `dry close-mic`, `one dry lead`.

**Guitar:** distorted power chords, downtuned riffs, tremolo picking, palm-muted
chugs, clean arpeggios, jangly chords, twangy lead, slide guitar, feedback,
harmonised twin guitars, fingerpicked nylon.

**Keys:** felt piano, upright piano, Rhodes, clavinet, Wurlitzer, church organ,
music-box piano, analog monosynth, supersaw chords, synth pads, gated reverb.

**Rhythm:** D-beat, blast beat, double-kick, four-on-the-floor, boom-bap,
brushed snare, gated snare, marching toms, half-time feel, swung/shuffle,
breakbeat, 808 slides, handclaps, tambourine.

**Bass:** picked punk bass, walking upright bass, Reese bass, sub bass,
distorted saw bass, sine bass.

**Production:** raw live mix, dry close mix, tape saturation, vinyl crackle,
room mics, plate reverb, cathedral reverb, mono drums, brickwall compression,
lo-fi, hi-fi glossy, 1980s, mid-1990s, modern radio.

## 3. Genre cards

Each card is a recipe, not a validated genre competency: a descriptor string you
can adapt, plus what to exclude. Tempos are the centre of the range, not a law.
A card stays experimental until a render and a native ear confirm it.

### Oi! / street punk
`German vocals, Oi! street punk at 168 BPM, distorted power chords, driving punk drums, shouted male lead, gang vocals, terrace-chant chorus, raw live mix, belligerent`
- Lead: one guitar riff that survives being hummed without an amp.
- Chorus: narrow range, repeated notes, fifty drunk people on the second listen.
- Syllable density sits closer to folk than rap. The exception is hardcore, not
  punk in general.
- Exclude: `pop, autotune, ballad, clean vocals, EDM`

### Hardcore punk / D-beat
`hardcore punk at 190 BPM, D-beat drums, distorted power chords, barked male lead, gang shouts, short brutal lines, no melody, dry punchy mix`
- Lines are one idea, 8–10 syllables. Nothing decorative.
- Exclude: `metalcore, clean vocals, chorus, pop`

### Pop-punk / emo
`pop-punk at 172 BPM, clean arpeggio verses into distorted chorus, driving drums, nasal male lead, gang backing vocals, 2000s Warped Tour mix, bitter and sarcastic`
- Quiet-loud dynamics are the genre. Verse half-power, chorus full.
- Exclude: `autotune, EDM, ballad, country`

### Arena rock / stadium anthem
`stadium rock at 120 BPM, wide distorted guitars, big tom-driven drums, raspy male lead, crowd gang vocals, huge room reverb, triumphant`
- Chorus must be shoutable; the riff answers the vocal, not the other way round.
- Deliberate stack: `crowd gang vocals` with `huge room reverb` is the stadium
  wall this genre wants. For a dry solo hook, replace both with `single raspy
  male lead, dry close-mic` and exclude `choir, crowd, gang vocals, stacked
  harmonies, backing vocals`.
- Exclude: `lo-fi, indie, rap, autotune`

### Thrash / speed metal
`speed metal at 205 BPM, tremolo-picked riffs, frantic double-kick, high shouted male lead, one short shredding solo, raw mid-1980s mix, unhinged`
- At this tempo extra syllables vanish. Short lines, hard consonants on the beat.
- Exclude: `slow, ballad, clean vocals, pop`

### Nu-metal
`nu-metal at 100 BPM, downtuned palm-muted riffs, DJ scratches, heavy drums, short rapped verses, shouted chorus, pounding bass, dry mix`
- The verse is rhythmic speech, the chorus is a release. Do not sing the verse.
- Exclude: `autotune, synthpop, clean vocals, ballad`

### Doom / funeral doom
`funeral doom at 52 BPM, down-tuned guitars, church organ, tolling bells, cavernous drums, deep spoken-sung male lead, slow funeral choir, cathedral reverb`
- Nothing hurries. Lines can be long and bare; silence is an instrument.
- Deliberate stack: `slow funeral choir` with `cathedral reverb`. For a dry
  lead, drop the choir and the reverb from the card and exclude `choir, crowd,
  gang vocals, stacked harmonies, backing vocals`.
- Exclude: `fast, punk, pop, upbeat`

### Post-rock
`cinematic post-rock at 76 BPM, clean delayed guitars, slow layered build, cello, sparse drums, spoken-word verses, huge distorted climax, long quiet outro`
- Structure is the lyric: quiet, quieter, wall, silence.
- Exclude: `rap, EDM, dense vocals, pop`

### Industrial / NDH
`industrial rock at 108 BPM, downtuned marching riffs, mechanical drums, cold synth layers, deep shouted male lead, gang shouts, dry heavy mix, black humour`
- Repetition is the point; vary the text, not the riff.
- Exclude: `pop, funk, autotune, acoustic`

### Synth-pop / new wave
`synth-pop at 118 BPM, analog polysynth, gated snare, bright arpeggios, cool female lead, double-tracked chorus, 1980s glossy production, wistful`
- One hook line, one synth motif, one drum machine. Keep the arrangement clean.
- Exclude: `metal, punk, autotune-trap, lo-fi`

### Deutschpop
`German vocals, Deutschpop at 112 BPM, clean electric guitars, bright piano, punchy live drums, warm bass, clear male lead, modern radio mix, hopeful`
- The chorus is a crowd line, not a vocal showcase: write it so a stadium can
  answer it, and keep the diction clear. Slurred or dialect-heavy German fights
  this genre; the words have to land on the first listen.
- The crowd chorus is an opt-in stack: add `[Chorus: gang vocals, full band]`
  and `wide gang-vocal chorus` only when that wall is wanted; for a solo hook
  keep one clear lead and exclude `choir, crowd, gang vocals, stacked
  harmonies, backing vocals`.
- Exclude: `rap, metal, autotune, lo-fi, english vocals`

### Deutschrock
`German vocals, Deutschrock at 148 BPM, distorted power chords, driving rock drums, raspy male lead, raw but wide mix, defiant`
- Earnest, not ironic. The genre dies when the vocal winks; write the conviction
  straight even when it is simple.
- The riff and the chorus share the same three notes. The song is a slogan with a
  body, so the chorus must survive being shouted by people who have had four
  beers.
- Deal with the shout along, don't sneak it into the style line: when the crowd
  is the point write `[Chorus: terrace-chant chorus, gang vocals]`; for a single
  lead keep `one dry lead` and exclude `choir, crowd, gang vocals, stacked
  harmonies, backing vocals`.
- Deutschrock is a broad label, not a test: a German-language rock song is not
  automatically Deutschrock.
- Exclude: `metalcore, autotune, pop, english vocals, ballad`

### Hamburger Schule
`German vocals, Hamburger Schule at 128 BPM, jangly electric guitars, organ, melodic bass, dry drums, deadpan male lead, 1990s indie mix, wry`
- Intellectually playful and socially observant, with everyday imagery and
  self-questioning. The references are Tocotronic, Blumfeld and Die Sterne:
  study their sentence construction, not their lines.
- The lyric is the point, but it still has to sing. Unusual syntax is welcome;
  an essay with a backbeat is not.
- Exclude: `metal, rap, autotune, stadium rock, english vocals`

### Neue Deutsche Welle
`Neue Deutsche Welle at 132 BPM, driving drum machine, bouncy synth bass, bright analog synth lead, deadpan German male vocals, early 1980s production, playful`
- Play it straight and deadpan; the joke dies if the vocal winks. German lyrics
  carry it, and English lines break the accent.
- Use it as a compositional influence — dry analog synths, deadpan delivery,
  minimal repetition — not as 1980s fancy dress.
- Exclude: `modern EDM drop, metal, autotune, ballad`

### Eurodance / rave
`90s Eurodance at 144 BPM, four-on-the-floor kick, supersaw chords, rave stabs, euphoric rap verses, big female hook, festival chorus, glossy club production`
- Verse = spoken/rapped energy, chorus = hands up. Count-in works.
- Exclude: `ballad, acoustic, metal, lo-fi`

### Schlager
`ironic Schlager at 128 BPM, brass section, cheesy synth strings, four-on-the-floor, cheerful male lead, big backing choir, key change before the last chorus, radio-clean`
- The joke is playing it straight. Never wink in the arrangement.
- Deliberate stack: `big backing choir` is the genre's wall of voices. For a
  solo hook, replace it with `single warm male lead, dry close-mic` and exclude
  `choir, crowd, gang vocals, stacked harmonies, backing vocals`.
- One note per syllable, open vowels, simple pure rhymes. A dense rap flow
  fights the genre.
- Modern Schlager borrows dance-pop, drops and processed vocal fragments; the
  lyric still runs on love, longing, memory and belonging. Change the production,
  not the subject.
- Exclude: `metal, punk, autotune, sadness`

### Partyschlager / Ballermann
`German vocals, Partyschlager at 136 BPM, brass section, four-on-the-floor kick, offbeat synth stabs, shouted male lead, gang chant chorus, key change before the last chorus, loud compressed mix, drunk and happy`
- One hook phrase, four times, with a counting or spelling gimmick if it helps.
  The lyric has to work for a beer tent at one in the morning, not on headphones.
- The arrangement is the joke; the vocal is dead serious. Never wink.
- Exclude: `ballad, metal, rap, autotune, sadness`

### Karneval / Kölsche Musik
`German vocals, Karneval at 132 BPM, brass section, marching snare, accordion, gang vocals, dialect-coloured lead, live hall mix, celebratory`
- Karneval is a context before it is a production: it borrows from Schlager,
  brass-band pop and the local dialect song. The crowd sings the chorus, so one
  line, repeated, beats a clever one.
- Deliberate stack: `gang vocals` with `live hall mix` is the beer-tent wall.
  For a dry lead, drop both and exclude `choir, crowd, gang vocals, stacked
  harmonies, backing vocals`.
- Name the region in Style (`Kölsch`, `Mainzerisch`) and use its vocabulary, not
  a generic carnival accent spelled into the words.
- Exclude: `metal, rap, autotune, ballad, english vocals`

### Deutschrap
`German vocals, Deutschrap at 88 BPM, boom-bap drums, deep 808 sub bass, dark sampled piano loop, gritty male rap vocals with clear German diction, dry punchy mix, confident`
- Language and tradition go first: `sung in German, Deutschrap`. Rap lives on
  multisyllabic rhyme, so German compounds are an asset, not a problem.
- Build multisyllabic and split rhymes, not only line ends: `Straßenbahn` /
  `Straßenrand`, `Hausaufgaben` / `aufgeben`, on the beat.
- Ad-libs are opt-in: leave `ad-libs` out of the style line, write `[Ad-lib]`
  or sparse parentheses where an answer belongs, and keep the hook one dry lead
  with `choir, crowd, gang vocals, stacked harmonies, backing vocals` in Exclude.
- Exclude: `english accent, autotune, EDM, pop`
- **Dark narrative variant:** `German vocals, dark 1990s underground Deutschrap at 90 BPM, hard boom-bap drums, dusty clipped snare, eerie minor-key sampled piano, cold upright bass, sparse arrangement, close dry male rap vocal, spoken hook, claustrophobic mix`
  - Use it when the subject is grim. `warm`, `clear` and `punchy` pull the same
    lyric toward pop.
  - Exclude: `trap, drill, autotune, sung chorus`

### Piano ballad
`piano ballad at 72 BPM, felt piano, soft string swell, intimate close-mic vocal, no drums until the last chorus, restrained production, aching`
- The lyric carries it. Do not add a drum kit early.
- Exclude: `EDM, rock band, autotune, upbeat`

### Boom-bap
`boom-bap at 90 BPM, dusty sampled drums, upright bass loop, vinyl crackle, laid-back male rap lead, internal rhymes, dry close mix, 1990s`
- Rap needs multis and internal rhyme, not just line ends.
- Exclude: `trap, autotune, EDM, clean vocals`

### Trap
`trap at 140 BPM half-time, rolling 808 bass, rapid hi-hats, dark synth bells, melodic rapped lead, sub-heavy mix`
- Space in the vocal is part of the beat. Leave gaps.
- Ad-libs are opt-in: leave `ad-libs` out of the style line and `wide` out of
  the mix wording; write `[Ad-lib]` or sparse parentheses for an answer, and
  keep a dry hook with `choir, crowd, gang vocals, stacked harmonies, backing
  vocals` in Exclude.
- Exclude: `boom-bap, live drums, rock, ballad`

### G-funk
`West Coast G-funk at 92 BPM, whiny synth lead, talkbox hook, deep sub bass, boom-bap drums, vinyl crackle, laid-back menacing delivery`
- The synth is the hook; the vocal rides behind the beat.
- Exclude: `trap, drill, autotune, EDM`

### Horrorcore
`Memphis horrorcore at 84 BPM, low whispered solo hook, nursery-rhyme piano, distorted 808s, church bells, chainsaw bass, tape hiss, horror samples, dark comedy`
- Whisper for menace; the hook is a chant, not a melody.
- Whispered answer lines are opt-in: add sparse parentheses or an `[Ad-lib]`
  section, never `ad-libs` in Style. For a dry lead keep `choir, crowd, gang
  vocals, stacked harmonies, backing vocals` in Exclude.
- Exclude: `trap, autotune, pop, cheerful`

### Drum'n'bass
`drum and bass at 174 BPM, chopped amen breaks, distorted Reese bass, cold synth pads, rapid-fire male lead, shouted hook, stark minimal mix`
- Half-time vocal against double-time drums is the tension.
- Exclude: `trap, dubstep, guitars, ballad`

### House / techno
`deep house at 124 BPM, four-on-the-floor, warm Rhodes chords, filtered pads, dry soulful female vocal, sidechained bass, club mix`
- Few words, repeated well. The drop is structural, not a lyric event.
- Exclude: `rock, rap, ballad, lo-fi`

### Gabber / hardstyle
`gabber at 180 BPM, distorted kick drum, relentless snare, shouted male lead, gang shouts, industrial noise stabs, no melody, brutal and short`
- Everything is percussion, including the vocal.
- Exclude: `melodic, ballad, pop, clean vocals`

### Synthwave
`synthwave at 100 BPM, gated reverb drums, analog arpeggios, wide pads, breathy male lead, nostalgic 1980s production, neon-night drive`
- One arpeggio, one pad, one snare. Restraint keeps it from becoming parody.
- Exclude: `modern pop, trap, acoustic, metal`

### Lo-fi / bedroom pop
`lo-fi bedroom pop at 78 BPM, dusty drum loop, detuned guitar, soft double-tracked vocal, tape hiss, intimate room mix, shy`
- Imperfection is the production: keep noise, keep the breath.
- Exclude: `hi-fi, EDM, autotune, stadium`

### Outlaw country
`outlaw country at 112 BPM, acoustic guitar, banjo, slide guitar, honky-tonk piano, upright bass, male lead with campfire gang vocals, warm room, tragicomic`
- Story first; the chorus is a refrain the room can join.
- Exclude: `pop-country, EDM, autotune, metal`

### Folk / singer-songwriter
`indie folk at 84 BPM, fingerpicked acoustic guitar, upright bass, brushed drums, close-mic vocal, room noise, plain-spoken`
- One voice, one guitar, one room. Any more must earn its place.
- German references: Dota Kehr, Gisbert zu Knyphausen, Niels Frevert. Study the
  observation and the restraint, not the lines.
- Exclude: `EDM, autotune, arena, rap`

### Blues / swing
`jump blues at 132 BPM, shuffle drums, walking bass, honking sax, raspy male lead, live room, wry`
- The groove is the joke; keep the band audible and the vocal conversational.
- Exclude: `rock, EDM, autotune, ballad`

### Ska / reggae
`ska-punk at 168 BPM, upstroke guitar, punchy brass, walking bass, snotty male lead, gang chorus, horn break, dry live mix`
- The offbeat is the engine. Leave room for the horns.
- Exclude: `metal, EDM, autotune, ballad`

### Dark cabaret / waltz
`dark cabaret waltz in 3/4 at 132 BPM, accordion, tuba, brushed drums, muted trumpet, snarling male lead, gang answers, smoky room, gallows humour`
- The 3/4 lilt against ugly words is the whole effect.
- Exclude: `metal, rap, EDM, pop`

### Cinematic / orchestral
`cinematic orchestral rock at 96 BPM, war drums, low strings, full choir, brass, grim male lead, long build, massive final chorus, wide hall`
- Energy is architecture: build for 60 seconds before the first full chorus.
- Deliberate stack: `full choir` with `wide hall` is the cinematic wall. For a
  dry lead, drop the choir and the hall, use `close-mic male lead, dry mix`, and
  exclude `choir, crowd, gang vocals, stacked harmonies, backing vocals`.
- Exclude: `lo-fi, rap, autotune, pop`

### Mittelalter-Rock
`German vocals, Mittelalter-Rock at 136 BPM, bagpipes, hurdy-gurdy, distorted guitars, double-kick drums, chant-like male lead, gang shouts, big hall reverb, theatrical`
- The folk instruments carry the melody and the guitars carry the weight. One
  concrete scene beats a list of archaic nouns; "medieval" is a setting, not a
  vocabulary.
- Deliberate stack: `gang shouts` with `big hall reverb` is the tavern wall.
  For a single lead, drop both, use `one dry lead`, and exclude `choir, crowd,
  gang vocals, stacked harmonies, backing vocals`.
- Exclude: `pop, rap, autotune, ballad, electronic`

## 4. Choosing a BPM

| Feel | Range |
|---|---|
| Funeral, doom, ballad | 50–76 |
| Downtempo, lo-fi, horrorcore | 76–92 |
| Hip-hop, funk, G-funk, Deutschrap | 84–100 |
| Rock, pop, country, synth-pop, new wave, synthwave | 100–148 |
| Dance, Schlager, house, Eurodance | 120–145 |
| Punk, ska, hardcore | 150–190 |
| DnB, gabber, thrash | 170–210 |

Half-time and double-time are separate instructions: `140 BPM half-time` feels
like 70; `174 BPM with half-time vocal` keeps the drums fast and the voice slow.

## 5. Exclude field

Use it for the two to four things this genre *actually drifts into*, in the
model's own vocabulary:

- Rock/punk: `pop, autotune, ballad, clean vocals`
- Metal: `metalcore, clean vocals, synthwave, ballad`
- Rap: `trap, autotune, EDM, melodic chorus`
- German vocals: `english accent, autotune`
- Schlager/cabaret: `metal, punk, autotune, EDM`
- Cinematic: `lo-fi, rap, pop, autotune`

Negations inside the Style field are unreliable — a "no reverb" test across 585
generations was not honored and sometimes produced the opposite. Put the
negative in Exclude instead.

## 6. Adapting an existing song to another genre

Keep the lyric, change the arrangement, and re-check the staging:

1. Replace the style string with the target genre card.
2. Fix **stage directions** that belonged to the old arrangement: clavinet cues
   under a guitar genre, accordion cues under punk, "beat drops out" under a
   rock band. These are part of the arrangement, not the poem.
3. Keep the line lengths. A fast genre punishes long lines; a slow one exposes
   short, empty ones.
4. If the task is DEEP or the user asked for a check, re-run
   `scripts/check_song.py`: the structure rules do not change, but the syllable
   warnings matter more at 190 BPM than at 70.
5. If the original was written for a different voice, decide whether the lyric
   still belongs in that mouth before changing a single word.
