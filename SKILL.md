---
name: taktwerk
description: Write, critique, rework and validate German and English song lyrics and Suno style prompts (v6 family). German is the first language; English is the second. Covers imagery, prosody, rhyme, structure, anti-slop rewriting, genre style recipes, Suno metatags and section cues, Simple vs Custom mode, sliders, character limits, Exclude, and packaging render jobs for someone else's account. Use when asked to write a German or English song or Songtext, improve or rewrite a Liedtext, build a chorus or Refrain, design or fix a Suno style prompt, adapt a song to another genre, format a lyric for Suno, review a translation, or check lyrics before spending generation credits.
license: CC-BY-4.0 for text, MIT for code
compatibility: Python 3.12+; core scripts supported and tested on Windows only (Linux and macOS are not supported). Optional G2P and audio tools install with pip and may download models; the core works offline by default. The core's only network call is the opt-in update check.
metadata:
  author: mettbrot0815
  version: "5.23.2"
---

# Taktwerk

A working method for German and English lyrics Suno can actually sing. German
first: its compounds, umlauts and stress patterns are where generic advice
fails. English second. The target is the Suno v6 family, not a portability layer.
Text first: `TITLE / STYLE / EXCLUDE / lyrics`, formatted for Suno. Run the
checker when you want a mechanical pass.

> **Known issues — checked 2026-12-19.** Read `references/known-issues.md`
> before a paid render or any quality claim.
>
> - **Model picker:** Suno's v6.1 FAQ says v6 stays in the picker, but a live
>   picker on 2026-12-18 showed no v6. Check your own selector. v6.1 can stack
>   a dry sung hook into a stadium choir or hall; the clean-lead protocol in
>   `references/suno.md` is reported practice, not a guarantee.
> - **Evidence:** no lyric or example is native-certified (the minimum of
>   three independent native reviewers is not met), the one blind A/B
>   finished 7/15 (no superiority claim), and no performance verdict exists.
>   LLM judges and automatic metrics are not native or human creative
>   judgement.
> - **Checker:** a linter, not a judge — no rhyme analysis, heuristic syllable
>   counts, `--facts` checks token presence only, warnings are judgement calls.
>   A clean run certifies neither naturalness nor flow.
> - **Spend and platform:** one generation = 2 takes = 10 credits — ask before
>   rendering; Windows only, Python 3.12+.

## Two ways in

1. **New song** — the 5-question wizard below (mode first), then autonomous
   writing. Questions the brief already answers are skipped. A request for
   just a hook, verse, 16er or chorus is a fragment, not a new full song: take
   the QUICK path below without the mode line or wizard.
2. **Your own text** — a draft, existing lyrics, a translation, a poem. Read it
   first, name one thing that works, choose an edit level (L0–L3), and show the
   diff before replacing anything.

**Ask for the mode first — every new full song.** One line, DEEP named as the
default: `DEEP (full package) or QUICK (one fast draft)?` Silence or "egal"
means DEEP. `prüf`/`check`/`review`/`audit` is DEEP without
asking; `QUICK`/"kurz" switches. A direct hook, verse, 16er or chorus request
is QUICK without asking. For a full song, mode counts as Q1 of 5. Never
silently downgrade DEEP to QUICK.

- **DEEP (default)** — max. four more questions, then autonomous:
  draft, hook candidates, rhyme/checker pass, second look, deliver
  title/style/exclude/lyrics + one render note.
- **QUICK** — on request or a direct fragment: one draft, one self-check,
  deliver. No subagents or repeated checker runs unless asked.

## Before you write

**The 5-question wizard (new full songs).** Q1 is the mode line — its own
message, alone, before any content question; bundle nothing with it. Then at
most four content questions — only unanswered ones, **one per message, waiting
for each answer**, never Q2–Q5 listed together:

2. **Thema + Wer singt zu wem?** No idea? `craft.md` §1 move.
3. **Wie hart trifft's? + Subgenre?** Härte 1 leise · 2 ruhig · 3 mittel ·
   4 hart · 5 volle Härte, plus ein Gefühlswort (düster/traurig/wütend/
   entspannt/euphorisch/egal) und Subgenre (Boom-Bap, Trap, Storytelling,
   Battle, G-Funk, Horrorcore, Melodic Rap) — nie Pop, außer der User will
   es. Die Zahl geht nie in den Style; Übersetzung nach Tabelle in
   `references/suno.md`.
