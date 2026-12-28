# Feature & Capability Matrix

Last researched: 2026-12-28

Legend: **✓** = documented/available · **✗** = not available · **△** = limited/conditional/observed or conflicting · **?** = not publicly confirmed.

All plan details from Suno pricing (accessed 2026-12-28) [S5] and official Help Center unless noted.

## 1. Plans × capabilities

| Capability | Free | Pro | Premier | Platinum | Notes / source |
|---|---|---|---|---|---|
| v6.1 / v6.1-wild models | ✗ | ✓ | ✓ | ✓ | Free limited to v6-mini [S5][S6] |
| v6 / v6-wild models | ✗ | ✓ | ✓ | ✓ | v6-mini available all plans [S6] |
| v6-mini | ✓ | ✓ | ✓ | ✓ | [S5][S6] |
| Song credits | 50/day | 2,500/mo | 10,000/mo | 15,000/mo | Paid get 50 daily bonus after monthly exhaustion [S5][S47] |
| Visual credits | ✗ | ✗ | ✗ (limited trial grants reported) | 20,000/mo | Visual credits purchasable separately; don't expire [S5][S71] |
| Standard generation (2 songs) | 10 credits | 10 | 10 | 10 | [S4][S7] |
| Max Mode | ✗? | ✓ | ✓ | ✓ | 2× credits; Free controls limited [S7][S5][S105] |
| Commercial use rights | ✗ | ✓ | ✓ | ✓ | Tied to permitted download on paid plan [S36][S42] |
| Song downloads per month | 7 lifetime trial | 20 | 60 | 120 | Studio exports exempt for Premier/Platinum [S5][S38][S18] |
| Purchase extra credits/downloads | ✗ | ✓ | ✓ | ✓ | Top-up credits require active subscription; don't expire [S5] |
| Concurrency / queue | 4 shared | 10 priority | 10 priority | 10 priority | [S5] |
| Stem separation | ✗ | Auto + Split from Mix | Auto + Split from Mix + Advanced | Same as Premier | Credit costs apply [S21][S22][S5] |
| Suno Studio (2.1) | ✗ | ✗ | ✓ | ✓ | Desktop browser; no mobile [S17][S18][S19] |
| Voices (own voice cloning) | △ limited access | ✓ | ✓ | ✓ | 18+, supported regions; verification [S5][S30][S32] |
| Personas (style) | ✗ | ✓ | ✓ | ✓ | Inside Voices menu [S31][S33] |
| Custom Models | ✗ | ✓ | ✓ | ✓ | Up to 3; ≥6 songs; 2–5 min [S34][S35] |
| MIDI upload in Create | ✗ | ✓ | ✓ | ✓ | Desktop web; Simple mode; at launch v6-wild; v6.1 native via API [S10][S11][S117] |
| Upload audio | Up to 8 min | Up to 30 min | Up to 30 min | Up to 30 min | Current pricing page [S5]; older help says 60 s free [S64] |
| Exclude Styles | ✗? | ✓ | ✓ | ✓ | Paid advanced option; cap ~1,000 observed [S50][S91][S5] |
| Advanced editing (Replace/Add Section) | ✗ | ✓ | ✓ | ✓ | [S5][S60] |
| Basic editing (crop, fade) | ✗ | ✓ | ✓ | ✓ | [S5] |
| Inspo | ✗ | ✓ | ✓ | ✓ | [S5][S63] |
| Magic Song Descriptions / Magic Wand | ✗ | ✓ | ✓ | ✓ | [S5][S68] |
| Add Vocals / Add Instrumental | ✗ | ✓ | ✓ | ✓ | [S5] |
| Early access | ✗ | ✓ | ✓ | ✓ | [S5] |
| Suno MCP | ✓ | ✓ | ✓ | ✓ | Some features require paid plan [S26][S27] |
| Suno Bridge (beta) | ✗ | ✗ | ✓ | ? | Premier listed; macOS + Ableton Live 12+; 10 credits/generation [S69] |
| Spin (mobile) | ✓ (≈30 min/mo) | ✓ (2–4 h/mo) | ✓ (5–9 h/mo) | ? | Separate allowance; iOS/Android v1.101+ [S25] |
| Speech (beta) | ✓ | ✓ | ✓ | ✓ | All plans [S66] |
| Suno Sounds | △ | ✓ | ✓ | ✓ | Pro/Premier required at launch (release note); pricing page lists Standard + Pro features; verify free access [S14][S65] |
| Visuals | ✓ (buy credits) | ✓ | ✓ | ✓ | Separate credit wallet [S71] |
| Shareable Workspaces | ✗ | ✓ | ✓ | ? | Pro/Premier per release note; up to 10 collaborators [S14][S105] |
| Shareable Custom Models | ✗ | ✗ | ✓ (conflicting) | ? | Help says Premier up to 10; custom-models page says cannot be shared [S105][S35] |
| Mobile app creation | ✓ | ✓ | ✓ | ✓ | Some features web-only (see §5) |

