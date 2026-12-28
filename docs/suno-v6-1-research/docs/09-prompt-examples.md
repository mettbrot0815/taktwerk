# Prompt Examples for Suno v6.1 / v6.1-wild

Last researched: 2026-12-28

> **Important:** These are **evidence-informed, original templates**, not audio-verified presets from our own generations (no songs were generated for this research). They follow Suno's documented fields, the v6.1 production-cue emphasis, and community-tested patterns (short detailed Style, one job per bracket, explicit duet labels, Variety 0 for control). Treat them as starting points and change one variable at a time.
>
> All lyrics, titles and styles below are original. They do not reference real artists, songs or copyrighted works. Add your own lyrics/ideas and keep the model/settings log described in [`07-best-practices.md`](07-best-practices.md).

## Quick settings guide for these examples

| Goal | Model | Variety | Max Mode | Vocal Gender | Other |
|---|---|---|---|---|---|
| Precise single / lyrics already written | v6.1 | 0 (Off) | Off for drafts; On for >2 min keeper | Set if solo | Weirdness 40–50%, Style Influence 50–65% |
| Duet | v6.1 | 0 | On for keeper if long | **Unset** | Voice labels per section |
| Explore melody / fringe genre | v6.1-wild | Normal or 0 if Style must hold | Off | As needed | Expect wider variance |
| MIDI-led | v6.1 | 0 | Optional | As needed | Prompt "follow exactly" or "develop motif" |
| Stems / Studio draft | v6.1 | 0 | Off | As needed | Sparse arrangement, clear parts |

---

## Example 1 — Precision synth-pop single (v6.1)

**Use:** a clean, radio-length pop song where every section change is specified.
**Model/mode:** `v6.1` · Custom/Advanced · Variety **0** · Max Mode off for drafts; on for final if >2 min.
**Approx. Style length:** ~310 chars.

**Style**
```text
Modern synth-pop, 112 BPM, bright female lead with clear diction and warm midrange, intimate verses opening into an anthemic layered chorus; pulsing analog bass, glassy Juno pads, tight electronic drums, delayed plucks; clean wide stereo mix, nostalgic neon-night mood, original melody
```

**Exclude**
```text
autotune, heavy distortion, crowd noise, spoken word, fade out
```

**Lyrics**
```text
[Intro: glassy synth pad, no drums]
[Verse 1: close-mic vocal, sparse bass and soft pad]
Streetlights hum a steady blue
I keep the engine running, waiting here for you

[Pre-Chorus: drums enter gradually, vocal more forward]
Every red light becomes a metronome
Counting down the miles until you're home

[Chorus: full band, doubled harmonies, wide and bright]
Hold the night open, don't let the signal fade
We are only sparks until the dark is stayed
Hold the night open, let every color run
Morning's just a rumor we outrun

[Verse 2: bass and drums, lighter pads]
Windows down, the city breathes in time
Your hand is on the dial and the static's mine

[Pre-Chorus: drums build, pads open]
Every red light becomes a metronome
Counting down the miles until you're home

[Chorus: full band, doubled harmonies, wide and bright]
Hold the night open, don't let the signal fade
We are only sparks until the dark is stayed
Hold the night open, let every color run
Morning's just a rumor we outrun

[Bridge: drums drop out, filtered synth, whispered vocal]
If the sun comes up too soon
Leave one star above the avenue

[Final Chorus: full band, highest energy, extra high harmony]
Hold the night open, don't let the signal fade
We are only sparks until the dark is stayed
Hold the night open, let every color run
Morning's just a rumor we outrun

[Outro: sustained pad and single piano note, clean fade]
[End]
```

**Why it works:** front-loaded genre/BPM/vocal/instruments; the verse→pre-chorus→chorus energy arc is mirrored by matching cues (sparse → drums enter → full band); `[End]` discourages a rambling outro [S91][S101].
**QC focus:** vocal intelligibility in verse vs chorus; no cymbal wash on vocal; last 10 s clean fade; chorus lift not just louder but wider.