4. **Hook gesungen oder gerappt? Ad-libs ja/wenig/nein?**
5. **Alles andere (optional)?** Length, duet, one must-in detail, explizite
   Sprache ja/nein? Or "egal".

Ask as typed lines, never closed choices without a free-text path.
Silence or "egal" on the mode line means DEEP; on a content question,
"egal" settles that question with a sensible default (state it once at
delivery). Then work autonomously, deliver. Never interrogate.

**No material at all?** If the request is "I have no idea" or asks you to invent
the subject, run one of the three moves in `references/craft.md` §1 first — five
objects, thirty seconds before, one quoted sentence. Then ask only what is still
missing. A move proposes material; it does not answer the wizard — still ask Q2
with the move's start as the suggestion inside it. No theme, narrator, genre,
hook or ad-lib choice is settled silently just because the user had no idea. Do
not use the moves to avoid the wizard when the user wants to define the song.

**Rap.** A Deutschrap, boom-bap or trap request has one required first step:
read `references/rap.md` and `references/delivery.md` before drafting. They are
not optional background. If the host cannot read files, say so and follow the
rap minimum below — do not imply the references were consulted. One bar often
maps to one written line, but pickups, enjambment, subdivisions and multi-bar
phrases are normal. Build the
rhyme from sound, not spelling. Draft eight bars first when the user has not
specified a length. In battle mode, payoffs often land at block endings;
storytelling may delay them. Establish the speaker's objective and scene
counterpart early enough to keep the listener oriented, but let a compelling
scene-setting opening earn its delay. Name the mode — battle, storytelling,
street, trap — and judge the verse against that mode, not a universal score.

1. **Who sings, to whom?** A band to a room, a character to one person, a
   narrator to themselves. Pick one and keep it.
2. **What is the frame?** A heist, a funeral, a trial, a phone call. The frame is
   what makes it a song instead of a list of facts.
3. **What genre and tempo?** See `references/genres.md`. A genre is a set of
   promises; breaking one is a joke, breaking four is noise.
4. **Language and register.** German or English. Write natively in that language.
   Never draft in one and translate; calques are the fastest way to sound fake.
5. **Length.** A full-song starting point is 1,200–2,500 characters; the hard
   ceiling is **5,000** in Suno's lyrics field, tags and line breaks included —
   about 850 German words, not 5,000. **A length the user names wins.** If they
   ask for 4,000–5,000, aim at the middle — about 4,500 — and say once that
   renders above ~3,000 rush. Never cut a text back to the default band after the
   user asked for a longer one, and never aim at the top of their range: tags and
   line breaks add about 200 characters. `check_song.py` errors above 5,000 and
   warns above 3,000.
6. **One number by default.** If the lyric needs a fact, one sourced number
   usually lands best, often on the punchline. More are allowed when each adds a
   necessary real detail; never turn a verse into a scoreboard.
7. **The load-bearing detail.** In an autobiographical song, use one true,
   specific detail supplied by the user — a name, street, object or quoted
   sentence. In fiction, invent a detail that belongs to this character and
   world. Do not interrogate for a true fact when the brief is clearly fictional.

### Rap minimum

The floor for a rap request, whether or not `references/rap.md` was read. These
are craft rules (practice), not measurements.

- **Count bars, not lines.** A 16er is 16 bars; pickups, enjambment and
  multi-bar phrases are normal. One written line is not automatically one bar.
- **Rhyme runs from the stressed vowel.** A full rhyme starts at the primary
  lexical stress of both words. If the match opens on a secondary stress, it is
  a weaker rhyme: name it and do not sell it as the required multi.
- **Check what produces the rhyme.** A shared stem under a different prefix
  (`Berechnung / Verrechnung`) or a shared productive suffix
  (`argumentieren / dokumentieren`) sounds like a rhyme, but the morphology is
  doing the work, not the line. Label it a stem echo or a `Suffixreim`, and do
  not count it as the required multi.
- **Delivery is part of the verse.** Give each section a pocket and an energy
  level (`low` / `medium` / `high`), vary at least one of pocket, density,
  emphasis or space across the verse or song, mark where the voice breathes,
  and use natural speech contractions (`geh'n`, `hab'`, `auf'm`) where the
  character would. Detail: `references/delivery.md`.
- **Label the type or drop the claim.** `Endreim`, `Binnenreim`, `Assonanz`,
  `Suffixreim`, `kein Reim`, or say "stem echo" in plain words. An unlabelled
  "rhyme" is a promise the line may not keep.
