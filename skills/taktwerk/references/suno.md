# Suno: models, fields, tags, settings

Load this before writing a style prompt, formatting lyrics for Suno, or choosing
a model and sliders. The model family, default, plan, price and limit rows
were rechecked against Suno's help centre, public plan JSON, product pages and
v6.1 FAQ on 2026-12-29; download and rights rows were last checked on
2026-12-11. The v6.1 notes were checked against Suno's v6.1 announcement on
2026-12-14 and FAQ on 2026-12-22. Anything marked
**(reported)** comes from independent tests and is listed with its confidence
in `sources.md`.

## Contents

Models and plans · Simple mode vs Custom (Advanced) mode · Fields and limits · Style
prompt · Sliders and settings · Lyrics field and section tags · Parentheses and
typography · Exclude · Pre-flight checklist

## 1. Models and plans

| Model | Who has it | Use |
|---|---|---|
| `v6.1` | Pro, Premier and Platinum (pricing page, checked 2026-12-22); announced rolling out to subscribers from 2026-12-14 | **Taktwerk default on paid plans; check the picker.** Precision model: cleaner vocals, better bracket-cue adherence, longer detailed prompts followed better **(reported)**, with own-run stadium-choir/hall stacking risk on hooks; use the clean-lead checklist below. Change model only on the user's explicit request |
| `v6` | Pro, Premier and Platinum (pricing page, checked 2026-12-22); Suno's v6.1 FAQ explicitly says v6 remains in the picker (checked 2026-12-25). One live picker on 2026-12-18 showed no v6 (tier unrecorded); a Premier picker on 2026-12-22 included it | Legacy control. Use **only when the user explicitly requests v6** and the picker lists it. Earlier own runs made it the cleanest control for a dry single lead; that engineering tradeoff is not permission to override the default |
| `v6-wild` | Pro, Premier and Platinum (pricing page, checked 2026-12-22) | Exploration, genre switches, texture, less predictable; only on explicit user request |
| `v6.1-wild` | Pro, Premier and Platinum (pricing page, checked 2026-12-22); announced with v6.1 | v6.1 improvements plus wider melodic variety per take **(reported)**; only when the user asks for exploration, not for a fixed brief |
| `v6-mini` | All plans (v6 FAQ); pricing page lists it as Free's model | Fast; Free-plan model (still uses credits: 2 takes = 10); sketches and lyric tests |

- **v6 replaced every older model for new generations.** Old songs stay
  playable, shareable, remixable and coverable, but new output uses the current v6 family.
- **Default policy: use v6.1; change the model only on the user's explicit
  request.** This is Taktwerk's conservative default, not a published Suno
  account default: selection can persist from earlier sessions, so confirm the
  active model in the picker (and, through MCP, `allowed_models`/account usage)
  before sending. A newer model or the dry-lead tradeoff noted below never
  authorizes silently selecting v6, v6-wild, v6.1-wild or any other model. On
  Free, the only available model is v6-mini.
- **Check the picker; do not assume either way.** Suno's v6.1 FAQ (checked
  2026-12-25) explicitly says v6 is still available in the model picker, and the
  pricing page (checked 2026-12-22) lists v6, v6.1, v6-wild and v6.1-wild for
  Pro, Premier and Platinum. One live picker on 2026-12-18 showed no v6 (tier
  unrecorded), but a Premier account's picker and `allowed_models` on
  2026-12-22 included v6, v6-mini, v6-wild, v6.1 and v6.1-wild. If the user
  explicitly requests a model the picker lacks, stop and report it; do not
  substitute another model on your own.
- **One generation = 2 takes = 10 credits.** The v6 family (including v6.1)
  costs the same as previous models did. Official pages say Max Mode costs
  "more credits" and publish no multiplier; the app info label says "Costs 2x
  credits per song" (Premier UI check 2026-12-22; the Create button showed no
  price before submit), reported as 20 credits per generation. Check the charge
  the app shows. Many image/video
  references cost more. Edit Lyrics returns two new songs; official help does
  not publish per-action prices for Edit Lyrics, Replace Section, Cover, Extend
  or Remaster - read the credit balance before and after.
- **Max Mode** is worth it for songs over two minutes, covers that must stay
  close to the source, style transfer, and keeping a voice consistent across a
  track. For short sketches, standard mode is enough.
- **Plans:** Free receives 50 credits that renew daily. Paid tiers are Pro
  (2,500 song credits/month), Premier (10,000) and Platinum (15,000 plus 20,000
  Visual credits); see `sources.md` for current page dates. The pricing page
  (checked 2026-12-22) lists v6, v6.1, v6-wild and v6.1-wild for all three paid
  tiers; the older v6 FAQ names only Pro and Premier. Download allowances are
  separate from generation credits: Free has zero monthly download credits;
  help pages conflict on trial downloads (up to seven one-time lifetime trial
  downloads for personal, non-commercial use, but another FAQ limits that to
  free accounts created before 2026-09-03 and says newer accounts may
  occasionally receive trial downloads). Pro has 20/month, Premier 60 and
  Platinum 120. Studio workflows are not subject to those download limits.
  The current help-centre plans article (14617153, edited 17 Nov 2026) names
  three paid plans; the older article that still says two is 2417089 (edited
  19 Dec 2025) and is stale.
- **Feature gates:** Studio is Premier and up. Replace Section is Pro and up.
  Voices is location-gated and not available to under-18 accounts. Free accounts
  can reject the advanced package (`negative_style`, sliders, forced vocal
  gender) with `feature_not_on_plan`; retry plain (title, style, lyrics, model)
  and treat the result as a sketch. **(reported; our Free render, 2026-12-10)**

