# Glossary

Last researched: 2026-12-28

Terms are defined in the context of Suno's v6.1 pipeline as of late December 2026. "Official" facts cite the source list in [`sources.md`](sources.md).

## Models & plans

| Term | Definition |
|---|---|
| **v6.1** | Suno's December 14, 2026 point-update to the v6 flagship model: tuned for clearer vocals/instruments, steadier long-song fidelity, less stem bleed, and closer following of long prompts, MIDI, production cues and duets. A fine-tune on the v6 foundation, not a new generation [S3][S2]. |
| **v6.1-wild** | The exploratory sibling of v6.1: same core improvements, but trades predictability for wider melodic variation between takes and fringe genres (punk, minimal experimental) [S2][S3]. |
| **v6 / v6-wild** | The original v6 family (launched 2026-09-09): polished flagship and less predictable exploratory variant. Still selectable on paid plans after v6.1 launch [S6][S12]. |
| **v6-mini** | Fast, lightweight free-tier model available to all plans; remains the only model for Free accounts [S5][S6]. |
| **v6.1-mini** | Nonexistent model; no v6.1-mini was released as of 2026-12-28 [S110][S105]. |
| **Custom Model** | A private model tuned on at least six songs you own (up to three models; 2–5 min training); selectable from the model picker [S34][S35]. |
| **Platinum** | Suno's top subscription tier (introduced November 2026): 15,000 song credits, 20,000 Visual credits, 120 song downloads/month; Studio and stem modes included [S5][S80]. |
| **Pro / Premier** | Paid tiers: Pro 2,500 credits + 20 downloads/mo; Premier 10,000 credits + 60 downloads/mo + Studio + Advanced Split [S5]. |
| **Song credits** | Generation currency (not the same as Visual credits or Spin allowance). Standard Create = 10 credits for two songs; Max Mode = 2×; top-up credits don't expire [S4][S5][S7]. |
| **Download credit / download allowance** | Monthly per-song download quota (Pro 20, Premier 60, Platinum 120; Free up to 7 lifetime trial downloads). One song counts once regardless of formats/stems; Studio exports exempt [S5][S38][S39][S18]. |
| **Visual credits** | Separate wallet for Visuals image/video generation; purchased separately; don't expire [S71][S5]. |
| **Spin allowance** | Separate monthly time allowance for mobile Spin; Free ≈30 min, Pro 2–4 h, Premier 5–9 h [S25]. |
| **Suno Bridge (beta)** | Standalone macOS app (Ableton Live 12+) that analyzes a Live project and generates tempo-synced audio stems straight onto the DAW timeline; Premier; 10 credits/generation [S69]. |

## Create form & controls

| Term | Definition |
|---|---|
| **Simple mode** | Describe the song in natural language (up to ~3,000 chars); Suno writes lyrics and infers arrangement/workflow; accepts audio, image, video and MIDI references [S55][S7][S115]. |
| **Custom / Advanced mode** | Full control mode: your own Lyrics, Style, Exclude Styles, title, vocal gender, sliders, Duration, Variety, Max Mode [S51][S50]. |
| **Style of Music (Styles)** | The text field describing genre, era, BPM, vocal identity, instruments, mix and mood. Observed hard cap 1,000 chars; practical sweet spot ~200–450 [S91][S92]. |
| **Lyrics field** | Sung text plus bracketed section tags and production cues. Observed cap 5,000 chars; practical sweet spot ~1,500–3,000 [S91][S92]. |
| **Exclude Styles (negative tags)** | Field for unwanted genres, instruments, vocal traits; observed cap 1,000 chars. Guidance, not a hard mute [S50][S91][S105]. |
| **Production cues** | Suno's term for bracketed instructions inside lyrics that describe what should happen at a specific moment (e.g., `[Chorus: full band, doubled harmonies]`). v6.1 follows them better; no official syntax list published [S2][S99][S101]. |
| **Vocal Gender** | Advanced option/Male-Female bias; works with descriptive voice terms in Style; bias rather than guarantee; leave unset for duets [S54][S101]. |
| **Instrumental** | Toggle for vocal-free output; reinforce with "instrumental, no vocals" in prompt and Exclude for Simple mode [S115]. |
| **Duration** | Target song length: Auto or 10 s–6:00 in Custom/API; official single-generation max is 8 minutes adjustable via Auto/Extend [S9][S117][S105]. |
| **Variety** | Slider controlling how far the output roams from the Style prompt. At 0/Off, style tags are used as written; above Off, Suno adjusts/rewrites style prompts per take. API levels 0–4: off, normal, high, extra, max [S7][S4][S117][S112]. |
| **Max Mode** | Optional higher-compute setting for consistency from start to finish (vocals, style, long songs, covers, style transfer); costs **2× credits** (≈20 per Create) [S7][S112][S117]. |
| **Weirdness** | Creative sliders 0–100%; 50% = normal expected result; higher = more adventurous/experimental [S49]. |
| **Style Influence** | Slider from Loose to Strong; how strictly the model adheres to Style input [S49]. |
| **Audio Influence** | Slider that appears with audio upload / Persona / Voice; controls how strongly source audio or voice conditions output [S49][S30]. |
| **Personalize / My Taste** | Personalization feature learning listening/creation taste; Magic Wand expands style from My Taste; can be viewed/edited/disabled in avatar menu [S68][S105]. |
| **Co-write with Suno** | Built-in lyrics generation from a prompt/theme ("classic model" per pricing page) [S5]. |
| **Inspo** | Use a playlist (3–5 songs recommended) as a style/vibe reference for a brand-new song [S63]. |
| **Speech (beta)** | Separate spoken-word generator (script/prompt + tone, optional music) for narration, stories, announcements [S66]. |
| **Sounds** | Experimental sample/SFX/loop generator: One Shot or Loop, optional BPM/key [S65]. |
| **Visuals** | AI music-video/image tool (separate Visual credits; model "H3 Move" based on MiniMax H3) [S71]. |
| **Spin** | Mobile-only feature: continuously generates songs shaped by "ingredients" (genres, instruments, vocals, lyrics theme, language, vibe, speed); can spin a song/playlist/album/profile [S24][S25]. |