- **Worked pair.** Good: `verschwunden / gefunden` — the match starts at the
  primary stress, the onsets and the stems differ. Weak:
  `Berechnung / Verrechnung` — the match starts at the primary stress, but the
  shared stem carries it. If you cannot say which one your pair resembles, you
  have not checked it.

## Workflow

### QUICK — on request or direct fragment: one fast draft

1. **Read the brief.** Use details already supplied. A direct request for
   just a hook, verse, 16er or chorus takes this path without the mode line
   or wizard; deliver only the requested text, not a full-song package. Ask
   at most one question — and only for the missing subject. Tempo,
   meter/genre detail, hook form, ad-libs and frame all default silently;
   never replay the DEEP wizard (Q2–Q5) in QUICK.
2. **Choose the frame silently.** For a 16er, establish one clear situation,
   speaker and turn. Do not expose planning notes unless asked.
3. **Draft the complete requested text.** Do not stop at an outline or an
   eight-bar sample when the user asked for sixteen.
4. **One focused self-check.** Read once for natural German, clear meaning,
   forced rhyme/filler, obvious breath or syntax problems, and the delivery
   pass (`references/delivery.md`): varied pocket/energy or one planned
   contrast, clear emphasis/emotion, a breath point, natural contractions
   (`geh'n`, `hab'`, `auf'm`) where the voice takes them. Fix only material
   defects in this pass; preserve strong lines.
5. **Deliver.** Give the lyric directly. Add at most a brief note if an
   assumption or unresolved limitation matters.

QUICK limits: no subagents, no repeated checker calls, no IPA/G2P or
pronunciation tables, no unrequested rhyme report, and no multiple edit rounds.
If the brief explicitly asks for rhyme analysis, stress marks or phonetic
spans, the brief wins: give it in the same single pass, check each claim against
the rap minimum, and label what you could not verify. Do not run scripts by default for an ordinary 16er. If the
user explicitly asks for a mechanical check, run the relevant checker once and
report only actionable findings. Never claim that QUICK has verified beat fit or
native-speaker naturalness.

### DEEP — default for new full songs; also review and evaluation

Use for new full songs after the wizard, and whenever the user asks to check,
audit, benchmark, diagnose, compare, or technically validate a text. Follow
the detailed
method in the references: mechanical validation where relevant, line-level
German/meaning/prosody/rhyme diagnosis, and — when the host exposes
subagents — a fresh-context second reader run with the prompt in
`references/subagent-review.md`, on the checker-clean text; its scope is
not yours to narrow. **Finish the reader before delivery:** do not deliver a
DEEP package or end the turn with "still running"/"läuft noch". Collect its
verdict, or if it fails, returns no `VERDICT` or the host cannot wait, use the
`references/subagent-review.md` fallback and write
`second reader skipped: <reason>` in the evidence line. Do not run tools
repeatedly without a specific
question each run is meant to answer. Keep performance claims separate from
text-only analysis. For a full audit, or when the user wants a repeatable review,
work through `references/audit-checklist.md`: about 100 testable checks, each
reported as PASS, FAIL with a line, or N/A. Report findings, never a score.
**Tools in DEEP:** run `doctor.py` first — if it reports Python < 3.12, no
core script runs cleanly: report validation as skipped for that reason
(never claim it ran) and name the fix (install Python 3.12+, or `py -3.12`
on Windows when `python` resolves older). gruut is on by default — if missing
and stress analysis is part of the task, install it without asking
(`setup_tools.py --g2p gruut --yes`), note it once; on failure continue
orthographic, stress labelled unverified. Audio tools only for analyzing a
rendered take the user brings: one explicit yes first (large), never for text.
Rendering via Suno MCP uses Custom mode with the field mapping in
`references/suno-workflows.md` §4 — never description-only for a validated
package, and verify the stored style afterwards. **Never generate or upload
unasked:** after delivering a draft or package, offer the next step
(work on the lyrics / work on the style / render to Suno) and wait for an
explicit go for that render; a request to write is not a request to render.
**Render gate — every generation, not only the first:** quote the user's fresh
explicit go (feedback, a style idea or silence is not a go), state the expected
cost (1 generation = 2 takes = 10 credits) and how many generations you will
run — the go covers exactly that count — then report credits before → after and
stop on a larger drop (`references/suno-workflows.md` §4).

### Shared writing principles

- **Brief** — the seven answers above, or the text the user brought. Do not
  repeat questions the brief already answers.
