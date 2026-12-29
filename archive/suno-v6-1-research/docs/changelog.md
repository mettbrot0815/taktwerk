# Research Log & Documentation Changelog

Last researched: 2026-12-28

This file is both the **version history of this documentation set** and the **research log** for the v6.1 investigation. It records when the research was performed, what changed in the docs, and the observable version history of Suno's v6 family from launch to the research cut-off.

> Scope note: this is a research snapshot dated **2026-12-28**. Suno ships quickly and without a fixed changelog cadence; verify anything plan-, credit-, or availability-sensitive in the live product before relying on it.

---

## 1. Research plan

### Objective
Build a source-grounded, end-to-end reference for the **Suno v6.1 / v6.1-wild song creation pipeline** (released 2026-12-14): model access, prompting and inputs, generation flow, post-production, third-party APIs, independent performance evidence, legal notes, feature matrices, examples, glossary, and sources.

### Method
1. **Official sources first** — suno.com release notes, blog, product pages, pricing, Help Center, Terms of Service.
2. **Cross-check claims** — independent reviews, hands-on comparisons, community synthesis, and third-party API documentation.
3. **Date and grade every time-sensitive claim** — distinguish *official*, *third-party/independent*, *community/observed*, and *unverified*.
4. **Do not reverse-engineer private APIs or generate songs** — strictly public information; no account credentials or private endpoints used.
5. **Write progressively** — keep terminology and citations consistent via numeric source IDs (`[S#]` → `sources.md`).
6. **Self-review** — internal link check, required "Last researched" header, citation resolution, terminology consistency.

### Information quality labels used in these docs
| Label | Meaning |
|---|---|
| **Official** | Stated on a Suno-owned page (suno.com, help.suno.com, platform.suno.com). |
| **Third-party** | Independent publication, test, or vendor API documentation; not affiliated with Suno. |
| **Community** | User reports or community-maintained synthesis (e.g., r/SunoAI aggregates). Anecdotal unless sample size is stated. |
| **Unverified** | Repeated claim we could not confirm in a primary source, or sources conflict. |

---

## 2. Documentation changelog

| Date | Version | Change |
|---|---|---|
| 2026-12-28 | 1.0.0 | Initial full release of the documentation set: `00`–`09`, `sources.md`, `glossary.md`, `changelog.md`, root `README.md`, `.gitignore`, and `scripts/check_docs.py`. Research window: 2026-12-28. |
| 2026-12-28 | 1.1.0 | Added `site/` — a self-contained 11-slide presentation website with interactive model chooser, claims-vs-evidence scorecards, pipeline steps, prompt lab, API provider switcher, credit calculator, and curated sources. No external dependencies. |

### Planned follow-ups (not done here)
- Re-verify live credit costs and plan line-ups after any post-holiday product update.
- Re-run the link checker against external URLs periodically (links age; price/plan pages change).
- Add independent v6.1 audio measurements once a credible public benchmark exists (none published by Suno as of 2026-12-28).

---

## 3. Suno v6-family and related product history (2026-09-09 → 2026-12-28)

Dates below are publication dates on Suno's release notes/blog unless marked otherwise.

### 3.1 Models and platform

| Date | Event | Why it matters to the v6.1 pipeline | Source |
|---|---|---|---|
| 2026-08-10 | New ToS and download-policy announcement; effective **2026-09-03** | Commercial rights tied to paid downloads; Free 7 lifetime trial downloads; Pro 20/mo, Premier 60/mo; Studio exports exempt; watermark/fingerprint clauses. | [S37], [S36], [S38] |
| 2026-09-03 | ToS + download caps take effect | Governs commercial use of v6.1 outputs. | [S36] |
| 2026-09-09 | **v6 family launches**: `v6`, `v6-wild`, `v6-mini`; all pre-v6 models retired | Foundation for v6.1; v6 stays selectable after Dec 14. | [S12], [S13], [S7] |
| 2026-09-17 | Studio MIDI improvements (faster/more accurate audio↔MIDI) | Feeds the Studio 2.x workflow. | [S14] |
| 2026-10-01 | **Speech (beta)** launches | Separate spoken-word generation mode; all plans. | [S14], [S66] |
| 2026-10-05 | **Albums** launch | Library/publishing feature. | [S14] |
| 2026-10-08 | Studio timing, clip stretch, fade curves | Studio iteration. | [S14] |
| 2026-10-15 | Shareable Workspaces (Pro/Premier), shareable Custom Models (Premier) | Collaboration features. | [S14] |
| 2026-10-23 | iOS updates (iPhone Duo, AirPlay) | Mobile parity. | [S14] |
| 2026-10-28 | **Suno MCP (beta)** + developer API sign-in portal spotted | Official AI-assistant connector; developer API remains partner beta. | [S14], [S26], [S81], [S74] |
| 2026-10-29 | Studio UI updates; Studio Chat | Studio workflow. | [S14] |
| 2026-11-04 | **MIDI upload in Create** (Simple mode, desktop web, Pro/Premier; v6-wild at launch) | New conditioning modality; v6.1 later improves MIDI following. | [S11], [S10] |
| 2026-11-06 | Daily Song Challenge (mobile) | Mobile feature. | [S14] |
| 2026-11-13 | **Bridge (beta)** (Ableton Live 12+, macOS, Premier; 10 credits/generation) | DAW integration. | [S69] |
| 2026-11-17 | **Visuals** (video/image generation, separate Visual credits) | Non-song media pipeline; H3 Move model per FAQ. | [S14], [S71] |
| 2026-11 | **Platinum plan** introduced ($120/mo or $100/mo annual; 15,000 song credits, 20,000 visual credits, 120 downloads) | New top tier; v6.1 available on it. | [S5], [S80] |
| 2026-12-02 | Remix: Holiday Classics (40+ public-domain songs, all plans) | Official public-domain remix pool eligible for commercial use with paid download credit. | [S14], [S45] |
| 2026-12-07 | **Edit Lyrics** (web) | New lyric-editing flow designed to keep melody/vocals/arrangement; saves a new version. | [S53], [S52] |
| 2026-12-07 | "Promoting Human Artistry" principles; Liner Notes + human-authored badge announced | Legal/positioning context; features not yet live as of 2026-12-22 per community check. | [S70], [S105] |
| 2026-12-14 | **v6.1 + v6.1-wild release**; cleaner stems; rolling out to all paid plans | Subject of this documentation set. | [S1], [S2], [S3], [S4] |
| 2026-12-17 | **Spin** launches (iOS/Android app v1.101+; monthly allowance separate from song credits) | Mobile-only real-time reshaping workflow. | [S24], [S25] |
| 2026-12-21 | **Studio 2.1**: Video Tracks, Vocal Tune, Actions (Premier/Platinum) | Latest Studio update in research window. | [S15], [S16], [S17] |
| 2026-12-22 | Community first-week synthesis of v6.1 reports (Dec 15–22) | Used for user-feedback section; community-grade evidence. | [S105] |
| 2026-12-28 | **Research cut-off for this documentation** | — | — |

