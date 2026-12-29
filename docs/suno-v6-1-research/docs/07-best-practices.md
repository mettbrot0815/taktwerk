# Best Practices & Playbooks

Last researched: 2026-12-28

> These practices combine Suno's official guidance with independent tests and community consensus. Where a rule is a community heuristic rather than official documentation, it is marked **[community]**. No practice guarantees a specific result; model output varies between takes.

## 1. Before you spend credits

### 1.1 Decide the job and the model

| Job | Model | Mode | Default controls |
|---|---|---|---|
| Releasable song from a written brief | `v6.1` | Custom/Advanced | Variety 0; Max Mode off for drafts, on for keeper if >2 min |
| Hunt alternate melodies for fixed lyrics | `v6.1-wild` | Custom/Advanced | Variety low/normal; audition both takes |
| Fringe genre / raw texture (punk, minimal, noise) | `v6.1-wild` | Custom/Advanced | Short concrete cues; expect more variance [S2] |
| Duet with written roles | `v6.1` | Custom/Advanced | Vocal Gender unset; per-section voice labels |
| MIDI melody/score as core | `v6.1` | Simple + MIDI | State follow-exactly vs develop-motif in prompt |
| Free sketch | `v6-mini` | Simple/Custom | Accept lower fidelity; no commercial rights |
| A/B against old v6 sound | `v6` | same prompt | Match loudness and compare endings/stems |

### 1.2 Set up a prompt log from day one
Record: date, model, mode, exact Style, Exclude, Lyrics/cues, attachment IDs, sliders (Weirdness/Style/Influence/Audio Influence), Variety, Max Mode, duration, plan tier, and the verdict for each take. Keep this with the downloaded master. It makes iteration scientific and gives you evidence of human input for commercial/disclosure records [S70][S89].

### 1.3 Budget credits
- Count **Creates**, not songs: standard Create = 10 credits = 2 takes [S4][S7].
- Build a budget before a session:
  - 3 exploration Creates = 30 credits
  - 1-2 Max Mode keeper Creates = 20–40 credits
  - Auto Split stems = 50 credits (or Split from Mix 20 credits)
  - MIDI extraction = 10 credits
- Save Max Mode for the final configuration; images/video references add cost [S7][S86][S105].
- Remember monthly song credits don't roll over; top-up credits do (with active subscription) [S5].

## 2. Prompting playbook

### 2.1 Style box formula

```
[genre + era/subgenre], [BPM/meter], [lead vocal + delivery + language],
[3–5 instruments], [arrangement arc], [mix/production character], [mood]
```

- **Front-load** the genre, vocal and tempo; the first ~10 descriptors do most of the work [S91][S106].
- **Sweet spot ~200–450 chars**; hard cap observed at 1,000. Cut synonyms before cutting concrete instruments [S91][S92].
- **One vocal identity** unless intentionally directing a duet/group.
- **No artist names**: Suno replaces them and deals don't make them prompt targets [S105].
- **Put negatives in Exclude Styles**, not "no X" in Style [S91].

### 2.2 Production cues (brackets)

Use a simple grammar and keep one job per bracket [S99][S103]:

```text
[Section: one or two concrete changes]
```

Examples:
- `[Intro: muted synth pad, no drums]`
- `[Verse 1: close-mic vocal, sparse piano]`
- `[Pre-Chorus: drums enter gradually, vocal more forward]`
- `[Chorus: full band, doubled harmonies, wide stereo]`
- `[Bridge: drums drop out, piano and vocal only]`
- `[Final Chorus: both voices, full arrangement]`
- `[Outro: sustained piano chord, clean fade]`
- `[End]`

