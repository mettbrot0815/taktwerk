# Generation Pipeline

Last researched: 2026-12-28

## 1. End-to-end flow (consumer app)

```mermaid
flowchart TD
    A[Idea / brief / lyrics / reference] --> B{Mode}
    B -->|Simple| C[Prompt + optional media refs]
    B -->|Custom/Advanced| D[Lyrics + Style + Exclude + controls]
    B -->|Sounds / Speech / Spin| Z[Alternative generators]
    C --> E[Pick v6.1 or v6.1-wild]
    D --> E
    E --> F[Create: spend 10 credits standard; 2x for Max Mode]
    F --> G[Job queued / generated]
    G --> H[Two takes returned]
    H --> I{Evaluate both takes}
    I -->|discard| F
    I -->|keeper| J[Refine]
    J --> K[Edit Lyrics / Replace Section / Song Editor / Remaster]
    J --> L[Cover / Extend / Mashup / Sample / Inspo]
    J --> M[Get Stems / Open in Studio / DAW]
    K --> M
    L --> M
    M --> N[Export MP3/WAV/stems/MIDI/MP4]
```

### Stage detail

| Stage | What happens | Key facts |
|---|---|---|
| **1. Brief** | Choose Simple, Custom/Advanced, Sounds, Speech (or Spin on mobile) | Simple accepts description + references; Advanced exposes lyrics/style/exclude/sliders [S55][S51][S115] |
| **2. Model** | Select `v6.1` or `v6.1-wild` (paid) in model picker | Selection persists; free accounts are limited to `v6-mini` [S72][S6] |
| **3. Conditioning** | Optional audio/image/video/MIDI uploads; Persona/Voice/Custom Model; Inspo playlist | Images/video add credit cost; MIDI currently Simple-mode only on web [S4][S7][S10][S11] |
| **4. Submit** | Create button / API job creation | Standard: **10 credits → 2 takes**; Max Mode 2×; paid priority queue supports up to 10 concurrent generations; Free uses a shared queue (4) [S4][S5][S7] |
| **5. Generate** | Asynchronous job | App shows progress; public API wrappers expose task IDs and status polling [S110][S117][S115][S119] |
| **6. Audition** | Two takes (variations) returned | Listen to both; check vocal clarity, cue placement, ending (last 10–30 s), structure [S105] |
| **7. Refine** | Targeted edits or regenerate | Edit Lyrics, Replace Section, Song Editor, Remaster; or new prompt/takes [S52][S60][S61][S62] |
| **8. Transform** | Cover, Extend, Mashup, Sample, Inspo, Add Vocals/Instrumental | Each is a separate operation with its own credit/plan behavior [S57][S59][S63][S67] |
| **9. Finish** | Stems, Studio, DAW, downloads | Stems cost credits; Studio needs Premier/Platinum; downloads are metered per song [S21][S18][S40][S39] |

## 2. Two takes, credits, and queues

- Every standard Create produces **two songs** for **10 credits** (5 credits per returned take), unchanged from v6 and prior pricing [S4][S7].
- **Max Mode** doubles credit consumption (≈20 credits for two songs) [S112][S117][S105].
- **Concurrency:** Free plan allows 4 concurrent generations in a shared queue; paid plans allow up to 10 concurrent in a priority queue [S5].
- **Takes vary by design.** Even with identical settings, the two takes can differ more than a small prompt tweak does [S105]. Use one generation as a pair; change one variable between generations.
- **Explore/commit pattern:** draft with standard mode (or `v6.1-wild`), then spend Max Mode on the final configuration [S86][S105].

## 3. Asynchronous job model

### 3.1 Consumer app
The consumer UI does not officially publish task IDs or status strings. In practice it shows a queue and progressive generation; two takes arrive when the job completes. Public docs from Suno's MCP and from third-party wrappers reveal the async pattern used beneath most integrations [S26][S117][S110].

### 3.2 Common async contract (third-party providers)

