# Unofficial / Third-Party APIs & Tooling

> **Scope and warning (added 2026-12-29).** Historical research only: Taktwerk
> ships no API client and handles no keys or cookies; it does not endorse,
> support or recommend the unofficial providers below. Their prices, model
> names, endpoints and availability change, and using them may carry account,
> terms-of-service or rights risk. Prefer the official Suno MCP/OAuth route or
> pasting text into Suno; verify official Suno sources before spending.

Last researched: 2026-12-28

## 1. Official status: no public self-serve REST API

| Access route | Status (2026-12-28) | Auth | What it is for | Source |
|---|---|---|---|---|
| **Suno developer API** (`platform.suno.com`) | **Exists, but partner-gated / beta**; sign-in portal says "Make music with the Suno API" and "Sign in to manage your API account"; no public self-serve key generation, public docs, or published per-song API pricing | Account sign-in (Google or email code) for approved partners | Building Suno generation into third-party apps | [S74][S81][S93] |
| **Suno MCP** (`https://api.suno.com/mcp`) | **Live/official**; works with all Suno plans (Free included); some features require paid plans | OAuth sign-in with your own Suno account; **no API key** | Connecting Suno to Claude, ChatGPT, Gemini, Claude Code, Cursor, other MCP clients | [S26][S27][S29] |
| **Unofficial third-party APIs** (MusicAPI, TTAPI, Kie.ai, APIMart, reAPI, SunoAPI.org, APIXO, Suno-API.io, etc.) | Independent, **not affiliated with Suno**; expose v6.1 / v6.1-wild by proxying or automating Suno | Vendor API key | Prototypes, automation, integrations where the official partner API is unavailable | [S110][S111][S113][S114][S117][S121][S93] |
| **Open-source wrappers** (gcui-art/suno-api, Suno-API/Suno-API) | Community projects; not official; maintenance/breakage risk | Your own Suno session cookie + CAPTCHA solver or token | Self-hosted personal automation | [S123][S124][S93] |

> **Explicit statement required by scope:** **Suno does not currently offer a public self-serve developer API.** There is no open API-key signup or public REST documentation for standard Pro/Premier/Platinum accounts. The official developer portal is a partner-beta sign-in portal [S74][S81][S93]. Any site selling "Suno API keys" is an independent wrapper, not Suno Inc. [S93].

### 1.1 Official MCP — what it can and cannot do

**Can do (official list):** [S26]
- Turn ideas, lyrics and audio uploads into songs, including with your own Custom Voice.
- Create Covers, Extends and Mashups; edit songs; adjust sections.
- Split stems; upload MIDI; convert songs/stems to MIDI.
- Create images and build videos with Visuals (storyboards, characters, editing).
- Generate sound effects/loops with Sounds; create Speech (beta).
- Play and analyze songs (instruments, tempo, key, lyric timings).
- Browse library, manage playlists, organize workspaces.
- Manage song settings, visibility, remix permissions, plan and credits.
- Outputs save automatically to your Suno Library; creations use your credits.

**Setup:** `https://api.suno.com/mcp` as a custom connector in Claude/ChatGPT/Gemini/Cursor, or via Claude Code: `claude mcp add --transport http suno https://api.suno.com/mcp` [S28][S29].

**Cannot / limits:**
- It is **not a headless server-to-server API** with API keys for reselling generation inside your own product [S93].
- Tool names/schemas are not published on Suno's marketing pages; inspect the connected server's tools for current parameters [S105].
- Community observations from one Pro account: model label accepted `v6.1`; Max Mode Create cost 20 credits; `variety` 0–4; `negative_style` up to 1,000 chars; style/lyrics limits enforced with 400 errors rather than truncation; no Persona field; custom models via `custom_model_id`; MIDI upload remains Simple-mode + v6-wild only on MCP; downloads return signed URLs and spend one download credit per song; concurrent MCP calls over Streamable HTTP can fail ("rejected by transport") so send calls serially [S105]. These are one-account observations, not official docs.

