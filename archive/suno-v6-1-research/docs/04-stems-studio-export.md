# Stems, Studio, Export & Mastering

Last researched: 2026-12-28

## 1. Stem separation

### 1.1 What v6.1 changes

Suno's v6.1 launch introduces an **updated stem separation model** that "delivers higher-quality audio with less bleed between stems" [S1][S2]. Suno did not publish a separation score, before/after audio, or a number [S98]. It is also **not stated** whether re-splitting an older v6 song benefits from the updated model; test one old and one new song on the same split mode if this matters [S98].

### 1.2 Modes, stem counts and cost

| Mode | What you get | Plan | Cost (Suno credits) | Notes |
|---|---|---|---|---|
| **Auto Split** | Up to **12 stems**: lead vocals, backing vocals, drums, bass, percussion, guitar, keyboards, strings, synth, brass, woodwinds, other | Pro / Premier / Platinum | **50 credits** per extraction | Original separation model; fastest way to get a full stem set [S21][S23] |
| **Split from Mix** | Two stems: one chosen instrument or vocal + the complement (everything without it) | Pro / Premier / Platinum | **10 credits per stem** (20 credits total for both stems) | Replaces old "Vocal + Instrumental" with arbitrary instrument choice [S21][S23] |
| **Advanced Split** | Custom set of stems chosen from **nearly 100 instruments** (e.g., bass, electric guitar, lead vocals, didgeridoo) | Premier / Platinum only | **10 credits per stem** (20 credits for an extracted stem + complement) | User chooses separation targets [S21][S22][S23] |

**Caveats:**
- Splitting an instrument that is **not present** in the song still consumes credits and may return an unusable stem [S21][S23].
- Splitting into a complement delivers two stems; docs state both cost 20 credits total [S21][S22][S23].
- Suno began rolling out this three-mode system in June 2026; it predates v6.1, which updates the separation quality [S14][S21].

### 1.3 How to access

| Surface | Path | Notes |
|---|---|---|
| Web Library/Workspace | Song `...` → **Get Stems** → choose split type → Extract | Stems are added as new clips; download from Library or Create [S22] |
| Suno Studio | Right-click audio clip → **Split Stems** → choose mode → Extract | Parts appear on timing-aligned tracks; mute original to replace [S19][S22] |
| Mobile app | Open song → Edit menu → Get Stems | Stems land in Library as individual tracks; mixing requires Studio on web [S23] |

### 1.4 Export and quality workflow

- Stems are exported as WAV (Studio exports 32-bit/48 kHz WAV; individual stem WAV downloads available) [S18][S20].
- **Main master vs stems:** stems are reconstructions from the finished mix, not the original multitrack. They can differ slightly from the master; avoid layering a stem on top of the full mix unless intentionally blending [S98].
- **Credit/download accounting:** stems are part of the song's single download; downloading stems does not consume separate download credits [S38][S39][S40].
- **Stems + MIDI:** In Studio you can extract MIDI from a stem via **Get MIDI** (10 credits) [S20].

### 1.5 Independent quality evidence

| Test / source | Findings | Scope / limits |
|---|---|---|
| **AI Musicpreneur** (same song, v6 vs v6.1, Auto Split, listening + audio examples) | Lead vocal stem crisper; drum stem had no audible bleed; bass stem still wobbly; guitar stem still weak on its own. "Clean separation did not make the bass or guitar sound good on their own." | One song, one take per model, 18-second excerpts; not a benchmark [S95] |
| **Meloty first-week roundup** (cites Wieduwilt and Rei/WASHABI) | Vocals and drums more usable; bass/guitar still need work; a dense high-gain rock test found no clear bleed reduction | Listening notes, not controlled measurement [S88] |
| **Suno.ing** (cites AI Musicpreneur + a third-party video test) | Vocal/drum stems improved most; bass/guitar still weak; some testers still hear late-song muddiness | Secondary synthesis [S87] |
| **Suno official** | "Cleaner stems with less bleed"; no metrics or audio examples | Vendor claim [S1][S2] |