## Conditioning & identity

| Term | Definition |
|---|---|
| **MIDI** | Musical Instrument Digital Interface; `.mid`/`.midi` files store note/timing instructions, not audio. Uploaded in Simple mode on desktop web (Pro+); v6.1 improves conditioning; API limits ~256 KB, ≥6 s, one file [S10][S11][S117]. |
| **MIDI conditioning** | Using an uploaded MIDI file to shape melody/rhythm/score of the generated song; prompt decides whether to follow exactly or develop a motif [S10][S11]. |
| **Inspiration media** | Audio, image or video uploaded to guide vibe/mood; increases credit cost when many images/videos are used [S4][S7]. |
| **Persona** | Saved style/vibe character from a song (vocals, style, feel) reusable in new songs; available inside the Voices menu [S33][S31]. |
| **Voice** | A verified model of your own singing voice, created from 15 s–4 min audio (best 2 min) plus a spoken verification phrase; 18+, supported regions [S30][S32]. |
| **Audio Influence / Voice strength** | In Voice contexts, how strongly the cloned voice conditions output; Suno recommends raising it if the voice doesn't sound like you [S30]. |
| **Vocal Gender preference** | Bias toward male/female voice; not a guarantee and not suitable for mixed duets [S54][S115]. |
| **Upload filter** | Automated screening that blocks/uploads flagged as copyrighted; users report false positives on own recordings/MIDI [S69][S105]. |

## Editing, stems, studio, export