## 2. Third-party API providers exposing v6.1 / v6.1-wild

> All providers below are **independent and unaffiliated with Suno** unless explicitly noted. Model names are **provider-specific**; you cannot assume a name from one provider works on another. Prices/credit mappings are as published on provider pages at research time and may change.

| Provider | v6.1 model parameter(s) | Endpoint / base | Auth | Async pattern | Published price / credits (v6.1 where stated) | Notable docs/limitations |
|---|---|---|---|---|---|---|
| **MusicAPI** (`musicapi.ai`) | `mv`: `sonic-v6-1`, `sonic-v6-1-wild` | `POST https://api.musicapi.ai/api/v1/sonic/create`; task: `GET /api/v1/sonic/task/{task_id}` | `Authorization: Bearer $MUSICAPI_KEY` | Returns `task_id`; poll task | **20 credits** per generation (`/create`, `/upload-cover`, `/mashup`, `/sample`), `/upload-extend` 15, `/replace-section` 15; polling free; failed upstream refunded | Same price as v6; webhook payloads carry upstream `chirp-v6.1`; no v6.1-mini [S110] |
| **TTAPI** (`ttapi.io`) | `mv`: `chirp-v6.1`, `chirp-v6.1-wild` (plus `chirp-v6`, `chirp-v6-wild`, `chirp-v6-mini`, `chirp-custom:{id}`) | `POST https://api.ttapi.io/suno/v1/music`; fetch endpoint/webhook | Header `TT-API-KEY` | Async job; `hookUrl` callback supported | **5 quota/task** = ~$0.05 (1 USD = 100 quota); `max_mode=true` **2×**; stems 10 quota; all stems 25 quota; music/speech/extend/cover/etc. 5 quota | Detailed schema; `custom` required; `gpt_description_prompt` ≤3,000 chars; lyrics ≤5,000; tags ≤1,000; title ≤80; duration 10–360; variety off/normal/high/extra/max; MIDI refs supported on v6-wild/v6.1/v6.1-wild [S111][S112] |
| **Kie.ai** (`kie.ai`) | `V6_1`, `V6_1_WILD` (plus `V6`, `V6_MINI`, `V6_WILD`) | `POST /api/v1/jobs/createTask` (task/job API) | API key from Kie.ai dashboard | Async jobs | **12 credits/request** (≈$0.06); Max Mode (Custom only) **24 credits** (≈$0.12); stems/WAV/MIDI/effects extra | Unified music API with many operations (lyrics, covers, extend, stems, MIDI, MV); max_mode doubles credits; custom-mode only per playground [S113] |
| **APIMart** (`apimart.ai`) | `version` (model `ai-music`): `v6.1`, `v6.1-wild` | `POST https://api.apimart.ai/v1/music/generations`; poll `GET /v1/music/tasks/{task_id}` | `Authorization: Bearer $APIMART_API_KEY` | `data[0].task_id`; poll every 5–10 s | Gold tier: **0.5 credits/gen** (~$0.05); Max 1.0 credits (~$0.10); inspo 0.68; stems_all 2.4; all operations listed with credits | Results kept 72 h; statuses `completed`/`failed`/`cancelled`; supports 30+ ops; `max_mode` billed 2× in custom mode; title ≤80, style ≤1,000, lyrics/prompt limits per mode [S114] |
| **reAPI** (`reapi.ai`) | `model: "suno-music"` + `version: "V6_1"` or `"V6_1_WILD"` (also 9 version-bearing ops) | `POST https://api.reapi.ai/v1/audio/generations`; poll `GET https://api.reapi.ai/v1/tasks/{id}` | `Authorization: Bearer YOUR_API_KEY` | Returns `{id, model, status:"processing"}`; poll every 1–2 s | **$0.066/request** (2 tracks, 66 credits at $0.001/credit); Max **$0.132**; rework $0.066; sounds $0.014 | Model operations: music, speech, sounds, extend, upload-cover, upload-extend, add-vocals, add-instrumental, mashup; high-detail schema; `variety` 0–4; `duration` 10–360; `max_mode` 2×; public URLs only [S117][S118] |
| **SunoAPI.org** | `model`: `V6_1`, `V6_1_WILD` (default `V6`; also `V6_WILD`, `V6_MINI`) | `POST https://api.sunoapi.org/api/v1/generate`; poll `GET /api/v1/generate/record-info?taskId=...` | `Authorization: Bearer YOUR_API_KEY` | `data.taskId`; `callBackUrl` optional | Credit packages: $5 = 1,000 credits; $50 = 10,000; $500 = 105,000; $1,250 = 275,000 | Status example `GENERATING`/`SUCCESS`; files retained 14 days; customMode + instrumental + model required; variety 0–4; maxMode 2×; MIDI refs supported by V6_1/V6_1_WILD/V6_WILD [S115][S116] |
| **APIXO** (`apixo.ai`) | `input.mode`: `V6_1`, `V6_1_WILD` (also `V6`, `V6_MINI`, `V6_WILD`) | `POST https://api.apixo.ai/api/v1/generateTask/suno`; poll `GET /api/v1/statusTask/suno?taskId=...` | `Authorization: Bearer YOUR_API_KEY` | `data.taskId`; states `processing`/`success`/`failed`; `resultJson` is JSON string with `resultUrls[]` | Not stated on docs page | Non-custom prompt 1–500 chars per overview; custom prompt 1–5,000; style ≤1,000; `max_mode` in Custom; MIDI supported on V6_1/V6_1_WILD/V6_WILD (customMode false, max_mode false) [S119] |
| **Suno-API.io** | `model`: `suno-v6.1`, `suno-v6.1-wild` (default `suno-v6`; `suno-v6-mini` available) | `POST https://www.suno-api.io/api/music/create`; poll `POST /api/music/query` | `Authorization: Bearer YOUR_API_KEY` | Returns two `song_id` values (`pending`); query endpoint | **CNY 0.6/run** (≈CNY 0.3/song), returns 2 tracks; top-up bonuses; failed generations refunded; unlimited MP3/WAV downloads | Synchronous request waits: most 1–3 s, ~10% >30 s, max ~230 s observed; unknown/retired names fall back to `suno-v6.1`; Remaster has `style_profile` natural/boost/clarity [S120][S105] |
| **BeatAPI** | Checked 2026-12-28: page lists `suno-v6`, `suno-v6-mini`, `suno-v6-wild` only | `POST https://api.beatapi.io/v1/audios/tasks` | Bearer | Task polling | $0.10/call (1–2 tracks); stems 12 = $0.42; WAV etc. | **No v6.1 listing observed** at research date [S121] |
| **Minu** | Checked: model id `suno/suno-v6` only | `POST https://api.minu.ai/v1/tasks` | Bearer | Task polling or webhook | $0.06/request | **No v6.1 listing observed** at research date [S122] |
| **RunAPI** (SDK) | SDK README lists v6 family variants (v6, v6-mini, v6-wild, Speech); no v6.1 variant page in README | RunAPI task API via SDK | RunAPI API key | Async tasks via SDK | Per variant page | Multi-language SDK (JS, Python, Ruby, Go, Java, PHP; Apache-2.0); verify v6.1 support in catalog before use [S125] |