### 3.2 Model matrix over time

| Model | Launched | Status at 2026-12-28 | Access | Position |
|---|---|---|---|---|
| `v6.1` | 2026-12-14 | Current | Pro / Premier / Platinum | Precision; follows detailed prompts, MIDI and production cues; cleaner sound and stems. |
| `v6.1-wild` | 2026-12-14 | Current | Pro / Premier / Platinum | Same v6.1 improvements + wider melodic variation; fringe genres/exploration. |
| `v6` | 2026-09-09 | Still selectable | Pro / Premier / Platinum | Original flagship; kept for comparison/legacy workflow. |
| `v6-wild` | 2026-09-09 | Still selectable | Pro / Premier / Platinum | Original exploratory model. |
| `v6-mini` | 2026-09-09 | Current | All plans incl. Free | Fast, efficient free model. |
| `v6.1-mini` | — | Does not exist | — | Confirmed absence per third-party API + community. |
| Pre-v6 (`v5.5`, `v5`, `v4.5*`, etc.) | Before 2026-09-09 | Retired for new generations | — | Existing songs playable/shareable; new remixes/covers/extensions run on current models. |

---

## 4. Research verification notes

- **No published v6.1 benchmarks**: Suno's launch post and video/audio pages contain no quantitative tests; TNW and other outlets noted this explicitly. All quality claims are therefore a mix of vendor claims and small independent listening tests.
- **Character limits are not officially documented**: The 1,000-char Style / 1,000-char Exclude / 5,000-char Lyrics limits are measured from the live UI and repeated by multiple independent guides and API docs; treat as observed, not contractual. Title limits conflict (80 in most APIs; 256 in one MCP schema observation).
- **Voices FAQ is stale**: `help.suno.com/en/articles/11362433` still references v5.5, while the Voices product page, pricing page, MCP help, and third-party API docs describe broader v6-family support. This is flagged wherever it matters.
- **Custom Model sharing conflicts**: `suno.com/custom-models` says models cannot be shared; a Help Center article and Oct 15 release note say Premier can share with up to 10 people. Flagged as conflicting.
- **Free upload limit conflict**: Current pricing page says Free can upload up to 8 min and paid up to 30 min; an older Help Center article still says Free 60 s / paid 8 min. Treated pricing page as current.
- **Standard export technical specs are not published by Suno**: Studio export is officially 32-bit/48 kHz WAV (plus MP3/MIDI/MP4); bitrate/sample-rate claims for standard MP3/WAV downloads come from third-party analyses and are marked unverified.
- **Third-party API model names differ by provider** and are documented with explicit provider attribution in `05-third-party-apis.md`.

---

## 5. Files in this documentation set

| File | Purpose |
|---|---|
| `README.md` | Entry point and guide to the docs |
| `docs/00-overview.md` | Executive summary + quick start |
| `docs/01-models-and-access.md` | Models, tiers, credits, limits, rollout |
| `docs/02-prompting-and-inputs.md` | Modes, prompting, cues, MIDI, media inputs, controls, limits |
| `docs/03-generation-pipeline.md` | End-to-end flow, async model, editing/remix tools, duets, architecture hints |
| `docs/04-stems-studio-export.md` | Stem separation, Studio, export, loudness/mastering |
| `docs/05-third-party-apis.md` | Unofficial APIs, MCP, provider parameter mapping, open-source tools |
| `docs/06-comparisons-and-feedback.md` | Official claims vs independent evidence; complaints; when to pick which model |
| `docs/07-best-practices.md` | Practical playbook derived from evidence |
| `docs/08-feature-matrix.md` | Comprehensive feature/capability matrix |
| `docs/09-prompt-examples.md` | Curated, annotated prompt examples |
| `docs/sources.md` | Full source list (`S#` IDs) |
| `docs/glossary.md` | Key terms |
| `docs/changelog.md` | This file: research log + version history |
| `site/` | Interactive 11-slide presentation website (`index.html`, `styles.css`, `app.js`, `favicon.svg`) |
