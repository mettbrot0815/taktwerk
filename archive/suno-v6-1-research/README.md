# Suno v6.1 Song Creation Pipeline — Research Pack (2026-12-28)

> **Historical research only — not the Taktwerk product and not supported
> guidance (banner added 2026-12-29).** This pack documents unofficial
> third-party "Suno APIs", wrappers and community claims for research; Taktwerk
> ships **no API client and no keys**, does not endorse or support those
> providers, and is not affiliated with Suno, Inc. Prices, models, endpoints and
> provider availability change; verify official Suno sources before spending.
> The pack is not shipped in the skill package; the shipped references remain
> the product source.

**Last researched:** 2026-12-28

**Focus:** Suno v6.1 and v6.1-wild (released 2026-12-14), from idea → finished track → export, plus third-party APIs, independent tests, legal notes, and prompt examples.

**Status:** docs-only research pack for agents working on Taktwerk. It does **not** change `skills/taktwerk/`, `SKILL.md`, its manifest or its version. For shipped skill behaviour, `skills/taktwerk/references/suno.md` and `docs/field-notes-v6.1.md` remain authoritative where they differ from this broader snapshot.

This folder is a self-contained, source-grounded research pack. It is **research and documentation only** — no songs were generated for it, no copyrighted audio is included, and the project is **not affiliated with or endorsed by Suno, Inc.**

---

## Why this exists

Suno's v6.1 release is an incremental update on v6 with a lot of vendor claims (clearer vocals, better endings, cleaner stems, better prompt/MIDI/duet adherence) and very little published measurement. At the same time, the surrounding workflow has grown large: Simple vs Custom modes, production cues, MIDI and media conditioning, Variety, Max Mode, Edit Lyrics, Replace Section, Cover/Extend/Mashup/Sample, stem separation, Studio 2.1, Bridge, Voices/Personas, MCP, and a crowd of unofficial third-party APIs with conflicting model names.

These docs consolidate official sources, independent tests, community sentiment, and provider documentation into one dated reference so you can make decisions and cite sources. They complement Taktwerk's own v6.1 field notes and skill references; they are not a replacement for Taktwerk's tested rules.

---

## Interactive presentation site

A self-contained, presentation-style website lives in [`site/`](site/index.html). It turns the research into **11 visual slides** with no external fonts, libraries, or network calls:

- keyboard / dot / overview navigation (`←` `→`, `O` for slide overview, `Esc` to close)
- **model chooser** (pick a job → recommended model + settings)
- **claims vs. ears** scorecards and first-week sentiment chart
- clickable **7-stage pipeline**
- **prompt lab** with four copy-ready presets (pop, duet, punk, ambient)
- **API reality** provider switcher with model-parameter translation and request snippets
- **session budget calculator** (credits remaining per plan)
- field rules and curated source cards

Serve it from the repository root so links to `docs/` work (no install needed):

```bash
python -m http.server 8000
# open http://localhost:8000/archive/suno-v6-1-research/site/
```

Or open `archive/suno-v6-1-research/site/index.html` directly in a browser (all features work from `file://`; clipboard copy may require the local server in some browsers).

## Documentation map