---

## Example 2 — Narrative indie folk (v6.1)

**Use:** story-led folk with an intimate male vocal and a quiet bridge.
**Model/mode:** `v6.1` · Custom/Advanced · Variety **0** · Duration Auto.
**Vocal Gender:** Male.

**Style**
```text
Indie folk, 82 BPM, warm low male baritone, close conversational delivery with clear diction, acoustic fingerpicked guitar, soft upright piano, brushed drums, restrained cello; intimate verses, gentle chorus lift, natural room sound, bittersweet and hopeful, original melody
```

**Exclude**
```text
autotune, heavy reverb, arena drums, crowd vocals, electric guitar solo
```

**Lyrics**
```text
[Intro: fingerpicked acoustic guitar, soft room tone]
[Verse 1: close vocal, guitar only]
The suitcase by the doorway held the dust of twenty years
A folded map of everywhere we never got to steer
You left the porch light burning like a sentence incomplete
I read it every evening from the quiet of the street

[Chorus: piano and brushed drums enter, still gentle]
Take the long way home, the one that winds through fields
Where every mile remembers what the shorter road conceals
I don't need a promise, just a place to set this down
Take the long way home and I'll be waiting in the sound

[Verse 2: bass and soft drums]
The kitchen radio still plays the station that you chose
I learned to keep the windows open when the north wind blows
Half the things I packed for you were only things I'd miss
I guess a little distance is another kind of kiss

[Chorus: piano, brushed drums, subtle cello]
Take the long way home, the one that winds through fields
Where every mile remembers what the shorter road conceals
I don't need a promise, just a place to set this down
Take the long way home and I'll be waiting in the sound

[Bridge: drums drop out, piano and vocal only, quiet]
If the road forgets my name
Let the winter take the blame
I will learn to leave the light on anyway

[Final Chorus: full gentle band, warm harmony]
Take the long way home, the one that winds through fields
Where every mile remembers what the shorter road conceals
I don't need a promise, just a place to set this down
Take the long way home and I'll be waiting in the sound

[Outro: fingerpicked guitar, single held piano chord]
[End]
```

**Why it works:** vocal identity and emotional arc live in Style; cues only mark arrangement transitions; lyrics have even line lengths and natural breath points.
**QC focus:** baritone stays warm not gravelly; words in verse 1 intelligible on first listen; bridge truly drops instrumentation.

---

## Example 3 — Pop duet with written handoffs (v6.1)

**Use:** a male/female duet with whole-verse ownership and a shared chorus.
**Model/mode:** `v6.1` · Custom/Advanced · Variety **0** · **Vocal Gender unset** · no gender exclusions.

**Style**
```text
Pop duet, 92 BPM, warm baritone male vocal and airy soprano female vocal with clear diction, call-and-response verses, shared chorus in harmony; electric piano, soft live drums, warm bass, subtle strings; clean modern mix, romantic and bittersweet, original melody
```

**Exclude**
```text
autotune, spoken word, heavy rock guitar, choir, crowd noise
```

**Lyrics**
```text
[Intro: electric piano, soft strings]
[Verse 1: Male Vocal, close and restrained]
I saw the porch light on from halfway down the street
You left the door unlocked like you were waiting up for me

[Pre-Chorus: Female Vocal, drums enter softly]
I told myself I wouldn't call your name across the dark
But every step I took rehearsed the quiet in my heart

[Chorus: Both Vocals, harmony, full band]
Meet me where the river keeps the lights of every town
We can let the morning find us with our shadows on the ground
I will be the answer when your questions run too loud
Meet me where the river keeps the lights of every town

[Verse 2: Female Vocal, bass and soft drums]
You keep your worries folded like a jacket on the chair
I keep the rainy weather tangled up inside my hair

[Pre-Chorus: Male Vocal, drums build]
I told myself I wouldn't let the silence take the lead
But every word I didn't say is everything I need

[Chorus: Both Vocals, harmony, full band]
Meet me where the river keeps the lights of every town
We can let the morning find us with our shadows on the ground
I will be the answer when your questions run too loud
Meet me where the river keeps the lights of every town

[Bridge: call and response, Male then Female, piano only]
— Tell me what you're afraid of —
— That the light will go out —
— Tell me what you're holding —
— Everything I doubt —

[Final Chorus: Both Vocals, full band, high harmony on last line]
Meet me where the river keeps the lights of every town
We can let the morning find us with our shadows on the ground
I will be the answer when your questions run too loud
Meet me where the river keeps the lights of every town

[Outro: Both Vocals, soft harmony, electric piano]
Meet me where the river, meet me where the river
[End]
```