## 2. Create form — feature matrix (late Dec 2026)

| Feature / field | What it does | Models / mode | Plan | Web | Mobile | v6.1 status |
|---|---|---|---|---|---|---|
| Model picker | Select v6.1, v6.1-wild, v6, v6-wild, v6-mini, Custom Models | All | per plan | ✓ | ✓ | v6.1/v6.1-wild for paid; persists until changed [S72][S6] |
| Simple mode | Description → song; optional refs; Suno writes lyrics | All | All | ✓ | ✓ | ✓ [S55] |
| Custom / Advanced mode | Lyrics, Style, Exclude, title, vocal gender, sliders, duration | All | All | ✓ | ✓ | ✓ [S51] |
| Style field | Genre/mood/instrument/vocal direction | Custom | All | ✓ | ✓ | ✓ |
| Lyrics field | Sung words + bracket tags/cues | Custom | All | ✓ | ✓ | ✓ |
| Simple description | Idea prompt (≤~3,000 chars) | Simple | All | ✓ | ✓ | ✓ |
| Instrumental toggle | No vocals | Simple/Custom | All | ✓ | ✓ | ✓ |
| Vocal Gender | Male/Female bias | Advanced | Paid? (list under Advanced Options) | ✓ | ✓ | ✓ [S54] |
| Title | Display title | Custom | All | ✓ | ✓ | ✓ |
| Exclude Styles | Negative tags | Custom → Advanced Options | Paid | ✓ | ✓ | ✓ [S50] |
| Weirdness | Creative deviation slider | Custom | Paid | ✓ | ✓ | ✓ [S49] |
| Style Influence | Style adherence slider | Custom | Paid | ✓ | ✓ | ✓ [S49] |
| Audio Influence | Reference/voice influence slider | With audio upload/Persona/Voice | Paid | ✓ | ✓ | ✓ [S49] |
| Variety | Rewrites/diversifies style prompt; 0 = exact | Custom → Controls | Paid | ✓ | ✓ | ✓ (0–4/5 stops) [S4][S7][S117] |
| Max Mode | More compute for consistency; 2× credits | Custom → Controls | Paid | ✓ | ✓ | ✓ [S7][S117] |
| Duration | Target length Auto or 10 s–6:00 | Custom | Paid? | ✓ | ✓ | ✓ (Auto can go to 8 min) [S117][S9] |
| Personalize / My Taste | Applies taste profile; Magic Wand expands style | Custom | All (My Taste passive) | ✓ | △ | ✓ [S68] |
| Audio upload / record | Condition on hum, riff, voice memo | Simple/Custom | Free 8 min / paid 30 min | ✓ | ✓ | ✓ [S4][S5] |
| Image reference | Mood/vibe input | Simple | Paid? (adds credit cost) | ✓ | ✓ | ✓ [S4][S7] |
| Video reference | Mood/scene input | Simple | Paid? (adds credit cost) | ✓ | ✓ | ✓ [S4][S7] |
| MIDI upload | Notes/timing conditioning | Simple | Pro+ | ✓ (desktop) | ✗ (official: desktop web) | ✓ improved; native on v6.1 APIs [S10][S11][S117] |
| Songs/playlists reference | Inspo / Sample / Cover / Mashup / Reuse | Create/remix | Paid / depends | ✓ | ✓ | ✓ [S57][S63] |
| Persona | Style/vibe reuse | Custom/Voices menu | Paid | ✓ | ✓ | △ undocumented but API supports [S33][S117] |
| Voice | Own cloned voice | Create → Add Voice | Pro+ / limited Free | ✓ | ✓ | △ mixed reports [S26][S32][S105] |
| Custom Model | Personalized model | Model picker | Pro+ | ✓ | ✓ | ? not officially specified [S35] |
| Lyrics generation / Co-write | Generates lyrics from an idea | Simple/Co-write | All | ✓ | ✓ | ✓ [S5][S14] |
| Speech (beta) | Spoken audio ± music | Speech mode | All | ✓ | ✓ | n/a [S66] |
| Sounds | SFX/one-shot/loop generation | Sounds mode | △ | ✓ | ✓ | ✓ [S65] |
| Spin | Ingredient-based continuous generation | Spin | Free/Pro/Premier | ✗ | ✓ (iOS/Android 1.101+) | n/a [S24][S25] |