## 3. Model parameter naming across providers

The same v6.1 / v6.1-wild models are exposed under very different field conventions:

| Provider | Field | Standard v6.1 value | Wild value |
|---|---|---|---|
| Suno UI / MCP | model label | `v6.1` | `v6.1-wild` |
| MusicAPI | `mv` | `sonic-v6-1` | `sonic-v6-1-wild` |
| TTAPI | `mv` | `chirp-v6.1` | `chirp-v6.1-wild` |
| reAPI | `version` (model `suno-music`) | `V6_1` | `V6_1_WILD` |
| SunoAPI.org | `model` | `V6_1` | `V6_1_WILD` |
| Kie.ai | model ID in task body | `V6_1` | `V6_1_WILD` |
| APIMart | `version` (model `ai-music`) | `v6.1` | `v6.1-wild` |
| APIXO | `input.mode` | `V6_1` | `V6_1_WILD` |
| Suno-API.io | `model` | `suno-v6.1` | `suno-v6.1-wild` |

### Upstream naming
- MusicAPI says webhook payloads carry the upstream name `chirp-v6.1`; TTAPI's `chirp-v6.1` naming matches that convention [S110][S111].
- **`chirp-v6-1` (hyphenated) is not used by any provider reviewed.**

## 4. Common request/response shapes

