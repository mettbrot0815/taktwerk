# v6.1 chorus and hall stacking: own run notes

Evidence base for the stacking guard in `skills/taktwerk/scripts/check_song.py`
and `skills/taktwerk/scripts/check_jobs.py`, and for the stacking rules in
`skills/taktwerk/references/suno.md` (§1, §6–§9) and
`skills/taktwerk/references/genres.md` (§1–§3). All runs are original test
songs, rendered in Suno Custom (Advanced) mode in December 2026. No lyrics,
link IDs or private paths are reproduced here.

Labels: **observed** = our own renders plus `audio-listen` and a listening
pass; **reported** = platform behaviour as listed in `references/sources.md`.
No Suno renders or credits were spent for this note.

> **Historical test filler:** `tuned to A=432 Hz concert pitch` appears in the
> example STYLE strings below because it was used as filler in these December
> 2026 experiments. It is not a house rule and not a tuning control; include a
> tuning claim only when the user explicitly asks for it.

Independent corroboration (reported, 2026-12-16): an external v6.1-vs-v6
review also saw v6.1 double single-singer lines and add an unprompted crowd
sound with no crowd in the prompt; Suno's v6.1 FAQ says v6 remains available
in the model picker (`references/sources.md`).

## 1. Runs at a glance

| Run | Song | Model | Styles × takes | Clean takes (no choir/crowd/hall stack on the hook) | Main cue pattern |
|---|---|---|---|---|---|
| R1 | Falsch, aber richtig (satirical Deutschrap) | v6.1 | 5 × 2 = 10 | 0/10 confirmed (set was audibly stadium-choir/hall) | `ad-libs` in STYLE, `ad-libs` in every chorus header, 14 parenthetical ad-libs per style, `lo-fi`/`tape hiss`/`whispered ad-libs` |
| R2 | Falsch, aber richtig (hardened "studio" packages) | v6.1 | 5 × 2 = 10 | **4/10** fully clean, 6/10 still showed crowd/choir traces | ad-libs removed from STYLE and headers, parentheses removed, `solo rap vocal` cues, single dry lead, Exclude widened |
| R3 | Falsch, aber richtig (same packages as R2) | v6 (6.0) | 5 × 2 = 10 | **10/10** clean | control run for the packages, not for v6.1; v6 is no longer used |
| R4 | Endlosschleife (ambient/boom-bap/trap/industrial/neo-soul) | v6.1 | 5 × 2 = 10 | **0/10** clean; every style carried a stack or hall cue | `doubled` in the chorus header, `monotone sung hook doubled`, `soft harmony stack`, `wide (dark) reverb` on a sung hook, `low sung hook almost whispered` |

Slider record: the R1/R2 slider values were not separately logged (a quick
check of the package docs, own logs and session tool calls found no record)
and are not reconstructed from memory. R2 and R3 used identical package
files; the R3 sliders are recorded only as the v6 control: `variety 0`,
`style_influence 0.8`, `weirdness 0.2` (80/20 on the 0–100 slider scale),
Vocal Gender male, Max Mode off. R4 sliders are complete per style in
section 3.2 (Custom/Advanced, Vocal Gender male, Max Mode off, variety 0).

**Which change moved how many takes (R1 → R2, v6.1):** removing the 14
parenthetical ad-libs, dropping `ad-libs` from STYLE and the chorus headers,
and widening EXCLUDE (`backing vocals, gang vocals, crowd noise, reverb, sung
chorus, autotune`) moved v6.1 from 0/10 confirmed clean to 4/10 fully clean.
The same hardening on v6 moved 10/10 in the earlier run. Read R2's 4/10 against
R3's 10/10 as a **lead, not a result**: the earlier v6 takes were not
human-checked for crowd, R1/R2 sliders were not logged and several prompt
pieces changed together. The 2026-12-18 human pass (§5) heard stadium/crowd
yelling in 12/12 takes that `audio-listen` passed as crowd-free, so the
automated clean counts overstate how clean a hook is to a human ear. The
package rules still avoid the stacking vocabulary outright instead of relying
on Exclude alone, because the direction was consistent across runs.

## 2. Song A: exact STYLE, EXCLUDE and hook cues

### 2.1 R1 packages (v6.1, before hardening)