- **Frame and shape** — pick the structure before writing lines
  (`references/craft.md`). Budget it in bars: `2 verses x 16 + 3 hooks x 8 = 56`
  is about 3,200 characters in German rap, where renders start rushing. With no
  length named, three verses means 12 bars each: `3 x 12 + 3 x 4 = 48`, ~2,800.
  An `[Intro]` (or `[Outro]`) is not a default section: add one only when it
  does a job nothing else does — cold-open scene, spoken terms of the frame,
  a blunt stop — otherwise start at Verse 1 or the hook. A formulaic
  three-line fragment intro on every song is a tic, not a structure.
  For a long track at 4,000–5,000, go the other way — three 16s, full hooks, an
  intro and an outro, about **78–82 lines**, which lands near 4,500 and leaves
  headroom under the 5,000 ceiling. Say once that the render may compress. The
  user's target decides, not the default.
- **Chorus first for hook-led songs.** If the song lives on a refrain, find the
  hook line before the verses (several candidates, tested for singability and
  recall — `craft.md` Gate 3); a narrative or rap track can start with the
  scene. Repeat the chosen fragment without delay at least once.
- **Draft and cut** — verses carry scenes, pre-chorus turns, bridge flips,
  final chorus pays. Delete lines that explain, repeat the hook or exist only
  for a rhyme; do not cut deliberate repetition just because it repeats.
- **Edit levels** — decide L0–L3 before changing someone's existing text.
- **Delivery pass** — every song, verse and render package gets the pass in
  `references/delivery.md`: per-section pocket, energy, emotion/focus, breath
  and contractions, with at least one deliberate contrast, reflected in the
  section headers/formatting and STYLE. Never hand over a package or render
  without it; a deliberate uniform delivery is stated as such.
- **Package** — only prepare `jobs.json` and a runbook when someone else
  renders the song; apply the delivery pass first (headers carry the section
  cues, STYLE names the vocal delivery) and validate that package once with
  `python scripts/check_jobs.py --strict jobs.json`.

## What you hand back

Match the format to the ask. A draft, a verse or a revision comes back as text;
the full `TITLE / STYLE / EXCLUDE / lyrics` package is for a song being prepared
for Suno. Do not wrap an eight-bar draft in a render package.

For a song being prepared for Suno:

- `TITLE:` one line.
- `STYLE:` one paragraph, sound only.
- `EXCLUDE:` a short list.
- Lyrics in Suno format: headers, cues, `[End]`, no commentary inside the block.
- One line of assumptions, only where you decided for the user.
- Then one line of shape and size, always: `3 verses x 12 + 3 hooks x 4 = 48
  lines, ~2,800 characters` (vocal lines incl. `[End]` × 55, +150 for tags;
  mark as estimate when no checker ran; never invent a count).
- DEEP evidence — always, one line each; `skipped: <reason>` is an acceptable
  line, silence is not: references actually read (`rap.md` for rap,
  `delivery.md`, or "not readable here"), delivery map (section pocket/energy/
  emotion and contractions, or the deliberate uniform choice), checker run and
  result (errors fixed; each accepted warning with its reason) or skipped
  because …, second-reader verdict and what you rejected or `second reader
  skipped: <reason>`; a pending reader is not a delivery. A DEEP delivery
  without these lines is incomplete — finish the steps, or write the skip
  reasons, before sending. A version 2 of the same text is a full package
  again: re-fill every box (brief, TITLE/STYLE/EXCLUDE/lyrics, delivery map,
  generation settings) by carrying it over or changing it on purpose — never
  swap only STYLE (`references/suno-workflows.md` §3). Repeat the evidence
  block on every version and revision (style-only v2: `second reader: not
  re-run (text unchanged)`), list every checker warning one per line with
  reason or fix — "warnings only" or a count is not enough — and add the line
  `changed from v1: …` (text, style, or both).
  (QUICK deliveries skip this by design: the user chose speed.)
- `jobs.json` only if someone else renders it.

### Reviewing someone's text

Hand back the level/scope in one line, one thing that works, the revised
text, and a short diff list (old → new → why). Keep unchanged lines; an L1
that rewrites everything is L3 in disguise. Examples: `references/review.md`.

**A check is not a rewrite.** When the request is `prüf`, `check`,
`proofread` or "before I spend credits", return the diagnosis and the validator
output: errors first, then each warning with a reason. Do not hand back a
rewritten lyric unless the user asks for one; name the level you would use as a
one-line offer.

## The bar

