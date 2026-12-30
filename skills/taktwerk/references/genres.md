# Genres and style prompts

Load when you need a sound, tempo or style prompt. Words: `core-craft.md`; Suno mechanics: `suno.md`.

## 1. The style prompt formula

Style prompt = recording brief, not mood board. Six slots: language + who sings (`sung in German, Deutschrap`, `English male lead`, `instrumental`); lead genre + BPM; 3–5 instruments with role; vocal/delivery; production/era; mood/stance.

**Optional scene-fitting menu (Q3):** if the scene is concrete and Q3 still needs genre/hardness/feeling, append 2–3 one-line A/B/C bundles: `A — Stimmung: [Gefühl] & [Energie] ([kurzer Szenen-Grund]) · [subgenre] at [BPM] · [3–5 instruments] · [vocal/delivery] · [production]`. Fill every bracket; no placeholders/meta labels in STYLE/EXCLUDE. Stimmung = two plain German words (feeling + energy) first; translate to concrete STYLE words; optional with free-text path; skip if genre named; never choose silently.

**Rules:** one lead genre (two = blend; name hybrids); concrete production beats evaluative adjectives; artist names are a moderation risk → era/instrument/vocal/production traits unless the user accepts rejection; moderation pre-flight: no artist names, copyrighted lyrics, trademarked terms, impersonation, excessive profanity; negatives in Exclude; 120–300 chars / 6–12 descriptors; pick a palette, not a costume box — hard rap carries weight with a small rhythm core; repeat the key cue in STYLE and header; one hook voice unless wall intended (cards dry-first, stacks opt-in; risk words `suno.md` §1); ad-libs in a section, never Style; English style vocabulary even for non-English songs (keep `Oi!`/`Schlager`/`Chanson`; state language and German tradition); BPM as digits/words; instrumental: `instrumental` + `vocals, singing` Exclude.

## 2. Descriptor vocabulary

**Voice:** male/female lead, baritone, tenor, alto, raspy, breathy, nasal, deadpan, shouted, belted, whispered, half-spoken (gang vocals, choir, layered harmonies, call-and-response, double-tracked = opt-in wall; solo = `one solo male lead`, `dry close-mic`). **Guitar:** distorted power chords, downtuned riffs, tremolo picking, palm-muted chugs, clean arpeggios, jangly chords, twangy lead. **Keys:** felt/upright piano, Rhodes, clavinet, church organ, music-box piano, analog monosynth, supersaw, synth pads. **Rhythm:** D-beat, blast beat, double-kick, four-on-the-floor, boom-bap, brushed snare, half-time, swung/shuffle, breakbeat, 808 slides. **Bass:** picked punk bass, walking upright, Reese, sub, distorted saw. **Production:** dry close/punchy mix, tape saturation, vinyl crackle, mono drums, brickwall compression, lo-fi, 1980s, mid-1990s, modern radio.

## 3. Genre cards

Each card is a recipe (descriptor string to adapt + exclude), not validated competency; tempos are centres, not law; dry-first; deliberate voice wall opt-in, never default.