Parenthetical ad-libs: 14 per file, from eight forms: `(Nehmen!)`, `(Hah!)`,
`(Nochmal!)`, `(Mann!)`, `(Pappkarton!)`, `(Nicht allein!)`, `(Sitzt!)`,
`(Nö!)`.

| Style | STYLE (exact) | EXCLUDE (exact) | Hook cues (exact) |
|---|---|---|---|
| Boom-Bap | `German vocals, Deutschrap, battle rap, boom-bap at 92 BPM, dusty sampled drums, eerie minor-key soul piano loop, upright bass, gritty male rap lead with clear German diction, punchy ad-libs, rapped hook, sardonic dark party mood, dry punchy 1990s mix, tuned to A=432 Hz concert pitch` | `sung chorus, autotune, trap, EDM` | `[Chorus: rapped, full beat, ad-libs]` (×2) and `[Final Chorus: rapped, full beat, ad-libs]`; `[Bridge: beat drops, close-mic vocal]` |
| G-Funk | `German vocals, Deutschrap, West Coast G-funk at 94 BPM, whiny portamento synth lead, deep sub bass, swung boom-bap drums, funky rhythm guitar, laid-back male rap lead, clear German diction, rapped hook, ad-libs, sunny ironic party mood, glossy wide 1990s mix, tuned to A=432 Hz concert pitch` | `sung chorus, talkbox vocals, autotune, trap` | `[Chorus: rapped, full beat, synth lead, ad-libs]` (×2), `[Final Chorus: rapped, full beat, synth lead, ad-libs]`; `[Bridge: beat drops, close-mic vocal]` |
| Dark Trap | `German vocals, Deutschrap, dark trap at 140 BPM half-time, rolling distorted 808 bass, rapid hi-hats, eerie cowbell melody, sparse dark synth pads, gritty male rap lead, clear German diction, rapped hook, ad-libs, menacing party mood, wide sub-heavy mix, tuned to A=432 Hz concert pitch` | `sung chorus, autotune, boom-bap, EDM` | `[Chorus: rapped, full beat, 808s in, ad-libs]` (×2), `[Final Chorus: rapped, full beat, 808s in, ad-libs]`; `[Bridge: beat drops, close-mic vocal]` |
| Horrorcore | `German vocals, Deutschrap, Memphis horrorcore at 84 BPM, creepy nursery-rhyme piano loop, distorted 808 bass, tape hiss, slow sparse drums, low gravelly male rap lead, clear German diction, rapped hook, whispered ad-libs, dark gallows humour, lo-fi mix, tuned to A=432 Hz concert pitch` | `sung chorus, pop, autotune, trap` | `[Chorus: rapped, full beat, eerie piano, ad-libs]` (×2), `[Final Chorus: rapped, full beat, eerie piano, ad-libs]`; `[Bridge: beat drops, close-mic vocal]` |
| Big Beat | `German vocals, Deutschrap, funky big-beat breakbeat at 104 BPM, chopped drum breaks, fat acid bassline, scratched turntables, bright horn stabs, energetic male rap lead, clear German diction, rapped hook, shouty ad-libs, euphoric trash-party mood, loud 1990s mix, tuned to A=432 Hz concert pitch` | `sung chorus, trap, EDM, autotune` | `[Chorus: rapped, full beat, drums in, ad-libs]` (×2), `[Final Chorus: rapped, full beat, drums in, ad-libs]`; `[Bridge: beat drops, close-mic vocal]` |

### 2.2 R2 packages (v6.1 studio hardening, identical to R3)

EXCLUDE is the same for all five styles: `backing vocals, gang vocals, crowd
noise, reverb, sung chorus, autotune`.

