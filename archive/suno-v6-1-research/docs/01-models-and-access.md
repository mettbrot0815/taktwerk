# Models & Access

Last researched: 2026-12-28

## 1. Model identifiers and lineage

| UI / model name | Official API-style identifier(s) seen in the wild | Status | Launched | Positioning | Access |
|---|---|---|---|---|---|
| **v6.1** | `v6.1` (Suno MCP/UI), `V6_1` (reAPI, SunoAPI.org, Kie.ai, APIXO), `chirp-v6.1` (TTAPI, upstream name reported by MusicAPI), `sonic-v6-1` (MusicAPI), `suno-v6.1` (Suno-API.io), `v6.1` as `version` (APIMart) | Current | 2026-12-14 | Precision; clearer sound, better prompt/MIDI/cue following, duets, cleaner stems | Pro / Premier / Platinum |
| **v6.1-wild** | `v6.1-wild`, `V6_1_WILD`, `chirp-v6.1-wild`, `sonic-v6-1-wild`, `suno-v6.1-wild`, `v6.1-wild` | Current | 2026-12-14 | Same improvements as v6.1 + more melodic variety per take; fringe genres | Pro / Premier / Platinum |
| **v6** | `v6`, `V6`, `chirp-v6` | Still selectable | 2026-09-09 | Original flagship: reliable, precise, polished | Pro / Premier / Platinum |
| **v6-wild** | `v6-wild`, `V6_WILD`, `chirp-v6-wild` | Still selectable | 2026-09-09 | Original exploratory model | Pro / Premier / Platinum |
| **v6-mini** | `v6-mini`, `V6_MINI`, `chirp-v6-mini`, `suno-v6-mini` | Current | 2026-09-09 | Fast, efficient free model | All plans incl. Free |
| **v6.1-mini** | — | **Does not exist** | — | — | — |
| Pre-v6 (`v5.5`, `v5`, `v4.5*`, etc.) | Legacy names mapped/rejected depending on provider | **Retired** for new generations (2026-09-09) | — | — | Existing songs remain playable/shareable; new Covers/Extends/edits run on current models |

Sources: [S1][S2][S3][S6][S7][S12][S110][S111][S112][S113][S114][S115][S116][S117][S119][S120].

### Key relationships
- **v6.1 is a fine-tune / point update of v6**, not a new generation. Suno's FAQ: "The .1 means it is an improvement on v6, not an entirely new generation" [S3]. A Suno staff comment described it as "not an entirely new model… we did fine tune the model to help reduce audio degradation" [S105].
- **v6.1-wild inherits all v6.1 improvements** and adds wider melodic variation; v6-wild varied instrumentation/tone/timbre, while v6.1-wild goes further into melody and fringe genres [S2][S3].
- **v6.1 does not replace v6.** Suno explicitly keeps v6 in the model picker [S3][S6].
- **There is no v6.1-mini** as of 2026-12-28 [S5][S110][S105].
- **Model selection persists** until changed in the Create page model picker [S72]. Suno does not document a default model for new accounts or the MCP [S105].
- **v6-family feature coverage:** Suno lists Simple/Advanced creation, Custom Models, Sounds, Speech (beta), Cover/Mashup/Inspo/Sample/Extend and Studio among tools powered by the v6 family; Voices, Personas, Edit Lyrics, Remaster, Song Editor and Bridge are not on that list (silence, not a statement of incompatibility) [S8][S105].

### Naming caution
- Most third-party providers use either `V6_1` / `V6_1_WILD` or dotted `chirp-v6.1` / `chirp-v6.1-wild`. **`chirp-v6-1` with hyphens was not observed** in current provider docs; do not assume it works.
- Internal/upstream codenames and front-end strings are not official model identifiers; do not rely on them.

## 2. Access tiers and plan comparison

Suno's pricing page (accessed 2026-12-28) lists four tiers [S5]:

| | Free | Pro | Premier | Platinum |
|---|---|---|---|---|
| Price (monthly) | $0 | $10/mo | $30/mo | $120/mo |
| Price (annual, per month) | — | $8/mo (billed $96/yr) | $24/mo (billed $288/yr) | $100/mo (billed $1,200/yr) |
| Song credits | 50/day, non-cumulative | 2,500/mo | 10,000/mo | 15,000/mo |
| Visual credits | — | — | — | 20,000/mo |
| Song downloads | No monthly; up to 7 lifetime trial downloads* | 20/mo | 60/mo | 120/mo |
| Commercial rights | No | Yes | Yes | Yes |
| Models | v6-mini only | v6, v6.1, v6-wild, v6.1-wild (+ v6-mini) | Same as Pro | Same as Pro |
| Stem separation | Not included | 2 types: Auto; Split from Mix | 3 types: Auto; Split from Mix; Advanced | 3 types |
| Suno Studio | No | No | Yes | Yes |
| Upload audio | Up to 8 min | Up to 30 min | Up to 30 min | Up to 30 min |
| Concurrency / queue | 4, shared queue | 10, priority queue | 10, priority queue | 10, priority queue |
| Voices | Limited access | Included | Included | Included |
| Custom Models | No | Included | Included | Included |
| Advanced editing (replace/add section) | No | Included | Included | Included |
| Add-on credits/downloads | No | Available | Available | Available |
| Early access | No | Yes | Yes | Yes |