Default to **v6.1, not wild**, for a fixed brief and check its clean-lead
protocol below; v6-wild and v6.1-wild supply surprise and exploration only when
the user asks for that. v6-mini is the Free model and a sketch tool. One early
combined-package run (2026-12-17) reported 10/10 clean on v6 against 4/10 on
v6.1, but the earlier v6 takes were not human-checked for crowd, and a later
human pass heard crowd in 12/12 takes that Suno's `audio-listen` passed as
crowd-free; treat the gap as a lead, not a result. If the user explicitly
requests v6 and the picker lists it, use it with this caveat stated; otherwise
stay on v6.1. Do not promise a clean take on either model, budget for retries
and use the repair path when only one section drifts.

### v6.1 notes (reported, checked 2026-12-14)

- **Bracket cues land better.** Suno reports v6.1 adheres to bracketed
  production cues more reliably than v6, including duet voices picking up
  at the right moment. Use a cue only where a moment needs one (a section
  change, a duet handoff, a spoken hook); a track with no moment direction
  needs no cues.
- **Longer prompts are followed better**, especially direction for a
  specific part of the song (official claim). That licenses one precise
  direction per moment, not a longer prompt by default.
- **Clearer pronunciation is reported** across languages. Treat German
  diction as improved on paper, still check it by ear; do not relax the
  mouth tests on this basis. Same-day community reports still describe
  quality drift toward the end of longer songs, so the consistency claim
  is contested **(reported; sources disagree)**.
- **v6.1-wild** pushes melodic variety further per take. Reach for it when
  exploration is the point, not for a fixed brief.
- **Stacked vocal hooks can drift into a choir (reported; own runs,
  2026-12-17, confounded single-tester evidence).** In two v6.1 test songs,
  `doubled`, `double-tracked`, `harmony stack`, `layered harmonies`,
  `wide`/`cathedral`/`hall reverb` and `ad-libs` in Style or chorus cues were
  followed by a stadium-choir/hall stack on the hook. On "Falsch, aber richtig",
  removing 14 parenthetical ad-libs, `ad-libs` from Style and the headers, and
  widening Exclude moved v6.1 from 0/10 to 4/10 fully clean takes in that
  combined-package run; the same hardened packages had been 10/10 clean on v6
  earlier, but those takes were not human-checked for crowd, so treat the gap
  as a lead, not a result. On "Endlosschleife", all 10 v6.1 takes stacked when
  the styles or cues carried `doubled`, `harmony stack` or wide reverb on a
  sung hook. **Treat this as a lead, not a per-word law:** the runs were
  single-tester, R1/R4 deliberately requested stacks, several variables changed
  together and R1/R2 sliders were not logged; a later human listening pass
  heard stadium/crowd yelling in 12/12 takes that `audio-listen` called clean.
  Treat vocal multiplicity as opt-in and keep a lead-only hook dry and close;
  run data is kept in the repo research note, not shipped with this skill. Independent
  corroboration **(reported, 2026-12-16)**: a v6.1-vs-v6 review found v6.1
  still doubled single-singer lines and added an unprompted crowd sound near
  the end of a duet with no crowd in the prompt. Suno has rolled v6.1 out to
  subscribers; v6.1 is now the default. Suno's FAQ says v6 remains in the
  picker, but a live picker on 2026-12-18 had no v6. On v6.1 use the clean-lead
  checklist below and expect retries. There is no prompt trick that guarantees
  a clean v6.1 take when it adds unprompted voices.

### Clean single-lead checklist on v6.1 (default; practice; unvalidated)

Use this on the default v6.1 whenever the song needs one dry lead vocal (and
always when the picker has no v6). The evidence is R1/R2/R4: the combined
package change (removing ad-libs/stack words and widening Exclude) moved v6.1
from 0/10 to only 4/10 clean in one run
— a combined-package result, not a per-step measurement, and none of it is a
lock (`known-issues.md` §1 has the human-listen caveat). R1/R4 requested the
stack words they test, and a later human pass heard crowd in 12/12 takes the
automated listener called clean.
The remaining steps below are community heuristics, not measured per-word
triggers or a guarantee; treat them as starting points and keep what your own
human-checked takes confirm. One batch = one generation = 2 takes = 10 credits
(reported 20 with Max Mode; official pages say only "more credits" - verify the charge).

1. **Model and sliders:** `v6.1` first, not wild, for a fixed brief; `Max Mode`
   off on a short first test. Set `Variety` 0 (Suno's v6 FAQ says reduce it to
   0 to retain full control of style tags; reported/observed that 0 leaves the
   style text unchanged), `Vocal Gender` to the
   lead's gender, and treat `Weirdness` 0–20 / `Style Influence` 75–100 as
   **unvalidated starting points** from general faithful-prompt practice, not
   measured stacking results: R1/R2 changed several prompt pieces at once and
   their sliders were not logged. Change one control at a time and keep values
   that reduce stacking on your own takes. If 2–4 hardened v6.1 batches all
   stack, `v6.1-wild` with the same package is a variation experiment, not a
   promise **(judgement; official FAQ: wild trades predictability for range)**.