**Bottom line:** v6.1 stems are more usable for vocals and drums; treat bass and guitar stems as **sketches to re-record or replace**, and solo-check every stem for artifacts before building a mix around it [S95][S88].

### 1.6 Stem quality checklist

1. Export the full master and the stems; keep the original untouched.
2. Solo each stem and listen for bleed (e.g., cymbal wash in vocal; vocal sibilance in drums).
3. Check for artifacts (warbling bass, smeared guitar, metallic transients).
4. Compare stem sum against the master; remember stems can differ slightly from the master [S98].
5. Decide: use stems as a replacement set, or as reference for re-recording — don't stack both casually [S98].

## 2. Suno Studio (2.1 as of 2026-12-21)

### 2.1 What it is and who gets it

- Browser-based **generative DAW**; multitrack timeline plus generative AI, MIDI, synths, effects, automation and chat [S18][S19].
- **Access:** Premier and Platinum subscribers [S17][S18]. Free and Pro are excluded [S5].
- **Platform:** desktop/laptop/tablet with minimum 768 px screen width; **mobile devices are not supported**; Google Chrome recommended; Web MIDI not available in Safari [S19].
- **Hardware guidance:** CPU with SIMD support (SSE4.1 or Neon), at least 4 GB RAM; audio interfaces and MIDI controllers work via OS drivers/Web MIDI [S19].
- **Plugin formats:** does **not** host VST, AU or AAX plugins; includes built-in effects, Wavetable synth and chat-designed plugins [S18][S19].
- **Downloads:** Studio exports are exempt from monthly download limits for Premier/Platinum users [S18].
- **Old projects:** Studio 1.x projects open in Studio 2.x/2.1 [S18][S19].

### 2.2 Feature set

| Area | Capabilities | Source |
|---|---|---|
| **Multitrack editing** | Arrange, layer, trim, fade (linear/exponential/log curves), crop, split, reverse, loop, stretch, pitch in semitones/cents, show/hide tracks, grid density/contrast, pop-out windows | [S19][S14] |
| **Chat bar** | Natural-language edits: add instruments/vocals, generate sections, change sounds, mixing, build plugins/presets, ask project questions; aware of BPM/tempo changes | [S19][S14] |
| **Actions (2.1)** | One-click prebuilt workflows: Create Audio, Cover Audio (same melody/rhythm/harmony on a different instrument), Convert to MIDI, Split Stems, Trim Silence, Chop Audio, Build Plugin; some Actions cost credits | [S15][S17] |
| **MIDI (2.0)** | MIDI tracks, piano roll (draw/move/resize/quantize/velocity/pitch bend/modulation), musical typing (Cmd/Ctrl-K), chord mode, arpeggiator, external MIDI via Web MIDI, audio↔MIDI transcription | [S19][S14] |
| **Built-in synths** | Wavetable synth (oscillators, filters, envelopes, LFOs, mod matrix, presets); MIDI tracks playable immediately | [S19] |
| **Audio effects** | Compressor, Convolution Reverb, Delay, Distortion, EQ, Gate, Reverb; sidechain compression; Automation + MIDI Learn | [S19] |
| **Design-your-own plugins** | Describe an effect in chat ("warm tape saturation with wobble") → Studio builds a working plugin; can revise conversationally; saves to library; supports presets/automation/MIDI Learn | [S19][S18] |
| **Vocal Tune (2.1)** | Built-in pitch correction for recorded/uploaded vocals; Time (retune speed) and Flex (natural variation) knobs; Live and Quality modes | [S15][S17] |
| **Video Tracks (2.1)** | Drag videos (MP4/M4V/MOV/WebM/MKV—MKV Chrome only) onto timeline; filmstrip; linked audio; frame-snap; preview window; export MP4 up to 10 min (1280×720 budget, max 99 videos / 499 segments) | [S17] |
| **Stem separation** | Advanced stem modes inside Studio; parts on aligned tracks | [S19] |
| **Instruments & recording** | Record audio/MIDI, import WAV/MP3/MIDI, use library songs | [S19] |
| **Generative clip alternates** | Two generated clips per generation; "Take Lanes" let you cycle takes and commit/dismiss | [S19] |
| **Automation** | Draw automation for pan, volume, plugin parameters; MIDI Learn | [S19] |
| **Export** | Full song, selected time range, multitrack, individual clips; MIDI; MP4 video | [S20][S17] |
| **Limitations** | No VST/AU/AAX; no direct DAW sync or plugin-host integration (use exports or Bridge); no mobile; AI-generated results can vary | [S18][S19] |

