---
name: taktwerk
description: Write, critique, rework and validate German and English song lyrics and Suno style prompts (v6 family). German is the first language; English is the second. Covers imagery, prosody, rhyme, structure, anti-slop rewriting, genre style recipes, Suno metatags and section cues, Simple vs Custom mode, sliders, character limits, Exclude, and packaging render jobs for someone else's account. Use when asked to write a German or English song or Songtext, improve or rewrite a Liedtext, build a chorus or Refrain, design or fix a Suno style prompt, adapt a song to another genre, format a lyric for Suno, review a translation, or check lyrics before spending generation credits.
license: CC-BY-4.0 for text, MIT for code
compatibility: "Python 3.12+. Core scripts: Windows official; Linux and macOS best effort (experimental). Optional tools can download packages and models, but only after an explicit yes. The core is offline except for the opt-in update check."
metadata:
  author: mettbrot0815
  version: "5.25.7"
  manifest_sha256: "eb87ecc239187477aa95e785e75c10ecc04d593de85bad5ab117e65bd2ab71d5"
---

# Taktwerk

A careful, opinionated workflow for German and English lyrics Suno can actually
sing. German first: its compounds, umlauts and stress are where generic advice
fails. English second. Target: the Suno v6 family.
Text first: `TITLE / STYLE / EXCLUDE / lyrics`; run the checker for a
mechanical pass. A method and spot-check tool, not proof of better songs.

> **Known issues — checked 2026-12-22.** See `references/known-issues.md` before
> a paid render or any quality claim.
>
> - **Picker:** the v6.1 FAQ says v6 stays, but one picker on 2026-12-18
>   showed none (tier unrecorded); check yours. v6.1 can stack a dry sung hook
>   into a stadium choir or hall; the clean-lead protocol (`references/suno.md`
>   §4) is practice, not a guarantee.
> - **Evidence:** nothing is native-certified; the one blind A/B finished 7/15,
>   so no superiority claim; no performance verdict exists.
> - **Checker:** a linter, not a judge — no rhyme analysis, approximate
>   syllables, `--facts` is token presence only, language warnings are
>   short-list spot checks; a clean run certifies neither naturalness nor flow.
> - **Spend/platform:** 1 generation = 2 takes = 10 credits; Max Mode 20
>   (reported) — ask first. Windows official; Linux/macOS best effort
>   (experimental); optional tools Windows-only; recorded runs: OpenCode only.

## Two ways in

1. **New song** — ask the mode first, then write autonomously. A hook, verse,
   16er or chorus request is a fragment: QUICK without mode line or wizard.
2. **Your own text** — a draft, lyric, translation or poem. Read it first,
   name one thing that works, choose an edit level, and show the diff before
   replacing anything.

**Ask for the mode first — every new full song.** One line: `DEEP (full
package) or QUICK (one fast draft)?` Silence or "egal" means DEEP.
`prüf`/`check`/`review`/`audit` is DEEP without asking; `QUICK`/"kurz" switches.
Never silently downgrade DEEP to QUICK.

- **DEEP** — at most four more questions, then autonomous full package + evidence.
- **QUICK** — one draft, one self-check; no subagents, repeated checks or
  unrequested reports.

### Edit levels — state which one before starting

| Level | Scope | Keeps |
|---|---|---|
| **L0** | formatting only: tags, breath gaps, structure | every word |
| **L1** | line polish: filler, stress, weak rhymes | the story and most lines |
| **L2** | rewrite of specified sections | the frame, best lines, the hook |
| **L3** | new lyric from the same brief | only the concept |

Default for "improve these lyrics" is L1. If the draft has nothing concrete to
polish, say why and start at L2. Never jump silently to L3. A fragment gets L2
on its lines plus new material around them — still not L3. If a
translated-sounding line is the problem, rewrite it natively at L1/L2; do not
translate it again.

## Before you write