**Why it works:** contrasting voice descriptions in Style; section-level ownership labels; no single-gender preference; only one shared chorus arrangement, reducing failure modes [S100][S101][S102].
**QC focus:** Male sings verse 1, Female sings verse 2; pre-chorus handoff works; bridge alternates voices; final chorus harmony isn't one voice doubled.

---

## Example 4 — Gritty punk exploration (v6.1-wild)

**Use:** raw punk vocal texture and high energy; accept melodic variation between takes.
**Model/mode:** `v6.1-wild` · Custom/Advanced · Variety **0** (keep style fixed) · Duration Auto.

**Style**
```text
Fast punk rock, 172 BPM, gritty raspy male lead vocal, rough live-room energy, distorted rhythm guitars, driving bass, punchy snare, short shout-along chorus; raw minimal production, no gloss, urgent and defiant, original riffs
```

**Exclude**
```text
autotune, synth pop, polished pop vocals, long guitar solos, slow tempo
```

**Lyrics**
```text
[Intro: drums count-in, one distorted guitar riff]
[Verse 1: shouted lead, full band]
The clock is cracked, the window's open wide
I packed the static and I left the rest outside
This city's teeth can keep the keys I threw away
There's nothing left to lose that I would need to stay

[Pre-Chorus: drums build, vocal rises]
No more waiting for the lights to turn
No more swallowing the words that burn

[Chorus: full band, shout-along, no layered pop harmonies]
We are the noise they tried to bury
We are the spark inside the wire
We are the noise they tried to bury
Turn it up and let it catch fire

[Verse 2: bass and drums, guitar drops out on first line]
I've got a pocket full of borrowed time
A razor chorus and a borrowed rhyme
They built the walls to keep the quiet in
We're gonna play until the walls give in

[Pre-Chorus: full band returns, vocal strained]
No more waiting for the lights to turn
No more swallowing the words that burn

[Chorus: full band, shout-along]
We are the noise they tried to bury
We are the spark inside the wire
We are the noise they tried to bury
Turn it up and let it catch fire

[Bridge: half-time breakdown, guitar feedback]
Sing it if you've got a reason
Sing it if you've lost the season
One, two, three, four —

[Final Chorus: full band, fastest feel]
We are the noise they tried to bury
We are the spark inside the wire
We are the noise they tried to bury
Turn it up and let it catch fire

[Outro: one held guitar chord, snare hit, clean stop]
[End]
```

**Why it works:** v6.1-wild is positioned for fringe genres and gritty vocals [S2][S95]; styles specify raw texture; short cues avoid over-direction; no "polish" words that fight punk.
**QC focus:** vocal grit without losing words; drums drive rather than sound compressed; guitar tone not thin; ending stops rather than fades.

---

## Example 5 — Minimal experimental ambient, instrumental (v6.1-wild)

**Use:** space, texture, and restrained dynamics; no vocals.
**Model/mode:** `v6.1-wild` · Custom/Advanced · Instrumental **on** · Variety **0**.

**Style**
```text
Minimal experimental ambient, 70 BPM, instrumental, sparse prepared piano, soft analog pads, distant metallic percussion, field-recording room tone; wide space between events, slow evolving texture, quiet dynamics, no drums, no lead melody, no vocals
```

**Exclude**
```text
vocals, singing, speech, drums, beat, electric guitar, synth arpeggios, loud climax
```