2. **Style word bank — keep the target positive.** Use `one solo male lead`
   (or `one solo female lead`), `dry close-mic`, `centered`, `upfront in front
   of the band`, and name the instruments that create the chorus lift (for
   example `open drums enter`, `guitars double the chorus`, `string swell`).
   Be cautious with large-energy words (`anthem`, `anthemic`, `stadium`,
   `arena`, `festival`, `huge`, `big`, `massive`, `epic`, `wall`, `glossy`),
   group/response words (`choir`, `crowd`, `gang`, `group vocals`,
   `call-and-response`, `singalong`, `chant`), vocal-thickness words (`harmony`,
   `harmonies`, `layered`, `stacked`, `doubled`, `double-tracked`, `backing
   vocals`) and room words (`live`, `concert`, `room`, `hall`, `reverb`, `echo`,
   `wide`, `cathedral`, `cavernous`) in the style prompt: these are community
   heuristics, not measured per-word triggers, and can also be useful when the
   arrangement wants them. Keep it tight: one genre, one vocal target, 3–5
   instruments **(practice; risk vocabulary from the community clean-vocal guide
   in `sources.md`)**. `check_song.py` warns when it finds explicit v6.1 risk
   words or contextual phrases such as `big room` or `wide chorus` in STYLE; it
   is a short-list spot check, not language understanding (bare `big heart` or
   `living room` does not trigger it). The warning asks you to check the picker
   and the intended effect; it never blocks. **A 2-take diagnostic that removed
   `battle rap`, `chorus lift from drums and bass`, `concert pitch` and
   `full beat` coincided with human-heard crowd disappearing, so do not treat
   that phrase as a safe positive default without checking your own takes.**
3. **Cues:** normal `[Verse 1]`, `[Chorus]`, `[Bridge]`, `[Final Chorus]` are
   safe. On the sections that usually drift, add solo-vocal behavior:
   `[Chorus: solo male lead, dry close-mic, full band]`,
   `[Bridge: solo male lead, dry close-mic]`,
   `[Final Chorus: solo male lead, dry close-mic, key change]`. No parentheses
   in the lyric, no `[Ad-lib]`, and never `[Choir]`, `[Backing Vocals]`,
   `[Harmony]`, `[Call and Response]` unless the wall is intended. Delivery
   contrast still applies here (`delivery.md`): make the pocket/energy change
   with concrete arrangement words (`sparse`, `drums drop out`, `full band`,
   `half spoken`, `vocal pushes forward`), not with room/stack risk words.
4. **Exclude:** exclude only the drifts the take actually shows (§8), plus
   `sung chorus` if the hook is rapped. A long stacked-vocal exclusion list was
   a test setting in the 2026-12-18 controlled run, not a default: it did not
   prevent human-heard crowd voices (0/6 clean). Exclude is a steer, not a
   guarantee.
5. **Audition and stop rule:** generate 1–2 batches (2–4 takes; 10 credits
   each; reported 20 with Max Mode — verify the charge); judge only whether the lead is alone and dry, with
   human ears when it matters. If one take is clean, keep it. If the whole song
   keeps stacking after 2–4 batches total, stop rerolling: simplify Style
   further, remove any remaining risk word, lower Weirdness, and change one
   thing.
6. **Repair path:** if the song is good and only one chorus/bridge/final chorus
   stacks, use `Replace Section` or `Song Editor` on that section with the solo
   cue above instead of regenerating the whole song **(practice; Pro+
   features)**. If the whole vocal is a blended group/wet texture, stems may
   not isolate it cleanly; regenerate from the hardened Creation setup. If the
   mix is wet but the voice is solo, Suno Studio's **Remove Effects** can return
   dry lanes (reported practice; it strips reverb/FX, not extra blended
   voices).

## 2. Simple mode vs Custom (Advanced) mode

Custom mode is labelled **Advanced** in the current UI; both names mean the
two-field form.

**Simple mode** takes a plain-language request. v6 can reference Suno songs,
playlists, audio uploads, images and video, combine several inputs, and choose
the workflow (cover, remix, extend) itself. Use it when the user has a vibe or a
reference and no finished words: "a song that feels like midnight on a rooftop".

**Custom mode** is the two-field form this skill writes for: Style, Lyrics,
model, sliders, Exclude. It is the only mode where you control lines, tags,
pronunciation and takes. Do not send a finished lyric to Simple mode and expect
line-level control. The validated package goes into Custom unchanged; the exact
mapping and the read-back gate are in `suno-workflows.md` §4 (exact-text
delivery gate).

Decision rule: lyrics that must be sung exactly → Custom. A reference, a mood,
or "make something like this" → Simple first, then Custom once the direction is
clear. Accent repair lives in Style Influence and Exclude, so it needs Advanced.

### Writing a Simple-mode request

One paragraph, in this order: what the song is about, who sings and how it
feels, one or two references (a song of yours, a playlist, an image), genre and
tempo, and what must survive.

```
A grim German rap song about clearing out my father's flat and finding something
I can't keep, clear male rap vocal, 90 BPM boom-bap, dark sampled piano, dry
punchy mix. Take the feel from my playlist "Terrace Songs". Keep the hook words
I pasted.
```

- Name which part of a reference to take: vocals, drums, mood, tempo.
- Say what must survive if you already have words or a hook.
- Many image and video references cost more credits.
- If the result is close, move to Custom and paste the fields rather than
  prompting again.

## 3. Fields and limits

Working limits, read off live forms and third-party guides — Suno does not
publish them as a table, so the UI wins. A Premier UI check on 2026-12-22
(Custom now labeled Advanced) showed Lyrics 0/5000, Styles 0/1000 and Exclude
maxlength 1000 (no visible counter), matching the table **(reported; observed
2026-12-22)**:

| Field | Working limit | What belongs there |
|---|---|---|
| Title | 80 is the common API/MCP cap and the checker's conservative portability limit; the live form may allow 100 and one MCP observation recorded 256 (unverified) | The song's name, not a description |
| Style | 1,000 characters | Sound only: genre, tempo, instruments, voice, production, mood |
| Exclude | 1,000 characters | Elements to avoid as free text: genres, instruments, vocal treatments; no official term list |
| Lyrics | 5,000 characters | Words plus `[bracketed]` section headers and cues |

These four fields map to Suno MCP as `title`, `style`, `negative_style`
(EXCLUDE) and `lyrics`; `suno-workflows.md` §4 gives the exact-text delivery
gate and what read-back can and cannot verify.

- **Style prose can bleed into the vocal** if it reads like a lyric. Keep it
  dense and technical, and always put the words in the lyrics box. **(reported)**
- **1,200–2,500 characters of lyrics sings best.** Over ~3,000 the model starts
  rushing lines. Tags and line breaks count against the limit. **(reported)**
- **A user who asks for 4,000–5,000 is choosing the compression.** Write to their
  range, say once that the render may rush, and do not cut back to the default.
- **5,000 characters is about 850 German or 1,000 English words.** The field
  counts characters, so German compounds spend the budget faster. Measured on
  the four example lyrics at 4.9–6.0 characters per word, spaces included.
- **The Title field is metadata.** A title that never appears in the lyric is
  allowed, but then the hook has to carry the song on its own. A title-only
  mismatch in read-back can be corrected with a free `audio-edit` title change
  where available; that is metadata only and never repairs lyric, style or
  EXCLUDE deviations (`suno-workflows.md` §4).

## 4. Style prompt

The six-slot formula — language and voice, genre and tempo, instruments, vocal
character, production, mood — lives in `genres.md` §1, including its rules for
one lead genre, concrete production language, artist touchstones as a moderation
risk (prefer traits; see `genres.md`), and keeping the prompt tight (120-300
characters, 6-12 descriptors). For natural German rap voice directions and the
limits of text cues vs. voice references, see `stimmen.md`. Suno-specific rules:
- **No negations in Style.** "No reverb" is unreliable and sometimes produces
  the opposite. Use Exclude.
- **No section directions in Style.** A whispered bridge belongs in the bridge
  header, not in the global prompt.
- **English vocabulary, even for non-English songs.** Keep language names that
  only exist in that language (`Oi!`, `Schlager`, `Chanson`) and state the
  language explicitly.
- **BPM is guidance, not a lock.** `168 BPM` is clearer than `fast`, but do not
  expect sample-accurate tempo.
- **Never add tuning keywords by default.** Include `tuned to A=432 Hz`,
  `440 Hz` or `concert pitch` only when the user explicitly asks for that
  tuning claim; it is not a house rule and must not be filled into every STYLE.
- **Frequency/tuning words are style cues, not a tuning control.** Suno has no
  documented A4-reference field in song creation; third-party tests report
  `432 Hz` prompt text does not retune output. Treat `tuned to A=432 Hz`,
  `440 Hz` or `concert pitch` as style flavor, never a guarantee. For true
  A=432 Hz, pitch-shift the rendered audio by about -31.8 cents in post
  (`1200*log2(432/440) = -31.77`; ratio `432/440 = 0.981818`): Studio Clip
  Settings -> Pitch uses `semitones.cents` (Premier/Platinum; UI check
  2026-12-22: entering `-0.32` in the Semitones field displays `-0.32`
  / -32 cents; entering `-32` in the Cents field is shown as `+0.32` — use the
  Semitones field and verify the sign), or use a DAW. Resampling to 98.18%
  speed also lowers pitch but lengthens about 1.85%; time-stretch back if tempo
  must stay. Verify with a tuner. **(reported + practice)**
- **One lead voice unless stacking is intended.** Do not use multiplicity
  words (`doubled`, `double-tracked`, `harmony stack`, `layered harmonies`,
  `gang vocals`, `gang shouts`, `choir`, `crowd`, `call-and-response`) or
  big-room words (`wide`/`hall`/`cathedral`/`cavernous` reverb, `big hall`,
  `wall of reverb`, `live`, `concert`) in Style on a lead-only hook: v6.1 may
  render that as a stacked hall choir (reported own-run lead, not a per-word
  law). For a lead-only hook write `dry close lead vocal` or `single lead vocal`
  and keep the lift in instruments. Never
  write `ad-libs` in Style: opt in per section (`[Ad-lib]`, sparse parentheses)
  or leave the track dry. Use a genre card's multiplicity word only when the
  arrangement wants those voices. On the default v6.1, run the clean-lead
  protocol above.
- **Model adjustments:** v6 takes a detailed prompt; v6.1 follows a detailed
  prompt and part-specific direction or bracket cues better; v6-wild works
  better with a shorter, clearer core; v6.1-wild is its wider-variety variant;
  v6-mini needs the simplest version.

### What v6 renders reliably **(reported)**

- **High confidence:** pop, rock and its subgenres, hip-hop/trap, house/techno,
  R&B/soul, country, folk, jazz.
- **Usable with guidance:** metal (extreme vocals are hit-or-miss), orchestral
  (simple arrangements), Latin, afrobeats, K-pop/J-pop.
- **Expect iteration:** avant-garde/noise, non-Western traditional forms, pure
  sound design. Training data skews Western; treat these as approximations.

### Optional experiment: lean STYLE, detail in lyric cues, wide EXCLUDE (own-run practice 2026-12-24/25)