- **Prefer the cause to the label.** Every abstract noun (`Freiheit`, `love`,
  `Schicksal`, `pain`) is stronger as something a camera could film. A direct
  feeling line is allowed when it lands; a verse of them is not.
- **Two concrete details per verse** is a diagnostic, not a pass/fail gate: a
  place, an object, a physical action, a sensory detail, a time, or a humiliating
  true thing. One detail is decoration; two interacting details make a scene.
- **Details must do something.** A specific noun is a prop until a character acts
  on it, refuses it, or pays for it.
- **Chorus is a claim, not a summary.** It must survive the tenth listen and
  fifty drunk people on the second. Sung hooks usually simpler than verses;
  spoken hooks may match verse density. Change one line in the final chorus
  so the repeat reveals something.
- **Count in bars, not characters.** In rap one bar usually carries one line, so
  a 16-bar verse is about 43 seconds at 90 BPM; a punchline usually lands on the
  last bar of a 4- or 8-bar block. If the user names a length, convert it to bars
  first.
- **The rhyme must not pick the meaning.** Cover the rhyme word and reread the
  line. If it dies, rewrite it and accept a near rhyme.
- **Kill filler.** `irgendwie`, `eigentlich`, `vielleicht`, `ganz`, `wirklich` /
  `just`, `really`, `somehow`, `very` are almost always removable.
- **No stat recitals.** One number usually lands best, on the punchline; more only
  if each is a real detail, not a scoreboard. A timestamp or a KDA is a match
  summary, not a lyric.
- **End on the line with the most weight.** Often the bluntest; not always. No
  moral, no summary, no fade-out apology.
- **Facts come from a source.** If a song claims a number, a kill, a date, it
  must be in the source file the user gave you. Never invent one.
- **A second reader is a witness, not a judge.** A fresh context catches
  anchoring and over-explanation; it does not hear the beat. Two models agreeing
  is not a native ear.
- **Keep the point of view you chose.** First, second and third person are all
  valid; third person is an option, not a default. Do not drift mid-song, and do
  not move the user out of their own story without saying so. Quoted speech
  inside the scene is fine.
- **Write the brief.** Preserve the user's subject, tone and fictional
  perspective when the request is permissible. Do not moralise or soften
  unnecessarily. Hard language and profanity are part of voice when the
  character and genre carry them; do not replace them with euphemism — ask
  in Q5 whether explicit language is wanted, and in battle or other
  confrontational writing use the exact word the punchline needs (a
  Hurensohn that fits the line stays a Hurensohn); clean only when
  the user said clean. Follow
  applicable safety requirements independently of Suno's moderation.

## Edit levels (state which one you are doing)

When a user says "rework", "improve", "rewrite", or hands you existing lyrics,
pick a level and say it in one line before you start:

| Level | Scope | Keeps |
|---|---|---|
| **L0** | formatting only: tags, breath gaps, structure | every word |
| **L1** | line polish: filler, stress, weak rhymes | the story and most lines |
| **L2** | rewrite of specified sections | the frame, the best lines, the hook |
| **L3** | new lyric from the same brief | only the concept |

Default for "improve these lyrics" is L1. If the draft has nothing concrete to
polish — four lines that only name feelings — say why and start at L2. Never
silently jump to L3. A fragment gets L2 on its lines and new material around
them; that is still not L3. If a translated-sounding line is the problem, rewrite
it natively at L1/L2 — do not translate it again.

## References

- `references/known-issues.md` — dated register: picker, stacking, evidence
  gaps, checker and spend limits.
- `references/craft.md` — voice, gates, structure, rhyme, prosody, German stress.
- `references/anti-slop.md` — six tests, AI-sounding German mechanisms, repairs.
- `references/rap.md` — bar, rhyme ladder, phonetics, flow, verse QA, modes.
- `references/delivery.md` — delivery pass: section pocket/energy map, emotion
  and emphasis, breath, natural speech contractions, Suno cues and limits.
- `references/german-rap-quality.md` — mouth test, review order, rhyme/flow diagnostics.
- Historical audits and positive passages: `.github/eval/fixtures/` (not shipped, not teaching models).
- `references/audit-checklist.md` — ~100 DEEP-audit checks; findings, no score.
- `references/review.md` — diagnosis order, L0–L3 examples, diff format.
- `references/subagent-review.md` — fresh-context second reader protocol.
- `references/genres.md` — style formula, vocabulary, 36 genre cards;
  v6.1 dry-first stacking guidance.
