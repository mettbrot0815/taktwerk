# Genre expansion in Taktwerk: research note

> Historical note: `QUALITY-TODO.md` and `RESEARCH-TODO.md` referenced below
> were archived on 2026-12-22 as `archive/QUALITY-TODO-2026-12-22.md` and
> `archive/RESEARCH-TODO-2026-12-22.md`.

**Status:** research note on branch `research/genre-expansion-2026-12-19`, written
2026-12-19 against `main` `06d812b` (after PR #158). Decision pending. Docs-only:
no skill content, references, scripts, renders, credits or version bump.

Labels follow `AGENTS.md`:

- **Fact** — verified in the repo, in primary documentation, or in data we can
  inspect. Checked 2026-12-19 unless a date is given.
- **Practice** — a working method writers or skill authors use, with a reason.
- **Judgement** — taste, strategy or opinion; not a citation.
- **Reported** — a community, vendor or partner claim; confidence is stated.

## 1. Answer in short

**Is more genres in Taktwerk a good idea?** Yes, but as curated *reference breadth*
for user-named genres, not as a completeness race and not as the next strategic
priority. Taktwerk's public beta promise is deliberately narrow (German rap,
"German that sounds German"), its cards are explicitly recipes rather than
validated genre competencies, and the open release gaps are evidence gaps
(independent native review, round-2 blind test, a listened render), not a missing
genre count. Adding cards is cheap; keeping them accurate across Suno model
changes and giving them evidence is not.

**Would a separate genre project be better?** Not for this goal. Choosing a
genre is part of writing the song and building its style prompt, so genre
knowledge belongs inside the songwriting skill. A second skill would have to be
installed and updated separately, would compete with Taktwerk for the same
triggers, and has no dependency mechanism in the Agent Skills spec; the shared
rules (style formula, Exclude, v6.1 clean-lead guard) would need a second home
or drift. A separate project only makes sense if the owner wants a *different
product* for a different audience (for example producer/instrumental genre
prompting, non-lyric, multilingual, or a community-contributed taxonomy), with
its own trigger tests, brand clearance and maintenance plan. That is a product
decision, not the best way to add genres to Taktwerk.

**Best way to include more genres (judgement):**

1. Add a small, targeted handful directly to `references/genres.md` only if the
   answer is "yes, these 1–5 genres now". Use a selection gate: demand signal,
   fit with German/English and Suno, distinct recipe, six concrete production
   terms, no invented reliability claim.
2. Before real expansion, stop growing one flat file. `genres.md` is already
   445 lines / ~25.9 KB / ~6.4k tokens (repo chars/4 heuristic) and is loaded
   whole on any genre request. Split it into a router/index (formula,
   vocabulary, BPM, Exclude, adaptation, family map) plus flat family files in
   `references/` (e.g. `genres-punk-metal.md`, `genres-german.md`,
   `genres-pop-dance-electronic.md`, `genres-hiphop.md`,
   `genres-roots-americana.md`, `genres-screen-cabaret.md`). Tell the agent which family file to
   load from its request. This is ordinary progressive disclosure inside one
   coherent skill, not a second project.
3. Update the machinery that a split touches: `validate_skill.py` counts
   `###` headings only in `references/genres.md` today; `package_beta.py` ships
   only top-level `references/*.md` (not subfolders); `AGENTS.md` says "under
   the right family" although no families exist; counts appear in `SKILL.md`
   and `HANDOVER.md`; `README.md` currently states no count.
4. Add an evidence status per card or family (`recipe` / `render-tested` /
   `native-checked`, with date/model/reviewer where applicable). Today all 36
   cards look equally authoritative although only a few families have recorded
   end-to-end evidence.
5. Keep one home for shared rules and keep the PR/release discipline: new
   cards are a minor change when released, docs/research are changelog-only
   under the current post-tag exception, a description change re-runs trigger
   cases, and the canonical `RELEASE.md` §3 list runs before push.

Revisit the separate-project question only when one of these is true: the genre
content serves a different audience or workflow; it grows larger than the
songwriting method itself; another owner/maintainer/brand runs it; or the owner
deliberately wants a commercial genre pack and accepts the crowded market
(commercial 10,000-prompt / 200-genre bundles sell for roughly $20–30).

## 2. How Taktwerk handles genres today

### 2.1 Product shape that matters for the decision

- **Fact (repo):** Taktwerk is a standalone Agent Skill for German and English
  lyrics and Suno v6-family style prompts. Suno only; German first, English
  second; other languages and engines are out of scope until a native tester
  works on them (`SKILL.md`, `BETA.md`, `HANDOVER.md`).
- **Fact (repo):** the beta is deliberately narrow: "German rap, and the
  question of whether a line that looks right sounds wrong. The skill can do
  other genres, but this beta tests German rap only" (`BETA.md` §top).
- **Fact (repo):** the New-song wizard's Q3 asks for grit and *rap* subgenres
  (Boom-Bap, Trap, Storytelling, Battle, G-Funk, Horrorcore, Melodic Rap) and
  says "nie Pop, außer der User will es" (`SKILL.md` lines 68–73). The 36-card
  library is therefore mostly a passive reference for users who name another
  genre, plus the adaptation workflow in `references/genres.md` §6; it is not
  what drives the default wizard.
- **Fact (repo):** the `SKILL.md` description mentions "genre style recipes"
  and "adapt a song to another genre", so genre tasks do trigger the skill.
- **Judgement:** any expansion of the card library widens the gap between the
  beta's German-rap promise and what the skill carries. That can be fine as
  reference material, but the docs should say which promise is being tested and
  which part is unvalidated breadth.

### 2.2 The current genre reference (`references/genres.md`)

`references/genres.md` is one of the larger shipped references. Measured
2026-12-19:

| Measure | Value |
|---|---:|
| Bytes / lines | 25,884 B / 445 lines |
| Words / chars | 4,086 words / 25,800 chars |
| Token estimate (repo chars/4 heuristic) | ~6,450 |
| Cards (`^### ` headings) | 36 |
| Section structure | Contents, §1 style formula, §2 descriptor vocabulary, §3 36 cards, §4 BPM table, §5 Exclude, §6 adapting an existing song |
| Proof-string length | 112–229 chars, median 142.5 |
| Descriptors per proof-string | 6–11 comma chunks, median 8 |
| BPM in proof-string | 52–205, median 126 |
| Craft bullets per card | 1–8, median 2 |
| Exclude bullets per card | 1–2; all 36 have at least one |
| Cards mentioning an opt-in/deliberate stack | 22 |

The 36 cards are:

- Punk / hard rock / metal: Oi! / street punk; Hardcore punk / D-beat;
  Pop-punk / emo; Arena rock / stadium anthem; Thrash / speed metal; Nu-metal;
  Doom / funeral doom; Post-rock; Industrial / NDH.
- Pop and German-language scenes: Synth-pop / new wave; Deutschpop;
  Deutschrock; Hamburger Schule; Neue Deutsche Welle; Eurodance / rave;
  Schlager; Partyschlager / Ballermann; Karneval / Kölsche Musik;
  Deutschrap (+ dark narrative variant).
- Rap / ballad: Piano ballad; Boom-bap; Trap; G-funk; Horrorcore.
- Electronic / lo-fi: Drum'n'bass; House / techno; Gabber / hardstyle;
  Synthwave; Lo-fi / bedroom pop.
- Roots / cabaret / screen: Outlaw country; Folk / singer-songwriter;
  Blues / swing; Ska / reggae; Dark cabaret / waltz; Cinematic / orchestral;
  Mittelalter-Rock.

Structural audit (fact, keyword check on 2026-12-19):

- Every card has a proof-string, tempo in BPM, at least one instrument, a vocal
  descriptor, at least one craft bullet and an Exclude line.
- Two proof-strings name no drum/percussion word: **Outlaw country** and
  **Ska / reggae**. One names no mix/production word: **Post-rock**. These may
  be deliberate (sparse acoustic arrangement, song-first recipe) or drift; per
  `AGENTS.md`'s "When adding a genre" list (proof-string, tempo, lead
  instrument, drums, vocal, production, one do/don't, exclude set) they are
  worth fixing or explicitly waiving when the file is next touched.
- All cards are written dry-first after the v6.1 work; 22 carry an opt-in
  "deliberate stack" line for walls of voices, and the rest stay solo by
  default.