### Oi! / street punk
`German vocals, Oi! street punk at 168 BPM, distorted power chords, driving punk drums, shouted male lead, dry close-mic, repeated solo chorus, punchy studio mix, belligerent` — hummable riff Exclude: `pop, autotune, ballad, clean vocals, EDM`.
### Hardcore punk / D-beat
`hardcore punk at 190 BPM, D-beat drums, distorted power chords, barked male lead, dry close-mic, short brutal lines, atonal and percussive, dry punchy mix` — one idea per line, 8–10 syllables Exclude: `metalcore, clean vocals, chorus, pop`.
### Pop-punk / emo
`pop-punk at 172 BPM, clean arpeggio verses into distorted chorus, driving drums, nasal male lead, dry close-mic, 2000s Warped Tour mix, bitter and sarcastic` — quiet-loud: verse half-power, chorus full Exclude: `autotune, EDM, ballad, country`.
### Arena rock / stadium anthem
`uplifting rock at 120 BPM, distorted chord guitars, tom-driven drums, raspy male lead, dry close-mic, punchy studio mix, triumphant` — shoutable chorus Exclude: `lo-fi, indie, rap, autotune`.
### Thrash / speed metal
`speed metal at 205 BPM, tremolo-picked riffs, frantic double-kick, high shouted male lead, one short shredding solo, raw mid-1980s mix, unhinged` — extra syllables vanish Exclude: `slow, ballad, clean vocals, pop`.
### Nu-metal
`nu-metal at 100 BPM, downtuned palm-muted riffs, DJ scratches, heavy drums, short rapped verses, shouted chorus, pounding bass, dry mix` — verse rhythmic speech, chorus release Exclude: `autotune, synthpop, clean vocals, ballad`.
### Doom / funeral doom
`funeral doom at 52 BPM, down-tuned guitars, church organ, tolling bells, slow heavy drums, deep spoken-sung male lead, dry close-mic, mournful` — nothing hurries Exclude: `fast, punk, pop, upbeat`.
### Post-rock
`cinematic post-rock at 76 BPM, clean delayed guitars, slow string build, cello, sparse drums, spoken-word verses, distorted climax, long quiet outro` — structure is the lyric: quiet, quieter, wall, silence. Exclude: `rap, EDM, dense vocals, pop`.
### Industrial / NDH
`industrial rock at 108 BPM, downtuned marching riffs, mechanical drums, cold synth pads, deep shouted male lead, dry close-mic, dry heavy mix, black humour` — repetition is the point Exclude: `pop, funk, autotune, acoustic`.
### Synth-pop / new wave
`synth-pop at 118 BPM, analog polysynth, gated snare, bright arpeggios, cool female lead, dry close-mic, 1980s polished production, wistful` — one hook line, one synth motif, one drum machine Exclude: `metal, punk, autotune-trap, lo-fi`.
### Deutschpop
`German vocals, Deutschpop at 112 BPM, clean electric guitars, bright upright piano, punchy studio drums, warm bass, clear male lead, modern radio mix, hopeful` — hook-line chorus, not vocal showcase Exclude: `rap, metal, autotune, lo-fi, english vocals`.
### Deutschrock
`German vocals, Deutschrock at 148 BPM, distorted power chords, driving rock drums, raspy male lead, dry close-mic, raw punchy mix, defiant` — earnest, never winking Exclude: `metalcore, autotune, pop, english vocals, ballad`.
### Hamburger Schule
`German vocals, Hamburger Schule at 128 BPM, jangly electric guitars, organ, melodic bass, dry drums, deadpan male lead, 1990s indie mix, wry` — playful, observant, everyday imagery Exclude: `metal, rap, autotune, stadium rock, english vocals`.
### Neue Deutsche Welle
`Neue Deutsche Welle at 132 BPM, driving drum machine, bouncy synth bass, bright analog synth lead, deadpan German male vocals, early 1980s production, playful` — play straight/deadpan Exclude: `modern EDM drop, metal, autotune, ballad`.
### Eurodance / rave
`90s Eurodance at 144 BPM, four-on-the-floor kick, supersaw chords, rave stabs, euphoric rap verses, strong solo female hook, euphoric drop chorus, punchy club production` — verse spoken/rapped, chorus hands-up Exclude: `ballad, acoustic, metal, lo-fi`.
### Schlager
`ironic Schlager at 128 BPM, brass section, cheesy synth strings, four-on-the-floor, cheerful male lead, dry close-mic, key change before the last chorus, radio-clean` — play straight, never wink in arrangement Exclude: `metal, punk, autotune, sadness`.
### Partyschlager / Ballermann
`German vocals, Partyschlager at 136 BPM, brass section, four-on-the-floor kick, offbeat synth stabs, shouted male lead, dry close-mic, solo shout-along hook, key change before the last chorus, loud compressed mix, drunk and happy` — one hook phrase four times, counting/spelling gimmick if… Exclude: `ballad, metal, rap, autotune, sadness`.
### Karneval / Kölsche Musik
`German vocals, Karneval at 132 BPM, brass section, marching snare, accordion, dialect-coloured lead, dry close-mic, brass-band studio mix, celebratory` — context before production Exclude: `metal, rap, autotune, ballad, english vocals`.
### Deutschrap
`German vocals, Deutschrap at 88 BPM, boom-bap drums, deep 808 sub bass, dark sampled piano loop, gritty male rap vocals with clear German diction, dry punchy mix, confident` — language/tradition first (`sung in German, Deutschrap`); multisyllabic/split rhymes on beat; ad-libs opt-in per section, never Style; hook one dry lead. Exclude: `english accent, autotune, EDM, pop`.
**Dark narrative variant:** `German vocals, dark 1990s underground Deutschrap at 90 BPM, hard boom-bap drums, dusty clipped snare, eerie minor-key sampled piano, cold upright bass, sparse arrangement, close dry male rap vocal, spoken hook, claustrophobic mix` — for grim subjects; `warm`/`clear`/`punchy` pull toward pop. Exclude: `trap, drill, autotune, sung chorus`.
**Hard street / gangster lane (reported practice, not validated recipe):** Boom-bap: `dark 1990s underground German gangster rap at 88 BPM, hard boom-bap drums, dusty clipped snare, eerie minor-key sampled piano, cold upright bass, sparse arrangement, close dry male rap vocal, snarling delivery, claustrophobic mix`; Exclude `trap, drill, autotune, pop, sung chorus`. Trap: `dark 2010s German gangster rap at 140 BPM half-time, heavy distorted 808 bass, hard clipped trap drums, dark minor bell melody, aggressive male rap vocal, hard clipped delivery, dry close-mic, rapped hook, menacing`; Exclude `autotune, pop, sung chorus, melodic rap, boom-bap`. One identity, one male rap vocal; no `Deutschrap` + `Gangster-Rap` as two genres; avoid `lead`/`punchy`/`polished`/`clean pop`; `German street rap`/`aggressive male rap vocal in German` also used; say `rapped hook`. Delivery drift risk: rap turns melodic/autotuned by verse 2 despite aggressive tags; positive dry/raw/hard-spoken cues + concrete drums/bass help; `no autotune` can make it worse; `sung chorus` in Exclude steers, not filters. Evidence: `limits.md` §1.
### Piano ballad
`piano ballad at 72 BPM, felt piano, soft string swell, intimate close-mic vocal, drums enter only at the final chorus, restrained production, aching` — lyric carries it Exclude: `EDM, rock band, autotune, upbeat`.
### Boom-bap
`boom-bap at 90 BPM, dusty sampled drums, upright bass loop, vinyl crackle, laid-back male rap lead, internal rhymes, dry close mix, 1990s` — multis/internal rhyme beyond line ends. Exclude: `trap, autotune, EDM, clean vocals`.
### Trap
`trap at 140 BPM half-time, rolling 808 bass, rapid hi-hats, dark synth bells, melodic rapped lead, sub-heavy mix` — space in vocal is part of beat Exclude: `boom-bap, live drums, rock, ballad`.
### G-funk
`West Coast G-funk at 92 BPM, whiny synth lead, talkbox hook, deep sub bass, boom-bap drums, vinyl crackle, laid-back menacing delivery` — synth is the hook Exclude: `trap, drill, autotune, EDM`.
### Horrorcore
`Memphis horrorcore at 84 BPM, low whispered solo hook, nursery-rhyme piano, distorted 808s, church bells, chainsaw bass, tape hiss, horror samples, dark comedy` — whisper for menace Exclude: `trap, autotune, pop, cheerful`.
### Drum'n'bass
`drum and bass at 174 BPM, chopped amen breaks, distorted Reese bass, cold synth pads, rapid-fire male lead, shouted hook, stark minimal mix` — half-time vocal against double-time drums is the tension. Exclude: `trap, dubstep, guitars, ballad`.
### House / techno
`deep house at 124 BPM, four-on-the-floor, warm Rhodes chords, filtered pads, dry soulful female vocal, sidechained bass, club mix` — few words, repeated well Exclude: `rock, rap, ballad, lo-fi`.
### Gabber / hardstyle
`gabber at 180 BPM, distorted kick drum, relentless snare, shouted male lead, dry close-mic, industrial noise stabs, atonal and percussive, brutal and short` — everything is percussion, including vocal Exclude: `melodic, ballad, pop, clean vocals`.
### Synthwave
`synthwave at 100 BPM, gated snare drums, analog arpeggios, warm pads, breathy male lead, dry close-mic, 1980s production, neon-night drive` — one arpeggio, one pad, one snare Exclude: `modern pop, trap, acoustic, metal`.
### Lo-fi / bedroom pop
`lo-fi bedroom pop at 78 BPM, dusty drum loop, detuned guitar, soft solo vocal, dry close-mic, tape hiss, intimate tape mix, shy` — imperfection is production Exclude: `hi-fi, EDM, autotune, stadium`.
### Outlaw country
`outlaw country at 112 BPM, acoustic guitar, banjo, slide guitar, honky-tonk piano, upright bass, solo male lead, dry close-mic, warm acoustic mix, tragicomic` — story first Exclude: `pop-country, EDM, autotune, metal`.
### Folk / singer-songwriter
`indie folk at 84 BPM, fingerpicked acoustic guitar, upright bass, brushed drums, close-mic solo vocal, subtle tape noise, plain-spoken` — one voice, one guitar, one room Exclude: `EDM, autotune, arena, rap`.
### Blues / swing
`jump blues at 132 BPM, shuffle drums, walking bass, honking sax, raspy male lead, dry close-mic, small band mix, wry` — groove is the joke Exclude: `rock, EDM, autotune, ballad`.
### Ska / reggae
`ska-punk at 168 BPM, upstroke guitar, punchy brass, walking bass, snotty male lead, dry close-mic, solo hook, horn break, dry punchy mix` — offbeat is the engine Exclude: `metal, EDM, autotune, ballad`.
### Dark cabaret / waltz
`dark cabaret waltz in 3/4 at 132 BPM, accordion, tuba, brushed drums, muted trumpet, snarling male lead, dry close-mic, smoky club mix, gallows humour` — 3/4 lilt against ugly words is the effect Exclude: `metal, rap, EDM, pop`.
### Cinematic / orchestral
`cinematic orchestral rock at 96 BPM, war drums, low strings, string swells, brass, grim male lead, dry close-mic, long build, powerful instrumental finale` — energy is architecture: build 60 s before first full… Exclude: `lo-fi, rap, autotune, pop`.
### Mittelalter-Rock
`German vocals, Mittelalter-Rock at 136 BPM, bagpipes, hurdy-gurdy, distorted guitars, double-kick drums, stern male lead, dry close-mic, punchy studio mix, theatrical` — folk instruments carry melody, guitars weight Exclude: `pop, rap, autotune, ballad, electronic`.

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

Half-time/double-time separate: `140 BPM half-time` feels like 70; `174 BPM with half-time vocal` keeps drums fast.

## 5. Exclude field

Use for the two to four things this genre drifts into: rock/punk `pop, autotune, ballad, clean vocals`; metal `metalcore, clean vocals, synthwave, ballad`; rap `trap, autotune, EDM, melodic chorus`; German vocals `english accent, autotune`; Schlager/cabaret `metal, punk, autotune, EDM`; cinematic `lo-fi, rap, pop, autotune`. Negations in Style are unreliable (585-generation test); put them in Exclude.

## 6. Adapting an existing song to another genre

Keep lyric, change arrangement, re-check staging: use target card; fix old stage directions (clavinet under guitar, beat-drops under rock); keep line lengths; re-run `check_song.py` if DEEP/check asked; decide if the lyric fits another voice first.
