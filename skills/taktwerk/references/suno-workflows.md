# Suno workflows: generate, fix, hand over

Load this after the text is written and validated, when the job is to get a
finished take without burning credits. Field mechanics live in `suno.md`;
model, pricing and MCP facts were rechecked on 2026-12-29; other changing
feature details are labelled where they matter.

## Contents

Pick the path before generating · Generate and judge · Fix without rerolling · Voices,
Personas, Studio, MCP · Render gate and exact-text delivery · Pronunciation and
performance copy · Troubleshooting · Render packages for someone else's
account · Plans, downloads, rights · Free-plan realities

## 1. Pick the path before generating

| Situation | Path |
|---|---|
| New song, exact words | Custom (Advanced) mode, Style + Lyrics, v6.1 |
| Vibe or reference, no words yet | Simple mode, then move to Custom (Advanced) |
| Only the words need to change | Edit Lyrics (web); Replace Section if a 10–30 s phrase still misses |
| An existing Suno song to keep | Extend, Replace Section, Remaster, Cover |
| The agent has Suno MCP (beta) | Create from chat, cover/extend; for a validated package use Custom mode and the exact-text delivery gate (§4) |
| A melody or voice memo to keep | Upload audio (pricing/plan page: free up to 8 min, paid up to 30 min; an older help article says 60 s free / 8 min paid — check your upload dialog), then Cover |
| Same voice across songs | Voices menu (Style Persona) or Voice (your voice) |
| Production, stems, MIDI, mixing | Studio (Premier and up) |

## 2. Generate and judge

1. **Write both fields, validate the lyric, then generate.** Do not use
   generations to discover what a checklist can catch. Finish the delivery
   pass first (`delivery.md`): the section map, cues and STYLE should already
   carry the pocket, energy and emotional changes, or the take risks sounding
   uniform.
2. **Judge across at least two generations (four takes).** Two takes from one
   generation can differ more than a deliberate prompt change does; one lucky
   take proves nothing.
3. **Pick by the hardest thing to fix:** the chorus melody and the overall
   sound. Lyrics, single words and arrangement details can be edited later; a
   weak hook usually cannot.
4. **Stop generating when the takes agree.** If most takes miss the same way,
   the prompt is the problem. If one is close, the prompt is fine.

### Listen in this order

One pass per take, same order every time:

1. **Hook.** Can you sing the chorus after one listen? If not, stop: a better
   mix will not save it.
2. **Vocal.** Does the lead sound like a person, and is the accent right?
3. **Pronunciation.** Names, numbers, umlauts, English words inside German.
4. **Arrangement and delivery.** Does the section arc, energy and vocal
   delivery match the headers and the delivery map — varied pocket, a breath,
   a change where it was planned?
5. **Emotional effect.** Does it land without reading the lyric?

First listen at low volume for the hook; second on headphones for pronunciation
and mix. That is the order ears actually work in.

### A/B without fooling yourself

- **Change one thing per generation.** Two changes and the take proves nothing
  about either.
- **Compare the same section**, not two whole songs, when the difference is
  local.
- **Write your verdict before reading the other take's notes.** Otherwise you
  hear the description, not the audio.
- **Newer is not better, and spent credits are not a reason.** Sunk cost is not
  a listening criterion.
- **Keep one take per generation at most.** "I'll decide later" is how a folder
  of forty takes becomes a session that never ships.

### Take log

Keep it next to the lyric: one row per take, five words per reason.

| Take | Model / mode | One change | Hook | Vocal / accent | Pronunciation | Arrangement / delivery | Keep |
|---|---|---|---|---|---|---|---|
| A1 | v6, Custom | first pass | sticks | close, German holds | clean | chorus lifts | yes |
| A2 | v6, Custom | same prompt | weak | thin | clean | chorus flat | no |
| B1 | v6.1, Custom | dry close-mic lead in chorus | sticks harder | strong | clean | chorus lifts, bridge drops to spoken | yes |

Words, not scores: a word survives the next session, a number invites a
comparison that was never measured. The column that matters is "one change" —
if it is empty, the generation taught you nothing.

## 3. Fix without rerolling

**Edit Lyrics** (web, Dec 2026): the dedicated path for changing words. It
reopens Create in Advanced with the original settings and lyrics, and is
designed to keep melody, vocals and arrangement — other parts may still sound a
little different. It generates two new songs. Official help publishes no
per-action price: expect about one generation's cost and read the balance
before and after; do not promise 10 credits. A 2026-12-22 UI check showed only
the button label "Edit lyrics" (no "2 new versions / 10 credits" text visible).