**Do:**
- Place cues at the start of the section; lyrics start on the next line [S103].
- Match cues to Style (don't switch genre inside a cue) [S101].
- Test one cue at a time: baseline → add cue → compare same section in v6 and v6.1 [S99].

**Don't:**
- Write paragraphs, contradictory directions, or 5+ demands in one bracket [S103].
- Use parentheses for instructions; parentheses are sung as backing/ad-lib words [S99].
- Expect deterministic timing ("exactly 4 bars")—cues are guidance, not timecode [S101].

### 2.3 Lyrics box

- Use clear section tags; `[End]` after the outro helps prevent rambling [S91].
- Write **singable lines**: even syllable counts within paired lines; short lines; natural breath points.
- Aim for **~220–400 words** for a 3:30–5:00 song (400–600 for dense rap/hip-hop) to avoid rushing/skipping [S106]; hard cap observed ~5,000 chars.
- Spell tricky names/acronyms phonetically when needed; test a short verse before committing [S91].
- Repeat the chorus consistently; avoid 4–5 verses or too many repeated tags [S106].
- Put ad-libs/backing words in parentheses, e.g., `(ooh, yeah)` [S91].

### 2.4 Duets

1. Style: "male and female duet, warm baritone male vocal, airy soprano female vocal" (contrasting textures) [S100].
2. Lyrics: `[Verse 1: Male Vocal]`, `[Pre-Chorus: Female Vocal]`, `[Chorus: Both Vocals]`, `[Bridge: call and response]` [S101][S102].
3. Keep one owner per section; switch at section boundaries first; add line-level switches only after that works [S100].
4. Leave Vocal Gender unset; don't exclude either gender [S101].
5. Test with one generation (10 credits / 2 takes); if roles swap, change only label wording or only Style, not both [S100].

### 2.5 Exclude Styles

- Use comma-separated, concrete terms: `autotune, heavy reverb, crowd noise, spoken intro, fade out` [S50][S91].
- Keep to 3–6 items; more is not better [S91].
- Exclude is **guidance, not a hard mute**. If an element persists, change arrangement prompts, re-roll, or fix with Replace Section/Crop [S105].
- Known leak categories on v6 family: kick/bass, vocal gender, vocal stutters, synth loops, opening swells [S105].

### 2.6 Variety, Max Mode, sliders

| Control | Starting recommendation | Adjust when |
|---|---|---|
| Variety | **0 / Off** for engineered prompts; Normal for casual exploration | Raise 1–2 steps if you want stylistic variation between takes; or switch to v6.1-wild [S7][S117] |
| Max Mode | Off for drafting; **On for keeper** if >2 min, Cover fidelity, style transfer, vocal consistency | 2× credits [S7][S112] |
| Weirdness | 50% default; 30–50% for radio-friendly structure | Raise for experimental harmony; lower if wild drifts too far [S49][S91][S105] |
| Style Influence | 50% default; raise for strict adherence | Lower to loosen stiff arrangements [S49] |
| Audio Influence | With Voice: start ~50% and iterate; community testers find high values (70–85%) for source/voice preservation | Suno support suggests raising Audio Influence if a Voice doesn't sound like you [S30][S105] |
| Vocal Gender | Set for single-lead songs; unset for duets | Bias not guarantee [S54][S101] |
| Duration | Auto unless you need a target; Custom 10 s–6:00 | Output length can vary; Auto can yield longer up to 8 min [S9][S117] |

### 2.7 MIDI conditioning

- **Prompt the relationship**: "Use the notes and chord progression exactly as written" vs "Take the top-line motif and develop it into a new arrangement" [S11].
- **Name instruments** and describe feel/energy; MIDI says *what* notes, prompt says *what plays them* [S10].
- **Limits:** `.mid`/`.midi`, ≤256 KB, ≥6 s, one file; Simple mode; desktop web; Pro/Premier [S10][S117][S115].
- **Fallback route [community]:** Render the MIDI part to audio, upload, and **Cover** it — keeps Advanced mode/sliders but may be flagged too [S105].
- Test the key phrase; don't assume note-for-note accuracy [S105].

### 2.8 Multilingual

- Put language at the front of Style: `sung in Spanish, ...` [S101].
- Keep section/cue headers in English even if lyrics are in another language [S101].
- For mixed-language duets, assign language per section: `[Verse 1: Male vocal, Turkish]`, `[Verse 2: Female vocal, Greek]` [S104].
- Review pronunciation with a native speaker before release; v6.1 improves but doesn't guarantee accuracy [S2].

### 2.9 Simple mode with references

- Describe **what each reference should do**: "the image sets the atmosphere; the audio clip sets the groove" [S86].
- Keep description ≤3,000 chars; mention instrument/vocal/mood explicitly even if references are attached [S115].
- Images behave like mood boards; don't rely on them to specify genre or tempo [S86].

## 3. Generation playbook

### 3.1 Standard loop
1. Write prompt + lyrics; set Variety 0; leave Max Mode off.
2. Generate (10 credits, 2 takes).
3. Audition both; score on: vocal clarity, cue placement, structure, chorus lift, ending stability, unwanted elements.
4. Change **one variable**; regenerate or use targeted edit.
5. When a take is close, rerun the same config with **Max Mode on** (if long/keeper) and compare at matched loudness.
6. Check the final 10–30 seconds for crackle/static/dropout before committing [S105].

### 3.2 If the ending breaks up (static/crackle/mush)
- **Don't redo the whole song**: regenerate or Replace Section only the ending [S105].
- Try Max Mode; if still failing, cut at a clean point before the breakdown and Extend with a short, simple outro [S87][S105].
- In Studio/DAW, replace or repair only the last few seconds; check stems for artifacts.
- If the song is long and dense, reduce arrangement density in the outro (fewer layers, simpler drums) [S105].

### 3.3 If vocals are still muffled/buried
- Simplify the arrangement/leave frequency space; name one lead instrument; reduce doubling [S104][S105].
- Raise vocal-forward cues: `[Verse: close-mic vocal, sparse arrangement]`, `[Chorus: vocal upfront, wide but clean]` [S103].
- Try `v6.1` (vs wild), and consider a different genre approach or Max Mode.
- Mix-stage: small low-mid cut (~400 Hz area) on competing instruments, not just boosting vocal [S105].
- Don't blind-brighten; check sibilance/harshness [S89].

### 3.4 If Covers drift
- Use Max Mode; raise Audio Influence; keep Variety 0 [S7][S105].
- Use targeted **Edit Lyrics** / **Replace Section** when only one line/section is wrong; don't Cover just to fix a word [S52][S60].
- Keep the original export; compare before committing [S88].
- Expect role/singer assignment to drift more on Covers than on fresh duet generations [S88].

### 3.5 If words are mispronounced
- Respell phonetically; split tricky names into syllables; add `[clear diction]` or `[crisp consonants]` cues near the line [S91][S105].
- Shorten lines around the word so the model isn't rushing.
- Try a fresh generation rather than micro-editing; check a native speaker.

## 4. Finishing playbook

### 4.1 From take to release
1. **Choose take** at matched loudness (normalize both takes before judging) [S89].
2. **Archive untouched WAV** (or Studio 32-bit/48 kHz mix) and save prompt/settings log.
3. **Split stems** only if needed: Auto (50 cr) for full set; Split from Mix (20 cr) for a specific instrument; Advanced on Premier.
4. **Solo-check stems**: vocals/drums first; expect to rebuild bass/guitar [S95][S98].
5. **Edit in Studio/DAW**: fix timing, tuning (Vocal Tune), levels, effects, arrangement; export multitrack/stems.
6. **Master**: measure LUFS/LRA/true peak/spectral balance; target genre loudness (~−8 to −14 LUFS) and −1 dBTP ceiling; don't brighten by default [S90][S89].
7. **Download final mix** on the same song credit; verify the file and metadata/watermark intact [S39][S36].

### 4.2 Release-readiness checklist

- [ ] Take passed full-listen QC, especially the last 30 seconds.
- [ ] Lyrics checked for sense, syllable fit, pronunciation, spelling; no unintended artist imitation.
- [ ] All samples/uploads owned or licensed; vocal is yours or Suno default/Voices with consent.
- [ ] Model/plan/download date/prompt log archived.
- [ ] Commercial rights confirmed: paid plan + permitted download for every track; Remix rules checked (others' songs = non-commercial) [S36][S42][S44][S45].
- [ ] Distributor/platform AI policy checked (disclosure requirements, AI-only exclusions).
- [ ] Master meets loudness/true-peak targets; no clipping; sibilance controlled.
- [ ] Files backed up (WAV master, mix, stems, MIDI, project).
- [ ] Watermark/fingerprint left intact (removing prohibited) [S36].

## 5. Workflow recipes by use case

### 5.1 Releasable single (precision path)
1. `v6.1`, Custom, Variety 0.
2. Style ~250 chars; lyrics with section cues only where arrangement changes.
3. Generate 1–2 standard Creates; pick best direction.
4. Rerun same config with Max Mode on; compare.
5. Edit Lyrics/Replace Section for any weak line/section.
6. WAV download; optional Auto Split for vocal/drum stems; rebuild bass/guitar; master externally.

### 5.2 Explore then refine (wild-to-precision path)
1. `v6.1-wild`, Custom, lyrics fixed, Style lean; generate 1–2 Creates to collect melodic ideas.
2. Pick the most compelling melody/take.
3. Recreate the direction on `v6.1` (same lyrics/Style, low Variety) or Cover the wild take on v6.1 if appropriate; check roles/words didn't drift [S105].
4. Finish with Max Mode + targeted edits.

### 5.3 Duet
1. Style names two contrasting voices; do not set Vocal Gender.
2. Lyrics label each section by voice; shared chorus only.
3. `v6.1`, Variety 0; generate one pair; if roles fail, simplify switches.
4. Use Replace Section to fix a single mis-sung verse before regenerating the whole song.
5. Avoid Covers for preserving assignments; prefer fresh generation or targeted edits [S88].

### 5.4 MIDI-led composition
1. Export a clean single-melody MIDI file (≤256 KB, ≥6 s).
2. Create → Simple → attach MIDI; write prompt: instrumentation, mood, "follow these notes exactly" or "develop the motif".
3. Select `v6.1` (or `v6.1-wild` to explore).
4. Check key phrases against the MIDI; if adherence poor, render MIDI to audio and try Cover workflow [S105].
5. For orchestral/score work, consider Studio MIDI + Wavetable/synth for direct control [S19].

### 5.5 Stems/DAW path
1. Generate/choose final take on `v6.1`.
2. Auto Split (50 cr) or Split from Mix (20 cr) for a specific part.
3. Solo-check bleed; download stems (counts under that song's one download).
4. Open in Studio (Premier/Platinum) or export WAV/MIDI to your DAW; Bridge for Ableton Live 12+ on Mac [S69].
5. Re-record bass/guitar; replace or layer; check phase/timing; master.

### 5.6 Long song (>4–5 min)
- Generate a clean first half; use Extend from a musically natural point; stitch with Get Whole Song [S59].
- Use Max Mode on keeper Creates [S7].
- Don't rely on drum variations from a previous section without checking; replace/regenerate only the broken ending [S105].
- Studio timeline can assemble/extend beyond 8 minutes [S9][S19].

### 5.7 Cover or style transformation
- Prompt: keep lyrics/melody vs transform genre; name target style with genre/BPM/instruments/vocal.
- Max Mode on for closeness; Audio Influence high when preserving source timbre/melody [S7][S105].
- Keep Variety 0; only Cover your own or remix-enabled songs; remixes of other creators' songs are non-commercial [S45].
- Listen for melody/lyric drift; use Edit Lyrics/Replace Section for small repairs [S88][S94].

### 5.8 Multilingual song
- Style front-loads language + genre + vocal tone.
- Write lyrics in target language; keep cues in English; avoid overly complex consonant clusters.
- Test a short excerpt first; then generate full; get native-speaker review [S101][S104].

## 6. Troubleshooting quick table

| Problem | First thing to try | If it persists |
|---|---|---|
| Style tags feel ignored | Set Variety to 0 | Shorten/clean Style; remove contradictions |
| Song sounds generic | Add specific instruments/era/production; reduce synonym pile | Try `v6.1-wild` for melody exploration [S95] |
| Chorus doesn't lift | Add `[Pre-Chorus: drums enter gradually]`, `[Chorus: full band, wider harmonies]` | Simplify verse arrangement so chorus has contrast |
| Duet roles confused | Assign whole verses per voice in brackets | Use `v6.1`; reduce line-by-line switches; Replace Section |
| Ending rambles | Add `[Outro: ... clean fade]` + `[End]` | Trim via Song Editor/Crop; Extend a simpler outro |
| Ending crackles/static | Regenerate or Replace Section ending only | Try Max Mode; reduce density; export stem/mix check [S105] |
| Bass/guitar stems unusable | Treat as reference; re-record | Try Advanced Split/Split from Mix; compare at solo level [S95] |
| Cover changes words/melody | Max Mode + high Audio Influence + Variety 0 | Do targeted Edit Lyrics/Replace Section instead of Cover [S88] |
| Upload flagged as copyrighted | Verify ownership; try trimming/retrying | Re-render MIDI to audio with different instrumentation; contact support [S105] |
| Voice doesn't sound like you | Raise Audio Influence; use clean acapella profile | Rebuild profile; confirm region/age eligibility [S30] |
| Credits evaporate | Track Create vs song count; check Max Mode/media inputs | Set Variety 0; draft standard, commit Max Mode; budget stems [S5][S7] |
| Output length wrong | Use Auto or set Duration target; add/trim lyrics | Extend/crop in Editor; length is variable [S9][S105] |

---
Cross-links: [`02-prompting-and-inputs.md`](02-prompting-and-inputs.md) · [`04-stems-studio-export.md`](04-stems-studio-export.md) · [`06-comparisons-and-feedback.md`](06-comparisons-and-feedback.md) · [`09-prompt-examples.md`](09-prompt-examples.md)