**Lyrics**
```text
[Intro: single prepared piano note, long decay]
[Section A: soft pad enters far left, sparse metallic tick]
[Section B: piano phrase repeats with more space, low pad swells]
[Section C: most elements drop out, room tone only]
[Section D: quiet metallic pulses, slow pad return]
[Outro: one sustained piano note, natural room decay]
[End]
```

**Why it works:** "no vocals" is explicit in Style + Exclude + instrumental toggle (triple reinforcement); cues describe density changes rather than melody; v6.1-wild is suited to sparse/fringe material [S2][S115].
**QC focus:** actual silence/space between events; no hidden vocals or rhythm section; no aggressive build; listen on headphones for noise floor.

---

## Example 6 — MIDI-led neo-classical (v6.1 + MIDI upload)

**Use:** you already have a melody/score as MIDI and want a full arrangement that follows it.
**Model/mode:** `v6.1` · **Simple mode** + MIDI attachment (desktop web, Pro/Premier) · prompt instructs exact following. Replace `[attach your .mid]` with your file.
**Compatibility note:** MIDI upload launched in Simple mode on `v6-wild` [S11]; Suno says v6.1 improves MIDI conditioning [S2], and third-party API docs list native MIDI support on both v6.1 models [S117][S120]. If your UI does not yet offer MIDI with v6.1 selected, check the picker/availability or use a v6.1-capable API rather than assuming it silently works.

**Simple prompt (≈380 chars)**
```text
Use the attached MIDI melody as the exact main theme. Arrange it for a small chamber ensemble: felt piano, solo cello, viola, second violin and soft woodwinds. Follow the notes and rhythm closely, keep the tempo around 88 BPM, gentle and reflective, with a warm close studio sound. Develop the second half into a fuller string texture, then return to solo piano for the final phrase. Original arrangement, no vocals.
```

**If using Custom mode instead (MIDI not attached there):**
- Render the MIDI part to audio, upload that audio, then use **Cover** with high Audio Influence and a style prompt describing the chamber ensemble [S105].

**Why it works:** tells Suno both *what* the MIDI is (exact main theme) and *what to do with it* (arrange, instrumentation, texture arc); names instruments and feel instead of vague "epic" [S10][S11].
**QC focus:** compare the first 2–4 bars to the MIDI pitch contour; check tempo and phrase endings; verify no extra unrelated counter-melody dominates; if adherence is poor, try the render-to-audio + Cover route.

---

## Example 7 — Long-form synthwave with arc (v6.1 + Max Mode)

**Use:** a ~4-minute track with a clear slow build, breakdown, and clean ending where late-song consistency matters.
**Model/mode:** `v6.1` · Custom/Advanced · Variety **0** · **Max Mode on** for keeper (2× credits) · Duration target ~240 s (or Auto).

**Style**
```text
Cinematic synthwave, 98 BPM, warm male lead vocal with clear diction, verses intimate and low, choruses wide and soaring; analog arpeggios, gated drums, deep bass, lush Juno pads, restrained guitar solo; gradual build from sparse intro to expansive final chorus, tape saturation, clean 80s-inspired mix, original melody
```

**Exclude**
```text
autotune, harsh distortion, modern EDM drop, rap, spoken intro, abrupt ending
```