**In-place edits** (v6, plain language): change one section or one lyric line
without rebuilding the song. Say what to keep, not only what to change.

- `Change the chorus so it's sung by a gospel choir, keep the melody.`
- `Replace "word" in verse 2 with "simpler word", keep everything else.`
- `End the song cleanly after the last chorus with one held note, no fade.`

**Song Editor** (Pro and up): replace a section, edit lyrics in place, extend,
crop, fade in/out, move sections. Valuable when the structure is right and one
part is wrong.

**Extend** (Remix/Edit → Extend): choose how much of the original to keep, add
lyrics or style for the new part, then **Get Whole Song** to stitch it. Use it
for a missing section or a new ending.

**Replace Section** (Pro and up): highlight a region of **10–30 seconds** —
not a single word — write the new lyrics or a prompt, audition two versions,
confirm. The new whole song is tagged separately, so nothing is lost. A
2026-12-22 UI check showed the selected range (e.g. `01:22.5–01:52.5`, 30 s)
without a visible "10–30 s" label.

**Remaster** (Create menu): subtle variations. Variation strength **Subtle**
cleans the mix or pronunciation; **Normal** keeps duration and style; **High**
changes musical details or vocals. Not for new lyrics or a different genre —
that is Cover territory.

**Cover:** significant transformation — new vocalist, style, timing or
instrumentation. **Inspo/Inspire:** point at a playlist of your own songs (3–5
works best) and let Suno extract mood, tempo and instrumentation for an original
composition.

### Feedback after a render: version 2

When the user has heard takes and gives feedback, do not regenerate first.
A new version of the same text is a **complete new package**, never just a
swapped STYLE line.

1. **Name what the feedback targets** — text, style, or both — in one line.
   "Too little horror" is ambiguous between lyric and sound: ask one short
   question or propose the split. Say the edit level for text (L0–L3); a
   style-only change is `L0, text unchanged`.
2. **Fill every box again.** Carry each field over or change it on purpose,
   and mark the unchanged ones `unchanged` — do not leave a box empty:
   - **Brief:** who sings to whom, subgenre + feeling word (hardness 1–5 only
     for rap/rock), hook sung or rapped, ad-libs, length, duet, must-in detail,
     explicit language. Where v1 said "egal" or the agent decided, state the value now
     instead of leaving it implicit.
   - **Package:** TITLE, STYLE, EXCLUDE, full lyric with section headers and
     delivery cues, the per-section delivery map (pocket, energy, emotion,
     space, contractions) and the assumptions line.
   - **Generation:** model, Custom mode, variety, weirdness, style influence,
     vocal gender, Max Mode — plus the user's pasted style prompt treated as
     input and checked.
   - **Evidence:** references read, checker run and result, second-reader
     verdict, every warning one per line with reason or fix.
3. **Show the change and re-check** — old → new style, or the diff lines for
   text — and re-run `check_song.py` on the full new package (TITLE/STYLE/
   EXCLUDE and lyrics). A pasted style prompt is input, not a validated STYLE
   field: check it for stacking, wet-room cues and risk words like any other
   (the checker flags explicit risk terms and contextual phrases such as
   `big room` or `wide chorus`; read for the rest). Report every warning.
4. **Deliver v2 as a full package:** `changed from v1: …`, TITLE/STYLE/EXCLUDE/
   lyrics, the DEEP evidence block and the warnings. Repeat the block even if
   only STYLE changed (`second reader: not re-run (text unchanged)`).
5. **v2 is a new render.** It goes through the render gate (§4): no generation
   until the user has seen v2 and given a fresh go.

## 4. Voices, Personas, Studio, MCP

- **Persona → Voices.** In the Create menu the **Voices** button has replaced
  Personas; Style Personas still live inside the Voices menu. A Style Persona
  captures the style and vocal essence of one of your songs and repopulates
  Style for new songs. Public by default; make it private if that matters.
- **Voice** uses your own voice. Upload or record 15 s–4 min, keep the best two,
   then read a verification phrase. Location-gated, 18+, and tied to the Voice
   model in the selector — check the UI before promising it on the chosen model.
- **Studio** is a DAW-like environment for Premier and up: stems, take lanes,
  effects, automation, MIDI. Studio downloads are exempt from the download
  allowance. It is not needed to write or validate a lyric.
