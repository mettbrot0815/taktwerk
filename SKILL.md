---
name: taktwerk
description: Write, critique, rework and validate German and English song lyrics and Suno style prompts (v6 family). German is the first language; English is the second. Covers imagery, prosody, rhyme, structure, anti-slop rewriting, genre style recipes, Suno metatags and section cues, Simple vs Custom mode, sliders, character limits, Exclude, and packaging render jobs for someone else's account. Use when asked to write a German or English song or Songtext, improve or rewrite a Liedtext, build a chorus or Refrain, design or fix a Suno style prompt, adapt a song to another genre, format a lyric for Suno, review a translation, or check lyrics before spending generation credits.
license: CC-BY-4.0 for text, MIT for scripts
compatibility: Python 3.12+; core scripts tested on Windows, Linux and macOS. Optional G2P and audio tools install with pip and may download models; the core works offline by default. The core's only network call is the opt-in update check.
metadata:
  author: mettbrot0815
  version: "5.22.0"
---

# Taktwerk

A working method for German and English lyrics Suno can actually sing. German
first: its compounds, umlauts and stress patterns are where generic advice
fails. English second. The target is the Suno v6 family, not a portability layer.
Text first: `TITLE / STYLE / EXCLUDE / lyrics`, formatted for Suno. Run the
checker when you want a mechanical pass.

## Two ways in

1. **New song** — answer only the brief details that are genuinely missing,
   then write. Short, well-specified requests go straight to **QUICK** once the
   mode line is answered.
2. **Your own text** — a draft, existing lyrics, a translation, a poem. Read it
   first, name one thing that works, choose an edit level (L0–L3), and show the
   diff before replacing anything.

**Ask for the mode.** Unless the request settles it — `prüf`, `check`, `review`,
`audit` is DEEP; `schreib`, `improve`, `mach` is QUICK — open with one line:
`QUICK (one draft, one self-check) or DEEP (references, checker, second reader)?`
Name QUICK as the default. Silence or "egal" means QUICK. The mode line is not one
of the content questions.

- **QUICK** is the default for a normal verse, 16er, hook or straightforward
  rewrite. One draft, one focused self-check, deliver. No subagents, repeated
  checker runs, pronunciation tables or multi-round polishing unless the user
  asks.
- **DEEP** runs only on an explicit request: review, audit, benchmark or
  technical validation, or the user saying DEEP. For a complex or risky task,
  recommend DEEP and say why, but do not start it unasked. If the QUICK pass
  cannot fix a material problem cleanly, name the limit and offer DEEP. It may
  use the detailed diagnostics, scripts and a fresh-context second reader when
  useful.

A user can switch modes at any time by saying QUICK or DEEP. Never silently
turn a QUICK request into a DEEP workflow. If a real limitation remains after
the one QUICK pass, state it briefly and offer DEEP; do not hold the lyric
hostage for more checks.

## Before you write

Answer these seven in one line each — but only the ones the request did not
already answer. A rich brief skips the round and goes to writing; a partial brief
gets at most three content questions, only where the answer changes the lyric; no
brief gets the short wizard: the mode line, then the seven in one line each, then
write. Interview when
it helps; never interrogate.

**No material at all?** If the request is "I have no idea" or asks you to invent
the subject, run one of the three moves in `references/craft.md` §1 first — five
objects, thirty seconds before, one quoted sentence. Then ask only what is still
missing. Do not use the moves to avoid the wizard when the user wants to define
the song.

**Rap.** A Deutschrap, boom-bap or trap request has one required first step:
read `references/rap.md` before drafting. It is not optional background. If the
host cannot read files, say so and follow the rap minimum below — do not imply
the reference was consulted. One bar often maps to one written line, but
pickups, enjambment, subdivisions and multi-bar phrases are normal. Build the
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
- **Label the type or drop the claim.** `Endreim`, `Binnenreim`, `Assonanz`,
  `Suffixreim`, `kein Reim`, or say "stem echo" in plain words. An unlabelled
  "rhyme" is a promise the line may not keep.
- **Worked pair.** Good: `verschwunden / gefunden` — the match starts at the
  primary stress, the onsets and the stems differ. Weak:
  `Berechnung / Verrechnung` — the match starts at the primary stress, but the
  shared stem carries it. If you cannot say which one your pair resembles, you
  have not checked it.

## Workflow

### QUICK — default for ordinary writing

1. **Read the brief.** Use details already supplied; ask only if one missing
   detail would materially change the verse.
2. **Choose the frame silently.** For a 16er, establish one clear situation,
   speaker and turn. Do not expose planning notes unless asked.
3. **Draft the complete requested text.** Do not stop at an outline or an
   eight-bar sample when the user asked for sixteen.
4. **One focused self-check.** Read once for natural German, clear meaning,
   forced rhyme/filler and obvious breath or syntax problems. Fix only material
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

### DEEP — explicit review and evaluation