Own-run practice on v6.1, one account, not a controlled test. In a series of
about 20 pairs (variety 0, weirdness 0.66, no Exclude) STYLE ranged from 5 to
105 characters down to an empty field, while the sound floor (genre, beat,
instruments) sat as a bracketed cue on the first lyric line and section cues
carried pocket, energy and entry. The listener's unblinded verdict (2026-12-25):
the genre bracket in the lyrics made Suno render the intended result without a
Style prompt, and fewer STYLE words rendered better. The wide-Exclude half has
no matching series of its own yet and stands in tension with §8 and the
2026-12-18 controlled crowd-voice run (`known-issues.md` §1); treat both halves
as practice until a logged A/B exists.

**This is an opt-in experiment, not the default.** The normal defaults in
§8/§9 and the shipped checker stay in force for normal packages. The original
series tested extreme forms (STYLE down to empty, sound floor as a standalone
first lyric bracket); `check_song.py` rejects an empty STYLE, warns below 120
characters, and flags standalone or inline genre brackets as suspected style
tags. Treat those variants as test-only deviations: explain the warnings or
stay checker-clean. Do not silently make this the default.

How to test it (opt-in; keep the evidence label):

- **STYLE stays lean — but non-empty.** For a normal opt-in test keep a concise
  non-empty STYLE (genre + tempo, 2-4 instruments, one lead vocal character,
  mood) and accept the documented short-STYLE warning as deliberate, or keep
  the normal 120–300-character form. The extreme empty/5–105-character forms
  belong to the own-run experiment only: an empty STYLE errors and a short one
  warns. Do not use a standalone genre bracket as the first lyric line
  (`check_song.py` flags it as a suspected style tag); fold extra sound floor
  into an existing section header, e.g.
  `[Verse 1: German boom-bap, 88 BPM, dusty drums, laid-back]`. All §4 slot
  rules stay (no negations, no stacking words unless intended, tuning
  keywords only on request). Short taste words in STYLE are an option, not a
  requirement and not a tuning control.
- **Detail moves into the bracket cues.** Per section: pocket, energy, vocal
  mode, one entry lift - e.g. `[Verse 1: laid-back, sparse hats, dry
  close-mic]`, `[Bridge: half-spoken, drums drop out]` (`delivery.md` §6).
  Cues stay under ~12 words and consistent on repeated sections; a cue that
  matters most may repeat in STYLE as one or two words.
- **EXCLUDE is wide, concrete and consistent (test-only, not the §8 default).**
  List every concrete
  sound/style/vocal element the genre's usual drift adds (the genre card's
  drift words in `genres.md`, common sub-genres, vocal techniques,
  production and room words). Exclude only what is unwanted - never what
  STYLE or a cue asks for - and grow the list from the drifts the take
  actually showed. The 2026-12-24 series itself ran with an empty Exclude and
  shows only the lean-STYLE half; the wide-Exclude half comes from a wider
  own-run sitting and is not a controlled measurement.
- **Tension to keep in view.** §8's field practice and the 2026-12-18
  controlled run found that a long stacked-vocal exclusion list did not fix
  crowd voices on v6.1, and community practice says a long list dilutes. The
  own-run impression is that a wide Exclude may help when STYLE is lean at the
  same time, but that half was not part of the matched 2026-12-24 series;
  treat it as an untested hypothesis. Exclude never replaces removing the
  attraction from STYLE.
- **What would test it:** same lyrics and cues, lean STYLE with wide EXCLUDE
  against detailed STYLE with a short list, same model, two takes each, blind
  check on voice liveliness and drift.

## 5. Sliders and settings