| Provider | Submit | Poll | Status values (documented) |
|---|---|---|---|
| **MusicAPI** | `POST https://api.musicapi.ai/api/v1/sonic/create` → `{ "message": "success", "task_id": "..." }` | `GET /api/v1/sonic/task/{task_id}` | Poll until complete; failed upstream task refunded (page) [S110] |
| **reAPI** | `POST https://api.reapi.ai/v1/audio/generations` → `{ "id": "task_...", "status": "processing", ... }` | `GET https://api.reapi.ai/v1/tasks/{id}` | `processing` → `completed` or `failed`; failed/refunded; poll every 1–2 s [S117][S118] |
| **SunoAPI.org** | `POST https://api.sunoapi.org/api/v1/generate` → `data.taskId` | `GET /api/v1/generate/record-info?taskId=...`; optional `callBackUrl` | `GENERATING`, `SUCCESS`, etc. (docs example) [S115][S116] |
| **APIMart** | `POST https://api.apimart.ai/v1/music/generations` → `data[0].task_id` | `GET /v1/music/tasks/{task_id}` | `completed`, `failed`, `cancelled` (example); results kept 72 hours [S114] |
| **TTAPI** | `POST https://api.ttapi.io/suno/v1/music` | Fetch endpoint per product (e.g., `/suno/v2/fetch`) or `hookUrl` webhook | Async job; failed/refund behavior documented per provider [S111][S112] |
| **APIXO** | `POST https://api.apixo.ai/api/v1/generateTask/suno` → `data.taskId` | `GET /api/v1/statusTask/suno?taskId=...` | `processing`, `success`, `failed`; `resultJson` is a JSON **string** containing `resultUrls[]` [S119] |
| **Suno-API.io** | `POST https://www.suno-api.io/api/music/create` → two `song_id` values with `pending` | `POST /api/music/query` with the IDs | `pending` → `completed`; request can take up to ~230 s worst observed [S120] |
| **Kie.ai** | `POST https://kie.ai/api/v1/jobs/createTask` | Job/task polling | Async job; page documents task API and many operations [S113] |
| **Suno MCP** | Tool calls inside an MCP client (e.g., `audio-create`) | MCP handles waiting/status; tool names/availability depend on account | OAuth, no API key; songs save to Suno Library [S26][S29][S105] |

### 3.3 Request/response shape examples (third-party)

**MusicAPI (v6.1 / v6.1-wild):**
```bash
curl https://api.musicapi.ai/api/v1/sonic/create \
  -H "Authorization: Bearer $MUSICAPI_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "custom_mode": false,
    "gpt_description_prompt": "a warm indie folk song about coming home",
    "mv": "sonic-v6-1"
  }'

# -> { "message": "success", "task_id": "..." }

curl https://api.musicapi.ai/api/v1/sonic/task/$TASK_ID \
  -H "Authorization: Bearer $MUSICAPI_KEY"
```
The same page lists operation costs (credits): `/sonic/create` 20, `/upload-cover` 20, `/upload-extend` 15, `/mashup` 20, `/sample` 20, `/replace-section` 15; polling free; failed upstream tasks refunded. It also states v6.1 generation is the same price as v6 and returns two songs [S110].

**reAPI (v6.1, Custom mode):**
```bash
curl https://api.reapi.ai/v1/audio/generations \
  -H "Authorization: Bearer $REAPI_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "suno-music",
    "version": "V6_1",
    "custom_mode": true,
    "instrumental": false,
    "title": "Harbor Lights",
    "style": "indie pop, warm female vocals, 104 BPM",
    "lyrics": "[Verse]\nSalt on the window, lanterns low\n[Chorus]\nCarry me home where the harbor lights glow",
    "variety": 0,
    "max_mode": false
  }'
```
Poll `GET https://api.reapi.ai/v1/tasks/{id}`; success returns `output.audio_urls[]` and `output.tracks[]` (id, url, title, duration, tags, lyrics). Save `tracks[].id` for follow-up operations (`audio_id`) [S117].

**SunoAPI.org (status check):**
```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "taskId": "suno_task_abc123",
    "status": "SUCCESS",
    "response": {
      "data": [
        { "id": "audio_123", "audio_url": "https://example.com/generated-music.mp3", "title": "Generated Song", "tags": "folk, acoustic", "duration": 180.5 }
      ]
    }
  }
}
```
[S115]

### 3.4 Integration gotchas
- **Polling is free** on reAPI and MusicAPI; some providers charge only completed tasks and refund failures [S117][S110][S114].
- **Results expire.** APIMart keeps results 72 hours; SunoAPI.org docs state generated files retained 14 days; RunAPI tells users to download within 7 days. Copy audio to durable storage immediately [S114][S116][S125].
- **Requests can be slow.** Suno-API.io documents synchronous submission waits: most return in 1–3 s, ~10% exceed 30 s, longest observed ~230 s; set client timeout ≥300 s and check history before retrying [S120].
- **Webhooks** are supported by several providers (`callBackUrl`, `hookUrl`, `callback_url`) [S115][S112][S119].
- **Idempotency:** Suno MCP `audio-create` requires an `idempotency_key` (1–255 chars); retrying the same key returns the original job rather than double-charging (community observation) [S105].
- **Model fallbacks:** Some providers map retired model names to v6 or v6.1 rather than rejecting them (e.g., TTAPI maps retired names to `chirp-v6`, Suno-API.io falls back to `suno-v6.1`). Don't rely on fallback silently [S112][S120].
- **Upstream naming:** MusicAPI notes task responses report `sonic-v6-1` while webhook payloads carry upstream name `chirp-v6.1` [S110].