**Lyrics**
```text
[Intro: filtered arpeggio and distant pad, no drums]
[Verse 1: close-mic vocal, bass and soft kick]
Midnight on the overpass, the city breathing slow
A dashboard full of tiny stars, a nowhere left to go
You said the future's just a road we haven't memorized
I kept my eyes ahead and let the headlights hypnotize

[Pre-Chorus: gated drums and bass build, pads open]
Every exit sign is burning like a promise we delayed
Every mile becomes a mirror of the choices that we made

[Chorus: full band, wide pads, layered harmony]
Drive until the morning turns the skyline into gold
Carry all the quiet things we never had the courage to hold
We were running from a shadow that was only ever ours
Drive until the morning turns the skyline into a thousand stars

[Verse 2: drums and bass continue, guitar plucks]
The radio is static but the rhythm feels like home
A signal from a version of ourselves we haven't known

[Pre-Chorus: drums build, arpeggio brightens]
Every exit sign is burning like a promise we delayed
Every mile becomes a mirror of the choices that we made

[Chorus: full band, wider harmony]
Drive until the morning turns the skyline into gold
Carry all the quiet things we never had the courage to hold
We were running from a shadow that was only ever ours
Drive until the morning turns the skyline into a thousand stars

[Bridge: drums drop out, arpeggio and voice, then guitar solo]
If we never find the edge of this electric night
Let the road become a promise and the dark become a light

[Guitar Solo: restrained, melodic, no shredding]

[Final Chorus: full band, highest energy, no harshness]
Drive until the morning turns the skyline into gold
Carry all the quiet things we never had the courage to hold
We were running from a shadow that was only ever ours
Drive until the morning turns the skyline into a thousand stars

[Outro: arpeggio fades, single held pad, clean final chord]
[End]
```

**Why it works:** Max Mode targets whole-song consistency and vocal/style continuity on longer tracks [S7]; cues create a controlled arc; explicit `[Outro]` + `[End]`; no contradictory "minimal vs huge" in the same section.
**QC focus:** compare 0:10 vs 3:30 vocal brightness and mix density; listen to last 30 s for crackle/static; confirm final chorus feels bigger without distortion; check guitar solo stays restrained.

---

## Example 8 — Studio-ready clean demo (v6.1, stems-friendly)

**Use:** a draft intended for stem separation/manual production; deliberately sparse and well-separated.
**Model/mode:** `v6.1` · Custom/Advanced · Variety **0** · Max Mode off · Weirdness ~40%.

**Style**
```text
Clean indie pop demo, 108 BPM, clear female lead vocal, natural diction, simple arrangement with distinct parts placed in separate registers; acoustic guitar on left, upright bass center, tight dry drums, soft Rhodes chords on right; dry studio sound, minimal reverb, no layered pads, room for editing
```

**Exclude**
```text
heavy reverb, wall of sound, distorted guitar, orchestral layers, crowd noise, vocal stacks
```

**Lyrics**
```text
[Intro: acoustic guitar, four bars]
[Verse 1: vocal and guitar only, dry]
Paper maps and coffee going cold
Every little plan we never told
[Pre-Chorus: bass and soft kick enter]
Maybe we were waiting for a sign
[Chorus: full simple band, single vocal, no stacked harmonies]
Take the little road, the one that turns
Where the summer learns to let us burn
[Verse 2: bass, drums and Rhodes]
Half the words I practiced disappeared
Still you heard the part I meant to hear
[Chorus: full simple band, single vocal]
Take the little road, the one that turns
Where the summer learns to let us burn
[Bridge: guitar and vocal only]
If the map is wrong, we'll draw it slow
[Final Chorus: full simple band, light harmony on last line]
Take the little road, the one that turns
Where the summer learns to let us burn
[Outro: acoustic guitar, clean final strum]
[End]
```

**Why it works:** Instruments are assigned distinct stereo/register roles, mix is dry, and arrangement is deliberately minimal — easier for Auto Split/Split from Mix to isolate vocals/drums/bass/guitar, though bass and guitar stems may still need work [S95][S98].
**QC focus:** each instrument audible and uncompressed; vocal not competing with pads; solo each extracted stem for bleed/wobble.

---

## Example 9 — Bilingual duet (v6.1)

**Use:** English/Spanish duet where each singer carries a language; section-level assignments.
**Model/mode:** `v6.1` · Custom/Advanced · Variety **0** · Vocal Gender **unset**.

**Style**
```text
Acoustic Latin pop duet, 84 BPM, warm English-speaking male baritone and clear Spanish-speaking female mezzo-soprano, alternating verses, shared bilingual chorus; nylon guitar, soft piano, upright bass, brushed drums, subtle strings; intimate warm mix, original melody, clear diction in both languages
```