**The 5-question wizard (new full songs).** Q1 is the mode line, alone in its
own message before any content question; bundle nothing with it. Then at most
four content questions, only unanswered ones, **one per message, waiting for
each answer**, never together. For English briefs ask the same four in
English (theme + who; genre + feeling, hardness only for rap/rock; hook
sung/rapped + ad-libs; anything else).

2. **Thema + Wer singt zu wem?** No idea? Run a `references/craft.md` §1 move
   first, then ask Q2 with that start as the suggestion. Never choose topic or
   scene silently.
3. **Genre + Härte + Feeling?** Take the subgenre from the request or
   `references/genres.md` (rap: Boom-Bap, Trap, Storytelling, Battle, G-Funk,
   Horrorcore, Melodic Rap; any `genres.md` card). Ask Härte 1 leise · 2 ruhig ·
   3 mittel · 4 hart · 5 volle Härte
   **only for rap or rock**; plus one feeling word (düster/traurig/wütend/
   entspannt/euphorisch/egal). Never add Pop unless asked. The number never
   goes in STYLE; map it via `references/suno.md`.
4. **Hook gesungen oder gerappt? Ad-libs ja/wenig/nein?**
5. **Alles andere (optional)?** Length, duet, one must-in detail, explicit
   language ja/nein — or "egal".

Ask as typed lines, never closed choices without a free-text path. "Egal"
settles with a sensible default; state it once at delivery. Then work
autonomously; never interrogate.

**Rap requests.** A Deutschrap, boom-bap or trap request has one required first
step: read `references/rap.md` and `references/delivery.md` before drafting. If
the host cannot read files, say so and follow the rap minimum below. Build
rhyme from sound, not spelling. Draft eight bars first when no length is given.
Battle payoffs often land at block endings; storytelling may delay them. Name
the mode — battle, storytelling, street, trap — and judge against that mode.

**Seven craft answers:**
1. **Who sings, to whom?** A band to a room, a character to one person, a
   narrator to themselves. Pick one and keep it.
2. **What is the frame?** A heist, funeral, trial, phone call — what makes it a
   song, not a fact list.
3. **Genre and tempo?** See `references/genres.md`. A genre is a set of
   promises; break one for a joke, four for noise.
4. **Language and register.** German or English; write natively in it, never
   draft in one and translate.
5. **Length.** Start 1,200–2,500 chars; ceiling **5,000** (tags and breaks
   included, ~850 German words). A user-named length wins: 4,000–5,000 → aim
   ~4,500, warn once it may rush, never cut to the default band.
   `check_song.py` errors >5,000, warns >3,000.
6. **One number by default.** One sourced number usually lands best on the
   punchline; more only if each adds a necessary real detail.
7. **Load-bearing detail.** One true, specific user detail (name, street,
   object, quoted sentence) or an invented one that belongs to character and
   world. Don't interrogate obvious fiction.

### Rap minimum

Floor for a rap request, whether or not `references/rap.md` was read (craft
practice, not measurements):

- **Count bars, not lines.** A 16er is 16 bars; pickups, enjambment and
  multi-bar phrases are normal.
- **Rhyme runs from the stressed vowel.** A full rhyme starts at the primary
  lexical stress of both words. A secondary-stress match is weaker: name it,
  never sell it as the required multi.
- **Check what produces the rhyme.** A shared stem under a different prefix
  (`Berechnung / Verrechnung`) or productive suffix
  (`argumentieren / dokumentieren`) is a stem echo or `Suffixreim`; label it,
  don't count it as the required multi.
- **Delivery is part of the verse.** Give each section a pocket and energy
  level (`low`/`medium`/`high`); vary at least one of pocket, density, emphasis
  or space; mark breath and natural contractions (`geh'n`, `hab'`, `auf'm`)
  where the character would (`references/delivery.md`).
- **Label the type or drop the claim.** `Endreim`, `Binnenreim`, `Assonanz`,
  `Suffixreim`, `kein Reim`, or "stem echo". Good: `verschwunden / gefunden`.
  Weak: `Berechnung / Verrechnung`.