## 4. Publicly discussed "under the hood" information

> This section records only public statements. No architecture, parameter counts, training-set composition beyond vendor statements, or speculative internals are asserted.

| Topic | Public information | Source |
|---|---|---|
| Model family | v6.1 is built on the same foundation as v6; a point improvement, not a new generation | [S3] |
| Training/partnerships | v6 family developed with Warner Music Group, BMG and Believe; Suno CPO said v6 was "trained entirely from scratch, from the ground up," on licensed partner material, user data and internal R&D, excluding UMG and Sony recordings | [S13][S80][S86] |
| v6.1 tuning | Suno says it tuned the model to reduce audio degradation, improve vocal pronunciation/instrument clarity, hold quality through long songs, isolate stems cleaner, and follow long prompts, MIDI, bracket cues and duets | [S1][S2][S3] |
| Staff characterization | A Suno staff comment said v6.1 is "not an entirely new model… we did fine tune the model to help reduce audio degradation" and suggested starting with shorter prompts, then adding | [S105] |
| Stem separation | v6.1 announcement introduces an updated stem separation model producing higher-quality stems with less bleed | [S1][S2] |
| Prompt handling | Variety slider "adjusts and updates your style prompts"; at 0 the style tags are retained as written | [S7][S117] |
| App architecture hints | Asynchronous generation; two takes per request; credits debited at submission; region-gated Voices verification; upload filtering for copyrighted material; watermark/fingerprint/metadata clauses in ToS | [S4][S26][S30][S69][S36] |
| Provenance/watermarking | ToS prohibits removing/altering fingerprints, watermarks or metadata; Suno has stated it appends provenance/status info. Exact technology is not detailed in the official pages reviewed (third-party reporting mentions durable audio watermarking + C2PA Content Credentials) | [S36][S86] |
| Visuals model | "H3 Move," based on MiniMax H3, self-hosted by Suno | [S71] |

**Not public:** v6.1 model architecture, parameter counts, training-data inventory, audio codec internals, exact inference pipeline, or stem-model architecture. Any such claims elsewhere should be treated as speculation.

## 5. Remix, cover, extend, mashup, sample, section edit, persona, style transfer, continue