### 2.3 Studio 2.1 (2026-12-21) specifics

- **Vocal Tune:** tune recorded or uploaded vocals; adjust retune time ("Time") and natural variation ("Flex"); Live mode for monitoring, Quality for final [S15][S17].
- **Actions:** context-aware shortcuts above the chat bar; type `/` in chat to pull up Actions; bookmark favorites; cannot create custom Actions yet [S17].
- **Video Tracks:** drop video onto timeline, score to picture, export MP4 with the finished mix; video tracks have no volume/pan/EQ themselves—edit linked audio track; linked audio locked to video timing (Option-drag to unlink; no relink) [S17].
- **Availability:** Premier and Platinum [S15][S17].

### 2.4 Suggested Studio workflow

1. Open a finished v6.1 take in Studio (`...` → Edit → Open in Studio) or drag a song from Library [S19].
2. Split stems with the desired mode; mute original once stems are placed [S19].
3. Use **Actions** for common jobs (Convert to MIDI, Cover Audio, Trim Silence) or chat for custom edits [S17].
4. Layer synth/MIDI parts, apply effects, automate parameters; use **Vocal Tune** on recorded vocals if needed [S15][S19].
5. For video work, add **Video Tracks**, sync cuts, export MP4 [S17].
6. Export full mix / selected range / multitrack WAV (32-bit/48 kHz), MIDI, or individual stems; take into your DAW for final mastering [S18][S20].

## 3. Export formats and technical characteristics

### 3.1 Official download matrix

| Format | Availability | Where | Notes | Source |
|---|---|---|---|---|
| **MP3** | All plans | Web and mobile | Mobile downloads default to MP3 | [S40] |
| **WAV** | Paid plans (Pro/Premier/Platinum) | Web (suno.com) only | Mobile downloads default to MP3 | [S40] |
| **Video** | Song downloads can include video files | Web/mobile depending on feature | Separate from Visuals generation | [S40] |
| **Stems** | When stems exist for a song | Web (Library) / Studio | WAV stem files; included in the song's single download | [S40][S39][S18] |
| **MIDI** | Songs created in Suno Studio | Studio / download | Premier/Platinum; audio→MIDI extraction costs 10 credits | [S40][S20] |
| **Studio full mix / selected range / multitrack** | Premier/Platinum | Studio | **32-bit/48 kHz WAV** or MP3; multitrack = all tracks as stems in mix context; individual clip WAV; project MP4 video | [S18][S19][S20] |

### 3.2 Download quota rules

- **Downloading:** from Library or Workspace, open the song's `...` menu → Download; multi-select songs for Download All (ZIP) [S41].
- **One song = one download**, regardless of how many formats or stems you download for that song [S39].
- Re-downloading the same song in another format or again is **free** (does not consume another download) [S39].
- Failed/interrupted downloads don't count [S38].
- Stems count as part of that song's download, not separate [S38][S39].
- Quotas: Pro 20/month, Premier 60/month, Platinum 120/month, Free up to 7 lifetime trial downloads (personal use only); unused downloads don't roll over; extra downloads purchasable on paid plans [S5][S37][S38].
- Studio exports/stems/multitracks are **exempt** from download limits for Premier/Platinum [S18][S38].

### 3.3 Standard download technical specs (unverified)

Suno does **not** publish bitrate/sample-rate specs for standard song downloads in its public Help pages reviewed. Third-party analyses report:
- Generation engine (v5.5 and later) outputs at **48 kHz / 16-bit**; WAV downloads preserve that; MP3 downloads typically **320 kbps** [S107].
- Studio exports are officially stated as **32-bit/48 kHz WAV** (or MP3) [S18][S19][S20].