| Control | What it does | Use |
|---|---|---|
| Variety | Adjusts the style prompt. Official FAQ: reduce to 0 to retain full control of style tags. Observed/third-party: five stops 0–4; 0 leaves the style text unchanged | 0–4: Off, Normal, High, Extra, Max. Keep 0 for A/B tests and exact style text |
| Weirdness | Safe ↔ Chaos; 50 is "normal" | Lower for consistency, higher to explore. Raise it before writing a longer prompt |
| Style Influence | Loose ↔ Strong | Raise it when the prompt is precise; leave it mid to let Suno interpret |
| Audio Influence | Appears with an audio upload; higher stays closer to it | Covering a demo while keeping its feel |
| Audio Strength | Add Vocals; how close the result stays to the uploaded instrumental | Adding vocals without losing the backing |
| Max Mode | Official pages say it costs "more credits" without a multiplier; app info label: "Costs 2x credits per song" (reported 20 credits; Create button showed no price before submit — Premier UI check 2026-12-22; check the app's charge) | Songs over two minutes, close covers, style transfer, voice consistency |
| Vocal Gender | Off / Male / Female | A nudge, not a guarantee; reinforce in Style |

Variety is a five-stop control, not a percentage: 0 Off, 1 Normal, 2 High,
3 Extra, 4 Max. Weirdness and Style Influence are 0–100 sliders; 50 is the
midpoint. The v6 FAQ only names 0 as the exact-style setting; the five stops
come from the form and API guides **(reported)**.

Starting points by intent **(reported practice)**:

- **Faithful, commercial:** low Weirdness, high Style Influence, Variety 0.
- **Clean solo lead on v6.1 (unvalidated starting points):** Variety 0,
  Weirdness 0–20, Style Influence 75–100, Max Mode off on the first short test
  **(reported practice; not measured in our stacking runs; see §1)**.
- **Exploring a blend:** v6.1-wild (or v6-wild if offered), mid-to-high
  Weirdness, mid Style Influence.
- **Testing a lyric:** v6-mini, low Weirdness, Variety 0.

Change **one control at a time**. Two changes at once and the take tells you
nothing about which one moved the result.

## 6. Lyrics field and section tags

Suno does not publish a tag grammar; the behaviour below is community-reported.

- **Every section gets its own header line:** `[Verse 1]`, `[Chorus]`, `[End]`.
- **Number repeated sections** so verses get different melodies while the chorus
  reuses its melodic slot.
- **Keep chorus words identical on every repeat.** That is what locks the
  melody. If the design calls for a turn, change at most one line in the final
  chorus; a verbatim repeat is valid when chosen.
- **Tags are requests, not locks.** The model can ignore, merge or sing a tag.
  Use fewer, clearer tags rather than a wall of instructions.

### Tag vocabulary that survives reports

| Kind | Tags |
|---|---|
| Structural | `[Intro]`, `[Verse]`, `[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, `[Post-Chorus]`, `[Hook]`, `[Bridge]`, `[Break]`, `[Breakdown]`, `[Build]`, `[Drop]`, `[Interlude]`, `[Instrumental]`, `[Part]`, `[Movement]`, `[Outro]`, `[End]` |
| Vocal | `[Male Vocal]`, `[Female Vocal]`, `[Duet]`, `[Harmony]`, `[Backing Vocals]`, `[Choir]`, `[Rap]`, `[Spoken Word]`, `[Whisper]`, `[Belted]`, `[Scream]`, `[Ad-lib]`, `[Humming]` |
| Instrumental | `[Guitar Solo]`, `[Piano Solo]`, `[Bass Solo]`, `[Drum Solo]`, `[Saxophone Solo]`, `[Synth Solo]`, `[Instrumental Break]` |
| Dynamic | `[Fade In]`, `[Fade Out]`, `[Crescendo]`, `[Decrescendo]`, `[Silence]`, `[Key Change]`, `[Tempo: slow]` |

These are community-observed, not an official list. Unknown or overlong tags
are ignored or sung, which is worse than leaving them out. **Keep tags in
English:** translated tags (`[Strophe]`, `[Refrain]`) are reported to be sung as
words, and English tags also help hold a German accent. The vocal tags
`[Harmony]`, `[Backing Vocals]`, `[Choir]` and `[Ad-lib]` are opt-in: a dry
solo hook uses none of them.

A bracketed tag is a section header only when it sits alone on its line. A
field label or pasted style direction such as `[Style: ...]`, `[Genre: ...]`
or `[120 BPM]` — or any `[tag]` inside a lyric line — is not a section header:
Suno may sing it or ignore it, and it can clash with STYLE. `check_song.py`
warns about these as suspected style tags, and about brackets in the STYLE
field (the style prompt is plain text). Move the direction into STYLE and keep
only known tags on their own lines; tell the user about any such warning
before rendering.

### Directed headers

The main lever in v6: add a short cue after a colon or pipe.

```
[Verse 1: dry close-mic vocal, muted guitar, no drums]
[Pre-Chorus: kick enters, vocal climbs]
[Chorus: full band, dry lead vocal, punchy open drums]
[Bridge: piano only, half-whispered, slower]
[Final Chorus: key change up, full band, same solo lead, everything in]
[End: clean ending]
```

Vocal-multiplicity words (`doubled`, `double-tracked`, `harmony stack`,
`layered harmonies`, `choir`, `gang vocals`, `crowd`) are opt-in: naming them
may produce stacked voices (observed in own runs; not a guaranteed per-word
trigger). Add one only when the arrangement really wants multiple voices, and
keep it away from `wide`/`cathedral`/`hall` reverb.
Ad-libs are separate: opt in with sparse parentheses or `[Ad-lib]`, never
`ad-libs` in Style.

Rules that keep cues working:

- **Direct changes, not the obvious:** "drums drop out", "half-time", "guitar
  only" — not "emotional", "epic", "catchy".
- **Two to four cues, under ~12 words.** Long headers get ignored or sung.
- **Do not fight the Style field.** A header cannot turn a drill beat into folk.
- **A hook cue chooses the delivery.** `[Chorus: full band]` can invite a sung
  chorus. If the hook must stay spoken or rapped, write
  `[Hook: spoken, full beat]` or `[Hook: dry rap vocal]`, and put `sung chorus`
  in Exclude. **(reported)**
- **Stack the hook on purpose or not at all.** `[Chorus: doubled vocal,
  gang vocals]` beside hall or wide reverb in Style can turn into a choir or
  crowd stack on v6.1 (own runs; automated clean counts overstate what a
  human hears, see `known-issues.md` §1). For a
  dry hook write `[Chorus: one dry lead, close-mic]` or simply `[Chorus]`, and
  put the stack words in Exclude. A deliberate wall of voices gets one clear
  cue and stays out of Exclude.
- **Repeat the cue you care about most** in the style prompt too. Two signals
  land; one is a suggestion. Never repeat a multiplicity/reverb cue unless that
  stacked sound is intended.
- **Plan the arc before the headers**, so the quietest and loudest sections exist.
- **Let delivery change on purpose.** Give each section its pocket/energy in
  the delivery map (`delivery.md`), cue only the sections where the sound or
  voice actually changes (verse/hook contrast, pushed pre-chorus, half-spoken
  bridge, forward final hook), keep repeated sections on the same cue, and
  never put two contradictory directions in one header. Style carries the
  overall vocal character (`laid-back verses, spoken hook`), not per-section
  directions. A whole song on one cue and one pocket risks a uniform render
  even when each line scans.

### Hardness meter (wizard Q3, rap and rock only): translating the number

Wizard Q3 asks for the genre/subgenre from `genres.md`; for rap and rock it also
asks a 1–5 **hardness** number and an optional **feeling word** (other genres
skip hardness). Hardness is the track's sound weight — vocal character and
drum/bass weight; the feeling word is its mood colour. Neither the number nor the German feeling word enters the Style prompt:
models respond to concrete production directions, not scale numbers
**(practice)**. Translate both with the tables below.

Hardness swaps only the Vocal/Drums/Bass intensity adjectives of the chosen
genre card (`genres.md` §1); the card's instruments and BPM stay. A user-named
BPM or tempo word overrides the translation, and the hook's sung-vs-rapped
choice overrides the Vocal row for the hook only. Cue count stays 2–4 (§6
above); ad-libs follow the track's own ad-lib choice, never the hardness alone.
The per-section energy curve in `delivery.md` §1 is a separate low/medium/high
layer that moves sections around this track baseline — it is not a second
hardness number.

| Hardness | Plain anchor | Vocal (Style) | Drums / Bass (Style) | Bracket cues |
|---|---|---|---|---|
| 1 leise | quiet, close, almost spoken; few instruments | intimate close-mic, half-spoken, restrained, dry | sparse drums, soft kick, muted bass, lots of space | 1–2 contrast cues: `[Verse: close-mic, sparse, no drums]` |
| 2 ruhig | relaxed, behind the beat, groove first | relaxed conversational rap, behind the beat | laid-back groove, soft hats, round bass | 2: `[Verse: laid-back, sparse hats]` `[Hook: direct, forward]` |
| 3 mittel (default) | clear genre-standard rap | confident clear rap vocal, forward in mix | genre card as written | 2–3 section-change cues |
| 4 hart | hard, clipped, driving; the hook projects | harder-edged, clipped consonants, projected hook | hard/clipped snare, saturated 808, driving bass | 3–4 hard cues, key cue repeated in Style: `[Hook: drums in, distorted 808, shouted rap hook]` |
| 5 volle Härte | maximum weight; shouted lead, heavy drums | shouted/barked lead | relentless distorted 808s, dense hats, hard compressed kick/snare | 3–4 cues naming the swap: `[Hook: full drums, distorted 808, gang shouts]` |

`gang shouts` in the hardness 5 cue example asks for stacked group backing: use
it only when the user wants a crowd hook, otherwise keep the shouted/barked lead
alone. Hardness comes from drum/bass character and delivery, not from raising
BPM or syllable density (density + shouting garbles German diction). On a
non-trap genre card, read `hard/clipped snare` and `distorted 808` as that
card's own drums and bass pushed harder, not as a genre swap. *(Practice/
judgement; the hardness anchors are editorial, not measured.)*

**Feeling word** (mood colour, separate from hardness): `düster` → dark,
minor-key, Exclude `cheerful, pop`; `traurig` → melancholic, sparse, held
notes; `wütend` → aggressive, snarling delivery; `entspannt` → laid-back, warm;
`euphorisch` → bright, powerful instrumental chorus. Silence on hardness
(rap/rock) means 3; a missing feeling word is derived from theme/subgenre —
never default to "neutral" **(practice)**.

### Repeat shorthand does not work

`[Chorus x2]` may be ignored or sung as "times two". Paste the full chorus every
time. Write `[End]` last, or the model chooses where the song stops — often a
long fade or a bonus chorus.

## 7. Parentheses and typography

Community-reported behaviour:

- `[brackets]` are silent instructions: section, arrangement, voice, ending.
- `(parentheses)` are **sung**: backing vocals, echoes, ad-libs,
  call-and-response. `(softly)` becomes a backing singer singing "softly".
- **Keep parentheses short:** one to five words. Long sentences get garbled.
- **Ad-libs are opt-in per section, not in Style.** Do not write `ad-libs` in
  Style: v6.1 can read that as a global direction for sung echoes and build a
  backing choir on the hook. Add a parenthetical ad-lib or one `[Ad-lib]`
  section only where the arrangement wants call-and-response or backing
  echoes, and keep it sparse. If the track wants none, write none — and if the
  model adds them anyway, exclude the drift you actually hear rather than
  negotiating in the lyrics. A
  parenthetical like `(Nehmen!)` is a sung backing/ad-lib, not a silent
  direction; remove it when the hook should stay one lead voice. On v6.1+,
  bracket cues for the moment itself are followed more reliably **(reported)**,
  but the sung ad-lib words still belong in parentheses, never in brackets.
- **Never put stage directions in parentheses.** `(whispered)` is a lyric, not a
  direction. Put it in the section header.
- **Formatting as delivery:** CAPS reads as louder/more intense (use once or
  twice); `...` reads as a pause or a trailing note; `—` as a break; line breaks
  as breath points; stretched vowels nudge a held note (`looove`). Use CAPS
  for the peak (one or two moments), not as a wall.
- **Natural speech spelling:** standard spelling first; write the spoken
  contraction the voice actually uses (`geh'n`, `hab'`, `auf'm`) consistently
  across repeats, and keep a clean reader copy. Elision is a performance
  choice and a request, not a guaranteed pronunciation switch (`delivery.md` §5).
- **No breath tags:** `[breath]`, `[Pause]`, `[Inhale]` are not established Suno
  tags; as lone headers they are unknown tags and inline they may be sung or
  ignored. Write the breath as a line break, `...` or a syntactic rest instead.

## 8. Exclude

- **Vocal songs need a positive vocal descriptor.** Derive it from the brief
  (for example `dry close-mic male lead`); never write `no vocals` or
  `without vocals` in STYLE (`check_song.py` warns on negations). Put unwanted
  vocal layers in Exclude; use `instrumental` in Style plus `vocals, singing`
  in Exclude only for instrumentals.
- **EXCLUDE is a concrete term list or omitted.** Write comma-separated terms
  (for example `autotune, trap`); never write meta labels such as `freitext` or
  `keine offiziellen Begriffe`. EXCLUDE takes sound, style and vocal elements
  only: never put story/content constraints or forbidden-motif lists from the
  brief there (that can prime them) - keep those out of the lyrics instead.
- **Never output placeholder/template tokens in STYLE or EXCLUDE.** No `[mood]`,
  `[subgenre]`, `Gefühl & Energie`, `Szenen-Grund`, `template`, `platzhalter`
  or a bare `Stimmung:` label; fill with concrete scene words. Bracketed
  section cues belong in lyrics only. `check_song.py` warns on these.
- **No official term list.** Suno does not publish a controlled vocabulary or
  list of valid Exclude terms (checked 2026-12-24). Official help says only to
  enter unwanted elements (instruments, etc.) under Advanced Options; the
  2024-09-19 release note says to try "specific instruments, specific styles, or
  even specific vocal-styles" and gives one example: `[female vocals]` in Lyrics
  plus `male vocals` in Exclude. Concrete terms in this file (`pop`, `autotune`,
  `ballad`, `clean vocals`, `choir`, `backing vocals`, `reverb`, ...) are
  practice/community choices, not an official list; do not present them as
  official or spend credits testing guesses.
- **What the public record adds** *(practice/reported, not official spec)*:
  third-party guides and field logs agree on plain comma-separated terms (not
  `no piano`), a working default around 2-5 specific items (other guides say
  under 10; Suno publishes no item count), never excluding what Style asks for
  (a contradiction usually lets the genre win), changing one exclusion per
  round and comparing takes, and expecting a steer that can still be ignored.
  Field logs say Exclude rarely fixed drift alone; changing the positive Style
  text did the work. Community reports on v6 also treat prompt-level negations
  in Style as ingredients (a reported 585-generation test, `sources.md`).
  These are practitioner reports, not controlled measurements.
- **Vocabulary:** Suno's official Music Glossary lists general music terms
  (genres, instruments, vocal techniques, production effects), not Exclude
  terms; it is useful for plain descriptors.
- Put unwanted elements in **Exclude**, never as negations inside Style.
- **Two to four concrete drifts**, in plain descriptors: `pop, autotune,
  ballad, clean vocals`.
- **For an instrumental:** `instrumental` in Style, `vocals, singing` in Exclude.
- **For a spoken or rapped hook:** `sung chorus` is the first exclusion. If the
  plan rejects Exclude, the header and Style have to carry it, and the render is
  a sketch.
- **For a dry solo hook:** add `sung chorus` if the hook is rapped, and exclude
  only the drifts the take actually shows. A long stacked-vocal exclusion list
  did not prevent human-heard crowd voices in the controlled v6.1 run
  (`known-issues.md` §1) and is not a default.
- **Do not list everything you dislike.** A short list steers; a long one
  dilutes.
- Exclude is a steer, not a guarantee. If the same element keeps returning,
  remove what attracts it from Style as well.

## 9. Pre-flight checklist

- **Model:** v6.1 by default, with the clean-lead checklist in §1 and retries
  budgeted. Change only on the user's explicit request: v6 when requested and
  listed (dry single-lead control tradeoff above); v6.1-wild/v6-wild for
  exploration; v6-mini on Free or for approved sketches.
- **Mode:** Custom for exact words; Simple only for a vibe or reference.
- **Exact text:** render from the validated package unchanged — canonical file
  or exact in-conversation text, never a retyped copy. After the call, read
  back title, style, negative_style and lyrics (plus model and controls where
  exposed) and report each as Verified, Deviation or Unverified; matching STYLE
  alone verifies nothing else. Read-back covers stored metadata/text, not the
  sung audio or pronunciation. Procedure: `suno-workflows.md` §4.
- **Style:** one lead genre, tempo, 3–5 instruments, voice, production, mood;
  120–300 characters is a lean default (v6.1 tolerates longer detailed prompts
  when each clause constrains something); prefer concrete traits over artist
  names (moderation risk), no negations or section directions. One positive solo
  vocal target, lift in instruments; treat big-energy/group/room words as
  cautions, not bans (§1/§4).
- **Vocal stack:** the hook is one dry lead or a stated choice; no stacking,
  big-energy or room words in Style unless intended; no `ad-libs` in Style; no
  stack/hall/`ad-libs` cue on a chorus header unless intended; no parentheses
  in the lyric.
- **Lyrics:** hook line identifiable, two concrete details per verse, no stat
  recital, chorus identical on repeat.
- **Tags:** every section headed, cues direct a change, `[End]` present.
  Each section carries the delivery/arrangement change from `delivery.md`; a
  full song with only bare headers gets a checker warning (fix it or state the
  deliberate uniform choice).
- **Exclude:** two to four elements, no essays; exclude only the drifts the
  song actually shows (§8).
- **Length:** 1,200–2,500 characters of lyrics.
- **Facts:** number claims need a supplied source; one number is a default, not a cap. More are fine when each carries a necessary, sourced detail.
