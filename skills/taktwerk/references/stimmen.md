# Stimmen: natural German rap voices

Load when the user asks for a rap voice, says the voices sound like the
cliché gangster/trap baritone, or wants a voice "in the direction of" a
German rapper. These are **directions**, not artist imitations: a named
reference is public shorthand for a cluster of vocal traits (register,
timbre, delivery) that helps the writer choose text cues. It is never prompt
text, never an endorsement, and never a claim to sound like or copy the artist.

## 1. Why the default voice drifts

Leaving STYLE free does not mean no voice. `German rap` alone reaches for the
genre prior: deep booming bass/baritone, gravelly growl, heavy vibrato,
autotune/melodic rap, posturing. *(Practice; writer's impression from other
runs, 2026-12-25 - not a measured default. The six-direction test in §6
started from an empty STYLE and its base was mid-register, dry and
conversational; do not read the list above as that test's result.)*
Steer with positive mid-register/tenor words and put the clichés in EXCLUDE if
you hear the drift. Never name an artist in STYLE, lyrics or the song title
(Suno moderation may block or replace artist names; see `style-reference.md`).
Text cues steer register,
delivery and rough timbre inside one voice family; they do not create an
individual vocal colour - for that see §6 (voice references).

## 2. The axes

| Axis | Want (positive words) | Avoid (put in EXCLUDE) |
|---|---|---|
| Register | `mid-register`, `light tenor`, `bright tenor` | `deep bass`, `baritone`, `booming` |
| Timbre | `dry`, `slightly nasal`, `clear`, `slight rasp` | `gravelly`, `growling`, `heavy vibrato` |
| Articulation | `crisp consonants`, `clear Standard German`, `conversational` | `slurred`, `mumbled`, `thick accent` |
| Flow | `laid-back behind the beat`, `punchy forward`, `deadpan`, `bouncy` | `hype`, `shouted`, `melodic` |

## 3. Directions (paste-ready English cues)

Put the voice core into the section header cue or the genre line; STYLE
follows the normal rules (`suno.md` §4/§9) and can carry a short voice phrase.
Do not leave STYLE empty in a normal package; for the opt-in lean-STYLE
experiment see `suno.md` §4.

All six directions are **writer-side mnemonics and judgement, not verified
artist profiles**; only the general finding in §6 was tested. If the user
names an artist or asks to sound like one, route through `style-reference.md`
first; never paste the name into a prompt.

1. **Bright nasal tenor, battle** *(direction: Savas)* - bright, nasal, biting,
   forward.
   `dry close-mic, bright nasal tenor, crisp biting consonants, punchy forward battle-rap delivery`
   `[Verse: dry close-mic, bright nasal tenor, punchy, high energy]`
2. **Rough smoky mid-register, sneering** *(direction: Sido)* - rough, scratchy,
   bouncy, street.
   `dry close-mic, rough smoky mid-register voice, sneering tone, bouncy street delivery, clear German`
   `[Verse: dry close-mic, rough smoky mid-register, sneering, bouncy]`
3. **Raw 90s underground, barked** *(direction: Die Firma)* - unpolished,
   hungry, barked punchlines.
   `raw 1990s German underground boom-bap MC, dry close-mic, unpolished mid-register voice, barked punchlines, direct delivery`
   `[Verse: dry close-mic, raw mid-register, barked punchlines, forward]`
4. **Calm dry nasal, deadpan** *(direction: Lakmann)* - laid-back behind the
   beat, storytelling, soft Ruhr colouring.
   `dry close-mic, calm dry slightly nasal mid-register voice, deadpan, laid-back behind the beat, soft Ruhr German`
   `[Verse: dry close-mic, calm nasal mid-register, deadpan, laid-back behind the beat]`
5. **Dry scratchy mid-register, offbeat** *(direction: Herr Kuchen)* -
   conversational, ironic, punchy (least tested of the six; adjust on the
   user's ear).
   `dry close-mic, dry slightly scratchy mid-register voice, casual ironic delivery, conversational punchy flow`
   `[Verse: dry close-mic, dry scratchy mid-register, conversational, punchy]`
6. **Bright clear light tenor, friendly** *(direction: Umse)* - precise,
   conversational, relaxed mid-tempo.
   `dry close-mic, bright clear light tenor, slightly nasal, friendly conversational tone, precise Standard German, relaxed mid-tempo flow`
   `[Verse: dry close-mic, bright clear light tenor, conversational, relaxed]`

**Generic "normal German" lead:** `one dry close-mic male lead, natural
mid-register speaking voice, clear Standard German, conversational rap
delivery`.

## 4. Cliché EXCLUDE (wide, concrete)

`autotune, melodic rap, sung chorus, deep bass voice, gravelly growl, heavy vibrato, trap, drill, ad-libs, choir, crowd vocals, reverb`

Use as the wide EXCLUDE for a voice test; drop terms the brief actually wants
(a trap beat, a sung hook). This is a test list, not the default EXCLUDE for a
normal package (normal packages keep the short list, `suno.md` §8). Exclude is
a steer, not a guarantee.

## 5. Placement rules

- STYLE: keep it non-empty under the normal rules (`suno.md` §4/§9); use at
  most a short voice phrase there (`nasal tenor, dry close-mic`) and put the
  detailed voice core in a section header cue, not a standalone bracket line.
  Do not leave STYLE empty in a normal package; the opt-in lean-STYLE
  experiment is described in `suno.md` §4.
- Repeat identical voice cues on repeated sections; never two contradictory
  voice words in one header.
- Solo lead guard: no `doubled`, `layered`, `harmony`, `choir`, `wide`,
  `ad-libs` in STYLE or header (`suno.md` §4).
- A crew: give each section its own voice words, keep them identical on
  repeats.
- **Header caveat:** `known-issues.md` records an unexpected duet when a
  persona/direction section header was used on v6.1; if a render adds unasked
  voices, test plain section headers before attributing it to the voice cue.
  Header voice cues are practice, not a guarantee.

## 6. Field check and limits (own-run test, 2026-12-25)

Test: all six directions (in the order above) as section-header cues on v6.1,
the same neutral test lyric, empty STYLE, genre bracket, wide Exclude, variety
0, weirdness 0.66, vocal_gender male; 12 takes. Listener's verdict: direction
1 ok, direction 2 sounded like the "standard voice" heard often, direction 3
slightly off the default and good, directions 4-6 ok too - **but every take
shared the same base voice family**: register and delivery shifted a little
(more nasal, more rumbling), never an extraordinary vocal colour. Suno's
automated listener had flagged direction 4 and several other takes as clean
solo voices; the human ear still heard "same voice".

**What text cues can and cannot do:** text words steer register, timbre
adjectives, articulation and flow inside one model prior; they do not invent
a new vocal identity. Expect the family resemblance, especially when all
directions use `dry close-mic`, a male German rap lead and the same beat.

**For a voice with its own colour, try a voice reference from the user's own
library.** In our one run, with a Voice selected, an individual colour came
in regardless of nasal, rumbling or other adjectives; this is a single
unblinded report, not a measured requirement. The exact tool/field names and
the accepted source options (own recording, library song, generated clip,
verification step) are client- and schema-dependent and were not recorded in
this repo's own run; check the current client/MCP help and the user's library
before naming or promising one. Keep the text cues for delivery/register and
the normal STYLE/cue rules; do not expect adjective stacking to replace the
voice reference. Never put an artist name in the prompt.

**A lucky outlier is not a repeatable method:** one take of an earlier own-run
series rendered an unusual, individual voice (probably a lucky model outlier
among ~40 takes). In our run, saving that clip as a Voice and reusing the
reference was the more repeatable path; repeating the text prompt was not.
Whether a client accepts a generated clip as a voice source is schema- and
verification-dependent; check before promising it.

Status: practice, one account, 2026-12-25; not a controlled test. Test a new
direction with a short `v6-mini` run first (Free-plan model, still uses
credits: 2 takes = 10; Free may also reject `negative_style`, sliders and
forced vocal gender); the field check used v6.1.