- **Suno MCP** (official; launched as beta 2026-10-28; current help/marketing
  pages present it as available without the beta label) connects Suno to Claude,
  ChatGPT, Claude Code and other MCP clients at `https://api.suno.com/mcp`:
  sign in and authorise the account, no API key. It is available on all plans
  including Free (some features need a paid plan), created songs land in the
  Library, and every action uses your credits. It creates songs from a chat and
  can cover, extend, remix, edit sections, split stems, convert MIDI and make
  visuals. Keep the validated text as the source of truth and do not let the
  client improvise the fields.
  **Rendering through MCP `audio-create` (connector schema observed
  2026-12-15; not public and not archived in the repo):** two modes, never
  mixed (mixing returns 400) — Simple is
  `description` alone (Suno writes lyrics and style itself); Custom is
  `lyrics` plus `style` and `title`. A validated package always goes out as
  Custom, mapped field for field: `lyrics` ← the lyrics body only (no
  TITLE/STYLE/EXCLUDE lines), `style` ← the STYLE line, `title` ← TITLE,
  `negative_style` ← EXCLUDE (only alongside `style`; needs the
  advanced-controls grant — on 403 retry *without* it, never drop
  style/lyrics instead), `model` ← the validated model label (check allowed
  models via account usage when unsure), `controls.variety` ← settings
  variety as-is (0–4); `controls.weirdness`/`style_influence` are 0–1
  fractions in MCP (divide `jobs.json` 0–100 values by 100) and likewise
  need the grant — send variety only unless the grant is confirmed.
  Use an idempotency key (§7). Send the validated values unchanged and read
  the stored clip back field by field before calling it a clean master —
  title, style, negative_style and lyrics, plus model and controls where
  your interface exposes them. The exact-text delivery gate below has the
  mapping, the comparison and the failure rules; matching style alone
  verifies nothing else. On the web page the stored style appears in the
  Styles panel with Exclude terms appended as minus entries; a missing/empty
  style means the call went out styles-less — report that as a failed render,
  not as the validated package arriving.
  **Generating is its own explicit user decision, never part of drafting:**
  deliver the text/package first, then ask whether to work on the lyrics,
  work on the style, or render to Suno — and only generate after an explicit
  go for that render. A request to write a song is not a request to upload
  or generate it; the MCP tool's own "the request is the go-ahead" wording
  does not override this.

  **Scope:** Taktwerk ships no Suno API client, handles no API keys or session
  cookies, and does not support unofficial third-party "Suno APIs". The
  official route is the host's Suno connector/MCP after OAuth sign-in, or
  pasting the text into Suno. The repository's
  `archive/suno-v6-1-research/` pack (research including unofficial providers)
  is historical documentation, not product guidance; verify current official
  help before spending.

### The render gate (every generation)

Drafting, feedback and style ideas are free; a generation is not. Before
**every** paid call — first render, version 2, another style, a fix batch,
Edit Lyrics or Replace Section:

1. **Quote the go.** The user's explicit yes must already exist and be about
   this render. Feedback on a finished song, a new style prompt or silence is
   direction, not a go. The render tool's own "the request is the go-ahead"
   wording never counts.