\* Suno's policy FAQ says each free account gets up to 7 lifetime trial downloads for personal, non-commercial use; users who joined on/after 2026-09-03 may occasionally receive trial downloads [S37][S38]. Pricing page shows "No monthly song downloads" for Free [S5].

Additional notes:
- **Platinum** is the newest top tier; it is the only plan listing Visual credits. Some older Help Center pages still mention only Pro and Premier—prefer the pricing page for current plan facts [S5][S48].
- **Voices** is included on Pro/Premier and "limited access" on Free; availability is age- and region-restricted (18+, supported regions) [S5][S30][S32].
- **Suno Studio** is included on Premier and Platinum only [S17][S18].
- **Bridge (beta)** requires a Premier subscription (and macOS + Ableton Live 12+) [S69].
- **MCP** works on all plans including Free; some tools/features require paid plans, and creations draw on your plan credits [S26][S27][S29].

## 3. Credit costs

### Standard generation and known add-ons

| Action | Cost | Notes | Source |
|---|---|---|---|
| Standard Create (any model, incl. v6.1/v6.1-wild) | **10 credits** | Produces **2 songs** (two takes); unchanged from v6 | [S4][S7][S80] |
| Max Mode | **2×** base (≈20 credits for a Create) | Optional; more compute for consistency through the song; requires/typically used in Custom mode on `suno-music` endpoints | [S7][S112][S117][S105] |
| Images/video as inspiration | Extra credits; exact formula not published | Suno: "if you input many images and videos in your prompts, it would increase credit cost" | [S4][S7] |
| Auto Split stems | 50 credits | Up to 12 stems | [S21][S22][S23] |
| Split from Mix | 10 credits per stem (20 cr for extracted stem + complement) | Pro+ | [S21][S22][S23] |
| Advanced Split | 10 credits per stem (20 cr for an extracted stem + complement) | Premier/Platinum only; ~100 instruments | [S21][S22][S23] |
| Studio Get MIDI (audio → MIDI extract) | 10 credits | Studio | [S20] |
| Bridge generation | 10 credits | Premier; outputs stay separate from Suno Library | [S69] |
| Audio → MIDI via MCP | 10 credits | Some MCP schema notes say free for already-transcribed Studio stems | [S105] |
| Spin | Separate monthly allowance, not song credits | Free ~30 min; Pro 2–4 h; Premier 5–9 h; no Platinum figure published | [S25] |
| Visuals | Separate Visual-credit wallet | Cost depends on duration/quality; 1 image=1/25/50 cr by model, videos 15/30 cr per second per MCP observation (community) | [S71][S105] |
| Custom Model training | Reported ~100 credits (not stated in official help) | 2–5 min training; up to 3 models | [S105][S34] |

### Credit mechanics
- **Paid plans:** monthly credits refresh on the billing date. If monthly credits run out early, you receive **50 song credits daily** starting the following day until the monthly refresh; monthly credits are used first when they replenish [S47].
- **Free plan:** 50 credits renew daily [S43][S48].
- **Rollover:** Subscription song credits do **not** carry over day-to-day or month-to-month; add-on top-up credits require an active subscription and **do not expire** [S5].
- **Daily bonus caveat:** Help Center credit articles still describe only Pro and Premier (older than Platinum). Use the pricing page and account page for current figures [S5][S47][S48].
- **Failed generations:** Third-party providers state failed tasks are refunded; Suno's consumer UI behavior is less explicit in public docs [S110][S117][S114].

### Cost examples (standard Create)
| Plan | Monthly credits | Standard 2-song Creates | Notes |
|---|---|---|---|
| Free | 50/day | 5 Creates/day (10 songs) | v6-mini only; no commercial rights |
| Pro | 2,500/mo | 250 Creates (500 songs) | Max Mode would halve this (125 Creates) if used throughout |
| Premier | 10,000/mo | 1,000 Creates (2,000 songs) | Same Max Mode caveat |
| Platinum | 15,000/mo | 1,500 Creates (3,000 songs) | Also 20,000 Visual credits |

## 4. Song duration and limits