**Exclude**
```text
autotune, reggaeton drop, spoken word, heavy reverb, crowd noise
```

**Lyrics**
```text
[Intro: nylon guitar and soft piano]
[Verse 1: Male Vocal, English, gentle]
The harbor lights are folding into morning gray
I kept the words you gave me and I practiced what to say

[Verse 2: Female Vocal, Spanish, warm]
La marea deja cartas en la arena del jardín
Y tu nombre entre las olas me devuelve hasta el jardín

[Pre-Chorus: Both Vocals, harmony, soft strings]
Where the water meets the morning, every language finds a home

[Chorus: Both Vocals, bilingual, full gentle band]
Caminemos por la orilla, let the quiet take the lead
Every tide becomes a promise, every promise becomes a seed
Caminemos por la orilla, hasta que amanezca el mar
I will learn the words you're keeping, you will learn the words I am

[Verse 3: Male Vocal, English, with Spanish line]
I don't need a perfect translation, just a hand to hold the light
Y aunque el mundo cambie de idioma, te sigo esperando aquí

[Bridge: Female Vocal, Spanish, piano only]
Si la noche nos olvida, que la luna sepa bien
Que este puerto se construye cada vez que vuelvo a ver

[Final Chorus: Both Vocals, full band, wider harmony]
Caminemos por la orilla, let the quiet take the lead
Every tide becomes a promise, every promise becomes a seed
Caminemos por la orilla, hasta que amanezca el mar
I will learn the words you're keeping, you will learn the words I am

[Outro: nylon guitar and held vocal harmony, soft decay]
[End]
```

**Why it works:** language is declared globally and per section; roles are explicit; line counts are similar in both languages to reduce rushed syllables; bilingual chorus has equal-length parallels.
**QC focus:** pronunciation of Spanish lines (listen without lyric sheet); whether male/female ownership alternates correctly; chorus harmony doesn't blur words; no code-switch confusion in verse 3.

---

## Example 10 — Boom-bap hip-hop (v6.1)

**Use:** clear flow, punchy drums, ad-libs and a loopable hook.
**Model/mode:** `v6.1` · Custom/Advanced · Variety 0 · Vocal Gender Male.

**Style**
```text
Boom-bap hip-hop, 88 BPM, confident low male rap vocal with clear diction, laid-back behind-the-beat flow, dense rhymes; dusty sampled soul piano, warm boom-bap drums with swing, upright bass, vinyl crackle; punchy low-end, clean modern master, introspective and resilient, original beat
```

**Exclude**
```text
autotune, trap hi-hats, mumble rap, EDM drop, sung pop chorus, crowd noise
```

**Lyrics**
```text
[Intro: dusty soul piano sample, vinyl crackle, no drums]
[Verse 1: rap vocal, drums enter after two bars]
I learned to count the quiet when the rent was running late
Kept a notebook full of couplets and a lock on every gate
Every setback was a lesson, every lesson had a cost
I turned the loss into a ledger so it never came across
Now the rhythm's in the pocket, now the pen is moving clean
I'm still hungry as a habit, still the sharpest in between

[Chorus: spoken-sung hook, no auto-tune, bass and piano]
Count it up, count it up, every night I stayed awake
Count it up, count it up, every promise that I make
If the road bends, let it bend, I've got work left in my hands
I'm building something steady out of everything that stands

[Verse 2: full drums, sparse scratches]
Old friends ring the phone, some are ghosts, some are gold
I keep the doors unlocked for those who knew me before the fold
They said keep your head down, boy, and let the system have its say
I kept my ear to the vinyl and my foot on the pedal all day

[Chorus: spoken-sung hook, full beat]
Count it up, count it up, every night I stayed awake
Count it up, count it up, every promise that I make
If the road bends, let it bend, I've got work left in my hands
I'm building something steady out of everything that stands

[Outro: drums and piano loop, clean stop]
[End]
```