| Style | STYLE (exact) | STYLE changes against R1 | Hook cue (exact) |
|---|---|---|---|
| Boom-Bap | `German vocals, Deutschrap, battle rap, boom-bap at 92 BPM, dusty sampled drums, eerie minor-key soul piano loop, upright bass, single gritty male rap lead, dry close-mic, clear German diction, rapped hook, crystal-clear high-end studio mix, punchy, tuned to A=432 Hz concert pitch` | `single`, `dry close-mic`, `crystal-clear high-end studio mix`; `punchy ad-libs`, `sardonic dark party mood`, `dry punchy 1990s mix` removed | `[Chorus: solo rap vocal, full beat]`, `[Final Chorus: solo rap vocal, full beat]` |
| G-Funk | `German vocals, Deutschrap, West Coast G-funk at 94 BPM, whiny portamento synth lead, deep sub bass, swung boom-bap drums, funky rhythm guitar, single laid-back male rap lead, dry close-mic, clear German diction, rapped hook, crystal-clear high-end studio mix, tuned to A=432 Hz concert pitch` | `single`, `dry close-mic`, `crystal-clear high-end studio mix`; `ad-libs`, `sunny ironic party mood`, `glossy wide 1990s mix` removed; `talkbox vocals` left EXCLUDE | `[Chorus: solo rap vocal, full beat, synth lead]`, `[Final Chorus: solo rap vocal, full beat, synth lead]` |
| Dark Trap | `German vocals, Deutschrap, dark trap at 140 BPM half-time, rolling distorted 808 bass, rapid hi-hats, eerie cowbell melody, sparse dark synth pads, single gritty male rap lead, dry close-mic, clear German diction, rapped hook, crystal-clear high-end studio mix, tuned to A=432 Hz concert pitch` | `single`, `dry close-mic`, `crystal-clear high-end studio mix`; `ad-libs`, `menacing party mood`, `wide sub-heavy mix` removed | `[Chorus: solo rap vocal, full beat, 808s in]`, `[Final Chorus: solo rap vocal, full beat, 808s in]` |
| Horrorcore | `German vocals, Deutschrap, Memphis horrorcore at 84 BPM, creepy nursery-rhyme piano loop, distorted 808 bass, slow sparse drums, single low gravelly male rap lead, dry close-mic, clear German diction, rapped hook, crystal-clear high-end studio mix, dark humour, tuned to A=432 Hz concert pitch` | `single`, `dry close-mic`, `crystal-clear high-end studio mix`; `whispered ad-libs`, `tape hiss`, `lo-fi mix`, `dark gallows humour` removed or replaced | `[Chorus: solo rap vocal, full beat, eerie piano]`, `[Final Chorus: solo rap vocal, full beat, eerie piano]` |
| Big Beat | `German vocals, Deutschrap, funky big-beat breakbeat at 104 BPM, chopped drum breaks, fat acid bassline, scratched turntables, bright horn stabs, single energetic male rap lead, dry close-mic, clear German diction, rapped hook, crystal-clear high-end studio mix, tuned to A=432 Hz concert pitch` | `single`, `dry close-mic`, `crystal-clear high-end studio mix`; `shouty ad-libs`, `euphoric trash-party mood`, `loud 1990s mix` removed | `[Chorus: solo rap vocal, full beat, drums in]`, `[Final Chorus: solo rap vocal, full beat, drums in]` |

Shared R2 cues: `[Intro: spoken, no drums]`, `[Verse 1: solo dry close-mic,
…]`, `[Verse 2: solo dry close-mic, …]`, `[Bridge: beat drops, solo close-mic
vocal]`, `[Outro: spoken, no drums]`, `[End]`. Verses of the other four styles
use `solo close-mic` instead of `solo dry close-mic`.

R2 cleanest v6.1 takes named in the package notes (4/10 fully clean, 6 listed
as cleanest candidates): G-Funk, Dark Trap, Horrorcore (two takes), Big Beat,
Boom-Bap.

## 3. Song B: Endlosschleife (v6.1, R4)

Five styles, two takes each = 10 clips, all v6.1, 50 credits, Vocal Gender
male, Max Mode off. `audio-listen` plus listening flagged a choir/hall stack
on all ten clips.

### 3.1 Exact STYLE, EXCLUDE and hook cues