- **There are no family headings in §3.** The cards sit as a flat sequence of
  `###` headings, even though `AGENTS.md`'s "When adding a genre" says "Add the
  card in `references/genres.md` under the right family". The Contents line
  lists all 36 names as a flat list.
- Style lengths are within the repo's working band (120–300 chars, 6–12
  descriptors) except Trap (112) and Blues / swing (116), both only slightly
  under; that is not a problem.

### 2.3 History: how genres were actually added and maintained

From `git log --follow -- references/genres.md` and the file at each commit:

| Date (2026) | Commit | Change |
|---|---|---|
| 12-09 | `fff63b6` | Initial 28 headings (the same commit's `CHANGELOG.md` said "25 genre cards" — count drift from day one). |
| 12-09 | `5161644` | +Deutschrap, +Neue Deutsche Welle → 30 cards. |
| 12-09 | `6359b5d` | +Deutschpop, +Deutschrock, +Partyschlager / Ballermann → 33 cards; added eval trigger T10 (Deutschpop) and corrected count in `SKILL.md`, `README.md`, `HANDOVER.md`. |
| 12-09 | `3fde5fb` | +Hamburger Schule, +Karneval / Kölsche Musik, +Mittelalter-Rock → 36 cards; counts updated in `SKILL.md` and `HANDOVER.md`. |
| 12-10 | `43e7e14` | 5.9.0; among many changes, `validate_skill.py` gained the `COUNT_RE` check comparing README/SKILL/HANDOVER genre counts with `###` headings in `genres.md`. |
| 12-10 | `21d857b` | Dark Deutschrap variant added inside the existing Deutschrap card (no new heading). |
| 12-17/18 | `0cc4f07`, `672fad9`, `b2c83ab` | v6.1 stacking guard and clean-lead rewrite: all cards made dry-first, opt-in stacks; `genres.md` changed 149 lines in `b2c83ab`. |

Facts:

- No new card has been added since `3fde5fb` on 2026-12-09; nine later commits
  edited the file (wording, stacking/clean-lead, dark Deutschrap variant).
- The card additions added one eval trigger (T10 Deutschpop, in `6359b5d`);
  recorded card-specific coverage otherwise stayed thin (see §2.6). The later work on the file
  was mostly guarding a model behaviour (v6.1 vocal stacking) across every
  card, which shows the maintenance multiplier: a rule change touches all
  cards, while most cards have never been rendered.
- Count drift was real: initial docs said 25 while the file had 28; the
  CHANGELOG later records "30 cards, not 25 or 27" and wrapped-line corrections.
  The automated count check arrived with 5.9.0 (`43e7e14`).
- The added-card commits also touched `SKILL.md`, `HANDOVER.md` and
  `CHANGELOG.md`; `6359b5d` also touched `README.md` and `.github/eval`. That is
  the established choreography for a genre addition.

### 2.4 The repo's own rules for a new genre

`AGENTS.md` §"When adding a genre" (fact):

- Add the card in `references/genres.md` under the right family (which does
  not exist as a structure yet).
- Give: proof-string, tempo, lead instrument, drums, vocal, production, one
  do/don't, and the exclude set.
- Prefer descriptors that appear in real prompts (catalog evidence) over
  invented adjectives.
- Do not add a genre you cannot describe in six concrete production terms.

`RESEARCH-TODO.md` §"Parked, not queued" (fact): "New genre cards: only if
describable in six concrete production terms; each card is a maintenance
liability." `HANDOVER.md` open question 1 is "Depth vs maintenance". So the
repo has already decided to park genre expansion behind quality work; any
expansion should treat that as a deliberate reopen, not a silent reversal.

`AGENTS.md` §"Know which claim you are making" (fact): facts need a
`references/sources.md` row, confidence label and date checked; practice needs
a reason and preferably a practitioner source; judgement is marked as opinion.
`references/genres.md` §3 says each card is a recipe, not a validated genre
competency: "A card stays experimental until a render and a native ear confirm
it."

### 2.5 What is automated vs manual, and where the seams are

**Enforced today (fact, checked against code and CI):**

- `scripts/validate_skill.py . --project`:
  - counts `^### ` headings in `references/genres.md` → `cards`;
  - scans `README.md`, `SKILL.md`, `HANDOVER.md` for
    `\b(\d+)\s+(?:genre\s+cards|experimental\s+recipes|recipes)\b` and errors
    on mismatch. On 2026-12-19 `SKILL.md` (line 356) and `HANDOVER.md` (line
    329) say 36; `README.md` contains no matching count phrase;
  - checks frontmatter, references named in `SKILL.md`, version consistency
    across `SKILL.md`/`pyproject.toml`/`CHANGELOG.md`/`HANDOVER.md`, line cap
    500 for `SKILL.md`, token estimate, project files.
  - It does **not** validate card content (tempo/drums/production/exclude/
    bullets), family placement, uniqueness of card names, or `sources.md` rows.
- `scripts/package_beta.py`: builds the zip from an explicit file list plus
  `references/*.md` — **top-level only, non-recursive**. A new flat file
  `references/genres-foo.md` ships automatically; a subfolder
  `references/genres/foo.md` would not. The package self-test extracts and
  validates the result (format checks, not card content).
- `scripts/check_song.py` / `check_jobs.py`: lyric mechanics and the v6.1
  stacking guard (warns on `ad-libs` in Style, stack terms with
  wide/hall/cathedral room words, stacked chorus headers). They do not judge
  genre fit; German/English heuristics and syllable counts are spelling/
  keyword heuristics; comments in code and docs say it is a linter, not a
  judge.
- `scripts/doctor.py`: presence/version preflight; `check_update.py`: opt-in
  read-only version check; optional G2P/audio tools are outside the core.
- CI (`.github/workflows/validate.yml`): Windows-only `checks` job, Windows
  `optional-tools` job, Ubuntu `secret-scan`; runs pre-commit equivalents, ruff,
  `validate_skill . --project`, every core/eval self-test, example package and
  lyric checks, validator/package/eval self-tests.
- Protected `main` ruleset `Protect main` (id 29248242, active): pull request
  required, linear history/no deletion/non-fast-forward, required status check
  `checks (windows-latest)`. `AGENTS.md` workflow: branch → concise commits
  staged by path → PR → merge only on CI and review; no direct pushes to `main`.

**Manual today (fact):**

- Everything about a card's accuracy: whether it is a real recipe, whether a
  descriptor appears in prompts, evidence that a render uses it, native review.
- Adding an eval/trigger row for a new genre, or recording a playtest, is
  optional unless the `SKILL.md` description changes.
- `AGENTS.md` "When adding a genre" rules have no automated check; the
  count check is the only genre-specific validator.

**Codified workflow for a change (fact, `AGENTS.md` + `RELEASE.md`):**

- Version semver: "new reference/genre = minor, wording = patch, breaking =
  major". Since `main` is post-`v5.23.2`, the owner decision of 2026-12-15 keeps
  `metadata.version` at `5.23.2` over post-tag commits until the next tagged
  release; changes are recorded under the current candidate/`Unreleased` entry
  and bumped deliberately at the tag. Docs/changelog-only edits need no bump.
- Update `CHANGELOG.md` with date; update `references/sources.md` if a claim
  changed; rerun trigger cases in `.github/eval/` if the `description` changed;
  run the canonical 39-command list in `RELEASE.md` §3 starting with
  `pre-commit run --all-files`; package clean-install test (RELEASE §4) and
  PR workflow for release work.
- Renders cost credits: "one generation = 2 takes = 10 credits — ask before
  rendering"; no renders or credits without an explicit owner OK
  (`SKILL.md` known issues, `HANDOVER.md`).

### 2.6 Evidence coverage by genre

What actually has recorded end-to-end evidence in the repository (fact, checked
in examples, `.github/eval/`, `docs/v6-1-chorus-stacking.md`, `HANDOVER.md`):

| Genre / card | Recorded examples and tests | Limits |
|---|---|---|
| Deutschrap core + adjacent styles | `examples/example-de.txt` (Kaliber, dark 1990s Deutschrap), `example-de-rap-16.txt` (Zeugenzeile, Boom-Bap), four 8-bar rap fixtures, suite W01–W14 and pilot/B4 prompts, R1–R4 clean-lead runs (Deutschrap and nearby custom styles: boom-bap, G-funk, dark trap, horrorcore, big beat, industrial rap, neo-soul, ambient) | Text/eval material; no independent native review panel; W-suite is German rap; no pass rate or superiority claim; blind A/B finished 7/15. |
| Deutschpop | `examples/example-de-pop.txt`; trigger T10 (`Schreib mir einen Deutschpop-Song…`, used card, validator clean, recorded); one 2026-12-09 Free-plan `v6-mini` cross-check (112 BPM, full song, two takes; take A looked at by Suno's listening agent only) | No independent native singer, no melody/pronunciation verification; only one take listened to in the cross-check. |
| Folk / singer-songwriter (English indie folk) | `examples/example-en.txt` (indie folk at 84 BPM, same vocabulary family as card); trigger T3 English new song | No independent English-language review or rendered check recorded. |
| Ska-punk adaptation | Trigger T5 (`Adapt this German lyric to a ska-punk arrangement`, T5 record: L0, words verbatim, 168 BPM card, validator warnings named) | A style-adaptation trigger, not a full original ska-punk write/render. |
| Arena rock, Doom, Schlager, Karneval, Cinematic/orchestral, Mittelalter-Rock | Named in `docs/v6-1-chorus-stacking.md` §4 rule 5 as cards whose wall of voices is deliberate; got dry-first/opt-in edits | Mentioned for guard/protocol, not render-tested as cards. |
| Remaining cards (~30 of 36) | No recorded example, trigger, render or native review; only prose entries/lists | Explicitly experimental recipes per `genres.md` §3. |

Also fact: there is **no** independent native review panel for any shipped
fixture yet (minimum three independent native reviewers not met; reviewer 1 is
the owner and therefore not independent for any item — corrected 2026-12-23;
T66 is the only independent reviewer so far and is silent page-only — open
B1/B6 in `RESEARCH-TODO.md`), and the repo's release blockers list native
review, blind round 2 and a listened render (RELEASE.md §6). So the existing 36 cards are already far ahead
of the evidence base. Adding more cards increases the number of untested
recipes, not the number of validated genres.

### 2.7 Claims, brand and commercial guardrails

- **Fact (repo):** `references/sources.md` records the catalog analysis as
  "engagement metadata, not a quality study. Do not present any of it as proof."
  Genre reliability ordering is labelled "Low; a starting expectation" from
  community reports with no controlled test. Genre cards are labelled recipes.
- **Fact (repo, `RESEARCH-TODO.md` Track C, `HANDOVER.md`):** Taktwerk has an
  open naming/brand question: DPMA/EUIPO hits for `Taktwerk`/`TW TAKTWERK`,
  existing businesses and domain registrations were recorded as facts for an
  owner decision, no legal conclusion or spend; Agensi listing unanswered; no
  paid listing real yet. A separate public genre product would add a second
  brand/name/domain decision on top of that, not avoid one (unless it gets its
  own name).
- **Fact (repo):** no API calls from the skill for core writing; optional
  network call is only the opt-in update check; optional G2P/audio tool
  installs are separate. A genre library that fetched live data would violate
  the skill's offline/tool-model constraints unless designed as an opt-in
  external tool.

## 3. External evidence

### 3.1 How large is "all genres"? (taxonomy scaling)

- **Fact (checked 2026-12-19):** MusicBrainz's public genre list at
  <https://musicbrainz.org/genres> renders thousands of entries (the page's list
  items include navigation chrome; more than 2,000 genre entries; the Soundlore
  project describes 2,212: <https://github.com/aydearcas/Soundlore>). Discogs'
  official database guidelines explicitly divide into a small set of genres and
  a larger list of styles, and say the style list is limited because excess
  sub-styles make the form "unmanageable, and more confusing"
  (<https://support.discogs.com/hc/articles/360005055213-Database-Guidelines-9-Genres-Styles>);
  an extracted Discogs styles list (758 rows incl. header) checked 2026-12-19:
  <https://github.com/hastefuI/discogs-dataset-genres-styles>.
- **Fact (our analysis of the Suno catalog below):** 21,087 catalog songs yield
  99,382 distinct normalized tag strings; 81,361 (81.9%) occur exactly once.
  Much of that is free-text prompt chunks and noisy extraction, not clean genre
  labels, but it makes the same point: the long tail is effectively unbounded.
- **Judgement:** a card-per-genre library cannot be "complete". Any genre
  reference is a curated subset and should say what it is a subset of. That is
  an argument for families + selection rules, not for chasing every microgenre
  or for a separate encyclopedia project.

### 3.2 What Suno users actually prompt (catalog snapshot)

Dataset: `wren11ws/suno_trends` on Hugging Face, snapshot `lastModified`
2026-09-17, file `catalog.json` (the same dataset `references/sources.md`
already cites as 21,087 songs; metadata extraction method is undocumented, and
this is a pre-v6 snapshot: model versions in records are mostly v5.5 (5,830),
v5 (3,016), v4.5-all (1,978), v4 (1,542), v3.5 (972), v4.5+ (971), v4.5 (766);
only 180 records say v6 and 4,091 have empty/unknown version). **Reported,
low-medium:** engagement metadata, not a quality study, not a demand survey;
tags were derived by the dataset author from prompt text.

Top exact normalized tags across 18,634 songs with tags (fact from our script;
relative order is useful, exact counts are not a controlled measurement):

| Tag | Songs | Tag | Songs |
|---|---:|---|---:|
| rap | 1,597 | rock | 299 |
| emotional | 670 | r&b | 297 |
| pop | 543 | electronic | 267 |
| cinematic | 513 | hip hop | 256 |
| female vocals | 479 | lo-fi | 241 |
| melodic | 441 | ambient | 238 |
| dark | 421 | soul | 186 |
| piano | 380 | house | 185 |
| edm | 371 | synthwave | 179 |
| tape saturation | 354 | jazz | 175 |
| catchy | 347 | indie pop | 173 |
| trap | 339 | techno | 172 |
| male vocals | 330 | alternative rock | 162 |
| raw | 304 | funk | 157 |
| | | j-pop | 153 |
| | | folk | 149 |
| | | country | 144 |
| | | dream pop | 135 |
| | | emo | 131 |
| | | k-pop | 130 |
| | | phonk | 129 |
| | | punk | 126 |
| | | industrial | 125 |
| | | ballad | 123 |
| | | hip-hop | 123 |
| | | metal | 121 |
| | | dubstep | 119 |

Additional token counts in `style_of_music` + tags (approximate: lowercased
term-boundary regex over the combined text; "reported, low-medium"): pop
3,519; ambient 1,484; metal 1,198; r&b 853; jazz 704; soul 691; funk 575;
alternative rock 419; country 390; dubstep 369; trance 332; phonk 326;
j-pop 304; k-pop 258; disco 264; classical 245; hard rock 221; dance pop 71;
indie pop 316; dream pop 214; electropop 168; dark pop 207; drill 143;
cloud rap 94; melodic rap 151; grunge 168; metalcore 164; death metal 55;
black metal 39; power metal 130; symphonic metal 139; gothic metal 111;
shoegaze 166; math rock 150; indie rock 146; pop rock 220; techno 668;
deep house 169; tech house 106; gospel 279; chiptune 189; vaporwave 73;
hyperpop 119; breakcore 56; reggaeton 124; bachata 202; salsa 71; latin pop 82;
bossa nova 75; flamenco 105; afrobeats 59; city pop 91.

German-specific mentions in the global catalog are sparse (fact from our
script): 183 songs mention "german", 20 "deutschrap", 14 "schlager", and the
exact German-language card names (Deutschpop, Deutschrock, NDW, Karneval /
Kölsche, Hamburger Schule) appear in at most a handful of style/tag strings.
That reflects the dataset's global/English-leaning sample more than German
demand; do not use this catalog to justify German-first priorities either way.
German market data is in §3.3.

**Illustrative gaps against the 36 cards (judgement, using the counts above):**

- **Pop as a broad family:** no general modern pop / dance-pop / indie-pop /
  dream-pop / electropop card. Deutschpop is German-language; Synth-pop / new
  wave and Lo-fi / bedroom pop are narrower. "pop" is the #2 exact tag (543)
  and the top repertoire segment in German streaming (§3.3). This is the
  clearest coverage gap for mainstream users.
- **R&B / soul / funk / disco:** no dedicated cards (soul 186, house etc.
  separate; blues/swing is jump blues). "r&b" 297, "funk" 157, "soul" 186.
- **Rock adjacency:** Arena rock, Post-rock and Industrial exist, but no
  general alternative rock / indie rock / pop rock / shoegaze / grunge /
  hard rock card; catalog has alternative rock 162, indie pop 173, dream pop
  135, pop rock 220.
- **Metal breadth:** only thrash/speed, nu-metal and doom; metalcore (164
  token count), heavy metal (128), power metal (130), symphonic metal (139),
  gothic metal (111), death/black metal are absent. Rock/metal also has a
  physical-format audience in Germany (§3.3), though streaming share is small
  (Skoove) and reported Suno reliability is contested (§3.4).
- **Rap subgenres around the lead wedge:** drill, cloud rap, melodic rap,
  phonk are not cards (some appear in `rap.md` prose / subgenre notes); the
  catalog has drill 143, phonk 326, cloud rap 94, melodic rap 151. Deepening
  the German-rap wedge is a different bet from widening into other languages.
- **Jazz / blues / roots breadth:** Blues / swing and Outlaw country and Folk
  exist; jazz (175 exact tag; 704 token count), bluegrass, Americana, soul/
  gospel are absent as cards.
- **Electronic breadth:** House / techno is written as a deep-house recipe
  (124 BPM); techno 172 exact tag, trance 332 token, dubstep 369 token; an
  ambient card is absent (though R4's custom ambient style was tested on v6.1
  and stacked 0/10 clean — that is a model-behaviour note, not a reason for or
  against a card). Eurodance, Gabber/hardstyle, Synthwave, DnB exist.
- **Classical / cinematic / musical:** Cinematic / orchestral exists; classical
  (245 token), musical/theatre, gospel/worship not cards.
- **Global pop / Latin / African / K-pop / J-pop:** k-pop 258 token, j-pop
  304, bachata 202, reggaeton 124, afrobeats 59 in a global catalog, plus
  strong market demand — but Taktwerk is German/English only and has no native
  tester for those languages; a K-pop card with German lyrics would be a
  pastiche, not a genre competency. Defer unless the language scope changes
  with a native tester (current hard rule).

### 3.3 German market demand (secondary/industry data)

- **Fact (primary, BVMI "Musikindustrie in Zahlen 2025",
  <https://www.musikindustrie.de/wie-musik-zur-karriere-werden-kann/markt-bestseller/musikindustrie-in-zahlen-2025>,
  checked 2026-12-19):** on German audio-streaming platforms 2025, Pop was the
  top repertoire segment at **26%** of audio-streaming revenue (+2 points vs
  2020), Hip-Hop/Rap second at **21%** (down from 25% in 2020); overall the two
  top segments were Pop and Hip-Hop/Rap. Rock/Hardrock/Heavy Metal holds
  **31%** of physical (CD/vinyl) revenue vs 23% for Pop, and has lost 5 points
  of audio-streaming share over ten years (2015: 19%). Deutschpop held **4.4%**
  of revenue; Schlager fell to **2.2%** (from 6.5% in 2014); secondary BVMI
  citations list Jazz 1.6%, Klassik 1.4%, Volksmusik 0.2% (reported via
  radioszene/UpcomingSounds; not all read directly from the BVMI table here).
- **Fact (secondary analysis, Skoove / DataPulse Research, Spotify Top 200
  weekly charts across 73 countries, 23 May 2024–10 July 2025, published
  2025-08-30/updated 2025-11-23, checked 2026-12-19):** German acts hold 48%
  of chart positions in Germany; of the local streaming success, 73% goes to
  Hip-Hop/Deutschrap, 21% Pop, 12% Electronic/Techno, less than 3%
  Rock/Metal, 0.3% Schlager (categories overlap; share of local chart success,
  not revenue). Source:
  <https://www.skoove.com/blog/spotify-local-vs-global-music-germany> ;
  summary also at upcomingsounds.com.
- **Judgement:** the demand signal supports the existing German-rap lead wedge
  and says the biggest sensible breadth additions for German users are general
  pop / dance-pop and adjacent R&B/soul/rap subgenres, not more niche Anglo
  rock/metal sub-genres or Schlager sub-styles. Rock/metal still has an
  audience (physical formats, and presumably users who ask for it), so the
  point is prioritisation, not deletion. These are market/revenue shares, not a
  measure of how many people ask an AI songwriting skill for a given genre.

### 3.4 Suno genre reliability and language limits

- **Fact (repo, `references/sources.md`):** the repo's own genre reliability
  ordering (pop/rock/hip-hop strongest; avant-garde and non-Western weakest) is
  "Synthesis of community reports; no controlled test | Low; a starting
  expectation". Keep that label; do not promote community test results to
  facts.
- **Reported (practitioner/commercial, low-medium):** community testing
  disagrees with itself. HookGenius claims 333 style tags across 50+ genres,
  says genre + subgenre drives roughly 60–70% of output character, recommends
  5–8 tags, and explicitly calls its work "practitioner research", not a
  laboratory-controlled experiment
  (<https://hookgenius.app/learn/suno-style-tag-research>, checked 2026-12-19).
  Other tester write-ups report v6 weakest on rock/metal/grunge/blues-rock/
  alt-country and strongest on pop/DnB/UK garage, while others name metal and
  DnB as weak and niche styles like hypnotic techno/rominimal as struggles;
  sources checked 2026-12-19 included
  <https://undetectr.com/blog/suno-v6-reactions>,
  <https://www.piclumen.com/blog/suno-v6-review> and the community notes in
  <https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/reference/suno/best-practices.md>.
  The contradictions are the finding: genre reliability claims are noisy, take-dependent and
  model-version-dependent. Any card or guide that promises "this genre works"
  needs its own render/native evidence, not a borrowed tier list.
- **Fact (academic):** "Music for All: Representational Bias and
  Cross-Cultural Adaptability of Music Generation Models" (ACL Findings NAACL
  2025; arXiv:2502.07328) documents under-representation of non-Western music
  in music-generation datasets/models and shows that adapting under-represented
  genres can require model fine-tuning (and not every model adapts equally).
  Not Suno-specific, so transfer is judgement, but it supports the cautious
  stance toward promising non-Western genre competency without native testing.
- **Judgement:** Suno reliability is a model/prompt problem, not something a
  bigger markdown library fixes. Taktwerk's own dry-first/clean-lead findings
  already show that a prompt-level rule can interact with genre (stack words,
  anthemic/cinematic language, wide/hall reverb), so adding cards multiplies
  the surface that must be re-checked whenever Suno changes.

### 3.5 Comparable skills and commercial prompt packs (landscape only)

Checked GitHub trees/READMEs on 2026-12-19; no quality endorsement:

- `regiellis/suno-songwriter-agent-skill`: one skill with a 15 KB `SKILL.md`
  and a 35-file `references/` tree including **five genre-writing families**
  split into files (`genre-pop-and-roots.md`, `genre-rap-rock-and-heavy.md`,
  `genre-electronic-and-experimental.md`, `genre-regional-and-diasporic.md`,
  `genre-jazz-stage-and-screen.md`), plus `genre-palettes.md` (32.9 KB),
  `genre-fusion.md` and `style-selection.md`. Genre breadth lives in the same
  skill as the craft, split by family.
- `NuNaught/suno-songwriting-skill`: one skill with nine `genres-*.md` family
  files (pop/rock, hip-hop, electronic/club, jazz/blues/roots, Latin/Caribbean,
  African/diasporic, global/folk/devotional, classical/liturgical) plus
  `genre-knowledge.md`, `extended-genre-diversity-matrix.md`, `tag-superlist.md`
  and many vocal files; nested under `suno-songwriting/SKILL.md`.
- `jayweiler/suno-song-creator`: one skill; references are per-model guides
  (`models/v4-5.md`, `v5.md`, `v5-5.md`), a prompting guide and templates — a
  reminder that time-varying dimensions (models) get their own references.
- Other public songwriting skills (e.g. Hermes Agent's built-in
  `songwriting-and-ai-music`, `bitwize-music-studio/claude-ai-music-skills`,
  `coinluu/chinese-songwriter-skill`) keep genre/style guidance inside the
  songwriting skill; a Chinese-language skill is the closest example of a
  language-first sibling product, not a genre spin-out.
- **Commercial prompt packs** sell genre volume directly: e.g. a "10,000 Suno
  prompts, 200 genres, 50 prompts per genre" bundle around $29.99 (promo
  pricing), a bundle listed at $197 list / $27 sale on a store page, a
  "10,000 prompts / 200+ genres" GitHub promo repo, and YouTube demos with
  200 genres × 50 prompts ("GMIV" formula:
  Genre, Mood, Instruments, Vocal). Reported marketing claims, not tested.
  **Judgement:** a standalone "genre project" competes in a crowded, low-moat
  volume market where 200 genres already cost pocket money. Taktwerk's
  differentiation is German-first craft, evidence discipline, checker and
  v6.1-specific prompt guard — not the number of genre cards. A genre-first
  project would have to sell curation/quality/evidence for a distinct audience
  to avoid being another prompt pack.

## 4. Architecture: one skill, split references, or a separate genre project?

### 4.1 What the Agent Skills and host rules say

Checked official docs on 2026-12-19 (facts):

- **Specification** (<https://agentskills.io/specification>): frontmatter
  fields are `name`, `description`, optional `license`, `compatibility`,
  `metadata`, `allowed-tools`; there is **no dependency or cross-skill
  reference field**. Progressive disclosure: metadata (~100 tokens) loaded at
  startup, instructions (<5,000 tokens recommended) loaded when activated,
  resources (`references/`, `scripts/`, `assets/`) loaded only as needed. Keep
  `SKILL.md` under 500 lines; keep file references one level deep; keep
  individual reference files focused, because agents load them on demand and
  "smaller files mean less use of context."
- **Best practices** (<https://agentskills.io/skill-creation/best-practices>):
  "Design coherent units... Skills scoped too narrowly force multiple skills to
  load for a single task, risking overhead and conflicting instructions. Skills
  scoped too broadly become hard to activate precisely. A skill for querying a
  database and formatting the results may be one coherent unit, while a skill
  that also covers database administration is probably trying to do too much."
  "When a skill legitimately needs more content, move detailed reference
  material to separate files in `references/`... The key is telling the agent
  *when* to load each file." "Overly comprehensive skills can hurt more than
  they help — the agent struggles to extract what's relevant and may pursue
  unproductive paths triggered by instructions that don't apply."
- **Anthropic skill authoring best practices**
  (<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>):
  keep `SKILL.md` body under 500 lines, split content when approaching the
  limit; keep references one level deep; include a table of contents for
  reference files longer than 100 lines; the description must state what the
  skill does and when to use it; the description is how Claude picks among
  100+ skills.
- **Optimizing descriptions**
  (<https://agentskills.io/skill-creation/optimizing-descriptions>): the
  description carries the triggering burden; near-miss negative test cases are
  the most valuable negatives; test multiple runs / trigger rates. If two
  skills overlap, their descriptions have to draw a clear boundary or trigger
  tests will expose the collision.
- **Anthropic engineering — equipping agents with Agent Skills**
  (<https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>):
  progressive disclosure is the core design principle; metadata lets the model
  know when to use each skill, body is level two, files are level three; the
  amount of context a skill can bundle via files is effectively unbounded at
  the directory level.
- **OpenCode skills docs** (<https://opencode.ai/docs/skills>): at each model
  step OpenCode lists permitted skills with id, name and description only; the
  model loads a skill by calling the `skill` tool with its exact id; OpenCode
  then adds the Markdown body (without frontmatter) and gives the skill's base
  directory plus a sample of up to ten supporting file paths; supporting file
  contents are not loaded automatically — the agent reads them when directed.
- **Claude Code skills docs** (<https://code.claude.com/docs/en/skills> and
  settings reference): skill names and descriptions are listed in context;
  the listing budget is 1% of the model context window by default (adjustable
  with `skillListingBudgetFraction`); when it overflows, descriptions are
  dropped starting with the least-used skills, removing the keywords needed to
  match a request. Listing cost is per skill, not per reference file.
- **Vercel Skills CLI** (<https://github.com/vercel-labs/skills>, README,
  `docs/creating-skills.md`, `docs/commands.md`): `npx skills add owner/repo`
  discovers skills; the root directory counts as a skill if it contains
  `SKILL.md`; a shallower `SKILL.md` shadows nested ones; `--skill <name>`
  selects among multiple skills. Today Taktwerk has one `SKILL.md` at the repo
  root, so the documented one-line install installs one skill.

### 4.2 Taktwerk-specific mechanics that constrain the choice

- **Fact:** `references/genres.md` is loaded whole whenever the skill decides
  it needs a sound/tempo/style prompt. There is no per-family routing today; the
  file's intro says "Load this when you need a sound, a tempo, or a style
  prompt." At 36 cards it is ~6.4k tokens. Doubling to 72 cards roughly doubles
  that to ~12–13k tokens loaded for any genre request, including simple ones.
- **Fact:** `SKILL.md` is 430 lines, ~6,193 tokens est. (repo validator; warning
  past ~5,000 accepted deliberately); its reference index lists 12 references.
  Adding family pointers there costs a few lines, still under 500; or
  `genres.md` can route to family files, though official guidance prefers
  references directly linked from `SKILL.md` / one level deep to ensure
  complete reads. The existing skill already points from `SKILL.md` to
  `references/genres.md` and has references that reference other references
  (e.g. `genres.md` ↔ `suno.md`), so the practical rule is: keep every new
  reference file a flat file in `references/` and make the when-to-read
  instruction explicit.
- **Fact:** `scripts/package_beta.py` only packages top-level
  `references/*.md`; flat family files ship; `references/genres/*.md`
  subfolders silently do not. Also its self-test asserts a fixed set of files;
  new family files will ship via the glob, but the clean-install/package test
  should be re-run and optionally extended.
- **Fact:** `validate_skill.py --project` counts cards only by reading
  `genres.md`; splitting requires updating that function and its self-test
  (and `COUNT_RE` docs checks if wording moves), or CI will fail/stop checking.
  It is easy to update, but it is real work and a source of drift if forgotten.
- **Fact:** `AGENTS.md`, `HANDOVER.md`, `RESEARCH-TODO.md`, `README.md`,
  `BETA-README.md`, `RELEASE.md` all describe the current single-file,
  single-skill shape in places. A structural move needs a grep-and-update pass
  (the repo has previously fixed doc-support drift; see `RESEARCH-TODO.md`
  Phase 7–8).
- **Fact:** Taktwerk already fought the "one rule, two homes" problem. Phase 8
  in `RESEARCH-TODO.md` records de-duplicating shipped references ("One home
  per rule, pointers elsewhere"; the v6.1 stacking rules were single-sourced
  between `genres.md`/`suno.md`/`check_song.py`). A separate genre skill would
  recreate that pressure across repositories with no automated cross-repo
  check.
- **Fact:** the repo's install promise is one command
  (`npx skills add mettbrot0815/taktwerk --agent opencode --global`) and the
  beta package is one zip with one `taktwerk/` folder. A second skill in the
  same repo would require restructuring to a `skills/` layout or changing the
  install command/flags and rewriting `README.md`/`BETA.md`/`INSTALL.txt`; a
  second repo adds a second install/update step for testers (and the friend
  loop currently updates one clone).

### 4.3 Options compared

| Option | What it is | Strengths | Costs / risks | Fit |
|---|---|---|---|---|
| **A. Flat expansion** | Keep adding cards to `references/genres.md` as one file; update counts/docs. | Simplest; existing workflow; validator count works; no structural diff. | File already 445 lines / ~6.4k tokens; every genre request pays for all cards; agent scans more irrelevant recipes; maintenance liability grows; no family structure; single flat list is harder to navigate; no evidence labels. | Acceptable for a few cards (judgement: ≤3–5) now; not for a real library expansion. |
| **B. Split references inside Taktwerk by family** | Keep one skill; `genres.md` becomes router/formula/vocab/BPM/Exclude/adaptation + family map; cards move to flat `references/genres-<family>.md` files (one level, listed in `SKILL.md` or routed with explicit triggers). Update validator, packaging test, docs, family headings. | Progressive disclosure at file level: formula + only relevant family loads; stays one coherent songwriting skill; one install, one CLI listing entry, one release; parallel to published skill practice (regiellis/NuNaught); scales to 60–100 cards; optional per-family evidence table/contribution ownership; keeps German-first method as core. | Structural PR (move cards, update validator + self-tests, docs, SKILL index, package test); need discipline to keep shared rules in one home; new file pointers must be explicit (when to read which family); cards still need evidence labels or most remain experimental; one more file path for agents to discover (OpenCode gives base dir + sample of paths; `SKILL.md` index is the reliable map). | **Recommended path if adding more than a small handful.** |
| **C. Separate genre project / skill** | New repo (or restructured multi-skill repo) with its own `SKILL.md`, description, triggers, release; users install Taktwerk + genre skill. Taktwerk either links optionally, keeps a minimal set, or drops genres. | Independent cadence/brand/audience; can cover producer/instrumental/multilingual/non-lyric workflows and a large library; keeps Taktwerk lean; community contributions; separate commercial product if desired. | Trigger overlap/competition with Taktwerk (both claim "Suno style prompt" / "song genre"); two skills often needed for one task → overhead/conflicting guidance per official scope guidance; users must install/update two things; no dependency field or reliable cross-skill invocation in spec; shared style formula/Exclude/clean-lead rules need a second home or drift; separate CI/trigger eval/brand/name/domain decision; owner time competes with open evidence gates and Track C name issue; commodity genre-prompt market is crowded; existing install/package/beta promises are single-skill. | Not better for "more genres in Taktwerk". Reasonable only as a deliberate separate product with distinct audience and owner plan. |
| **D. Data/generator pipeline** | Cards stored as structured data (JSON/YAML) and generated into Markdown references, with validators. | Schema validation, auto-counts, consistent fields, query/coverage reports. | Adds build tooling/complexity to a stdlib prose skill; card prose ("one do/don't", opt-in stack nuance, examples) resists rigid schema; contributors edit Markdown today; generator output diffs/noise; over-engineering for 36–80 cards. | Not recommended now; revisit only if the library becomes a maintained data product or contributions scale beyond human review. |

### 4.4 Recommendation and conditions

**Judgement, with reasons above:**

1. **Keep genre knowledge inside Taktwerk** as curated reference breadth. Genre
   choice is part of one coherent task (write/adapt the song and its style
   prompt); a separate skill would be narrower scope that forces two skills to
   load for one task, with overlapping triggers and shared rules that must stay
   in sync. The official coherent-scope guidance, the CLI/package/single-install
   reality, and the repo's own rule-single-sourcing history all point the same
   way.
2. **For a small addition (1–5 cards)**, Option A is enough: add the card(s)
   to the existing flat file with the rules already documented. Do not build a
   pipeline for five cards.
3. **For a real expansion (more than a handful / new families)**, do Option B
   first: family taxonomy + flat family reference files + router, validator and
   packaging updates, evidence status labels. This is the best way to include
   more genres without turning every request into a 13k-token scan or making the
   skill harder to trigger precisely.
4. **Do not start a separate genre project for this goal.** Revisit only if the
   owner deliberately wants a genre-first product for a different audience or
   business; then give it its own repo, description, trigger suite, single home
   for shared rules, brand decision and a stated market reason, and don't bolt
   it onto the Taktwerk repo root or make Taktwerk silently depend on it.
5. **Keep the beta's promise honest:** genre cards are reference recipes, not
   certified genre competencies; don't let the presence of a card imply render
   or native validation. If the German-rap lead wedge remains the promise,
   expansion should be framed as "helps when you name another genre", not a new
   product positioning.

## 5. A practical way to add genres in Taktwerk

### 5.1 Selection gate for new cards (proposed)

Apply in order; stop on a fail (judgement / synthesis of repo rules):

1. **Job to be done.** Does a user actually ask for it, or is it a pet genre/
   completeness list? Inputs: issues, tester reports, eval failures, our own
   catalog/German market data (§3.2–3.3), existing card usage. Do not use a
   single indirect catalog count as proof of demand.
2. **Fit.** German or English lyrics; Suno v6 family target; compatible with
   our prosody/pronunciation references (no native-language claim). For a
   non-German/English tradition, ask whether it is a style pastiche with
   English/German text (allowed only with an explicit caveat) or a language
   project (needs a native tester; currently out of scope).
3. **Distinctness.** Does it need its own recipe, or is it a variant of an
   existing family card (like the dark Deutschrap variant)? If two cards share a
   proof-string with only a label swap, make it a variant bullet, not a new
   `###` card. Prefer widening families/umbrellas with variants over microgenre
   proliferation.
4. **Six concrete production terms + card schema.** Can you write a proof-string
   with language/voice, genre + BPM, lead instrument + drums, vocal delivery,
   production/mix, mood (plus one do/don't and Exclude)? If you can't say it in
   concrete production terms, don't add it (`AGENTS.md`). Keep the dry-first
   solo default and opt-in stack line if the genre's wall is the point.
5. **Evidence status.** Record at creation: `recipe` (no render), or
   `render-tested (date, model, takes, who listened)`, or `native-checked
   (named reviewer, date, what was checked)`. Any claim in the card beyond
   production recipe (e.g. "Suno is strong at X") needs a `sources.md` row with
   confidence and date. If a new card is only a recipe, label it so; do not
   claim genre competency.
6. **Fit with context budget.** Add to a family that already exists if
   possible; if a new family is needed, check total file size and add routing
   in the index.

### 5.2 Proposed family taxonomy (for the split; judgement)

This groups the existing 36 without changing them yet; the exact filenames can
be shorter. Family headings in the Content list would also fix the
"under the right family" wording in `AGENTS.md`.

| Proposed family file | Existing cards (count) | Notes |
|---|---|---|
| `references/genres-punk-metal.md` | Oi! / street punk; Hardcore punk / D-beat; Pop-punk / emo; Arena rock / stadium anthem; Thrash / speed metal; Nu-metal; Doom / funeral doom; Post-rock; Industrial / NDH (9) | Punk/hard rock/metal; Post-rock could instead sit in a cinematic/indie family but its guitar-climax recipe fits here; Arena rock is rock/anthem. |
| `references/genres-german.md` | Deutschpop; Deutschrock; Hamburger Schule; Neue Deutsche Welle; Schlager; Partyschlager / Ballermann; Karneval / Kölsche Musik; Deutschrap (+ dark variant); Mittelalter-Rock; maybe Neue Deutsche Härte is inside Industrial/NDH (9 cards, NDH listed in punk/metal file) | German-language identity/culture cards; keep alphabetical or grouped with short "when to use" labels. Could split Schlager/cabaret later if it grows. |
| `references/genres-pop-dance-electronic.md` | Synth-pop / new wave; Eurodance / rave; Synthwave; Lo-fi / bedroom pop; Drum'n'bass; House / techno; Gabber / hardstyle; Piano ballad (8) | Broad pop/electronic; Piano ballad could live in a songwriting-roots family; new pop/R&B/ambient cards would join here (or split pop vs dance/electronic if file grows). |
| `references/genres-hiphop.md` | Boom-bap; Trap; G-funk; Horrorcore (4) + Deutschrap cross-reference | Small today; keep it for rap subgenre depth (drill, cloud rap, melodic rap) if the lead wedge expands. |
| `references/genres-roots-americana.md` | Outlaw country; Folk / singer-songwriter; Blues / swing; Ska / reggae (4) | Roots/Americana/folk-Blues-ska-reggae; a new R&B/soul card could sit here or in pop/dance; decide when added. |
| `references/genres-screen-cabaret.md` | Dark cabaret / waltz; Cinematic / orchestral (2) | Stage/screen/cabaret; add musical theatre/chanson here if ever. |

Plus `references/genres.md` remains the shared **router and method**: Contents
with family pointers, §1 style formula, §2 descriptor vocabulary, §4 BPM map, §5
Exclude field, §6 adapting an existing song, and a short "which family file to
read for which request" table. Keep shared rules there exactly once (point to
`suno.md` for v6.1 clean-lead, never duplicate). `SKILL.md` reference index
lists the family files or points to the router with when-to-load wording; since
OpenCode gives a sample of supporting paths and other hosts may preview files,
explicit pointers beat assuming the agent will list the directory.

### 5.3 Evidence labels and card lifecycle (proposed)

- Add a one-line status per card (or a compact table at the top of each family
  file) using the repo's evidence classes: `recipe` (default; no render),
  `render-tested (date, model, takes, listener)`, `native-checked (named
  reviewer, date, scope)`. This turns "36 cards look equal" into visible truth:
  likely 30+ start as `recipe`.
- Keep `genres.md`'s intro disclaimer, but make per-card status the first line
  after the proof-string or a table row so a reader cannot miss it.
- When a card gets render evidence, record it in the eval/results docs the same
  way the repo records other runs (date, model, commitment, who listened,
  limits); don't turn a single take or listening-agent note into "validated".
- Consider a lightweight "family coverage" table in the research/quality docs
  (demand signal, number of cards, tested cards, open questions) rather than a
  score or pass rate.

### 5.4 Tooling and docs changes that make expansion safe

Minimum for Option B (fact/mechanical; check with tests):

- `scripts/validate_skill.py`:
  - count cards across `references/genres.md` + `references/genres-*.md` (or a
    declared family file list) and update its project-mode logic + self-test
    (currently the self-test writes only `genres.md` with one `### One` and
    README "2 genre cards" to test mismatch; add a split-file case).
  - optional: check duplicate card names across files, each card has a proof
    string with a `BPM` token, at least one bullet, an `Exclude:` line; avoid
    brittle checks on instrument/drum words unless treated as warnings. Keep
    it a linter, not a judge.
  - `COUNT_RE` scans README/SKILL/HANDOVER for numeric count phrases; update
    if a file states counts and keep all three in sync.
- `scripts/package_beta.py`: top-level `references/*.md` glob already includes
  flat family files; add an assertion in `--self-test` or package test that a
  family file appears if the structure exists, and confirm no subfolder path is
  used (would silently not ship). Run clean-install test (RELEASE §4) before a
  release that changes packaging.
- `AGENTS.md`: define the family names and update "When adding a genre" to say
  which file + status line + when to update index; update layout map. Add the
  repo map entry for any new doc if relevant.
- `README.md` / `BETA-README.md` / `HANDOVER.md` / `SKILL.md`: update
  descriptions and counts (only where a count is actually stated); add family
  files to the `SKILL.md` reference index with when-to-read wording; keep
  `SKILL.md` under 500 lines and re-check the token warning.
- `.github/eval/README.md`: add one behaviour/routing case per new family
  (e.g. "Write a modern pop song…" or "Adapt this lyric to a metalcore
  arrangement…") that asserts the right family reference is read and the card
  is used; add a near-miss negative style-prompt case if descriptions change.
  Existing should-load/should-not-load trigger set must be rerun if the
  `SKILL.md` description changes (per `.github/eval/README.md`).
- `references/sources.md`: add rows only for new factual/practice claims
  (e.g. any genre reliability statement, market claim, or named artist
  reference); keep recipes labelled practice/judgement. `CHANGELOG.md`: dated
  entry; semver note (new genre = minor; docs-only research = Unreleased, no
  version bump under the 2026-12-15 post-tag exception until the next tag).
- CI: no new job needed; `validate.yml` already runs ruff, validator, all
  self-tests, examples and eval self-tests on Windows. Still run
  `pre-commit run --all-files` + canonical RELEASE §3 list on the branch.

### 5.5 Checklist matching the current Taktwerk process

For a real genre-card PR today (facts from AGENTS/RELEASE plus proposed gates):

1. Open/find the issue or tester report; state the goal and cap (how many cards,
   which families, evidence level expected). Confirm no open owner-local
   mailbox issues need handling (the mailbox is configured outside this public
   repo and its name is not recorded here).
2. Branch off `main` (`research/...`, `feat/...` or `docs/...`); keep one concern
   per commit; stage by path, never `git add -A`.
3. Decide card status (recipe vs tested) and write the card in the family file
   (or `genres.md` for a tiny addition) with proof-string, tempo, instruments
   incl. drums, vocal, production/mix, mood, one do/don't bullet, Exclude;
   dry-first solo default with opt-in stack line if relevant; six concrete terms.
4. Update router/index/Contents, `SKILL.md` reference pointer, `AGENTS.md`
   family wording, counts in README/SKILL/HANDOVER only where stated,
   `references/sources.md` rows for any non-recipe claim; add a dated
   `CHANGELOG.md` line; bump version per semver rules (minor for a new genre;
   under post-tag exception record in candidate/Unreleased and bump at next tag).
5. Update eval/behaviour docs if routing/description changed; record any render
   or listening evidence in the usual results files; do not spend credits without
   explicit owner OK.
6. Run `pre-commit run --all-files` then the canonical list in `RELEASE.md` §3
   (39 commands on 2026-12-19), including `validate_skill.py . --project`,
   self-tests and example checks; for packaging/release changes run §4 clean
   install.
7. Open PR with summary/evidence/limits, wait for green CI, review diff, merge;
   update `HANDOVER.md`/`RESEARCH-TODO.md` with what shipped and what is still
   evidence, and refresh installed copies (junction needs nothing; copies
   refreshed from `main`).

### 5.6 If the owner chooses a separate genre project instead

A minimal design if the product decision is "yes, separate": own repo with its
own `SKILL.md` (name/description not overlapping Taktwerk's triggers — e.g.
producer-facing style/instrumental prompting, not lyric writing, or a different
language/engine); own trigger eval set with near-miss negatives against
Taktwerk; one canonical home for shared style-formula/Exclude rules (link, do
not fork freely; accept some duplication if it must work without Taktwerk
installed); own versioning/CI/package/release; brand/name/domain check before
spend (Track C already shows the `Taktwerk` name is contested); install docs
that tell users why/when to install both; no second `SKILL.md` in the Taktwerk
repo root (root shadows nested skills in the CLI and changes the one-skill
install). Taktwerk should not depend on it at runtime; if it only links to it,
taktwerk's beta package must still work standalone.

## 6. How Taktwerk was checked for this note

Checked on 2026-12-19 on `main` `06d812b` before creating the research branch:

- **Mailbox:** owner-local private mailbox checked (not documented in this
  public repo) → 0 open issues; no mailbox work this session.
- **Public repo:** 0 open issues/PRs; latest merged PR #158
  (`docs/handover-eval-followup-2026-12-19`); protected `main` ruleset
  `Protect main` active, requires PR and `checks (windows-latest)`.
- **Baseline checks (fact):** ran all 39 commands from `RELEASE.md` §3 on this
  host (Python 3.12.10, pre-commit 4.7.0, optional tools present). All passed.
  The one apparent red was a parser mistake in my run (I passed the trailing
  comment `# needs the optional audio tools` as CLI args to `take_check.py`);
  re-running `python tools/audio/take_check.py --self-test` passed. Key
  outputs: `validate_skill.py . --project`: valid (430 lines, 671 char
  description, ~6,193 tokens est.); `package_beta.py --self-test` passed;
  examples clean; `pre-commit run --all-files` passed (including gitleaks);
  doctor reports Python 3.12.10, core files OK, host and venv tools present,
  espeak-portable present.
- **Data inspection:** downloaded the public catalog.json snapshot (2026-09-17)
  to a temporary folder outside the repo; parsed with Python stdlib; computed
  counts above. No repo files were generated from it; the temp file is not
  committed.
- **External pages:** fetched and read the official Agent Skills spec/best
  practices/description guide, Anthropic best-practices/engineering/skills
  docs, OpenCode skills docs, Vercel skills CLI docs, MusicBrainz genre list,
  Discogs guidelines/styles dataset, BVMI 2025 market page, Skoove study page
  and summary, HookGenius tag research, the Music for All paper page, and the
  comparative GitHub skill trees; dates/URLs in §8.
- **Tooling/process findings worth a follow-up PR (not changed in this docs
  note):**
  1. `AGENTS.md` says "under the right family" but `genres.md` has no family
     headings/taxonomy.
  2. No automated card-schema check; our keyword audit found Outlaw country and
     Ska / reggae proof-strings without a drum word and Post-rock without a
     production word (fix or waive deliberately).
  3. `validate_skill.py` counts cards only from `references/genres.md`; a
     split needs validator/self-test updates. `COUNT_RE` checks README/SKILL/
     HANDOVER; README currently has no count phrase, so only two files actually
     enforce it today.
  4. `package_beta.py` only picks up top-level `references/*.md`; family files
     must be flat (which also fits the one-level-deep guidance).
  5. `SKILL.md` Q3 defaults to rap subgenres ("nie Pop, außer der User will
     es"), while the reference carries 36 cards across many families; decide
     explicitly whether that stays as the beta's lead-wedge stance or adapts
     when the user names another genre.
  6. Historical count drift (25 in docs vs 28 headings initially; "not 25 or
     27" correction) shows why count checks matter; keep them when splitting.

## 7. Open decisions for the owner

1. **Goal:** Is the next step "support users who name a genre we don't cover"
   (keep Taktwerk method-first; small curated additions), or a genre-first
   standalone product/business (separate repo, brand, audience, trigger suite)?
   This note recommends the first and not the second unless a product case is
   made.
2. **Scope/cap:** Which families are in the first wave, how many cards per
   release, who writes/verifies recipes, and what evidence status is required
   before a card ships (`recipe` allowed vs want render/native evidence first)?
3. **Structure:** Split `genres.md` into family references now (before adding
   cards) or only after a threshold? The recommendation is split first if more
   than a small handful are planned; the split needs a small validator/self-test
   update and `SKILL.md` index edits.
4. **Positioning:** Keep the beta promise "German rap / German that sounds
   German" and treat other genres as reference recipes (current `BETA.md`), or
   make genre breadth part of the promise/marketing? The latter needs evidence
   and probably more than cards.
5. **Separate project criteria:** If a separate genre project is still wanted,
   write down the distinct audience, name/domain/trademark plan (Track C open),
   shared-rule ownership, trigger suite and maintenance owner before creating
   the repo.
6. **Card repairs:** Fix the two drum omissions and one production omission (or
   consciously waive) and decide the family taxonomy when the file is next
   touched.

## 8. Sources and evidence

Internal (all repo-relative; checked 2026-12-19 at `06d812b`):

- `AGENTS.md` — hard rules, claim labels, "When adding a genre", update
  protocol, layout rules.
- `SKILL.md` — description, wizard Q3, reference index, known-issues block.
- `BETA.md` — deliberately narrow German-rap beta, what the checker cannot do,
  what will not be added.
- `README.md`, `BETA-README.md`, `CONTRIBUTING.md`, `RELEASE.md` — install,
  packaging, canonical 39-command list, evidence classes, release blockers.
- `references/genres.md` — 36 cards, formulas, descriptor vocab, BPM table,
  Exclude, adaptation; `references/suno.md`, `references/suno-workflows.md`,
  `references/sources.md`, `references/known-issues.md`,
  `docs/v6-1-chorus-stacking.md`.
- `scripts/validate_skill.py`, `scripts/package_beta.py`,
  `scripts/check_song.py`, `.github/workflows/validate.yml` — checks and seams.
- `.github/eval/README.md`, `.github/eval/RESULTS.md`,
  `.github/eval/suite/` — trigger/behaviour cases W01–W14, T1–T11, B1–B14,
  labelled limits.
- `HANDOVER.md`, `RESEARCH-TODO.md`, `QUALITY-TODO.md`, `CHANGELOG.md` — state,
  open evidence, parked items, Track C brand facts, decisions.
- Git history of `references/genres.md` (`fff63b6`, `5161644`, `6359b5d`,
  `3fde5fb`, `43e7e14`, `21d857b`, `0cc4f07`, `672fad9`, `b2c83ab`) and
  `git show fff63b6:references/genres.md` vs its `CHANGELOG.md`.
- `examples/` and `examples/README.md` — fixture roles and limits.

External (URLs checked 2026-12-19 unless noted; labels as in text):

| Claim / topic | Source | Confidence / note |
|---|---|---|
| Agent Skills frontmatter, progressive disclosure, one-level references, no dependency field | <https://agentskills.io/specification> | Official spec |
| Coherent skill scope, moderate detail, when-to-load references | <https://agentskills.io/skill-creation/best-practices> | Official guidance |
| Description carries triggering, near-miss negatives, train/validation trigger testing | <https://agentskills.io/skill-creation/optimizing-descriptions> | Official guidance |
| Skill authoring best practices: 500-line body, one-level refs, TOC >100 lines, description selection among 100+ skills | <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices> | Official vendor docs |
| Spirit of progressive disclosure; effectively unbounded bundled files | <https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills> | Official engineering post |
| Skill listing budget 1% of context, descriptions dropped starting with least-used when overflow | <https://code.claude.com/docs/en/skills> and settings reference | Official docs |
| OpenCode lists skill id/name/description per step; loads body via skill tool; sample of up to ten supporting paths; files not auto-loaded | <https://opencode.ai/docs/skills> | Official docs (via Context7 `/websites/opencode_ai`) |
| Skills CLI discovery, root SKILL.md, shadowing, `--skill`, install formats | <https://github.com/vercel-labs/skills> and `docs/creating-skills.md`, `docs/commands.md` | Official CLI docs |
| MusicBrainz genre list is thousands of entries (>2,000 on page; Soundlore says 2,212) | <https://musicbrainz.org/genres> ; <https://github.com/aydearcas/Soundlore> | Checked list page / secondary count |
| Discogs genres vs styles; styles limited to avoid unmanageable list; 758-row (incl. header) extracted styles CSV | <https://support.discogs.com/hc/articles/360005055213-Database-Guidelines-9-Genres-Styles> ; <https://github.com/hastefuI/discogs-dataset-genres-styles> | Official guidelines / extracted list |
| Suno catalog snapshot: 21,087 songs, 18,634 tagged, 99,382 unique tags (81,361 once), top tags, model-version mix (pre-v6 heavy), token counts in §3.2 | <https://huggingface.co/datasets/wren11ws/suno_trends>, file `catalog.json`, snapshot 2026-09-17 (`592109b`) | Our analysis; dataset is engagement metadata, undocumented tag extraction, pre-v6; reported low-medium, not proof |
| Existing catalog evidence in the repo (median 9 descriptors, 185 chars, top descriptors, etc.) | `references/sources.md` §"Data — public catalog analysis" | Repo already labels as engagement metadata, not a quality study |
| BVMI 2025: Pop 26% audio-streaming revenue, Hip-Hop/Rap 21%, Rock/Hardrock/Metal 31% physical, Deutschpop 4.4%, Schlager 2.2% | <https://www.musikindustrie.de/wie-musik-zur-karriere-werden-kann/markt-bestseller/musikindustrie-in-zahlen-2025> | Official industry yearbook, via search extract; secondary summaries at radioszene.de/214180 and upcomingsounds.com add Jazz 1.6%, Klassik 1.4%, Volksmusik 0.2% |
| Spotify Top 200 Germany analysis: 48% local positions, 73% of local success Hip-Hop/Deutschrap, 21% Pop, 12% Electronic/Techno, <3% Rock/Metal, 0.3% Schlager | <https://www.skoove.com/blog/spotify-local-vs-global-music-germany> ; summaries at upcomingsounds.com | Secondary analysis (May 2024–Jul 2025, 73 countries), not writing-demand data |
| Suno style-tag reliability claims: 333 tags, genre+subgenre 60–70%, 5–8 tags sweet spot, self-described practitioner research | <https://hookgenius.app/learn/suno-style-tag-research> | Reported/practice, low-medium; contradicted by other community reports, not controlled |
| Conflicting community takes on v6 weak/strong genres | <https://undetectr.com/blog/suno-v6-reactions> ; <https://www.piclumen.com/blog/suno-v6-review> ; <https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/reference/suno/best-practices.md> ; repo `sources.md` low-confidence ordering | Reported only; cite as disagreement, not fact |
| Non-Western genre under-representation and cross-cultural adaptation in music generation | "Music for All: Representational Bias and Cross-Cultural Adaptability of Music Generation Models", ACL Findings NAACL 2025, <https://aclanthology.org/2025.findings-naacl.258.pdf> / arXiv:2502.07328 | Peer-reviewed; not Suno-specific; transfer is judgement |
| Comparable skill trees: genre families as reference files inside one skill | <https://github.com/regiellis/suno-songwriter-agent-skill> ; <https://github.com/NuNaught/suno-songwriting-skill> ; <https://github.com/jayweiler/suno-song-creator> | GitHub tree/README observation 2026-12-19; not a quality endorsement |
| Commercial genre prompt bundles: 200 genres / 10,000 prompts, promo around $20–30 | <https://sunoaipromptguide.org/10000-suno-ai-prompts> ; <https://chillpanic.store/en-usd/products/500-pop-prompts-for-suno-ai> ; <https://www.youtube.com/watch?v=qlYxYnpwHu8> | Marketing claims, reported; illustrates commodity volume, not effectiveness |
| Taktwerk's name/domain/trademark facts (Track C) | `RESEARCH-TODO.md` Track C / `HANDOVER.md` | Repo record from 2026-12-18; no legal conclusion or spend |