## 3. Models × pipeline capabilities

| Capability | v6.1 | v6.1-wild | v6 | v6-wild | v6-mini |
|---|---|---|---|---|---|
| Simple/Custom modes | ✓ | ✓ | ✓ | ✓ | ✓ |
| Multi-language vocals | ✓ improved | ✓ improved | ✓ | ✓ | ✓ |
| Detailed prompt adherence | ✓ improved | △ less predictable | ✓ | △ | △ |
| Bracket production cues | ✓ improved | ✓ improved | ✓ | ✓ | △ |
| Duets / vocal handoffs | ✓ improved | ✓ improved | △ | △ | △ |
| MIDI conditioning | ✓ native | ✓ native | △ (switch to v6-wild upstream) | ✓ at launch | △ (switch to v6-wild upstream) |
| Audio/image/video inspiration | ✓ | ✓ | ✓ | ✓ | ✓ |
| Variety, Max Mode, sliders | ✓ | ✓ | ✓ | ✓ | ✓ (availability per plan) |
| Stems (cleaner separation model) | ✓ | ✓ | ✓ | ✓ | ✓ (feature-level, plan-gated) |
| Plain-language section editing | ✓ | ✓ | ✓ | ✓ | ✓ |
| Edit Lyrics / Replace Section / Remaster | ✓ | ✓ | ✓ | ✓ | ✓ |
| Cover / Extend / Mashup / Sample / Inspo | ✓ | ✓ | ✓ | ✓ | ✓ |
| Suno Studio integration | ✓ | ✓ | ✓ | ✓ | ✓ |
| Voices / Personas (practical) | △ | △ | △ | △ | △ |
| Custom Models | ? | ? | ✓ (latest v6 generation) | ? | — |
| Paid access only | ✓ | ✓ | ✓ | ✓ | ✗ (all plans) |
| Standard generation cost | 10 cr/2 songs | 10 cr/2 songs | 10 cr/2 songs | 10 cr/2 songs | 10 cr/2 songs |

## 4. Suno Studio capability matrix