| File | What's inside |
|---|---|
| [`docs/00-overview.md`](docs/00-overview.md) | Executive summary, 30-second answers, quick start, top 10 rules |
| [`docs/01-models-and-access.md`](docs/01-models-and-access.md) | Model identifiers, v6→v6.1 lineage, plan tiers, credit costs, length/field limits, rollout, conflict registry |
| [`docs/02-prompting-and-inputs.md`](docs/02-prompting-and-inputs.md) | Simple/Advanced/Sounds/Speech modes, field limits, style/lyrics/cues, duets, Exclude, sliders, Variety, Max Mode, MIDI/audio/image/video inputs, Personas/Voices/Custom Models, v6 vs v6.1 differences |
| [`docs/03-generation-pipeline.md`](docs/03-generation-pipeline.md) | End-to-end flow diagram, two takes/queues, async task contracts, request/response examples, architecture hints (public only), remix/cover/extend/edit tools, duets, inspiration effects |
| [`docs/04-stems-studio-export.md`](docs/04-stems-studio-export.md) | Stem modes/costs/quality, Studio 2.1 feature set, export formats/quotas, loudness & mastering guidance, DAW/Bridge workflow |
| [`docs/05-third-party-apis.md`](docs/05-third-party-apis.md) | Official API status, Suno MCP, 8+ third-party providers, model parameter names, endpoints/auth/request/response shapes, credit mapping, risks, open-source clients |
| [`docs/06-comparisons-and-feedback.md`](docs/06-comparisons-and-feedback.md) | Official claims vs independent evidence, detailed tests, first-week community sentiment, model comparison/chooser, remaining limitations, evidence gaps |
| [`docs/07-best-practices.md`](docs/07-best-practices.md) | Practical playbook: budgeting, prompting, duets, MIDI, endings, covers, troubleshooting, release checklist, use-case recipes |
| [`docs/08-feature-matrix.md`](docs/08-feature-matrix.md) | Plan × feature, Create form, model × capability, Studio, web vs mobile, access route × v6.1, export/download matrices |
| [`docs/09-prompt-examples.md`](docs/09-prompt-examples.md) | 12 annotated, original prompt templates across pop, folk, duets, punk, ambient, MIDI, long-form, hip-hop, bilingual, trailer, and Simple mode |
| [`docs/sources.md`](docs/sources.md) | Full `[S#]` source registry with titles, dates, URLs, and quality caveats |
| [`docs/glossary.md`](docs/glossary.md) | Definitions of every key term (Max Mode, Variety, production cues, stems, Studio, MCP, etc.) |
| [`docs/changelog.md`](docs/changelog.md) | Research plan/method, documentation version log, Suno v6-family timeline 2026-09-09 → 2026-12-28, verification notes |

---

## How to use this set