**Why it works:** genre/BPM/vocal delivery/beat described in concrete terms; ad-libs/call-outs can be added in parentheses `(yeah)` if wanted; chorus is textually hooky and rhythmically even; no autotune in Exclude protects raw vocal.
**QC focus:** vocal clarity at 88 BPM; drums sound like acoustic/sampled boom-bap not trap; flow stays behind the beat; no sung pop chorus.

---

## Example 11 — Cinematic trailer instrumental (v6.1)

**Use:** purely instrumental trailer cue with precise dynamic sections.
**Model/mode:** `v6.1` · Custom/Advanced · Instrumental **on** · Variety 0.

**Style**
```text
Cinematic hybrid orchestral trailer, 90 BPM, instrumental, low strings ostinato, brass swells, taiko and tom-driven percussion, piano motif, choir pads in final section; three-act build from tense quiet to full climax and clean button ending; wide dynamic stereo mix, epic but controlled, original composition
```

**Exclude**
```text
vocals, lyrics, speaking, EDM synth lead, rock guitars, long fade out
```

**Lyrics**
```text
[Intro: low strings tremolo and single piano note, quiet]
[Act 1: pulsing string ostinato, soft low percussion]
[Build 1: brass swells, toms enter, rising tension]
[Drop: full percussion and low brass hit, no melody]
[Act 2: piano motif over sustained strings, quieter]
[Build 2: choir pads, rising strings, snare rolls]
[Climax: full orchestra, taiko, cymbal swells, highest register]
[Button: single hard orchestral hit, silence, room decay]
[End]
```

**Why it works:** cues name only concrete actions/instrument entries; "instrumental" repeated in Style + toggle + Exclude; button ending gives a clean finish instead of fade.
**QC focus:** dynamic contrast between Act 2 and Climax; no vocals/choir words; final hit decays cleanly; low end doesn't clip.

---

## Example 12 — Simple mode with image + audio reference (v6.1)

**Use:** turn a photo (mood) + a hummed voice memo (melody/groove) into a full song in Simple mode.
**Model/mode:** `v6.1` · Simple · attach image + audio · prompt ≤~3,000 chars.

**Simple prompt**
```text
Make a warm, hopeful indie-soul song using the attached photo as the atmosphere (golden-hour city street after rain) and the attached hummed voice memo as the core melody for the chorus. Clear male vocal with natural diction, Rhodes electric piano, soft live drums, round electric bass, subtle string pad. Verse 1 should feel close and intimate; the chorus should open up with the hummed melody played by the band and sung with the same contour. 92 BPM, clean warm mix, original melody, no imitation of existing songs or artists.
```

**Why it works:** gives each attachment a **job** (photo = atmosphere, audio = chorus melody), names instruments and vocal quality, describes how the hum should be used (band echo + vocal contour), and adds originality/no-imitation guidance [S86][S7].
**QC focus:** does the chorus quote the hummed contour? Does the image mood show up as tempo/texture without overriding the text? Check the last 10 s; audio upload may be flagged by copyright filters, so have a clean original hum ready [S105].

---

## Cross-example QC scorecard

Use this for every take; record verdicts in your prompt log.

| Check | Pass question |
|---|---|
| Vocal clarity | Can you understand every lyric line on first listen, in the intended language? |
| Prompt adherence | Are the named instruments/vocal style/genre/energy present? |
| Cue accuracy | Did each bracketed arrangement change happen in the right section? |
| Structure | Intro/verse/chorus/bridge/outro in intended order? No missing/duplicated sections? |
| Duet ownership | Does each labeled voice sing its assigned sections? |
| Ending | Last 10–30 s free of static/crackle/dropout; clean final chord/fade; no rambling? |
| Mix/dynamics | Not squashed; vocal sits in front; no harsh sibilance; low end clean? |
| Exclusions | Unwanted traits absent or acceptable? |
| Originality | No recognizable artist/song imitation; lyrics are your own? |
| Cost check | Credits spent aligned with plan (standard vs Max Mode vs stems)? |
