# Prompting & Inputs

Last researched: 2026-12-28

## 1. Creation modes

| Mode | What you provide | What Suno does | Availability / notes |
|---|---|---|---|
| **Simple** | A plain-language description of the song (up to ~3,000 chars) | Writes lyrics and infers arrangement; can accept references (audio, images, video, MIDI) in the same form | All plans; v6-family headline workflow [S55][S7][S115] |
| **Custom / Advanced** | Lyrics, Style, Exclude Styles, title, vocal gender, sliders, duration, Max Mode, Variety | Sings your lyrics (or instrumental); respects your style direction and controls | All plans; advanced features (Exclude, sliders, Max Mode, etc.) are paid-plan features in practice [S51][S50][S7][S5] |
| **Sounds** | Text description of a sound; one-shot or loop; optional BPM/key | Generates two short samples/SFX/loops | Menu `Simple / Advanced / Sounds`; beta; house-keeping feature [S65] |
| **Speech (beta)** | Simple prompt or Advanced script + tone; optional background music, vocal gender, Variety | Spoken audio with or without music | All plans [S66] |
| **Spin** (mobile only) | Genre/instrument/vocal/language/mood/speed "ingredients" | Continuously generates songs shaped by ingredients; separate monthly allowance | iOS/Android app v1.101+ [S24][S25] |

> At launch (Nov 2026) MIDI upload worked only in Simple mode on `v6-wild`; v6.1 adds improved MIDI conditioning and native support on both v6.1 models via APIs [S11][S117][S120]. Advanced-mode MIDI is not documented in the consumer UI as of this writing.

## 2. Fields and observed character limits

Suno has **not officially published character limits**. The values below are measured from the live UI / repeated in API documentation; treat them as observed and portable, not contractual [S91][S92][S105].

| Field | Observed hard cap | Practical sweet spot | Notes |
|---|---|---|---|
| Simple-mode description | 3,000 chars | 1–3 sentences | Used for idea + vibe; can include references [S115][S117] |
| Style of Music | 1,000 chars | 200–450 chars | Front-load genre, BPM, vocal, instruments, mix/arc [S91][S92] |
| Lyrics | 5,000 chars | 1,500–3,000 chars (≈40–60 lines) | Over ~3,000 Suno tends to rush, skip sections or shorten [S91][S92] |
| Exclude Styles | 1,000 chars | 3–6 concrete terms | Comma-separated negative tags; avoid "no X" phrasing [S50][S91] |
| Song title | 80 chars in most APIs; 256 in one MCP schema observation | Under 40 chars | Not a strong musical steering field; conflict noted [S112][S117][S105] |
| MIDI file | ≤256 KB, ≥6 s, 1 file (API constraints) | Short single-melody/motif | `.mid`/`.midi`, standard `MThd` header; Simple mode [S117][S115][S119] |

## 3. Writing the Style prompt

### 3.1 Formula

```
Genre + era/subgenre + BPM/meter + vocal identity & delivery +
3–5 defining instruments + arrangement arc + mix/production character
```

**Example (≈230 chars):**
```text
Modern indie pop, 108 BPM, warm female lead with clear diction, intimate verses opening into layered chorus harmonies; crisp acoustic guitar, pulsing Juno bass, tight drums; clean studio mix, nostalgic and uplifted
```

### 3.2 What goes where

| Put in Style | Put in Lyrics (brackets) | Put in Exclude Styles |
|---|---|---|
| Genre, subgenre, era, BPM/meter, key/mood | Song structure: `[Verse]`, `[Chorus]`, `[Bridge]`, `[Outro]` | Unwanted genres/instruments/vocal traits |
| Vocal gender, tone, register, delivery | Moment-specific changes: `[Chorus: full band, layered harmonies]` | Things that keep leaking in (e.g., `autotune`, `crowd noise`, `heavy reverb`, `fade out`) |
| Core instruments and production texture | Who sings which section in duets | — |
| Overall energy/arc and mix character | Ad-libs/backing vocal words in parentheses `(ooh, yeah)` | — |