| Term | Definition |
|---|---|
| **Cover** | Re-perform an existing song in a new style while ideally keeping melody/lyrics/structure; may drift; Max Mode recommended for closeness [S57][S88]. |
| **Extend** | Continue a song from a chosen timestamp; "Get Whole Song" stitches extension onto original; allows >8 min [S59][S9]. |
| **Mashup** | Blend two songs/sources into one new track [S57]. |
| **Sample** | Use a slice/segment of audio as the seed for a new song [S57][S7]. |
| **Replace Section** | Regenerate a highlighted 10–30 s section with new lyrics/prompt; returns two section candidates then a full song [S60]. |
| **Song Editor** | Section-based editor for moving/replacing/adding/cropping/fading/splitting parts of a song [S61]. |
| **Edit Lyrics** | December 2026 web feature: change lyrics while designed to keep original melody, vocals and arrangement; saves a new version, original unchanged [S52][S53]. |
| **Remaster** | Create subtle variations focused on mix/production polish; official variation strengths Subtle/Normal/High; third-party API exposes style profiles natural/boost/clarity [S62][S105]. |
| **Add Vocals / Add Instrumental** | Add a generated vocal to an instrumental or generated accompaniment to a cappella [S67][S5]. |
| **Stem** | Separated part of a finished mix (vocals, drums, bass, etc.); reconstructed from the mix, not original multitrack [S21][S98]. |
| **Auto Split** | Stem mode yielding up to 12 stems for 50 credits; Pro+ [S21][S23]. |
| **Split from Mix** | Extract one chosen instrument/vocal + complement track; 10 credits per stem (20 total); Pro+ [S21][S23]. |
| **Advanced Split** | Choose custom stems from nearly 100 instruments; 10 credits per stem; Premier/Platinum only [S21][S23]. |
| **Bleed** | Leakage of other instruments/vocals into a stem; v6.1 claims less bleed [S2][S95]. |
| **Suno Studio** | Browser-based generative DAW (Premier/Platinum): multitrack editing, chat bar, MIDI, synths, effects, automation, Actions, Vocal Tune, Video Tracks; no VST/AU plugin hosting [S18][S19][S17]. |
| **Vocal Tune** | Studio 2.1 built-in vocal pitch correction with Time (retune speed) and Flex (natural variation) controls; Live/Quality modes [S15][S17]. |
| **Video Tracks** | Studio 2.1 feature: import video onto timeline, score to picture, export MP4 ≤10 min [S17]. |
| **Actions** | Studio 2.1 one-click workflows above the chat bar (Create Audio, Cover Audio, Convert to MIDI, Split Stems, Trim Silence, Chop Audio, Build Plugin) [S17]. |
| **Take Lanes / Alternates** | Two generated clips per generation; cycle takes and commit/dismiss in Studio [S19]. |
| **MP3 / WAV** | Standard download formats: MP3 all plans web+mobile; WAV paid plans web only. Studio exports 32-bit/48 kHz WAV or MP3 [S40][S18]. |
| **MIDI export** | Available for songs created in Suno Studio; Premier/Platinum; audio-to-MIDI extraction in Studio costs 10 credits [S40][S20]. |

## API & ecosystem

| Term | Definition |
|---|---|
| **Suno MCP** | Official Model Context Protocol server at `https://api.suno.com/mcp`; OAuth sign-in (no API key), works on all plans, uses plan credits, outputs save to Suno Library [S26][S27][S28]. |
| **Suno Platform** | Official developer API portal at `platform.suno.com`; as of 2026-12-28 a sign-in page for an API account in closed partner beta; no public self-serve API [S74][S81][S93]. |
| **MCP (Model Context Protocol)** | Open standard that lets AI assistants (Claude, ChatGPT, Gemini, Cursor, etc.) call external tools/services via connectors [S27][S81]. |
| **Async task / job** | Generation request returns a task/song/job ID; clients poll an endpoint or receive a webhook; statuses vary by provider (`processing`/`completed`/`failed`, `GENERATING`/`SUCCESS`, etc.) [S117][S115][S119]. |
| **Provider alias** | Provider-specific model name for the same underlying model (e.g., `sonic-v6-1`, `V6_1`, `chirp-v6.1`, `suno-v6.1`) [S110][S111][S113][S117][S120]. |
| **Upstream name** | Internal/underlying model identifier reported by some providers (e.g., `chirp-v6.1` in MusicAPI webhook payloads) [S110]. |

## Legal & provenance

| Term | Definition |
|---|---|
| **Commercial use rights** | On paid plans, songs downloaded via a permitted download while subscribed can be monetized; free-plan songs are personal/non-commercial only; rights are tied to the download, not merely generation [S36][S42][S43][S37]. |
| **Permitted download** | Download obtained through Suno's approved channel within your plan's allowance; required for commercial use; removing watermarks/fingerprints/metadata prohibited [S36][S39]. |
| **Remix ownership/use** | Remixes of another creator's songs are not eligible for commercial use; own-song remixes can qualify with a paid download credit; public-domain Suno remixes may qualify [S45][S58]. |
| **Copyrightability** | Suno grants commercial-use rights but does not guarantee copyright; US copyright requires human authorship; lyrics you write remain yours [S42][S46]. |
| **Watermark / fingerprint / metadata** | Provenance markers Suno may embed in outputs (and indicate service tier/permitted-download status); ToS forbids removing/altering them; secondary reporting describes durable audio watermarking and C2PA Content Credentials [S36][S86]. |
| **Liner Notes / human-authored badge** | Announced 2026-12-07 as planned features (private read-only link showing human effort; optional badge for verifiable human creativity); not confirmed live as of 2026-12-22 [S70][S105]. |

---
Cross-links: [`00-overview.md`](00-overview.md) · [`02-prompting-and-inputs.md`](02-prompting-and-inputs.md) · [`05-third-party-apis.md`](05-third-party-apis.md) · [`sources.md`](sources.md)