| Item | Limit | Confidence / source |
|---|---|---|
| Single generation length | **Up to 8 minutes** | Official Help Center [S9] |
| Duration control (Custom / API) | Target **10–360 seconds** (10 s–6:00), default 20 s upstream if omitted | Third-party API schemas + community UI observation [S115][S117][S105]; official Help says up to 8 min, so Auto can yield longer |
| Longer songs | Use **Extend** to continue from a chosen point; or arrange/combine clips in **Studio** | Official [S9][S59][S19] |
| Output length variability | Actual length varies; lyrics density, arrangement, duration setting and model all affect it | Official [S9]; community [S105] |
| Lyrics field | **5,000 characters** (hard cap observed; ~3,000 practical sweet spot) | Observed/third-party [S91][S92][S115][S117]; not officially documented |
| Style field | **1,000 characters** hard cap observed; practical sweet spot ~200–450 | Observed/third-party [S91][S92][S115][S117] |
| Exclude Styles | **1,000 characters** observed | Observed/third-party [S50][S91][S92][S117] |
| Simple-mode description | **3,000 characters** | Third-party [S115][S117][S105] |
| Title | **80 characters** in most API docs; MCP schema observation says 256 | Conflict; not officially documented [S112][S117][S120][S105] |
| Audio upload | Free **up to 8 min**; paid **up to 30 min** (current pricing page). Older Help article says 60 s Free / 8 min paid | Conflict: prefer pricing page; flag old help [S5][S64] |
| MIDI upload in Create | Desktop web; Pro/Premier; `.mid`/`.midi`; **≤256 KB, ≥6 s, one file** (API constraints) | Official launch page + third-party API schemas [S10][S11][S117][S115] |
| Reference images | Up to **5**; JPEG/PNG/WebP/BMP; ≤10 MB each | Third-party API schemas [S115][S117][S119] |
| Reference video | Up to **1**; MP4/MOV/WebM; ≤100 MB; ≤241 s | Third-party API schemas [S115][S117][S119] |
| Reference audio | 6 s–30 min each; up to 10 refs in inspiration mode; ≤500 MB each | Third-party API schemas [S115][S117] |
| Total attachments | Up to 10 combined (style + lyrics + image + video + audio + MIDI) in SunoAPI.org docs | Third-party [S115] |

## 5. Rollout, availability and regional notes

- **Announcement:** 2026-12-14 ("rolling out to subscribers today") on all paid plans [S1][S2][S80].
- **Current availability:** Pro, Premier, Platinum; Free stays on v6-mini [S4][S5][S6].
- **No regional restriction for v6.1 was announced** in the launch materials. Regional restrictions do apply to other features:
  - **Voices** is available only in supported regions and to users 18+ [S30][S32].
  - **Spin** is mobile-only (iOS/Android app v1.101+) and allowances vary by plan [S24][S25].
  - **Studio** is browser-based on desktop/laptop/tablet (≥768 px), mobile not supported [S19].
- **Model picker:** Paid accounts see v6.1, v6.1-wild, v6, v6-wild (and v6-mini per Help Center); Free accounts see v6-mini [S5][S6][S72].
- **Rolling availability caveat:** "rolling out" language on launch day means some accounts may have seen the model slightly later; by 2026-12-28 all paid accounts are described as having access [S1][S4][S6].
- **Desktop web vs mobile differences** affect MIDI upload, Studio, WAV downloads, Edit Lyrics and Spin; see [`08-feature-matrix.md`](08-feature-matrix.md).

## 6. Conflicting or unverified information registry

| Topic | Conflict / uncertainty | Working interpretation |
|---|---|---|
| Voices compatibility | Voices FAQ still says model v5.5 and "other models do not support" Voices; Voices product page and MCP help describe current use; third-party APIs expose `persona_id`/`voice_persona` on V6_1 | Voices/Personas appear to work with v6.x in practice; treat FAQ as stale and test before relying for a release [S31][S32][S26][S117] |
| Custom Model sharing | `suno.com/custom-models` says "can't be shared"; Help article + Oct 15 release note say Premier can share with up to 10 people | Verify in live UI; documentation conflict [S35][S105] |
| Free upload limit | Pricing says Free up to 8 min; old Help article says Free 60 s | Use current pricing page (8 min) [S5][S64] |
| Standard download bitrate | No official bitrate/sample-rate statement for standard MP3/WAV; third-party claims 48 kHz/16-bit WAV and 320 kbps MP3 | Treat as reported, not guaranteed [S107] |
| Title character cap | Most provider docs say 80; one MCP schema observation says 256 | Use ≤80 for portability [S112][S117][S105] |
| Max Mode mode requirement | Official says "any generation"; third-party `suno-music` docs require `custom_mode: true` | In the app, use it wherever the toggle appears; via API, check the operation's schema [S7][S117][S112] |
| Default model for new accounts/MCP | Not published by Suno | Check the model picker / MCP `account-usage` [S105] |
| Platinum coverage in Help pages | Many Help pages predate Platinum and list only Pro/Premier | Pricing page wins [S5] |

---
Cross-links: [`02-prompting-and-inputs.md`](02-prompting-and-inputs.md) · [`06-comparisons-and-feedback.md`](06-comparisons-and-feedback.md) · [`08-feature-matrix.md`](08-feature-matrix.md) · [`sources.md`](sources.md)