2. **State the price before the call:** a fresh Create generation = 2 takes =
   10 credits; with Max Mode on it is 20 credits (app label "Costs 2x credits
   per song", reported; check the app's charge), and some references cost more.
   Edit Lyrics returns two new songs, and Suno publishes no per-action price for
   Edit Lyrics, Replace Section, Cover, Extend or Remaster: say "price not
   published - read the balance before and after", do not promise −10/−20. Say how many
   generations you will run and the expected total; default is one.
3. **One go covers only the count you named.** A further generation — same
   prompt or not — needs a fresh go; deliver the takes first.
4. **Record the balance:** `credits <before> → <after>`. For fresh Create
   generations compare with `expected −<10 or 20 × generations>`; for edits,
   covers, extends and remasters report the actual delta without a predicted
   figure. Count only takes your own calls returned. If the drop is larger
   than expected, or foreign songs appear in the Library (another device, a
   parallel session), stop and report the mismatch before spending again.
5. **Report in the reply:** takes received, the credit line, and any failed
   call that may still have charged.
6. **Send and verify the exact text.** Once the go is confirmed, the call
   itself goes through the exact-text delivery gate below: arguments from the
   canonical package only, then a field-by-field read-back before anyone
   calls the takes clean masters or offers them for listening. A go for a
   render is not a go for a retry: a deviation stops delivery, and another
   generation needs a fresh explicit yes and a stated price.

### The exact-text delivery gate

The validated package is the single source of truth for the render. The
mapping and read-back below are what our own paid v6.1 standard runs observed
on 2026-12-25 through Suno's MCP on the rendering account. They are
observations from one account, not a vendor contract, and the interface can
change.

**What our runs showed the interface exposed.** `audio-create` returned two
takes per call. `audio-wait` returned a metadata echo: our notes record it
matching `style`, `negative_style` and `lyrics` word for word for the first two
jobs, and `title`, `style`, `negative_style`, `controls` and `lyrics`
byte-for-byte in the v6.1 control round. Read-only account-side checks on
stored clips exposed the same stored `title`, `style`, `negative_style`,
`lyrics`, `model` and `controls`; the clean rerender's read-back covered
title, STYLE, EXCLUDE, lyrics, model and controls with zero deviations.
`audio-edit` changed clip titles for free and the new titles were read back;
it edits display metadata only and does not re-sing audio. The tools available
across our runs included `audio-create`, `audio-wait`, `audio-retrieve`,
`audio-edit`, `audio-listen`, `audio-analysis`,
`audio-lyrics-alignment`, `audio-download` (available, never called),
covers/extensions, stems, MIDI and read-only account/library calls. Our notes
name `audio-wait` for the metadata echo but do not record which of
`audio-wait`/`audio-retrieve` returned each later read-only field;
`audio-lyrics-alignment` was listed but not used, so what it returns is
unverified. `audio-listen` and `audio-analysis` are model estimates, not
metadata or proofreading: `audio-listen` reported no defects on takes whose
submitted lyric text was corrupted, and `audio-analysis` stayed neutral on a
beat the listener rejected.

#### One canonical source, one exact mapping

One validated package — `TITLE`, `STYLE`, `EXCLUDE`, lyric body, model and
settings — is the only source for the render. Never retype, reconstruct from
memory, paraphrase, reformat or "fix" a field on the way to `audio-create`.
If a field should change, change the canonical package first, re-validate it
and treat the result as a new package and a new render.

This mapping is for Custom mode only. Simple mode takes `description` alone
and has no caller-supplied TITLE, STYLE, EXCLUDE or lyric fields to map; it is
never used for a validated package.

| Canonical field | `audio-create` argument | Rule |
|---|---|---|
| `TITLE` | `title` | the exact title line |
| `STYLE` | `style` | the exact style text; never `description` (Simple mode) |
| `EXCLUDE` | `negative_style` | the exact exclude list; only alongside caller-supplied `style`; needs the advanced-controls grant |
| lyric body | `lyrics` | body only, never the `TITLE:`/`STYLE:`/`EXCLUDE:` lines; section headers, cues, spelling, umlauts and ß, punctuation, capitals and line breaks unchanged |
| validated model | `model` | the validated label; `v6.1` by default |
| `settings.variety` | `controls.variety` | as-is, 0–4 |
| `settings.weirdness`, `settings.style_influence` | `controls.weirdness`, `controls.style_influence` | 0–1 fractions in MCP: divide the `jobs.json` 0–100 values by 100; need the grant |
| `settings.max_mode` | `max_mode` | `false` for standard; one generation = 2 takes = 10 credits; Max Mode reported 20 (official says "more credits"; verify) |
| runbook key (project + job `id`) | `idempotency_key` | one key bound to this exact approved payload |

On a 403 (`feature_not_on_plan`) or without the advanced-controls grant,
retry plain — title, style, lyrics, model — and never drop style or lyrics
instead. A field that was not sent was not delivered: mark `negative_style`
and any unsent sliders `not sent / Unverified`, and treat the take as a
sketch, not as exact delivery of the validated package. On Free the only
model is `v6-mini` (`suno.md` §1, §9). `check_jobs.py --strict` checks the
package against its `source` file and the mechanics; it is a precondition,
not delivery evidence, and it neither hashes the file nor reads anything
back from Suno.

#### Before the call: freeze the file, or copy the text exactly

**File-backed package.**

1. Freeze the exact canonical file that was validated. Do not edit it after
   hashing; any change means re-validate, re-hash and a new package version.
2. Record the file's SHA-256 and its length (UTF-8 bytes and characters), and
   keep the field values you will compare after rendering. PowerShell:
   `Get-FileHash -Algorithm SHA256 <file>`; POSIX: `sha256sum <file>`.
3. Build the `audio-create` arguments from the file programmatically. Never
   retype, hand-copy or let a client improvise the fields.
4. **Handoff / independent renderer (another account or another agent):**
   hand over the canonical file or its exact text with the recorded SHA-256
   and length. The renderer hashes and measures what it received and checks
   both against the record **before** calling `audio-create`. On a mismatch
   or a missing record: stop, report back, do not call. A corrected payload
   is a new package version (with a new file hash when file-backed) and a
   new key; never reuse a consumed idempotency key or resend a stale draft.
5. **Ordinary text-only songwriting with no package file:** do not create an
   extra file and do not invent a hash. The validated in-conversation package
   is canonical; copy each field programmatically from that exact text into
   the tool argument (no retyping, reflowing or reconstructing) and report
   `hash: none (no package file)`. A hash only exists when there is a file
   to hash; read-back is then the check on what Suno stored.

**What the hash proves, and what it does not.** SHA-256 over the file fixes
the canonical bytes: it detects any later edit or transfer corruption, and
it lets the renderer show that it received the same package the sender
froze. It does **not** prove that `audio-create` received those bytes, that
the arguments were taken from the file rather than retyped, or that Suno
stored or sang them. No remote hash of stored fields exists in our evidence.
The post-render check compares read-back field values with the canonical
source; it is not a hash check of the remote object. A matching hash and a
matching STYLE still say nothing about title, EXCLUDE, lyrics, model or
controls.

#### After the call: read back every readable field

Wait for both clips, then read the stored clip back through the path your
host exposes (in our runs the `audio-wait` completion metadata and read-only
account-side retrieval) and compare each readable field with the canonical
source. Report per field; never summarise the package as "verified" from one
matching field.

| Field | Stored value to read | Compare with canonical | Verified when | Unverified when |
|---|---|---|---|---|
| Title | `title` | `TITLE` | stored title equals the canonical title (or the recorded post-render edit below) | no title returned |
| Style | `style` | `STYLE` | equal; missing or empty is never verified | no style returned |
| Exclude | `negative_style` | `EXCLUDE` | equal, when it was sent | not returned, or not sent on a plain 403 retry |
| Lyrics | `lyrics` | lyric body only | equal character for character: spelling, umlauts and ß, punctuation, capitals, section brackets and line breaks | no lyrics returned |
| Model | `model` | validated model label | equal | not returned |
| Controls | `variety`, `weirdness`, `style_influence`; `max_mode` where returned | validated settings | each equal, in the interface's units | any control not returned |

A field is **Deviation** when it was read back and differs from canonical.
Matching STYLE verifies nothing else: title, EXCLUDE, lyrics, model and
controls each need their own comparison. Call a clip or package
"exact-verified" only when every transmitted text field is Verified — title,
style, lyrics, and `negative_style` where it was sent — and model and
controls too where the interface exposes them. If any transmitted field
stays Unverified, name it and report the result as partially verified, not
exact-verified. If your host cannot read back, hand the comparison to
whoever has account access (the renderer or account owner) or mark the
fields Unverified; never fill them in from what you sent. A missing or empty
stored style means the call went out styles-less: a failed render, not the
validated package arriving.

**Deliberate title edits.** A recorded post-render title change — for example
adding take numbers with the free `audio-edit` — is metadata only: in our
runs it created no new takes and did not re-sing audio. Record the intended
edited title and read it back; compare the stored title against that
recorded value. A title edit never excuses a style, EXCLUDE or lyric
deviation and cannot repair a lyric that was sung wrong.

**What read-back proves, and what it does not.** It shows what Suno stored as
the clip's metadata and text — the fields that condition the generation and
appear on the song page. It does not verify the sung audio, vocal
pronunciation, timing, mix or whether every line was sung as written. Those
need a human ear. `audio-listen` and `audio-analysis` are model estimates and
are not exact-text proofreaders; in our runs `audio-listen` missed corrupted
lyric text. Read-back catches what reached the model, not what the model did
with it.

#### If a readable field differs: stop, name it, do not deliver as clean

A deviation means the take is **not exact delivery**. Do not call it a clean
master, do not send it for listening as one, and do not report the package
as delivered. Name the specific field and the concrete difference (for
example "stored lyrics: a hook word is misspelled where canonical has …"),
then:

- **Preserve the canonical source.** Never edit the canonical package to
  match a defective clip, and never silently rewrite the lyric to match what
  was sung. If the canonical text itself is wrong, that is a new validated
  package version, not a quiet fix.
- **Keep the clip out of accepted masters.** Mark it defective/rejected; do
  not download it, publish it or deliver it as a master.
- **Title only — metadata correction.** Where a free `audio-edit` title
  change is available, set the recorded intended title, read it back and log
  the edit. No new generation is needed for a title-only mismatch.
- **Lyrics, STYLE, EXCLUDE, model or controls — generation defect.** These
  shaped the generation (model and controls) or were stored as the
  conditioning text, and `audio-edit` does not re-sing audio. A display-only
  lyric or title edit is cosmetic: it cannot make a take generated from
  corrupted text a clean master. In our incident the approved sound
  direction arrived with hand-transcription typos in the lyrics; the
  accepted remedy was a clean rerender from the frozen canonical package,
  not a display edit.
- **Model differs.** The take ran on the wrong model; earlier v6 takes made
  this way are historical only. No metadata edit fixes it.
- **Never start another paid generation without fresh explicit consent.**
  Report the defect and the proposed remedy first, state the cost (one
standard generation = 2 takes = 10 credits; Max Mode reported 20 (official says "more credits"); check the
  app's charge) and how many generations you ask for. Feedback on a
  defective clip, or the go that produced it, is not consent to re-render. A
  new attempt is a new package version or corrected payload with its own
  idempotency key.
- **Unverified is not a deviation, and not a pass.** If a field is only
  unreadable, do not re-render for that alone and do not call it verified;
  get read-back through whoever has account access or report it Unverified.

## 5. Pronunciation and performance copy

Pronunciation can differ between takes: the same word is right in one generation
and wrong in the next. Judge across at least two generations before changing
text. Write standard spelling first; when a word is consistently wrong:

1. **Respell one word**, not the line. Standard spelling first, always.
2. **Hyphenate syllables** only in the performance copy: `ev-er-y`.
3. **Keep a clean reader copy** beside it. The performance copy goes to Suno;
   the user reads the clean one.

Numbers sung as words (`twenty-five`, not `25`), spaced acronyms (`F B I`), and
one-word fixes are covered in `craft.md` §8.

**Natural speech contractions are performance spelling too.** Standard form
first; if the voice would say `geh'n`, `hab'`, `auf'm`, `'nen`, write it the
same way in every repeat and keep the clean reader copy beside it. Do not
spell dialect costume or contract a word just to hit a count. One or two per
line is usually enough; dense doubletime lines lose consonants first. Rules
and register notes are in `delivery.md` §5.

**German under Suno** — reported practice, not guarantees:

- **Keep umlauts and ß.** `schön`, `Straße`. Transliteration (`schoen`,
  `Strasse`) is a last-resort repair for one failing word, never house style; it
  invites English vowels back. Do not fake umlauts with macrons or swap scripts
  (`ā ō ū`, Cyrillic) — it shifts the whole voice.
- **`sch` and `tsch` are expensive.** German packs a lot of them, and an AI vocal
  can smear them into a hiss on fast notes. Two or three in a line are fine; a
  line built on them is not. If a take sounds spitty, swap one `sch` word for a
  synonym before you respell anything.
- **Keep section tags in English.** `[Strophe]`, `[Refrain]` are reported to be
  sung as words, and English tags also help hold the German accent.
- **Keep German lines German.** Mixed German/English lines can flip the accent
  to English mid-song; test it in the take. If the song is bilingual by design,
  tag the sections (`[Verse – DE]`, `[Chorus – EN]`) and expect more takes.
- **Lead Style with language and tradition:** `sung in German, Deutschrap, …`.
  Name the vocal (`German male rap vocals`), not only the genre.
- **English-looking words are triggers:** `Handy`, `cool`, `Spirit`, `Kids`.
  Expect German pronunciation; if the accent flips, respell that word, replace
  it, or isolate it in a tagged section.
- **Abbreviations are read as words.** Write how they are spoken: `Ka-I` for KI,
  `Di-Dschei` for DJ.
- **One spelling everywhere.** Respell a word the same way in every repeat, or
  the second chorus will sound different from the first.
- **Fix the phrase, not the song.** If a phrase slips, Edit Lyrics re-sings it
  as two new songs; official help publishes no per-action price for it
  (expect about one generation; Max Mode costs more) - read the balance before
  and after rather than promising 10/20 credits. Replace Section needs a
  10–30 s region.
  Changing the text shown on an existing song does not re-sing it.
- **`english accent` in Exclude** is reported to help on German songs; treat it
  as a nudge, not a switch.
- **German rap bar adherence is take-dependent.** First baseline (v6-mini, 90
  BPM, 16 lines, 2026-12-09): one of two takes dropped lines 5–8 and rushed 9,
  10, 12; the other held all 16. Judge two takes and do not promise 16/16.

**English heteronyms.** `live`, `read`, `wind`, `lead`, `tear` and many names
have two pronunciations. If the wrong one is sung, respell that word only:
`lyve` for the adjective `live`, `red` for the past tense of `read`.

## 6. Troubleshooting

| Symptom | First fix |
|---|---|
| Genre drifts to pop | Lead with the genre, add `pop` to Exclude, raise Style Influence |
| Hard/street German rap comes out polished, pop-rap or singer-led | Drop the second genre label and polish/singer cues; name one hard identity, a male rap vocal in German, raw delivery and concrete drums/bass (`genres.md` Deutschrap hard-street lane). Keep Exclude 3–5 terms; re-check by ear |
| Rap turns melodic/autotuned by verse 2 | Positive dry/raw/hard-spoken cues and short consonant endings; `sung chorus` in Exclude; repair that section or expect retries. Do not write "no autotune" in Style (`genres.md` hard-street lane) |
| Style ignored | Shorten it, raise Style Influence, remove contradictions |
| Tags ignored | Shorten the header, keep two cues, repeat the key cue in Style |
| Tag words are sung | Move the direction into a bracket header; never use parentheses |
| Chorus melody changes | Paste the chorus verbatim, same tag and cue every time |
| Lines rushed or cut | Cut lyrics toward 1,500 characters; over 3,000 gets rushed |
| Song fades or adds a chorus | Add `[End]`; extend with a clean new ending |
| Vocal too clean or sterile | Add delivery energy and texture to the vocal cues and arrangement, try Max Mode; add room or ambience words only when you are not on the clean-solo-lead protocol (on v6.1 they can invite hall/choir stacks) |
| Takes too similar | Raise Weirdness or Variety one step, or switch to v6.1-wild (v6-wild if offered) |
| Takes too chaotic | Lower Weirdness, raise Style Influence, change one control or prompt clause at a time; model stays v6.1 unless the user explicitly requests another available model (`suno.md` §1) |
| Mix muddy | Remove instruments, drop "wall of sound", simplify the low end |
| Weak hook | Rewrite the chorus; no slider fixes a weak line |
| Lyrics ignored | Check for stray capitals or lyric-like text in Style |
| German tags are sung | Use English tags: `[Strophe]`, `[Refrain]` are read as words |
| One German word is wrong | Check two takes first; respell that word, then Edit Lyrics or a 10–30 s Replace Section |

## 7. Render packages for someone else's account

Downloads belong to the account that generated the song. A friend renders on
their own account and the files stay there, so hand over **text plus a runbook**,
never audio you expect them to fetch. Hand over the canonical package unchanged:
when a file exists, that file with its recorded SHA-256 and length; when none
exists, the exact validated text. The exact-text delivery gate (§4) governs the
handoff: the renderer checks what it received before calling and returns a
field-by-field read-back.

### `jobs.json`

```json
[
  {
    "order": 1,
    "id": "song-slug",
    "title": "Song Title",
    "style": "German vocals, Deutschrap at 90 BPM, boom-bap drums, dark sampled piano, dry punchy mix, ...",
    "negative_style": "trap, drill, autotune, sung chorus",
    "lyrics": "[Verse 1]\n...",
    "source": "lyrics/song-slug.txt",
    "model": "v6.1",
    "settings": {
      "variety": 0,
      "weirdness": 50,
      "style_influence": 60,
      "max_mode": false
    },
    "optional": false
  }
]
```

- `id` is stable and unique; reuse it in the idempotency key.
- `model` is the **Taktwerk default: v6.1 on paid plans**. Suno publishes no
  account default and selection can persist; confirm the picker. Change it only
  when the user explicitly requests another model and the picker lists it;
  never copy an old `v6` job just because the template once showed it.
- On Free plans, the advanced package (`negative_style`, sliders, forced vocal
  gender) can return `feature_not_on_plan` (403). Retry plain — title, style,
  lyrics, model — and treat the render as a sketch; on paid plans v6.1 with
  the clean-lead protocol and retries budgeted is the real test, not a
  guaranteed clean take.
- Keep optional work (alternate genres, experiments) in separate job files so a
  tired agent cannot burn the budget on comparisons.

Validate the package before handing it over:

```sh
python scripts/check_jobs.py jobs.json
```

`--strict` makes warnings fail; use it when accepting a handoff. Before you
call the package ready, apply the delivery pass in `delivery.md`: the lyric's
section headers carry the pocket/energy changes, STYLE names the vocal
delivery positively, repeated sections keep the same cue, and no stacking term
or wet-room cue (e.g. `big room reverb`) invites a choir, crowd or wet room
against a clean solo lead. A package with only bare headers gets a checker
warning in a full song; fix it or state why the delivery is deliberately
uniform. The repository
carries one worked package at `examples/jobs-example.json`; it is evaluation
material and not part of the shipped skill.

- `order` is a positive integer and unique in the file. `id` is unique lowercase
  kebab-case, so it survives a filename and an idempotency key.
- `settings.variety` is 0–4 (Off, Normal, High, Extra, Max; reported);
  `weirdness` and `style_influence` are 0–100; `max_mode` is a boolean. All four
  are required, so a take can be reproduced.
- `source` is relative to `jobs.json`. A job without it gets a warning: the
  package has no provenance. If the source contains `TITLE:`, `STYLE:` or
  `EXCLUDE:`, the validator warns when the source and the job disagree, so a
  stale lyric cannot ride along.
- Unknown keys are errors: a typo must not silently drop a field.
- The lyric is checked with the same rules as `check_song.py`; a package that
  fails that check is not ready to render.

`check_jobs.py` is a precondition, not delivery evidence. When the canonical
package is file-backed, hash that exact file (SHA-256) before handing it over
and send the recorded digest and length with it; the renderer verifies the
received payload against them before calling `audio-create` (§4). `jobs.json`
must point at the same canonical `source`.

### Runbook rules

1. Check the credit balance first; one job = 2 takes = 10 credits (20 with
   Max Mode, reported). The render gate (§4) applies to every job: explicit
   go, one go = one job, report the credit delta.
2. Handoff payload: the canonical package unchanged — the file with its
   recorded SHA-256 and length when file-backed, or the exact validated text
   when there is no file — plus `jobs.json` and these rules. The renderer
   never works from a retyped, stale or "cleaned-up" draft.
3. `idempotency_key: "<project>-<id>-v1"`. One approved payload = one key;
   reuse it on timeout only; a new key means a real new attempt. Before the
   first call the renderer checks the received payload's length and SHA-256
   against the record; on any mismatch, stop and report — do not call.
4. One `audio-create` → wait for both clip ids → read back and compare each
   readable field (title, style, negative_style, lyrics; model and controls
   where exposed) with the canonical source (§4) → report the per-field
   states to the sender/owner. Only then judge and download the chosen take;
   a deviation stops delivery and an unreadable field stays Unverified.
5. Downloads consume the paid-plan allowance (Pro 20/month, Premier 60/month,
   Platinum 120/month). Multiple formats and stems for one song count as one
   download. Free has no monthly download credits; help pages conflict on
   trial downloads (up to seven one-time lifetime trial downloads for personal,
   non-commercial use, or only for accounts created before 2026-09-03 with
   occasional trials for newer accounts). Ask the owner before confirming.
6. Save `out/<order>_<id>_take<A|B>.wav` and write ids, chosen take, model,
   settings, the recorded canonical hash and length when file-backed and the
   per-field read-back states to `out/manifest.json`.
7. Never re-render released songs; never publish. **v6.1 is the default model;
   do not substitute v6 or another model without the user's explicit request.**
   Do not enable Max Mode or spend download credits without the owner.
8. Report back: songs done, credits left, downloads used, failures, and the
   per-field read-back states (Verified / Deviation / Unverified) plus any
   title edits read back. A field the renderer could not read is reported
   Unverified, not assumed from the request; if the renderer has no read-back
   access, it says so and the comparison goes to the sender or account owner.

## 8. Plans, downloads, rights

- **Free:** 50 credits/day and v6-mini. Free use is personal and non-commercial.
  There are no monthly download credits; trial-download wording conflicts
  between help pages (up to seven one-time lifetime trial downloads for
  personal, non-commercial use, or only for accounts created before 2026-09-03
  with occasional trials for newer accounts; check your account).
- **Paid plans:** Pro has 2,500 song credits and 20 downloads/month; Premier has
  10,000 credits and 60 downloads/month; Platinum has 15,000 credits, 20,000
  Visual credits and 120 downloads/month. Premier and Platinum include Studio;
  Studio workflows are not subject to the download limit. Generation credits
  are separate from download credits; see `sources.md` for source dates.
- **Rights:** Suno's pricing page lists commercial-use rights on all three paid
  tiers. Its paid-rights help pages say songs made while subscribed on a paid
  plan receive commercial-use rights; the ownership FAQ specifically names
  Pro/Premier for ownership. Free output is non-commercial, and lifetime trial
  downloads do not add commercial rights. Do not infer the legal status from a
  download quota: ownership, commercial-use permission and copyrightability
  are separate questions. For a particular song or Platinum account, check the
  current Terms and account record before relying on rights.
- **Remixes:** a remix of someone else's song is not eligible for commercial
  use; a remix of your own paid-plan song can be, using a paid download credit.
- **Lyrics you write are yours**, on any plan.

## 9. Free-plan realities

- v6-mini only; `negative_style` may be rejected by API wrappers.
- Free trial downloads are not licensed for commercial use. Help pages conflict
  on whether every Free account gets up to seven one-time lifetime trials or
  only accounts created before 2026-09-03 do (newer accounts may get occasional
  trials); check your account.
- Expect more artifacts: quantized drums, heavy compression, a stacked
  mechanical lead, little room spill. Judge realism with that in mind, and keep
  the best take rather than the loudest.