## Workflow

### QUICK — one fast draft

1. **Read the brief.** Use supplied details. A direct hook, verse, 16er or
   chorus request skips the mode line and wizard; deliver only the requested
   text. Ask at most one question, only for a missing subject; default tempo,
   meter/genre, hook form, ad-libs and frame silently. Never replay Q2–Q5.
2. **Choose the frame silently.** For a 16er, establish one situation, speaker
   and turn.
3. **Draft the complete requested text** — never stop at an outline or 8-bar
   sample when a 16er was asked for.
4. **One focused self-check.** Read once for natural German, clear meaning,
   forced rhyme/filler, breath or syntax problems, and the delivery pass
   (`references/delivery.md`): varied pocket/energy or one planned contrast,
   emphasis/emotion, a breath point, natural contractions. Fix only material
   defects; preserve strong lines.
5. **Deliver** the lyric directly; add a brief note only if an assumption or
   unresolved limit matters.

QUICK limits: no subagents, no repeated checker calls, no IPA/G2P or
pronunciation tables, no unrequested rhyme report, no multiple edit rounds. If
the brief explicitly asks for rhyme analysis, stress marks or phonetic spans,
give it in this one pass, check every claim against the rap minimum, and label
what you could not verify. Don't run scripts by default for an ordinary 16er.
If the user explicitly asks for a mechanical check, run the relevant checker
once and report actionable findings. Never claim QUICK verified beat fit or
native naturalness.

### DEEP — default for new full songs; also review and evaluation

Use for new full songs after the wizard, and for check, audit, benchmark,
diagnose, compare or technical validation. Follow the references: mechanical
validation where relevant, line-level German/meaning/prosody/rhyme diagnosis,
and — when the host exposes subagents — a fresh-context second reader with
`references/subagent-review.md` on the checker-clean text. **Finish the reader
before delivery:** a completed report lacking `VERDICT` means ask that reader
once for `VERDICT`, `HARD ERRORS`, `FIRST THREE FIXES`; still missing or host
error: fall back with `second reader skipped: <reason>` in evidence. A pending
reader is not delivery.

For a full audit or repeatable review, work through
`references/audit-checklist.md` (~100 checks; report PASS, FAIL with line, or
N/A; findings, never a score). Keep performance claims separate from text-only
analysis.

**Tools and consent:** run `doctor.py` first; if Python < 3.12, report
validation as skipped and name the fix (`py -3.12` on Windows or install
Python 3.12+). It also reports the OS tier. Optional tools are never installed
unprompted: if stress analysis needs `gruut` and it is missing, ask once —
naming tool, pinned lockfile, target venv and network/download — and install
only after an explicit yes (`setup_tools.py --g2p gruut --yes`); otherwise stay
orthographic and label stress unverified. Audio tools only for a rendered take
the user brings, after one explicit yes (large downloads), never for text.

**Rendering guardrails:** after a draft or package, offer the next step (work
on lyrics / style / render to Suno) and wait for an explicit go; a request to
write is not a render go. Every generation — first render, v2, style idea, fix
batch — needs a fresh go: state the cost (1 generation = 2 takes = 10 credits;
Max Mode 20, reported) and how many generations it covers, then report credits before → after and stop
on a larger drop. Suno MCP renders use Custom mode and the mapping in
`references/suno-workflows.md` §4, never description-only for a validated
package; verify the stored style afterwards. Never generate or upload unasked.

### Shared writing principles

- **Brief** — the seven answers or the user's own text; never re-ask answered
  questions.
- **Frame and shape** — structure before lines (`references/craft.md`).
  `2 verses x 16 + 3 hooks x 8 = 56` ≈ 3,200 chars, where German rap renders
  rush; with no length named, use 3 x 12-bar verses + 3 x 4 hooks = 48 lines
  ≈ 2,800 chars; `[Intro]`/`[Outro]` only if they do a job; for 4,000–5,000-char
  requests go larger (~78–82 lines, ~4,500 chars) and say once it may compress.