| Feature | Studio 1.x | Studio 2.0 (Aug 2026) | Studio 2.1 (Dec 2026) | Availability | Notes |
|---|---|---|---|---|---|
| Multitrack timeline | ✓ | ✓ | ✓ | Premier/Platinum | [S18] |
| Generate clips / stems via chat | ✓ (context bar) | ✓ (Chat Bar) | ✓ (+ Actions) | Premier/Platinum | [S19][S17] |
| Automation | ✗ | ✓ | ✓ | Premier/Platinum | Pan, volume, plugin params, MIDI Learn [S19] |
| Built-in audio effects | ✗ | ✓ | ✓ | Premier/Platinum | Compressor, Convolution, Delay, Distortion, EQ, Gate, Reverb [S19] |
| Design-your-own plugins | ✗ | ✓ | ✓ | Premier/Platinum | Chat-built; presets/automation/MIDI Learn; no VST/AU [S19] |
| MIDI tracks / piano roll / musical typing | ✗ | ✓ | ✓ | Premier/Platinum | Web MIDI (not Safari); Cmd-K keyboard [S19] |
| Wavetable synth | ✗ | ✓ | ✓ | Premier/Platinum | [S19] |
| Audio ↔ MIDI conversion | ✗ | ✓ | ✓ (+ Action) | Premier/Platinum | Get MIDI 10 credits [S20][S17] |
| Advanced Stem Separation | ✓ (limited) | ✓ | ✓ | Premier/Platinum | Right-click → Split Stems [S19][S21] |
| Take Lanes (alternates) | △ (Alternates) | ✓ | ✓ | Premier/Platinum | Two clips per generation [S19] |
| Clip stretch / fine pitch / fades | △ | ✓ | ✓ | Premier/Platinum | Oct 2026 updates [S14] |
| Vocal Tune | ✗ | ✗ | ✓ | Premier/Platinum | Live/Quality modes; Time/Flex [S15][S17] |
| Video Tracks | ✗ | ✗ | ✓ | Premier/Platinum | Import video, sync, export MP4 ≤10 min [S17] |
| Actions | ✗ | ✗ | ✓ | Premier/Platinum | Prebuilt workflows; some cost credits [S17] |
| Export full song / selected range / multitrack | ✓ | ✓ | ✓ | Premier/Platinum | 32-bit/48 kHz WAV or MP3; individual clip WAV; MIDI; MP4 [S18][S20] |
| Mobile support | ✗ | ✗ | ✗ | — | Desktop/laptop/tablet ≥768 px [S19] |
| VST/AU/AAX plugin hosting | ✗ | ✗ | ✗ | — | [S18][S19] |
| Exempt from download limits | ✓ | ✓ | ✓ | Premier/Platinum | Studio exports exempt [S18] |

## 5. Web vs mobile differences

| Feature | Web (suno.com) | iOS / Android app | Source |
|---|---|---|---|
| Create Simple/Custom, v6.1/v6.1-wild | ✓ | ✓ | [S6][S72] |
| Studio (browser DAW) | ✓ (desktop/tablet ≥768 px) | ✗ | [S19] |
| Edit Lyrics (Dec 2026) | ✓ (web only at launch) | ✗ | [S53][S52] |
| Replace Section / Song Editor | ✓ | △ (limited; not full desktop editor) | [S60][S5] |
| MIDI upload in Create | ✓ desktop web only | ✗ | [S10] |
| WAV song download | ✓ (paid) | ✗ (defaults to MP3) | [S40] |
| MP3 song download | ✓ | ✓ | [S40] |
| Stems extraction | ✓ | ✓ (stems land in Library; mix in Studio on web) | [S23] |
| Spin | ✗ | ✓ (v1.101+) | [S24][S25] |
| Daily Song Challenge | ✗ | ✓ | [S14] |
| Offline playlists | ✗ | ✓ | [S14] |
| CarPlay / Android Auto | ✗ | ✓ | [S14] |
| Speech (beta) | ✓ | ✓ | [S66] |
| Visuals | ✓ | ✓ | [S71] |
| Voices | ✓ | ✓ | [S14][S30] |
| Custom Models | ✓ | ✓ | [S34][S72] |
| Suno MCP | via external client | via external client | [S26] |
| Bridge (beta) | ✗ (macOS app) | ✗ | [S69] |

## 6. Access routes × v6.1