Use when the user asks to check, audit, benchmark, diagnose, compare, or
technically validate a text, or explicitly says DEEP. Follow the detailed
method in the references: mechanical validation where relevant, line-level
German/meaning/prosody/rhyme diagnosis, and a fresh-context second reader only
when it adds independent value. Do not run tools repeatedly without a specific
question each run is meant to answer. Keep performance claims separate from
text-only analysis. For a full audit, or when the user wants a repeatable review,
work through `references/audit-checklist.md`: about 100 testable checks, each
reported as PASS, FAIL with a line, or N/A. Report findings, never a score.

### Shared writing principles

- **Brief** — the seven answers above, or the text the user brought. Do not
  repeat questions the brief already answers.
- **Frame and shape** — pick the structure before writing lines
  (`references/craft.md`). Budget it in bars: `2 verses x 16 + 3 hooks x 8 = 56`
  is about 3,200 characters in German rap, where renders start rushing. With no
  length named, three verses means 12 bars each: `3 x 12 + 3 x 4 = 48`, ~2,800.
  For a long track at 4,000–5,000, go the other way — three 16s, full hooks, an
  intro and an outro, about **78–82 lines**, which lands near 4,500 and leaves
  headroom under the 5,000 ceiling. Say once that the render may compress. The
  user's target decides, not the default.
- **Chorus first for hook-led songs.** If the song lives on a refrain, find the
  hook line before the verses; a narrative or rap track can start with the
  scene.
- **Draft and cut** — verses carry scenes, pre-chorus turns, bridge flips,
  final chorus pays. Delete lines that explain, repeat the hook or exist only
  for a rhyme; do not cut deliberate repetition just because it repeats.