- **Just want to make a song now:** read [`docs/00-overview.md`](docs/00-overview.md) → ["Quick start"](docs/00-overview.md#quick-start-from-idea-to-finished-track) and [`docs/07-best-practices.md`](docs/07-best-practices.md).
- **Choosing a model or plan:** [`docs/01-models-and-access.md`](docs/01-models-and-access.md) and the decision table in [`docs/06-comparisons-and-feedback.md`](docs/06-comparisons-and-feedback.md).
- **Prompt engineering:** [`docs/02-prompting-and-inputs.md`](docs/02-prompting-and-inputs.md), [`docs/07-best-practices.md`](docs/07-best-practices.md), [`docs/09-prompt-examples.md`](docs/09-prompt-examples.md).
- **Automation/API development:** [`docs/03-generation-pipeline.md`](docs/03-generation-pipeline.md) and [`docs/05-third-party-apis.md`](docs/05-third-party-apis.md) (start with the official API-status section).
- **Stems / Studio / mastering:** [`docs/04-stems-studio-export.md`](docs/04-stems-studio-export.md).
- **Fact-checking a claim:** search the inline `[S#]` marker, then open [`docs/sources.md`](docs/sources.md).

### Evidence labels
These docs distinguish **Official** (Suno-owned pages), **Third-party** (independent reporting/tests/vendor API docs), **Community** (user reports/community synthesis), and **Unverified** (conflicting or unconfirmed claims). See [`docs/changelog.md`](docs/changelog.md) for the method and conflict registry.

---

## Key takeaways at a glance

- **v6.1 and v6.1-wild are paid-plan updates** (Pro, Premier, Platinum); Free stays on v6-mini. Standard generation is still **10 credits for two songs**; Max Mode is **2×** [S4][S5][S7].
- **v6.1 = precision** (detailed prompts, MIDI, bracket cues, duets, cleaner stems); **v6.1-wild = exploration** (more melodic variation, fringe genres) [S2][S3].
- **v6 and v6-wild remain selectable**; every pre-v6 model was retired on **2026-09-09** [S3][S6][S7].
- **Suno published no benchmarks** for v6.1. Independent testing supports clearer vocals and cleaner vocal/drum stems, with mixed results on long-song endings, dynamics, Covers, and bass/guitar stems [S82][S95][S105].
- **No public self-serve Suno REST API exists.** Suno offers an official **MCP** server (`https://api.suno.com/mcp`) for AI assistants; its developer API portal (`platform.suno.com`) remains partner-gated/beta. Third-party APIs expose v6.1 under provider-specific names (`sonic-v6-1`, `chirp-v6.1`, `V6_1`, `suno-v6.1`, etc.) and carry ToS/uptime/commercial-rights risk [S26][S74][S81][S93][S110][S111][S117][S120].
- **Commercial use is tied to a permitted paid download**, not just generation; free outputs are non-commercial; copyright is not guaranteed [S36][S42][S43][S46].

---

## Research method & limitations

1. **Official sources first** — release notes, blog, product pages, pricing, Help Center, Terms of Service.
2. **Cross-checked with independent tests and reporting** — including one four-model same-song comparison, first-week reviews, and a community synthesis of ~120 r/SunoAI threads.
3. **Third-party API docs** — 8+ providers compared for model naming, endpoints, auth, async contracts, pricing, and limits.
4. **No private API access, reverse engineering, or song generation** was performed. Profile/login-only pages were not accessed; public sign-in pages were inspected only to confirm status.
5. **Dated snapshot** — prices, plan features, model availability, and third-party APIs change; re-verify live before spending credits or releasing music.

Known conflicts and unverified items are recorded in [`docs/01-models-and-access.md`](docs/01-models-and-access.md) §6 and [`docs/changelog.md`](docs/changelog.md) §4.

---

## Project layout

```text
.
├── README.md
├── .gitignore
├── docs/
│   ├── 00-overview.md
│   ├── 01-models-and-access.md
│   ├── 02-prompting-and-inputs.md
│   ├── 03-generation-pipeline.md
│   ├── 04-stems-studio-export.md
│   ├── 05-third-party-apis.md
│   ├── 06-comparisons-and-feedback.md
│   ├── 07-best-practices.md
│   ├── 08-feature-matrix.md
│   ├── 09-prompt-examples.md
│   ├── changelog.md
│   ├── glossary.md
│   └── sources.md
├── scripts/
│   └── check_docs.py
└── site/
    ├── index.html
    ├── styles.css
    ├── app.js
    └── favicon.svg
```

### Checking the pack
The checker uses only the Python standard library (Python 3.12+). From the repository root:

```bash
python archive/suno-v6-1-research/scripts/check_docs.py
```

### Documentation checker (`scripts/check_docs.py`)
Runs static self-review:

- required docs exist and contain `Last researched:`;
- internal Markdown links and heading anchors resolve;
- all inline `[S#]` citations exist in `docs/sources.md`;
- source IDs are unique and source rows contain URLs.

Optional live URL check (can be slow; some sites block bots):
```bash
python archive/suno-v6-1-research/scripts/check_docs.py --urls
```

---

## Updating this documentation

When Suno ships a new release or changes pricing/limits:

1. Update the relevant doc(s) and `docs/sources.md` (add new `S#` IDs; keep old ones for traceability).
2. Add a dated entry to `docs/changelog.md` (both the documentation changelog and the v6-family history if applicable).
3. Update `Last researched:` at the top of every touched doc and in this README.
4. If a headline finding changes, update the corresponding slide copy in `site/index.html` and data arrays in `site/app.js`.
5. Re-run `python archive/suno-v6-1-research/scripts/check_docs.py` (and optionally `--urls`).
6. If a previously unverified claim becomes official, or a conflict resolves, update the conflict registry in `docs/01-models-and-access.md` and `docs/changelog.md`.

---

## Disclaimer

- Independent research; **not affiliated with, endorsed by, or sponsored by Suno, Inc.**
- Not legal advice. Terms, plan limits, commercial rights, distributor policies, and copyright rules vary by jurisdiction and change over time; consult a qualified professional and the current Suno Terms before commercial release.
- Third-party services named here are independent; inclusion is not endorsement. Their pricing, availability, and legality are their own responsibility.
- Licensed under Taktwerk's `LICENSE`: text CC BY 4.0, code MIT.