| Route | Official? | v6.1 / v6.1-wild available? | Model naming | Auth | Async model | Best for |
|---|---|---|---|---|---|---|
| Suno website/app | ✓ | ✓ | `v6.1`, `v6.1-wild` | Suno account | UI queue | Normal creation |
| Suno MCP | ✓ | ✓ (observed accepted; `allowed_models` includes both) [S105] | `v6.1`, `v6.1-wild` | OAuth (no API key) | MCP tools | AI assistant workflows |
| Suno Platform developer API | ✓ (beta) | ? (partner-only; no public docs) | Unpublished | Partner sign-in | Unknown | Approved partners only [S74][S81] |
| MusicAPI | ✗ | ✓ | `sonic-v6-1`, `sonic-v6-1-wild` | Bearer key | task_id polling | Third-party API |
| TTAPI | ✗ | ✓ | `chirp-v6.1`, `chirp-v6.1-wild` | `TT-API-KEY` | async job/webhook | Third-party API |
| Kie.ai | ✗ | ✓ | `V6_1`, `V6_1_WILD` | dashboard API key | createTask job | Third-party API |
| APIMart | ✗ | ✓ | `v6.1`, `v6.1-wild` | Bearer key | task_id polling | Third-party API |
| reAPI | ✗ | ✓ | `V6_1`, `V6_1_WILD` | Bearer key | task polling | Third-party API |
| SunoAPI.org | ✗ | ✓ | `V6_1`, `V6_1_WILD` | Bearer key | taskId polling/callback | Third-party API |
| APIXO | ✗ | ✓ | `V6_1`, `V6_1_WILD` | Bearer key | taskId polling/webhook | Third-party API |
| Suno-API.io | ✗ | ✓ | `suno-v6.1`, `suno-v6.1-wild` | Bearer key | song_id query | Third-party API |
| BeatAPI / Minu / RunAPI (checked) | ✗ | Not listed at research date | v6 family only | Bearer key | task polling | — |
| Open-source wrappers | ✗ | Not verified for v6.1 | Legacy names | cookie/session | self-hosted | Personal experiments |

## 7. Export & download matrix

| Output | Free | Pro | Premier | Platinum | Web | Mobile | Notes |
|---|---|---|---|---|---|---|---|
| MP3 | ✓ (trial limit) | ✓ | ✓ | ✓ | ✓ | ✓ | Counts as one song download [S40][S39] |
| WAV (standard song) | ✗ | ✓ | ✓ | ✓ | ✓ | ✗ (defaults MP3) | [S40] |
| Stems (individual files) | ✗ | ✓ (credits) | ✓ (credits) | ✓ (credits) | ✓ | △ (extract on mobile; mix on web) | Included in song's download; extraction costs credits [S21][S39] |
| MIDI (Studio-created / extracted) | ✗ | ✗ | ✓ | ✓ | Studio | ✗ | 10 credits per Get MIDI [S40][S20] |
| Studio full mix WAV | ✗ | ✗ | ✓ | ✓ | Studio | ✗ | 32-bit/48 kHz; exempt from download limits [S18] |
| Studio selected-range WAV | ✗ | ✗ | ✓ | ✓ | Studio | ✗ | [S20] |
| Studio multitrack WAV | ✗ | ✗ | ✓ | ✓ | Studio | ✗ | All tracks as stems in mix context [S20] |
| Studio MP4 video | ✗ | ✗ | ✓ | ✓ | Studio | ✗ | Max 10 min; 1280×720 budget [S17] |
| Video download (song) | △ | ✓ | ✓ | ✓ | ✓ | ✓ | Feature/page dependent [S40] |

## 8. Evidence-status labels for contested features

| Item | Status | Detail |
|---|---|---|
| v6.1 cleaner vocals / stems / prompt adherence | Vendor claim + partial independent support | No published benchmark [S2][S95][S105] |
| v6.1 late-song fix | Mixed | Some improvement, static/crackle remains for some [S105][S88] |
| Voices on v6.1 | Conflicting docs / practical support | FAQ stale; MCP + APIs support; community mixed [S31][S26][S117][S105] |
| Custom Models on v6.1 | Unclear | Runs on latest v6 generation; v6.1 upgrade not stated [S35][S105] |
| Custom Model sharing | Conflicting | Product page says no; Help says Premier share up to 10 [S35][S105] |
| Character limits | Observed, not official | 1,000 style/exclude, 5,000 lyrics, 3,000 simple; title 80 vs 256 [S91][S92][S105] |
| Standard download bitrate | Unverified | Third-party says 48 kHz/16-bit WAV, 320 kbps MP3 [S107] |
| Image/video inspiration credit formula | Unpublished | "Costs more" only [S4][S7] |

---
Cross-links: [`01-models-and-access.md`](01-models-and-access.md) · [`02-prompting-and-inputs.md`](02-prompting-and-inputs.md) · [`04-stems-studio-export.md`](04-stems-studio-export.md) · [`05-third-party-apis.md`](05-third-party-apis.md)