- **Chorus first for hook-led songs.** Find the hook before verses (test
  candidates for singability and recall, `craft.md` Gate 3); narrative/rap may
  open on scene. Repeat the chosen fragment without delay at least once.
- **Draft and cut** — verses carry scenes, pre-chorus turns, bridge flips,
  final chorus pays. Cut lines that explain, repeat the hook or exist only for
  a rhyme; keep deliberate repetition.
- **Delivery pass** — every song, verse and package gets
  `references/delivery.md`: per-section pocket, energy, emotion/focus, breath
  and contractions, one deliberate contrast, reflected in headers and STYLE.
  State a deliberately uniform delivery.
- **Package** — prepare `jobs.json` and a runbook only when someone else
  renders; delivery pass first; validate once with
  `python scripts/check_jobs.py --strict jobs.json`.

## What you hand back

Match the format to the ask. A draft, verse or revision returns as text; the
full `TITLE / STYLE / EXCLUDE / lyrics` package is for a song prepared for
Suno. Don't wrap an 8-bar draft in a render package.

For Suno: `TITLE:` one line; `STYLE:` one sound-only paragraph; `EXCLUDE:` a
short list; lyrics in Suno format with headers, cues and `[End]`, no
commentary inside; assumptions only where you decided for the user; and always
a shape/size line, e.g. `3 verses x 12 + 3 hooks x 4 = 48 lines, ~2,800
characters` (mark as estimate when no checker ran; never invent a count);
`jobs.json` only if someone else renders.

**DEEP evidence — always, one line each; `skipped: <reason>` is acceptable,
silence is not:**
- references read (`rap.md` for rap, `delivery.md`, or "not readable here");
- delivery map (section pocket/energy/emotion and contractions, or the
  deliberate uniform choice);
- checker run/result (errors fixed; every warning one per line with reason or
  fix — "warnings only" is not enough) or skipped because …;
- second-reader verdict and what was rejected, or
  `second reader skipped: <reason>`; a pending reader is not delivery.

**Version 2 of the same text is a full package again:** re-fill every box
(brief, TITLE/STYLE/EXCLUDE/lyrics, delivery map, generation settings), never
swap only STYLE. Repeat the evidence block on every version (`style-only v2:
second reader: not re-run (text unchanged)`) and add `changed from v1: …`.

### Reviewing someone's text

Hand back the level/scope in one line, one thing that works, the revised text,
and a short diff list (old → new → why). Keep unchanged lines; an L1 that
rewrites everything is L3 in disguise. Examples: `references/review.md`.

**A check is not a rewrite.** For `prüf`, `check`, `proofread` or "before I
spend credits", return diagnosis and validator output: errors first, then each
warning with a reason. Don't rewrite unless asked; offer the level you would use
in one line.

## The bar

- **Prefer the cause to the label.** Abstract nouns (`Freiheit`, `love`,
  `Schicksal`, `pain`) are stronger as something a camera can film; a direct
  feeling line is fine when it lands, a verse of them is not.
- **Two concrete details per verse** is a diagnostic, not a gate: place,
  object, action, sensory detail, time or humiliating truth. One detail is
  decoration; two interacting details make a scene — and must do something.
- **Chorus is a claim, not a summary.** It must survive the tenth listen and
  fifty drunk people on the second. Sung hooks are simpler than verses; spoken
  hooks may match verse density. Change one final-chorus line so the repeat
  reveals something.
- **Count in bars, not characters.** One bar ≈ one line; 16 bars ≈ 43 s at
  90 BPM; a punchline usually lands on the last bar of a 4- or 8-bar block.
- **The rhyme must not pick the meaning.** Cover the rhyme word and reread; if
  it dies, rewrite and accept a near rhyme.
- **Kill filler.** `irgendwie`, `eigentlich`, `vielleicht`, `ganz`, `wirklich` /
  `just`, `really`, `somehow`, `very` are almost always removable.