| Capability | What it does | How to invoke | Credits / plan notes | Evidence / caveats |
|---|---|---|---|---|
| **Cover** | Re-performs a song in a new style while keeping melody/lyrics/structure (ideally) | Song menu → Remix/Edit → Cover; or drag song into Create → Cover | Standard generation credits; Max Mode recommended for staying close | Covers may drift in melody, lyrics, arrangement or singer assignment; several v6.1 reports of ending static on Covers [S57][S88][S105] |
| **Extend / Continue** | Adds music from a chosen point; "Get Whole Song" stitches original + extension | Song menu → Remix/Edit → Extend; drag marker; add lyrics/style | Generation credits; Max Mode optional | Useful beyond 8-min limit; verify seams; don't extend deep into an instrumental tail if lyrics remain [S59][S105] |
| **Mashup** | Blend two songs / sources | Song menu → Remix/Edit → Mashup | Generation credits | Mixing rights: remixes of others' songs not commercial-usable [S57][S45] |
| **Sample** | Use a slice/segment as the jumping-off point for a new song | Song menu → Use as Sample / Remix menu | Generation credits | Also natural-language sampling in v6+ Simple mode [S7][S57] |
| **Inspo** | Generate a new song in the style of a playlist | Create → Custom → `+ Inspo`; or playlist Inspire button | Paid plan feature | Use 3–5 songs for control [S63][S5] |
| **Replace Section** | Regenerate a highlighted section (10–30 s) with changed lyrics/prompt; returns 2 section versions then a full song | Song menu → Edit → Replace Section; or Song Editor Quick Replace | Paid feature; credit cost varies | Best for local fixes; larger/structural edits can alter surrounding audio [S60][S61][S86] |
| **Song Editor** | Section-level editing: move sections, quick replace, add sections, fade in/out, crop, split, lyrics edits | Song page editor | Paid | Deterministic path for trims/section swaps [S61] |
| **Edit Lyrics** | Regenerate song with changed lyrics while designed to keep melody/vocals/arrangement; saves a new version | Song menu → Edit → Edit Lyrics (web); or Create → attached song → Edit Lyrics | New generation; original unchanged | Added 2026-12-07; other aspects may still sound slightly different [S52][S53] |
| **Remaster** | Creates variations focused on mix/production polish, not rewriting | Create/Remix menu → Remaster; choose model + variation strength | Generation credits | Official: Subtle/Normal/High variation strength; third-party API exposes style profiles `natural`/`boost`/`clarity` + variation category [S62][S105] |
| **Add Vocals / Add Instrumental** | Add vocals to an instrumental or accompaniment to a cappella | Song menu → Remix → Add Vocals / Add Instrumental | Pro/Premier/Platinum | Beta-origin features; Audio Strength/Audio Influence controls adherence [S67][S5] |
| **Persona** | Reusable style/vibe character from a song | Song menu → Create → Make Persona; select in Create | Paid; inside Voices menu | Not officially named for v6.1; APIs support `persona_id` [S33][S31][S117] |
| **Custom Model** | Personalized model trained on your tracks | Model picker → Create Custom Model | Pro+; up to 3; ≥6 songs; 2–5 min training | Runs on latest v6 generation; v6.1 applicability unclear [S34][S35] |
| **Voice** | Use your own singing voice | Create → Add Voice → upload/record + verification | Pro/Premier included; limited Free; 18+, region-limited | Mixed consistency reports on v6.1; early verification required [S30][S32][S105] |
| **Style transfer** | Transfer style of one song onto another (e.g., Cover/Remaster with source audio) | Cover or Remaster workflows | Max Mode recommended | Suno explicitly lists style transfer as a Max Mode use case [S7] |
| **Spin** | Continuous stream of newly generated songs shaped by ingredients; can spin your song/playlist/album into new directions | Mobile app → Spin; pick preset or Start Spin on a song/playlist | Separate monthly Spin allowance; no song credits | Mobile-only (v1.101+); saved songs/History; changes affect upcoming songs, not current [S24][S25] |

## 6. Duets and timing

- **What Suno claims:** v6.1 follows bracketed instructions better, helping "two voices… pick up where they are supposed to" [S2]; v6.1 FAQ repeats "better duets" [S3].
- **What is documented:** No duet syntax, label grammar, or timing guarantees [S100].
- **What testers saw:** one first-week user got close to line-by-line duet control with some drift; Covers did not preserve assignments as reliably as fresh generations [S88][S105]. Community synthesis: cue-following improved (17 supporting vs 6 dissenting users) but not universal [S105].
- **Practical duet recipe:** see [`02-prompting-and-inputs.md` §4.3](02-prompting-and-inputs.md#43-duets-and-vocal-handoffs) and [`09-prompt-examples.md`](09-prompt-examples.md).

## 7. How inspiration media affects output

| Input | Claimed / observed effect | Practical notes |
|---|---|---|
| **Image** | Conditions mood/vibe; "turn anything into a song" [S4] | Mood board, not a spec; pin genre/instrumentation with text [S86] |
| **Video** | Conditions music on visual content/mood [S4][S7] | Maximum ~241 s per video via API; credit cost rises with media count [S117][S7] |
| **Audio upload** | Conditions melody/timbre/style; can "build a full composition around" a hum/riff/verse [S4] | Use Audio Influence to control adherence; upload filters may block content [S49][S69] |
| **MIDI** | Shapes exact notes/timing ("bones of the song"); prompt shapes instrumentation/arrangement [S10][S11] | Say whether to follow exactly or develop a motif; v6.1 condition improved [S2] |
| **Songs/playlists** | Inspo extracts vibe/mood/tempo/instrumentation; Sample/Mashup use actual audio | Playlist 3–5 songs; remixes of others' songs lack commercial rights [S63][S45] |
| **Voice/Persona** | Applies vocal/style identity; Audio Influence affects strength | Voices work best from clean acapella; verification prevents unauthorized voices [S30] |

---
Cross-links: [`02-prompting-and-inputs.md`](02-prompting-and-inputs.md) · [`04-stems-studio-export.md`](04-stems-studio-export.md) · [`05-third-party-apis.md`](05-third-party-apis.md) · [`06-comparisons-and-feedback.md`](06-comparisons-and-feedback.md)