### 3.3 Practical rules (official + community consensus)
- **Front-load the essentials.** Early words in the Style box carry the most weight; cut synonyms before cutting detail [S91][S106].
- **Use musician vocabulary.** Suno's Music Glossary explicitly recommends combining tempo terms with genres, dynamics with sections, instrumentation for texture, structural terms for song form [S56].
- **Avoid artist names / imitation requests.** Suno replaces artist names with a visible notice; write descriptive traits instead [S105].
- **Don't cram local instructions into Style.** Genre/tempo/vocal identity belong in Style; "what happens at the bridge" belongs in a bracketed cue [S99][S101].
- **One control at a time.** Change one setting or one cluster between generations; two takes already vary more than many prompt edits [S105].

## 4. Lyrics format and production cues

### 4.1 Structure tags

Suno documents section labels such as Verse, Chorus, Bridge, Intro, Outro in the lyrics editor [S101]. Reliable community-standard tags:

| Type | Examples | Purpose |
|---|---|---|
| Structure | `[Intro]`, `[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, `[Bridge]`, `[Final Chorus]`, `[Outro]`, `[End]` | Song flow; `[End]` helps stop rambling outros [S91] |
| Instrumental | `[Instrumental Break]`, `[Guitar Solo]`, `[Piano Interlude]`, `[Drop]`, `[Bass Drop]` | Vocal rest / featured moment |
| Energy/dynamics | `[Build]`, `[Half-Time Breakdown]`, `[Stripped Back]`, `[Quiet]` | Contrast between sections |
| Vocal delivery | `[Whispered]`, `[Spoken Word]`, `[Belted Chorus]`, `[Layered Harmonies]`, `[Female Vocal]`, `[Male Vocal]` | Performance inside a section |
| Ad-libs | `(yeah)`, `(ooh, ooh)` | Backing/call-and-response words (parentheses are sung) |

### 4.2 Production cues (bracketed instructions)

Suno's v6.1 announcement calls instructions in square brackets **production cues** and says v6.1 follows them "better than any model before" [S2]. Suno has **not published an official cue list or syntax**; the colon/dash patterns below are community conventions [S101][S100][S99].

**Recommended shape:**
```text
[Intro: warm synth pad, muted guitar]
[Verse 1: close-mic vocal, sparse piano]
[Pre-Chorus: drums enter gradually, vocal more forward]
[Chorus: full band, doubled harmonies, wide stereo]
[Bridge: drums drop out, piano and vocal only]
[Final Chorus: both voices, full arrangement]
[Outro: sustained piano chord, clean fade]
[End]
```

Rules that consistently work across guides:
- **One job per bracket.** One or two concrete changes (an instrument entry/exit, vocal handoff, dynamic shift).
- **Make it concrete.** Replace "more emotional" with "vocal more forward, softer drums" [S103].
- **Keep it short.** If Suno sings the cue, shorten it to 2–4 words [S99].
- **Keep cues consistent with Style.** Don't put a different genre in a bracket; that creates conflict [S101].
- **Don't overload.** Too many cues or contradictory directions get ignored [S99][S103].
- **Test one change at a time:** baseline labels → add one cue → compare same section across v6 and v6.1 [S99].

### 4.3 Duets and vocal handoffs

Suno says v6.1 improves duets and helps the two voices enter where intended, specifically tying this to bracketed production cues [S2]. There is **no official duet syntax** [S100]. Community-tested conventions:

1. **Describe two contrasting voices in Style**, not just "duet": e.g., "warm baritone male vocal, airy soprano female vocal" [S100].
2. **Label every section by voice** in Lyrics [S100][S101][S102]:
   ```text
   [Verse 1: Male Vocal] ...
   [Verse 2: Female Vocal] ...
   [Chorus: Both Vocals] ...
   [Bridge: call and response, male then female] ...
   [Final Chorus: Both Vocals, female takes high harmony] ...
   ```
3. **Keep switches minimal** at first: whole verses per voice, shared chorus. Line-by-line switches increase drift [S100].
4. **Leave Vocal Gender unset** for a mixed duet; it is a single-lead preference, not a duet assignment [S101][S54].
5. **Don't exclude either gender** in Exclude Styles if you want both [S101].
6. Independent first-week reports: users got close to line-by-line duet control with some drift; prompt-to-song duets improved more than Covers [S88][S105].

### 4.4 Multilingual lyrics

- Official v6.1 claim: "Words across languages are pronounced more accurately and clearly" [S2][S3].
- Practical guidance comes from independent multilingual prompt guides [S101]; Suno's claim is that v6.1 pronounces words across languages more accurately and clearly [S2].
- **No official list/count of supported sung languages** was found in current Suno docs. App store listings show UI languages (English, French, German, Hindi, Indonesian, Japanese, Korean, Portuguese, Russian, Spanish), which is not the same as sung-language support. Community tests report wide language use with varying pronunciation accuracy.
- Practical tips: put "sung in [language]" near the front of Style; keep section headers/cues in English for reliability; spell tricky names/words phonetically; test a short line before committing to full lyrics [S101][S91].

## 5. Advanced controls

### 5.1 Creative sliders (paid plans)

| Control | Range / default | What it does | When to adjust |
|---|---|---|---|
| **Weirdness** | Safe → Chaos; 50% = normal expected result | Creative deviation/adventurousness | Raise for unexpected chords/arrangements; lower if wild/dense genres drift too far [S49][S105] |
| **Style Influence** | Loose → Strong | How strictly the output adheres to style input | Raise to lock style; lower to loosen stiff arrangements [S49] |
| **Audio Influence** | Appears with audio upload / Persona / Voice | How strongly the reference audio (or voice) conditions the output | Higher to preserve voice/source character; exact sweet spot is goal-dependent [S49][S30][S105] |

### 5.2 Variety slider

- **Official:** "controls how far v6.1 roams from your style prompt: set it to 0 for full control or raise it to explore" [S4]. The v6 FAQ is more explicit: Variety "introduces variety in your outputs by adjusting and updating your style prompts"; reduce to 0 to retain full control of style tags [S7].
- **API mapping (third-party, upstream-aligned):** 0 = off/exact style, 1 = normal (default upstream), 2 = high, 3 = extra, 4 = max [S117][S115][S112].
- **Practical rule:** set **Variety 0** when you engineered your style prompt; raise it (or switch to `v6.1-wild`) when hunting for alternate melodies/arrangements. Do not change Variety and several sliders at once [S105][S101].

### 5.3 Max Mode

- **What:** Optional toggle that spends more compute "to keep vocals and style consistent from start to finish" [S7][S115].
- **Cost:** **2× credits** (≈20 credits per two-song Create) [S112][S117][S105].
- **Official best uses:** songs longer than ~2 minutes, covers that should stay close to the original, style transfer, and keeping vocals/style consistent across the track [S7].
- **When the app uses it:** pragmatic rule is explore on standard mode, commit on Max Mode for keepers [S86][S105].
- **API caveat:** on the `suno-music` generation endpoint some providers require `custom_mode: true` for `max_mode: true`; Covers/Extends have separate operations where Max Mode is supported [S117][S112].

### 5.4 Vocal Gender, Instrumental, Duration, Personalize

| Control | Behavior | Notes |
|---|---|---|
| **Vocal Gender** | Male / Female bias | Simple-mode: say "male vocals"/"female vocals" in description; Advanced: select under Advanced Options + describe voice in Style. Bias, not guaranteed [S54][S115] |
| **Instrumental** | Vocal-free output | In Simple mode, also say "Instrumental, no vocals, no lyrics" in prompt; don't describe singers [S115] |
| **Duration** | Auto or 10 s–6:00 target (Custom); default 20 s upstream if omitted | Auto may produce longer (up to 8 min); actual length varies [S9][S117][S115] |
| **Personalize / My Taste** | Applies listening/creation taste to generation; My Taste can be viewed/edited/disabled in avatar menu | Magic Wand can expand style from My Taste; passive personalization all tiers [S68][S105] |

## 6. Input modalities and inspiration

### 6.1 Audio upload / "soundbite to composition"

- Upload or record audio (voice memo, hummed melody, riff, verse, loop); v6.1 product page: "Hum a melody, record a riff or sing a verse, then create a full composition around it" [S4].
- Official upload limits: current pricing page says Free up to 8 min, paid up to 30 min [S5] (older Help article says 60 s Free / 8 min paid [S64]).
- Third-party API constraints: 6 s–30 min per reference, ≤500 MB, up to 10 audio refs in inspiration mode [S115][S117].
- Related tools: **Cover** (re-perform an upload in a new style), **Extend** (continue), **Add Vocals** (sing over an instrumental), **Add Instrumental** (accompany a cappella), **Sample** (use a slice as a seed), **Inspo** (playlist as style guide) [S57][S59][S67][S63].
- Upload filtering: Suno screens uploads for copyrighted material; users report false positives on own recordings/MIDI; support reportedly has no per-upload manual override [S69][S105].

### 6.2 Images and video

- Suno v6.1 accepts text, photos, video and audio in Create; describe the vibe and the model matches it [S4].
- Third-party API constraints: up to 5 images (JPEG/PNG/WebP/BMP, ≤10 MB each); 1 video (MP4/MOV/WebM, ≤100 MB, ≤241 s) [S115][S117][S119].
- **Credit cost:** adding images/video raises credit cost; exact formula not published [S4][S7].
- Image references act more like a mood board than a spec sheet; pin style with text [S86].

### 6.3 MIDI / score upload

- MIDI carries exact notes/timing (no audio). Suno: "Your MIDI shapes the bones of the song. Your prompt shapes everything else." [S10][S11]
- Tell Suno how to use it in the prompt: follow notes exactly vs. take a motif and develop it [S11].
- Limits: Simple mode, desktop web, Pro/Premier; `.mid`/`.midi`; API constraints ≤256 KB, ≥6 s, one file [S10][S11][S117][S115].
- **v6.1:** improved MIDI conditioning; both v6.1 and v6.1-wild support MIDI natively on `suno-music` inspiration-mode requests [S2][S117][S120].
- Studio MIDI is separate: import/edit/record MIDI, play Wavetable synth, audio↔MIDI; Premier/Platinum [S19][S20].
- Community reports: adherence varies from near-exact to unrecognizable; original MIDI files are often falsely flagged; rendering MIDI to audio and Covering remains an alternative [S105].

### 6.4 Songs, playlists and Inspo

- Use existing Suno songs/playlists as references: **Inspo** (playlist as style reference; 3–5 songs recommended for control) [S63]; **Reuse prompt**; **Mashup** (two songs); **Sample** (slice as starting point); **Cover** [S57][S58].
- Third-party inspiration mode supports up to 10 reference audio IDs (TTAPI), up to 10 audio URLs (reAPI schema lists up to 10; SunoAPI.org total attachments ≤10) [S112][S117][S115].

### 6.5 Identity layers: Personas, Voices, Custom Models

| Feature | What it captures | Inputs / setup | Access | Interaction with v6.1 |
|---|---|---|---|---|
| **Persona (style)** | Vibe/vocal character of a song | Create from a song; name/avatar/description; public or private | Pro/Premier/Platinum; lives under Voices menu [S33][S31] | Officially undocumented for v6.1; third-party APIs accept `persona_id` + `persona_model: style_persona` on V6_1 [S117][S115] |
| **Voices (cloned voice)** | Your own singing voice | 15 s–4 min recording, choose best 2 min; read verification phrase; 18+, supported regions; acapella works best | Pro/Premier included; limited Free [S30][S32] | MCP help mentions "your own Custom Voice"; APIs accept `voice_persona` on V6_1; community reports mixed likeness consistency [S26][S117][S105] |
| **Custom Model** | A version of Suno tuned on your catalog | ≥6 songs you own; bulk upload; 2–5 min training; up to 3 models | Pro/Premier/Platinum [S34][S35] | Runs on latest v6 generation; whether v6.1 applies is not officially stated [S35][S105] |

> **Conflict flagged:** the Voices FAQ still tells users to select v5.5, while the Voices product page and pricing page describe current availability and MCP supports Custom Voice. Treat the FAQ as stale [S31][S32][S5][S26].
>
> **Conflict flagged:** Voices product page says others cannot use your voice in remixes (new vocals use Suno's voices), while the older Voices FAQ says covers can let your voice appear. Prefer the product page FAQ but verify in the live product [S32][S31].

## 7. What's different vs. prompting v6

| Area | v6 behavior | v6.1 behavior (per Suno + tests) | Prompting implication |
|---|---|---|---|
| Prompt length/detail | Good, but could drift over long songs | "Listens better to longer, more detailed prompts, especially if prompting for a specific part of a song" [S2] | You can add specific section instructions, but keep them local and unambiguous |
| Bracketed cues | Inconsistent | Better adherence than prior models; still suggestions, not deterministic [S2][S99] | Use short cues tied to a section; don't overpack |
| Duets | Hit-and-miss | Better voice handoffs [S2] | Explicitly label voice per section; keep switches simple |
| MIDI | Limited at launch: Simple mode + v6-wild [S11] | Improved conditioning; native v6.1 support [S2][S117] | Re-test MIDI-led songs on v6.1; prompt whether to follow exactly or develop the motif |
| Long-song fidelity | Reported muffled late sections | Tuned for consistency; mixed independent results [S2][S95][S105] | Still check endings; use Max Mode/Extend/Replace for long tracks |
| Stems | More bleed | Less bleed claim; vocal/drum improvement in one test [S2][S95] | Re-split v6.1 takes; treat bass/guitar as drafts |
| Same prompt across models | — | Suno staff: "using the same prompts between models isn't always the best point of comparison"; try shorter prompts first, then add [S105] | Re-tune rather than assuming v6 prompts transfer 1:1 |
| Existing v6 prompts | — | Fields and limits unchanged; prompts generally still work [S101] | Start from your v6 prompt, set Variety 0, compare, then add v6.1-specific cues one at a time |

## 8. Common prompting failure modes

| Symptom | Likely cause | First fix |
|---|---|---|
| Style tags ignored or "rewritten" | Variety > Off rewrites style prompts per take [S7][S117] | Set Variety 0 |
| Prompt says one thing, bracket says another | Conflicting directions | Keep Style and cues consistent; remove one |
| Cue is sung aloud | Cue too long/sentence-like | Shorten to 2–4 words; put each cue on its own line [S99] |
| Duet voices swap or one sings all | No contrasting voices in Style; switches too frequent | Name two voices in Style; give whole verses per voice [S100] |
| Lyrics rushed or sections skipped | Lyrics too dense/long; too many repeated sections | Trim toward ~220–400 words for a 3:30–5:00 song; reduce repeated tags [S106][S92] |
| Ending rambles or cuts abruptly | No outro instruction; too many sections | Add `[Outro: ...]` and `[End]`; describe the final texture [S91][S101] |
| Unwanted element still present | Exclude is guidance, not a hard mute | Use specific negative tags; re-roll; Replace Section/Crop [S50][S105] |
| Song is muddy despite v6.1 | Dense arrangement/instrument frequency masking; model variance | Simplify arrangement, leave space, EQ in Studio/DAW; try Max Mode [S95][S105] |
| Voice/Persona sounds off on v6.1 | Model swap changes vocal rendition; old Voice/Persona may drift | Re-test Voice/Persona on v6.1; raise Audio Influence; consider re-recording profile [S105][S30] |

---
Cross-links: [`01-models-and-access.md`](01-models-and-access.md) · [`03-generation-pipeline.md`](03-generation-pipeline.md) · [`07-best-practices.md`](07-best-practices.md) · [`09-prompt-examples.md`](09-prompt-examples.md)