- **Edit levels** — decide L0–L3 before changing someone's existing text.
- **Package** — only prepare `jobs.json` and a runbook when someone else
  renders the song; validate that package once with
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
  lines, ~2,800 characters`. Count every vocal line, `[End]` included, multiply
  by 55, add 150 for tags and line breaks, and mark the result as an estimate
  when no checker ran. Never report a character count you did not derive this way.
- Validator result if a check was run: errors fixed, and each accepted warning
  with its reason.
- Second-reader verdict if one was run, and one line on what you rejected.
- `jobs.json` only if someone else renders it.

### Reviewing someone's text

Hand back the level and scope in one line, one thing that already works, the
revised text, and a short diff list: old line → new line → why. Keep every line
you did not need to change; an L1 pass that rewrites the whole lyric is an L3
pass in disguise. Worked examples, the diagnosis order and the diff template:
`references/review.md`.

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
  fifty drunk people on the second. Change one line in the final chorus so the
  repeat reveals something.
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
  character and genre carry them; do not replace them with euphemism. Follow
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

- `references/craft.md` — voice, the three gates, structure arc and bar budget,
  rhyme (German and English terms), prosody and melody-first, German stress and
  cadence, revision protocol.
- `references/anti-slop.md` — the six tests, the mechanisms behind AI-sounding
  German (genitive metaphor, `in mir`, personified abstraction, machine
  symmetry), the repair ladder with a worked rewrite, and what is *not* slop.
- `references/rap.md` — the bar, rhyme ladder, phonetic distinctions, flow and stress, verse QA, mode-relative diagnosis and scene map.
- `references/german-rap-quality.md` — German mouth test, rap-specific review order, sound-based rhyme checks, flow and breath diagnostics, mode-relative quality questions and honest performance-status labels.
- `references/rap-examples-audit.md` and `references/rap-fixture-audit.md` - historical audits of superseded teaching passages and repository fixtures. Positive example passages live in `.github/eval/fixtures/` as evaluation material; they are not shipped and are not teaching models.
- `references/audit-checklist.md` - about 100 testable checks for a DEEP audit: package and length, structure, German naturalness, prosody, rhyme, image, hook, slop, claims. Findings with line numbers, no score.
- `references/review.md` — diagnosis order, L0–L3 worked examples in German and
  English, the diff format and the keep-list.
- `references/subagent-review.md` — the fresh-context second reader: when to
  run it, what to pass, the verdict format and what not to let it do.
- `references/genres.md` — style-prompt formula, descriptor vocabulary, and 36
  genre cards with tempo, instruments, vocals, mix and excludes.
- `references/suno.md` — v6 models and plans, Simple vs Custom, field limits,
  sliders, section tags and cues, parentheses, Exclude.
- `references/suno-workflows.md` — generate and judge, listening order and take
  log, repair without rerolling, Voices/Studio, troubleshooting, render packages
  and their validator, rights.
- `references/sources.md` — every number, its source, and its confidence.
- `examples/` — two German rap songs (a full song and a 16-bar verse), a
  Deutschpop song, one English song, and a validated `jobs-example.json` render
  package.

## Scripts

The scripts are tools the host agent may run; the skill does not grant itself
shell access. Every core script is stdlib-only, so a host with Python 3.12+
needs no install. If the host blocks Python, the method still works as text; say
validation was skipped instead of pretending it ran. `python scripts/doctor.py`
reports Python, core files and optional packages.
`scripts/check_update.py` is the opt-in update check: it reads
`metadata.version`, fetches the same field from `main`, and reports current,
update or ahead. It is read-only and never installs. Run it only when the user
asks whether the skill is current.

### Start the ranking (one-time validation)

When the user says "start the ranking", "rank the examples" or asks for the
tester form, run `python scripts/ranking_form.py` from the skill root and open
the printed path or give the user the link. This is a one-time calibration of
the teaching examples, not a step in writing a song: never offer it after a
normal verse or as part of QUICK/DEEP. The form is local: it exports JSON and
uploads nothing. Do not fill it in for them or send the data anywhere.

`scripts/check_song.py` is stdlib-only and standalone:

```sh
python scripts/doctor.py
python scripts/check_song.py song.txt
python scripts/check_song.py lyrics/*.txt
python scripts/check_song.py --lyrics-only draft.txt
python scripts/check_song.py --verse-only verse.txt
python scripts/check_song.py --rap verse.txt
python scripts/check_song.py --facts source.txt song.txt
python scripts/check_song.py --json song.txt
python scripts/check_song.py --self-test
```

It checks limits, structure, chorus consistency, line length, number density,
filler and slop, negations in Style, repeat shorthand and overlong section cues,
stage directions sung inside parentheses, and text after `[End]`. It reports
title mentions, the repeated hook, chorus shape, the final-chorus delta and
section order. It warns
when no line repeats or the most repeated line sits outside the chorus. For
German lyrics it warns on transliterated umlauts, lines leaning English
according to a small stop-word heuristic, a German lyric whose STYLE never says
`German vocals`, German section tags, `du`/`Sie` mixing, selected calques and
years written as digits. It cannot reliably detect word-level code-switching.
It does not analyse rhyme: syllable counts are approximate and rhyme is an ear
task.
`--lyrics-only` reviews a pasted draft without requiring `TITLE`, `STYLE` or
`EXCLUDE`; `--verse-only` accepts a bare 16er or any verse without a chorus or
package; `--rap` forces the rap profile for a bare draft; `--facts` checks whether detected number tokens appear in a source file; it
cannot verify the number's meaning, referent or truth. `--json` prints one JSON
object per file.
Files are read as UTF-8, then Windows-1252 with a warning; UTF-16 is rejected.
Exit 1 = real error; warnings are judgement calls.

`scripts/rhyme_lab.py` groups line endings by written vowel and quantity; with
`--g2p gruut` or `--g2p phonemizer`, it anchors at the last marked IPA stress
when present and labels unmarked stress unknown. It is a candidate finder, not a
verdict; `--internal` includes words inside the line.
`scripts/flow_check.py` estimates syllables/second against a rap-pocket profile
(`--profile boom-bap-relaxed|boom-bap-technical|boom-bap-dense|trap-half-time|trap-conversational|trap-fast`)
or a custom `--target-sps`; `--bars 16` checks each verse against 16 bars.
Profiles are editorial starting points, not genre standards, and the tool cannot
hear stress, syncopation or delivery. `scripts/pronunciation_sheet.py` lists the `sch`/`tsch` clusters,
consonant clusters, umlauts, English-looking words, abbreviations and numbers a
take is most likely to blur. All three are stdlib-only; the IPA backend needs
`tools/.venv`.

Optional tools live in `tools/` and install into `tools/.venv`:

```sh
python scripts/setup_tools.py --all
python scripts/setup_tools.py --dry-run --all
```

Use that venv's Python for them: `tools/.venv/Scripts/python.exe` on Windows,
`tools/.venv/bin/python` on macOS/Linux. `--g2p gruut` turns `rhyme_lab.py` into
IPA candidates (pure Python; no eSpeak binary). `tools/audio/take_check.py`
reads a rendered take, estimates tempo and beats against the written grid, and
`--transcribe` uses faster-whisper. `--g2p phonemizer` is the alternative and
needs eSpeak NG; on Windows `--espeak-portable` extracts it into `tools/espeak/`
with `msiexec /a`, no admin. The wizard prints the platform command otherwise.
System binaries are never installed silently.

`scripts/check_jobs.py` validates a `jobs.json` render package before handoff:

```sh
python scripts/check_jobs.py jobs.json
python scripts/check_jobs.py --strict jobs.json
python scripts/check_jobs.py --self-test
```

It checks the array shape, required and unknown keys, unique `id` and `order`,
the model set, settings ranges and types, relative source paths, and missing or
stale sources. Each lyric is checked with `check_song.py`, so one validator
cannot pass what the other fails. `--strict` makes warnings fail, for accepting
a handoff.

## Working inside someone else's project

Priority order, highest first:

1. The project's instruction file (`AGENTS.md`, `CLAUDE.md`, band bible).
2. Existing lyrics in the repo — match their voice, not this skill's examples.
3. This skill.

Never overwrite an existing lyric without showing the diff you intend. Do not
add credits, dependencies, or network calls the project does not already have.

## Sharing this skill

Self-contained: copy the folder to `~/.config/opencode/skills/taktwerk` (or
any Agent Skills directory) and it works. No project paths, no private data.
Lyrics are original, user-owned, public domain or licensed; short third-party
quotations, where present, are marked and excluded from the CC BY grant. Text
CC BY 4.0, scripts MIT.