| Style | STYLE (exact) | EXCLUDE (exact) | Hook cues (exact) |
|---|---|---|---|
| Boom-Bap | `German vocals, 88 BPM dusty boom-bap rap, tuned to A=432 Hz concert pitch. Chopped minor piano loop, upright bass, MPC kick and snare with vinyl crackle, brushed ride, dry close-mic male rap with audible breath, sung chest-voice chorus doubled, tape saturation, dark headphone mix, restrained and claustrophobic.` | `autotune, trap hi-hats, edm drop, radio pop chorus, gang shouts, guitar solo, schlager` | `[Chorus: sung, doubled]` (×2), `[Chorus: sung, doubled, full]` (final); `[Outro: piano and vinyl hiss only]` |
| Trap | `German vocals, 140 BPM half-time trap, tuned to A=432 Hz concert pitch. Deep 808 sub with long glide, clipped snare on the three, sparse rolling hi-hats, dark detuned bell melody, reversed vocal texture, low almost-whispered male rap, sung hook in a narrow chest range, wide reverb, narcotic and slow.` | `boom-bap, autotune, gang shouts, edm drop, rock guitar, schlager, bright pop chorus` | `[Chorus: sung, narrow range, doubled]` (×2), `[Chorus: sung, narrow range, doubled]` (final) |
| Industrie | `German vocals, 100 BPM industrial rap, tuned to A=432 Hz concert pitch. Distorted sub bass, metal percussion hits, machine-loop kick, sheet-metal snare, low synth drone, cold close-mic male rap with clipped consonants, monotone sung hook doubled, mechanical repetition, dry concrete-room mix.` | `autotune, boom-bap, trap hats, edm drop, orchestral, gospel choir, warm analog soul, schlager` | `[Chorus: monotone sung, doubled]` (×2), `[Chorus: monotone sung, doubled]` (final) |
| Neo-Soul | `German vocals, 78 BPM melancholic neo-soul with rap verses, tuned to A=432 Hz concert pitch. Warm Rhodes chords, rounded electric bass, brushed drums and rim clicks, muted trumpet, close-mic male lead half-sung and half-spoken, soft harmony stack on the chorus, warm tape, night-room intimacy.` | `autotune, trap hats, edm drop, distorted guitars, gang shouts, big pop chorus, schlager` | `[Chorus: sung, soft harmony stack]` (×2) and final |
| Ambient | `German vocals, 68 BPM ambient trip-hop, tuned to A=432 Hz concert pitch. Felt piano, long sub bass tones, muted brushed drums entering late, tape hiss, rain on glass, close-mic spoken male voice with audible breath, low sung hook almost whispered, wide dark reverb, empty and cold.` | `boom-bap, trap hats, edm drop, autotune, gang shouts, orchestral swell, schlager` | `[Chorus: low voice, almost whispered]` (×2); `[Bridge: piano only, half-whispered]` |

### 3.2 R4 sliders

| Style | Variety | Weirdness | Style Influence | Vocal Gender | Max Mode |
|---|---|---|---|---|---|
| Boom-Bap | 0 | 40 | 70 | Male | no |
| Trap | 0 | 50 | 65 | Male | no |
| Industrie | 0 | 45 | 75 | Male | no |
| Neo-Soul | 0 | 35 | 70 | Male | no |
| Ambient | 0 | 40 | 60 | Male | no |

## 4. Derived rules (now in the references and the guard)

1. Do not put `ad-libs` in STYLE. Opt in per section with `[Ad-lib]` or sparse
   parentheses, or leave the track dry.
2. Do not combine `doubled`, `double-tracked`, `harmony stack`, `layered
   harmonies`, `choir`, `gang vocals` or `call-and-response` with `wide`,
   `hall`, `cathedral` or `cavernous` reverb on a hook unless the wall of
   voices is deliberate.
3. Keep the hook one dry close-mic lead (`one dry lead`, `solo rap vocal`,
   `dry close-mic`); a deliberate stack gets one clear cue and stays out of
   Exclude.
4. No default Exclude list for a dry solo hook. The stacked-vocal Exclude list
   used in R2 and the 178-char clean-lead list used in §5 were test settings;
   the controlled test still gave 0/6 clean by `audio-listen` and human-heard
   crowd in the first 12 takes, so a long exclude list is not a skill default
   (removed 2026-12-21). Keep `sung chorus` in Exclude when the hook is rapped.
5. Genre cards whose wall is the point (arena rock, doom, Schlager, Karneval,
   cinematic, medieval rock) label the stack as deliberate and show the dry
   alternative.