### 4.1 Typical generation request fields (provider-normalized)

| Concept | Common field names seen | Notes |
|---|---|---|
| Model | `model`, `mv`, `version` | See mapping above |
| Mode | `custom_mode` / `customMode` / `custom` (true = your lyrics; false = inspiration/description) | ReAPI/TTAPI snake_case; SunoAPI.org/APIXO camelCase |
| Prompt/description | `prompt`, `gpt_description_prompt`, `description` | Inspiration mode: idea (≤3,000 chars typically; APIXO says 1–500 for non-custom); Custom mode `prompt`/`lyrics` = sung words (≤5,000) |
| Lyrics | `lyrics`, `prompt` | `lyrics` takes priority over `prompt` in reAPI/SunoAPI.org |
| Style | `style`, `tags` | ≤1,000 chars |
| Exclude | `negative_tags`, `negativeTags` | ≤1,000 chars on v6 family |
| Title | `title` | 80 chars typical |
| Instrumental | `instrumental`, `make_instrumental` | Boolean |
| Vocal gender | `vocal_gender` (`m`/`f`), `vocalGender` (`Male`/`Female` in TTAPI, `m`/`f` elsewhere) | Bias, not guarantee |
| Style/audio/weirdness sliders | `style_weight`, `audio_weight`, `weirdness_constraint` / camelCase equivalents | 0–1, two decimals |
| Duration | `duration` | 10–360 s; custom mode only |
| Variety | `variety` | 0–4 int or off/normal/high/extra/max enum depending on provider |
| Max Mode | `max_mode` / `maxMode` | 2× credits; custom mode typically required |
| Persona/Voice | `persona_id`, `personaId`, `persona_model` | `style_persona` or `voice_persona`; cannot combine with custom model in some schemas |
| References | `image_urls`, `imageUrls` (≤5); `audio_urls`/`audioUrls` (≤10); `video_urls` (≤1); `midi_urls` (≤1); `reference_music_ids` (≤10) | Inspiration mode only; public URLs; no base64/data URIs on reAPI |
| Output format | `audio_format` (`mp3`/`m4a`/`wav`) | Default MP3 in most docs |
| Callback | `callBackUrl`, `hookUrl`, `callback_url` | Webhook delivery where supported |

### 4.2 Example request — TTAPI (full Custom-mode fields)
```bash
curl --request POST \
  --url https://api.ttapi.io/suno/v1/music \
  --header "TT-API-KEY: $TTAPI_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "custom": true,
    "mv": "chirp-v6.1",
    "title": "Harbor Lights",
    "tags": "indie pop, warm female vocal, 104 BPM, clear diction, acoustic guitar, soft drums",
    "negative_tags": "autotune, heavy distortion",
    "prompt": "[Verse: soft, close vocal]\nSalt on the window, lanterns low\n[Chorus: full band, layered harmonies]\nCarry me home where the harbor lights glow",
    "style_weight": 0.7,
    "weirdness_constraint": 0.4,
    "vocal_gender": "Female",
    "variety": "off",
    "duration": 180,
    "max_mode": false,
    "audio_format": "mp3"
  }'
```
Schema/source: [S111][S112]. Note TTAPI `variety` uses the enum `off|normal|high|extra|max`; `vocal_gender` uses `Male|Female`; `max_mode=true` doubles quota.