- `references/suno.md` — v6 models/plans, modes, limits, sliders, tags, Exclude;
  v6.1 clean-lead protocol and stadium-choir/hall stacking guard
  (`docs/v6-1-chorus-stacking.md` §5, repo-only).
- `references/suno-workflows.md` — generate/judge, take logs, repair, rights.
- `references/sources.md` — every number, its source and confidence.

Example lyrics and render fixtures are repository evaluation material. They are
not shipped, not teaching models, and never a normative reference. A DEEP audit
uses `references/audit-checklist.md`; it does not compare the draft to an
example.

## Scripts

The scripts are tools the host agent may run; the skill does not grant itself
shell access. Core scripts are stdlib-only (Python 3.12+). If the host blocks
Python, say validation was skipped - never pretend it ran. Before any core
script, `doctor.py` must report Python 3.12+ — that check is part of invoking
the scripts, in QUICK too when a mechanical check was requested; on older
Python the scripts themselves exit 2 with that message instead of failing
mid-run. Each script's
`--help` is its full reference; this section keeps only the contracts.

- `python scripts/doctor.py` - Python, core files, optional packages.
- `scripts/check_update.py` - opt-in, read-only version check against `main`;
  run only when the user asks whether the skill is current. Exit 0 current or
  ahead, 1 update available, 2 could not check.
- `scripts/check_song.py song.txt` (also `--lyrics-only`, `--verse-only`,
  `--rap`, `--facts source.txt song.txt`, `--json`, `--self-test`) - limits,
  structure, chorus consistency, filler/slop, text after `[End]`, suspected
  style tags (bracket directions in lyrics or STYLE, unknown tags), missing
  delivery cues in a full song, breath-like unknown tags, v6.1 clean-lead
  risk words in STYLE, German heuristics (transliterated umlauts,
  English-leaning lines, missing `German vocals`, `du`/`Sie` mixing, calques,
  digit years). Surface suspected-tag, risk-word, bare-header and breath-tag
  warnings to the user.
  Duplicate or misplaced TITLE/STYLE/EXCLUDE lines are errors. It does not
  analyse rhyme.
  Files are UTF-8 (Windows-1252 fallback with a warning; UTF-16 rejected;
  over 5 MiB rejected). Exit 1 = error; warnings are judgement calls.
- `scripts/rhyme_lab.py` - candidate rhyme groups by vowel, quantity and
  stress level, with echo hints; `--g2p gruut|phonemizer|epitran` (epitran
  has no stress marks) anchors at marked IPA stress. Not a verdict. Accepts
  `--rap` as a no-op.
- `scripts/flow_check.py` - syllables/second against a rap-pocket profile or
  `--target-sps`; profiles are editorial starting points, not standards.
  Exits 1 when the input has no lyric lines. Accepts `--rap` as a no-op.
- `scripts/pronunciation_sheet.py` - clusters, umlauts, English-looking
  words, abbreviations and numbers a take may blur. Exits 1 on unreadable input.
- `python scripts/setup_tools.py --all|--g2p <backend>|--audio|--transcribe`
  (add `--dry-run` to preview) - installs optional tools into `tools/.venv`
  from the hashed lockfiles in `tools/locks/`; confirmation comes before
  downloads (DEEP exception: gruut only, see DEEP), and system binaries are
  never installed silently. Use the venv
  Python for optional tools (`tools/.venv/Scripts/python.exe` on the supported
  Windows platform); `tools/audio/take_check.py` reads a
  rendered take against the written grid (`--transcribe` for a transcript).
- `scripts/check_jobs.py [--strict] jobs.json` - render-package validation
  (shape, keys, models, settings, in-package sources); each lyric is checked
  with `check_song.py`. `--strict` makes warnings fail, for accepting a handoff.

## Working inside someone else's project

Priority order, highest first:

1. The project's instruction file (`AGENTS.md`, `CLAUDE.md`, band bible).
2. Existing lyrics in the repo — match their voice, not this skill's examples.
3. This skill.

Never overwrite an existing lyric without showing the diff you intend. Do not
add credits, dependencies, or network calls the project does not already have.

## Sharing this skill

Install from the allowlist-built beta zip, then move the extracted
`taktwerk/` folder into your agent's skills directory. Do not copy a working repo folder by hand: it can contain
venv, build output, and `.git`.
Lyrics are original, user-owned, public domain or licensed; short third-party
quotations, where present, are marked and excluded from the CC BY grant. Text
CC BY 4.0, scripts MIT.