- **No stat recitals.** One number usually lands best on the punchline; more
  only if each is a real detail. A timestamp or KDA is a match summary, not a
  lyric.
- **End on the line with the most weight.** Often the bluntest; no moral,
  summary or fade-out apology.
- **Facts come from a source.** Any number, kill or date must be in the source
  file the user gave; never invent one.
- **A second reader is a witness, not a native ear.**
- **Keep the point of view you chose** (first, second or third); don't drift
  mid-song or move the user without saying so. Quoted speech in a scene is fine.
- **Write the brief.** Preserve subject, tone and fictional perspective;
  don't moralise or soften unnecessarily. Hard language and
  profanity belong to voice when character and genre carry them; Q5 asks about
  explicit language; in battle use the exact word the punchline needs. Follow
  applicable safety requirements independently of Suno moderation.

## References — load what the task needs (`references/`)

- `known-issues.md` — picker, stacking, evidence gaps, limits, hosts.
- `craft.md` — voice, gates, structure, rhyme, prosody, German stress.
- `anti-slop.md` — six tests, AI-sounding German, repairs.
- `rap.md` — bar, rhyme ladder, phonetics, flow, verse QA, modes.
- `delivery.md` — pocket/energy map, emotion, emphasis, breath, contractions, cues.
- `german-rap-quality.md` — mouth test, review order, rhyme/flow diagnostics.
- `audit-checklist.md` — ~100 DEEP-audit checks; findings, no score.
- `review.md` — diagnosis order, L0–L3 examples, diff format.
- `subagent-review.md` — fresh-context second-reader protocol.
- `genres.md` — style formula, vocabulary, 36 genre cards, v6.1 stacking guide.
- `suno.md` — v6 models/limits/sliders/tags/Exclude; v6.1 clean-lead protocol
  (`docs/v6-1-chorus-stacking.md` §5, repo-only).
- `suno-workflows.md` — generate/judge, take logs, repair, render gate, version 2, rights, runbooks.
- `scripts.md` — contracts, flags, exit codes, optional installs.
- `sources.md` — every number, source and confidence.

Example lyrics and fixtures in `.github/eval/fixtures/` are evaluation material:
not shipped, not teaching models, never normative; a DEEP audit uses
`references/audit-checklist.md`, not example comparison.

## Scripts

Core scripts are stdlib-only (Python 3.12+); the host runs them, and the skill
cannot grant itself shell access. If the host blocks Python, report validation
skipped — never pretend it ran. Run `doctor.py` first; older Python exits 2
with the fix. `--help` is each script's full reference; flags, coverage and exit
codes are in `references/scripts.md`. Entry points:
`check_song.py song.txt` (mechanics and short-list German warnings; no rhyme
analysis; `--rap` exists only here; `--verse-only` for a bare verse/16er
without chorus, `--lyrics-only` without TITLE/STYLE), `rhyme_lab.py` (candidate groups and
stem/suffix echo hints, optional `--g2p`), `flow_check.py` (outliers more than
1.5 syllables/s above or below an editorial profile), `pronunciation_sheet.py`, `check_jobs.py
[--strict] jobs.json`, `check_update.py` (opt-in, read-only, only when asked),
`setup_tools.py` (optional Windows-only installs after an explicit yes;
preview with `--dry-run`).

## Working inside someone else's project

Priority highest first: (1) the project's instruction file (`AGENTS.md`,
`CLAUDE.md`, band bible); (2) existing lyrics in the repo — match their voice,
not this skill's examples; (3) this skill. Never overwrite a lyric without
showing the diff. Add no credits, dependencies or network calls the project
lacks.

## Sharing this skill

Move the extracted `taktwerk/` folder from the allowlist-built release zip into
the agent's skills directory; never copy a working repo folder by hand (venv,
build output, `.git`). Lyrics are original, user-owned, public domain or
licensed; quoted bars are marked and excluded from CC BY. Text CC BY 4.0, code
MIT.