### 4.3 Example response wrapper — APIXO
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "taskId": "task_12345678",
    "state": "success",
    "resultJson": "{\"resultUrls\":[{\"audio_url\":\"https://file.apixo.ai/track1.mp3\",\"image_url\":\"https://file.apixo.ai/cover1.jpg\"},{\"audio_url\":\"https://file.apixo.ai/track2.mp3\",\"image_url\":\"https://file.apixo.ai/cover2.jpg\"}]}",
    "lyrics": "[Verse 1]\n...",
    "createTime": 1767965610929,
    "completeTime": 1767965700929,
    "costTime": 90000
  }
}
```
`resultJson` must be parsed as JSON; `resultUrls` is an array of objects with `audio_url`/`image_url` [S119].

### 4.4 Error/failure conventions
- reAPI error envelope: `{ "error": { "code", "message", "request_id" } }`; schema violations 400 with no charge; content moderation, invalid combos and upstream failures refunded [S117].
- APIMart: statuses `completed`, `failed`, `cancelled`; failed task error path [S114].
- APIXO: `state: "failed"` with `failCode`, `failMsg` [S119].
- MusicAPI/TTAPI/Kie.ai: failed tasks generally refunded; confirm each provider's current terms before relying on it [S110][S111][S113].

## 5. Credit mapping and pricing comparison

Third-party pricing is **not** Suno credits. Suno's own pricing is credits per plan (10 credits = two songs; Max Mode 2×). Providers map this to their own wallets:

| Provider | Unit | Approx. USD per standard 2-song generation | Max Mode | Notes |
|---|---|---|---|---|
| Suno (official) | credits | Included in plan: $10/mo Pro = 2,500 credits → 250 generations ≈ $0.04/gen at Pro; $30/mo Premier = 10,000 → 1,000 gen ≈ $0.03/gen | 2× (~20 credits) | Plus download limits and plan features [S5][S4] |
| MusicAPI | credits | 20 credits (USD value depends on credit pack) | Not separately stated on v6.1 page | Operation-specific credits [S110] |
| TTAPI | quota (100 = $1) | 5 quota ≈ **$0.05** | 2× → 10 quota ≈ $0.10 | Stems 10 quota; all stems 25 quota [S111] |
| Kie.ai | credits | 12 credits ≈ **$0.06** | 24 credits ≈ $0.12 | Custom-mode Max Mode only [S113] |
| APIMart | platform credits | 0.5 credits ≈ **$0.05** (Gold) | 1.0 credit ≈ $0.10 | Inspo 0.68 credits [S114] |
| reAPI | USD/credits ($0.001/credit) | **$0.066** (66 credits) | **$0.132** | Rework $0.066; sounds $0.014 [S117] |
| Suno-API.io | CNY | **CNY 0.6/run** | Not stated on homepage | ≈ CNY 0.3/song; unlimited downloads [S120] |
| BeatAPI / Minu | USD | $0.10 / $0.06 | n/a (no v6.1 listed) | Only v6 listed at research date [S121][S122] |

## 6. Limitations, risks and legal caveats

1. **Not official / no SLA.** All third-party services are independent; Suno has no support obligation for them. They can disappear, change pricing, or break when Suno changes its web payloads/auth [S93][S110][S117].
2. **Commercial rights are murky.** Suno's commercial-use rights attach to songs downloaded while subscribed via Suno's own platform/approved channels [S36][S42]. A vendor's shared account pool does not give your customers a clean chain of title [S93].
3. **Terms of Service risk.** Suno's ToS prohibits unauthorized access, scraping, circumventing protections, and using outputs to compete with Suno; self-hosted cookie scrapers may risk account suspension [S36][S93].
4. **Input/filter behavior differs.** Providers may have different moderation, upload filters, size limits, and parameter support (e.g., `max_mode` restricted to Custom mode; MIDI only Simple mode; title limits) [S117][S112][S119].
5. **Model fallbacks can mask mistakes.** Retired/unknown model names may silently map to `v6` or `v6.1` instead of erroring [S112][S120].
6. **Results expire.** Download outputs promptly (7–72 hours or 14 days depending on provider) [S114][S116][S125].
7. **Pricing/credit semantics differ.** Provider "credits"/"quota" are not Suno credits; map costs before budgeting [S111][S114].
8. **Feature gaps.** Some providers expose 20–30 operations (stem modes, voices, MIDI, visuals, etc.), others only basic generation; confirm the exact endpoint exists for your provider [S118][S113][S114].
9. **Data privacy/security.** Passing lyrics, voice samples, or commercial audio to an unaffiliated proxy carries privacy and IP risk; review each provider's terms and retention policy.

## 7. Open-source clients, SDKs and community tools

| Project | Type / stack | What it does | Caveats | Source |
|---|---|---|---|---|
| **gcui-art/suno-api** | Node/TypeScript, self-hosted; Playwright + 2Captcha + rebrowser patches | Implements Suno web creation API as REST: `/api/generate`, `/api/custom_generate`, `/api/generate_lyrics`, `/api/get`, `/api/get_limit`, `/api/extend_audio`, `/api/generate_stems`, `/api/get_aligned_lyrics`, `/api/concat`; OpenAI-compatible `/v1/chat/completions` | Requires your `SUNO_COOKIE` and a paid 2Captcha key; CAPTCHA/anti-bot fragility; not verified for v6.1; unofficial | [S123][S93] |
| **Suno-API/Suno-API** | Go, self-hosted via Docker/MySQL/SQLite | Unofficial Suno API supporting Inspiration/Custom/Continuation, OpenAI-compatible interface, task persistence | Requires `SESSION_ID`/`COOKIE`; unofficial; commercial use/legal caveats; MIT license | [S124] |
| **runapi-ai/suno-sdk** | SDK packages for JS, Python, Ruby, Go, Java, PHP (Apache-2.0) | Typed client for RunAPI's Suno endpoints: text-to-music, speech, lyrics blending, cover, extend, stems, custom voice, task polling, uploads | SDK for a **third-party paid gateway** (RunAPI), not direct Suno API; v6.1 availability not listed in README | [S125] |
| **Provider web consoles/SDKs** | Hosted | MusicAPI, TTAPI, Kie.ai, APIMart, reAPI, SunoAPI.org, APIXO, Suno-API.io each provide dashboards, API keys, docs, and in some cases Python/Node examples | Same risks as third-party APIs above | [S110]–[S120] |
| **Community prompt/tooling repos** | Markdown/skills | e.g., `bitwize-music-studio/claude-ai-music-skills` (prompting guidance), `zarlor/suno-band-manager` (platform reference/skills) | Community-maintained, not official; verify claims | [S105][S106] |

> Note: `worthable/suno-sdk` was referenced in search results but its README URL returned 404 at research time; it is not documented here as current.

## 8. Which route to choose

| Goal | Recommended route | Why |
|---|---|---|
| Personal songs inside Claude/ChatGPT/Gemini/Cursor | **Official Suno MCP** | Official, OAuth, uses plan credits, saves to Library, no key [S26][S29] |
| Self-hosted personal scratchpad / automation | Open-source wrapper only if you accept ToS/ban/maintenance risk | Cookie/CAPTCHA automation is fragile and unofficial [S123][S93] |
| Prototype app / internal pipeline needing an HTTP key | Third-party API with clear model mapping and refund policy | Fast to integrate; no SLA; not for regulated/commercial production without legal review [S93] |
| Commercial SaaS / customer-facing product | **Wait for official Suno partner API**; keep Suno generation out of the production path until partner access is granted | Clean licensing, SLAs, support; unofficial wrappers put commercial rights, privacy and uptime at risk [S93][S74] |

---
Cross-links: [`01-models-and-access.md`](01-models-and-access.md) · [`03-generation-pipeline.md`](03-generation-pipeline.md) · [`06-comparisons-and-feedback.md`](06-comparisons-and-feedback.md) · [`sources.md`](sources.md)