Treat standard-download bit depth/bitrate claims as **reported, not guaranteed**; inspect the actual file if it matters for delivery.

## 4. Loudness and mastering

### 4.1 What Suno says (and doesn't say)

- Suno v6.1 announcement says nothing about loudness, peaks, clipping, sample rate, or mastering [S89].
- Suno **Remaster** is a variation tool focused on mix/production polish, not a specification-grade mastering service. Official Help describes variation strengths **Subtle / Normal / High** (keeping structure/lyrics/arrangement; changing balance, FX, polish) [S62].
- Third-party API documentation for Remaster exposes **variation_category** (`subtle`/`normal`/`high`) plus **style_profile** (`natural`/`boost`/`clarity`) [S105].

### 4.2 Third-party loudness observations (not Suno specs)

| Metric | Reported raw Suno export | Streaming reference | Source |
|---|---|---|---|
| Integrated loudness | ~**−16 to −20 LUFS** (or quieter), with "dynamically loose" delivery | Commercial masters roughly **−8 to −14 LUFS** by genre; Spotify normalizes around **−14 LUFS** | [S90] |
| True peak | Varies; limits can clip | Target around **−1 dBTP** for lossy-codec headroom | [S90] |
| v6.1 change | v6.1 improves generation clarity but does **not** establish consistent loudness or mastering | "Better consistency doesn't mean consistent loudness" | [S89] |

> These are third-party observations (SunoMaster), measured on earlier Suno models and applied to v6.1 guidance; Suno has not published loudness data for v6.1 [S89][S90].

### 4.3 Practical mastering guidance

1. **Archive the unprocessed WAV master first**; keep it as reference [S107].
2. **Measure before processing**: integrated LUFS, loudness range, true peak, spectral balance [S89].
3. **Don't brighten by default on v6.1.** v6.1's clearer top end can tip into harshness; cut harshness where measured, add air only if the spectrum shows a deficit [S89].
4. **De-ess before pushing level**; crisper sibilance becomes sharper after limiting [S89].
5. **Restore dynamics if v6.1 sounds squashed**: gentle compression/transient work, avoid over-limiting; some listeners reported v6.1 "squashed dynamics" and flat depth [S94][S89].
6. **Target genre-appropriate loudness** (roughly −8 to −14 LUFS) with a true-peak ceiling around −1 dBTP [S90].
7. **Consider v6.1-wild clipping risk**: check true peak and repair clipping before any limiting; don't flatten its dynamics [S89].
8. **Master externally** (DAW or dedicated mastering tool) for release; treat Suno's Remaster as an in-app polish option, not a final delivery master [S89][S62].
9. **Avoid Suno's built-in mastering pass if it introduces artifacts** — some producers reported hiss/phantom elements on v6.1; verify by A/B against the unprocessed render [S94].

### 4.4 DAW integration

| Route | What it gives you | Requirements / caveats | Source |
|---|---|---|---|
| **Studio multi-track / stem export** | 32-bit/48 kHz WAV full mix, selected range, multitrack, individual stems, MIDI | Premier/Platinum; browser Studio; no VST/AU hosting | [S18][S20] |
| **Stems download** | Up to 12 WAV stems (Auto) or chosen instrument pairs | Paid stem modes; stems can differ from master | [S21][S98] |
| **Bridge (beta)** | Generate tempo-synced audio stems directly onto an Ableton Live timeline; uses project analysis; 10 credits/generation; outputs kept separate from Suno Library | macOS only; Ableton Live 12+ recommended; Premier; project uploaded to Suno; copyrighted material filtered; beta | [S69] |
| **MP3/WAV download** | Stereo mix for any DAW | Use WAV for editing; MP3 for previews | [S40][S107] |

---
Cross-links: [`03-generation-pipeline.md`](03-generation-pipeline.md) · [`06-comparisons-and-feedback.md`](06-comparisons-and-feedback.md) · [`07-best-practices.md`](07-best-practices.md) · [`08-feature-matrix.md`](08-feature-matrix.md)