6. Picker reality (rechecked 2026-12-22): Suno's FAQ says v6 remains in the
   model picker and the pricing page lists v6/v6.1 for Pro, Premier and
   Platinum; one live picker on 2026-12-18 showed no v6 but the account tier
   was not recorded. Check your own picker. If it lists v6 and the hook must
   stay a single dry lead, v6 was the better control in these runs (R3 10/10
   automated clean, see the caveat above). If v6 is gone, use the clean-lead
   checklist in `references/suno.md` §1: positive solo dry target, chorus lift
   in instruments, no risk words, solo cues on hook sections, and
   retries/repair. On v6.1, stripping every trigger and widening Exclude still
   left only 4/10 fully clean by `audio-listen` (R2), with the same caveat.

Guard behaviour (`scripts/check_song.py`, reused by `scripts/check_jobs.py`):
warning only, never an error, for `ad-libs` in STYLE, a stack term plus
reverb/hall language in STYLE, explicit or contextual clean-lead risk words in
STYLE (`big room`, `wide chorus`, `choir`; bare `big heart`/`living room` do
not trigger), and a chorus/hook/final-chorus header that names a stack, hall
reverb or `ad-libs` (also in `--lyrics-only` mode).

## 5. Follow-up controlled clean-lead test and stripped diagnostic (2026-12-18, observed)

A separate controlled v6.1 test (private mailbox report #10, 70 credits, 14
takes) checked whether the clean-lead protocol prevents human-heard
stadium/crowd vocals. Settings: Custom via MCP, model `v6.1`, male, Max Mode
off, Variety 0, Weirdness 0.2, Style Influence 0.8; judged by two
`audio-listen` question sets plus one human listening pass.

| Batch set | Package | Takes | Credits | Result |
|---|---|---:|---:|---|
| Required Arms A/B/C | A = old R4 baseline (`sung chest-voice chorus doubled`, `doubled` cues); B = clean-lead rewrite (solo lead, 178-char Exclude); C = R2 hardened Falsch Boom-Bap | 6 | 30 | 0/6 CLEAN by `audio-listen` (2 TRACE hall, 4 STACKED) |
| Optional | D = clean-lead rewrite of Falsch Boom-Bap; B on v6 (control); B batch 2 on v6.1 | 6 | 30 | 0/6 CLEAN; D 0/2, v6 control 0/2, B batch 2 0/2 |
| Diagnostic | D with `battle rap`, `chorus lift from drums and bass` and `tuned to A=432 Hz concert pitch` removed from STYLE; `full beat` removed from chorus cues; same Exclude and sliders | 2 | 10 | 1/2 CLEAN (`audio-listen`); Take 2 solo dry lead, Take 1 hall/backing |

**Human-heard crowd.** A human listening pass on the first 12 takes reported
stadium/crowd-like yelling in all 12, while `audio-listen` flagged
`crowd_or_stadium` false on every one. The human ear is authoritative: the
model listener missed the crowd in that set. On the two diagnostic takes the
human check confirmed no stadium/crowd yelling with the stripped STYLE, so
`audio-listen` and the human agreed there.

**Test setting, not a default.** The expanded 178-char clean-lead Exclude list
used in Arm B was part of the test setup. It did not stop the crowd (0/6 clean;
human-heard crowd in the first 12 takes), so it was removed from the skill's
default guidance on 2026-12-21.

**What the diagnostic suggests.** Prompt choices correlate with the
human-heard crowd on v6.1: the old R4 baseline explicitly asked for doubled
voices, and the clean-lead Arms B/C/D/Exclude (which contain no crowd words
and include `crowd vocals`/`stadium` in Exclude) still produced crowd for the
human ear. Removing `battle rap`, `chorus lift from drums and bass`,
`concert pitch` and `full beat` coincided with crowd disappearing in the two
diagnostic clips. This is a signal, not a single-term cause: several prompt
pieces changed together and only one batch (2 takes) was run. In particular
432 Hz/concert pitch is a style cue, not a verified tuning control (see
`references/known-issues.md`; `check_song.py` warns on it); its removal does
not establish that it triggered crowd. The earlier 12 takes also showed the old R3 10/10
clean v6 result did not reproduce on the Arm B package in this run (v6
control 0/2, one hall TRACE and one backing), though package and slider
settings differ. No claim beyond this run; keep changes one variable at a
time and listen with a human ear when crowd matters.
