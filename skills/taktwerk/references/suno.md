# Suno: models, fields, tags, settings, workflows

Load before writing a style prompt, formatting lyrics, choosing a model/sliders, rendering or handing off a package. **(reported)** = independent tests; confidence in `sources.md`. Limits/spending: `limits.md`; genres: `genres.md`.

## 1. Models and plans

| Model | Who | Use |
|---|---|---|
| `v6.1` | Paid | **Default on paid plans; check picker.** Cleaner vocals, better cue adherence, longer prompts followed better **(reported)**; own-run choir/hall stacking risk → checklist. Change only on explicit request |
| `v6` | Paid; v6.1 FAQ (2026-12-25) says still in picker | Legacy control; explicit request only when listed; cleaner dry single lead in earlier runs, never overrides default |
| `v6-wild` | Paid | Exploration, genre switches, texture; explicit request only |
| `v6.1-wild` | Paid | v6.1 + wider variety **(reported)**; exploration only |
| `v6-mini` | All; Free's model | Fast sketches; 10 credits/2 takes |

- **Default v6.1; change only on explicit request** (Taktwerk policy). Selection persists — confirm picker (`allowed_models` via MCP); Free = v6-mini; never substitute a missing requested model. **Credits:** 1 generation = 2 takes = 10 credits; Max Mode reported 20 (app label; verify); Free 50/day non-commercial; paid plans/limits in `limits.md` §4; Free `feature_not_on_plan` → retry plain, sketch.

**v6.1 (reported):** cues land better (one per moment); longer prompts followed better; clearer pronunciation; wild widens variety only. **Stacked hooks → choir (own runs 2026-12-17; single tester):** multiplicity/room words (`doubled`, `double-tracked`, `harmony stack`, `wide`/`hall` reverb, `ad-libs`) in Style or hook cues can stack on hooks; checklist below is practice, not a lock; detail `limits.md` §1.

### Clean single-lead checklist on v6.1 (default; practice; unvalidated)

Use for any one-dry-lead song (always if picker lacks v6). Combined-package evidence only; none is a lock.

1. **Model/sliders:** `v6.1`, not wild, fixed brief; Max off first test. `Variety` 0, `Vocal Gender` to lead; `Weirdness` 0–20 / `Style Influence` 75–100 are unvalidated starting points. Change one control at a time; if 2–4 hardened batches stack, `v6.1-wild` with same package is an experiment, not a promise.
2. **Positive target:** `one solo male lead`/`one solo female lead`, `dry close-mic`, `centered`, `upfront`; lift in instruments (`open drums enter`, `guitars double the chorus`). Caution with big-energy (`anthem`, `stadium`, `arena`, `epic`, `wall`), group (`choir`, `crowd`, `gang`, `group vocals`, `call-and-response`, `chant`), thickness (`harmony`, `harmonies`, `layered`, `stacked`, `doubled`, `double-tracked`, `backing vocals`) and room words (`live`, `concert`, `room`, `hall`, `reverb`, `wide`, `cathedral`): heuristics, not measured triggers. One genre, one vocal target, 3–5 instruments. `check_song.py` warns on explicit terms (`big room`, `wide chorus`; not bare `big heart`/`living room`) — check, never blocks.
3. **Cues:** normal `[Verse 1]`/`[Chorus]`/`[Bridge]`/`[Final Chorus]` safe. Add solo behavior where sections drift: `[Chorus: solo male lead, dry close-mic, full band]`, `[Bridge: solo male lead, dry close-mic]`. No parentheses, no `[Ad-lib]`, never `[Choir]`/`[Backing Vocals]`/`[Harmony]` unless wall intended; use arrangement words (`sparse`, `drums drop out`, `full band`, `half spoken`).
4. **Exclude:** actual drifts only (§8) + `sung chorus` if hook is rapped; long stacked-vocal list was a test setting (2026-12-18: 0/6 clean). Steers, not guarantees.
5. **Audition/stop:** 1–2 batches (2–4 takes); judge only whether lead is alone and dry (ears when it matters). If clean, keep. If whole-song stacking persists after 2–4 batches, stop rerolling: simplify Style, remove risk words, lower Weirdness, change one thing.
6. **Repair:** one bad section → Replace Section/Song Editor with solo cue (Pro+), not regenerate. Blended group/wet vocal → stems may not isolate; regenerate from hardened setup. Wet but solo → Studio Remove Effects returns dry lanes (reported; reverb/FX only).

## 2. Simple vs Custom (Advanced)

Custom = **Advanced**; both mean the two-field form. **Simple** takes a plain-language request (songs, playlists, uploads, images, video) for a vibe/reference with no finished words. **Custom** (Style, Lyrics, model, sliders, Exclude) is the form this skill writes for and the only mode with line/tag/pronunciation/take control; the validated package enters unchanged through the exact-text gate (§10).

## 3. Fields and limits

Working limits (no official table; UI wins; Premier UI 2026-12-22: Lyrics 0/5000, Styles 0/1000, Exclude maxlength 1000) **(reported)**. MCP: `title`, `style`, `negative_style`, `lyrics`.

| Field | Limit | Contents |
|---|---|---|
| Title | 80 (API/MCP + checker cap); live form may allow 100; one MCP observation 256 (unverified) | Song name, not description |
| Style | 1,000 chars | Sound only: genre, tempo, instruments, voice, production, mood |
| Exclude | 1,000 chars | Elements to avoid as free text: genres, instruments, vocal treatments; no official list |
| Lyrics | 5,000 chars | Words + `[bracketed]` headers/cues |

- Style prose can bleed into vocal if lyric-like; dense/technical only. **1,200–2,500 lyrics chars sings best**; over ~3,000 starts rushing; tags/line breaks count. A user asking 4,000–5,000 chooses compression: write to their range, say once it may rush, never cut to default. **Title is metadata:** title never in lyric is allowed if hook carries; title-only read-back mismatch can be fixed with free `audio-edit` (metadata only).

## 4. Style prompt

Six-slot formula — language+voice, genre+tempo, 3–5 instruments with role, vocal character/delivery, production/era, mood/stance — is in `genres.md` §1 (one lead genre; concrete production; artist names = moderation risk; 120–300 chars/6–12 descriptors; scene-fitting menu rules). Suno-specific:

- **No negations in Style** (`no reverb` unreliable/backfires) → Exclude; **no section directions in Style**; **English vocabulary** even for non-English songs except names (`Oi!`, `Schlager`); state language + tradition + vocal (`sung in German, Deutschrap`, `German male rap vocals`); **BPM is guidance**; **no tuning keywords by default** (`A=432 Hz`/`440 Hz`/`concert pitch` only on request; prompt doesn't retune; true A=432 needs post ~−31.8 cents; Studio Pitch `-0.32` Semitones).
- **One lead voice unless stacking intended.** Lead-only hook: avoid multiplicity/big-room words; `dry close lead vocal`/`single lead vocal`; lift from instruments. Never `ad-libs` in Style — opt in per section or stay dry. v6 takes detailed prompts; v6.1 follows detailed/part-specific direction better; v6-wild shorter core; v6-mini simplest.

## 5. Sliders and settings

| Control | What it does | Use |
|---|---|---|
| Variety | Adjusts style prompt; FAQ: 0 retains full style-tag control. 0–4: Off, Normal, High, Extra, Max; 0 leaves style text unchanged | 0 for A/B, exact style |
| Weirdness | Safe ↔ Chaos, 0–100; 50 normal | Lower for consistency; raise to explore/longer prompts |
| Style Influence | Loose ↔ Strong, 0–100 | Raise for precise prompts; mid lets Suno interpret |
| Audio Influence / Strength | With audio upload / Add Vocals | Stay close to uploaded feel / add vocals without losing backing |
| Max Mode | Official "more credits"; app label 2x; reported 20/generation (Premier UI 2026-12-22) | Songs >2 min, close covers, style transfer, voice consistency; check charge |
| Vocal Gender | Off/Male/Female | Nudge, not guarantee; reinforce in Style |


## 6. Lyrics, tags and cues

Community-reported; no public tag grammar. **Every section gets its own header line**; **number repeated sections**; **keep chorus words identical on repeat** (locks melody); a designed turn changes at most one final-chorus line; verbatim repeat valid when chosen. **Tags are requests**, not locks. **Tag vocab:** `[Intro]`, `[Verse]`, `[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, `[Post-Chorus]`, `[Hook]`, `[Bridge]`, `[Break]`, `[Build]`, `[Drop]`, `[Outro]`, `[End]`, `[Male Vocal]`, `[Female Vocal]`, `[Duet]`, `[Harmony]`, `[Backing Vocals]`, `[Choir]`, `[Rap]`, `[Spoken Word]`, `[Whisper]`, `[Belted]`, `[Scream]`, `[Ad-lib]`, `[Guitar Solo]`, `[Piano Solo]`, `[Drum Solo]`, `[Instrumental Break]`, `[Fade In]`, `[Fade Out]`, `[Key Change]`, `[Silence]`. Unknown/overlong tags ignored or sung. **English tags only** (`[Strophe]`/`[Refrain]` get sung); `[Harmony]`/`[Backing Vocals]`/`[Choir]`/`[Ad-lib]` opt-in; dry solo hook none. A tag is a header only alone on its line; `[Style: ...]`, `[Genre: ...]`, inline `[tag]` may be sung/ignored and clash with STYLE (`check_song.py` warns).

**Directed headers**: short cue after colon/pipe, e.g. `[Verse 1: dry close-mic vocal, muted guitar, no drums]`, `[Pre-Chorus: kick enters, vocal climbs]`, `[Chorus: full band, dry lead vocal, punchy open drums]`, `[Bridge: piano only, half-whispered, slower]`, `[End: clean ending]`.

- Direct changes not adjectives (`drums drop out`, `half-time`, `guitar only`, not `emotional`/`epic`/`catchy`); **2–4 cues, under ~12 words**; long headers ignored or sung; don't fight STYLE.
- **Hook cue chooses delivery:** `[Chorus: full band]` can invite sung chorus; spoken/rapped hook → `[Hook: spoken, full beat]` or `[Hook: dry rap vocal]` + `sung chorus` in Exclude **(reported)**. Dry hook → `[Chorus: one dry lead, close-mic]` or `[Chorus]`; stack words in Exclude; deliberate wall gets one clear cue and stays out of Exclude.
- Repeat key cue in STYLE too; never repeat multiplicity/reverb cue unless intended. Plan arc before headers; repeated sections keep same cue; never contradictory directions in one header; STYLE carries overall vocal character, not per-section directions. **No breath tags:** `[breath]`/`[Pause]`/`[Inhale]` not established; write line break, `...` or syntactic rest; `[Silence]`/`[Break]` community-observed, sparingly.

### Hardness meter (wizard Q3, rap and rock only)

Q3 asks genre/subgenre; rap/rock add 1–5 hardness + optional feeling. Hardness = vocal character + drum/bass weight; feeling = mood colour. **Neither number nor feeling word enters STYLE** — concrete production directions **(practice)**. Hardness swaps only Vocal/Drums/Bass intensity adjectives of the chosen card; instruments/BPM stay. User BPM overrides; hook sung-vs-rapped overrides Vocal for hook; 2–4 cues; ad-libs follow track choice. Per-section energy (`core-craft.md` §6) is separate.

| Hardness | Anchor | Vocal | Drums/bass | Cues |
|---|---|---|---|---|
| 1 leise | quiet, close, almost spoken | intimate close-mic, half-spoken, restrained, dry | sparse drums, soft kick, muted bass, space | 1–2: `[Verse: close-mic, sparse, no drums]` |
| 2 ruhig | relaxed, behind beat | relaxed conversational rap, behind beat | laid-back groove, soft hats, round bass | 2: `[Verse: laid-back, sparse hats]`, `[Hook: direct, forward]` |
| 3 mittel (default) | clear genre-standard | confident clear rap vocal, forward | card as written | 2–3 section-change cues |
| 4 hart | hard, clipped, driving | harder-edged, clipped consonants, projected hook | hard/clipped snare, saturated 808, driving bass | 3–4, key cue in Style: `[Hook: drums in, distorted 808, shouted rap hook]` |
| 5 volle Härte | maximum weight; shouted lead, heavy drums | shouted/barked lead | relentless distorted 808s, dense hats, hard compressed kick/snare | 3–4 naming swap: `[Hook: full drums, distorted 808, gang shouts]` |

`gang shouts` at 5 = stacked backing only if user wants crowd hook; otherwise lead alone. Hardness = drum/bass character + delivery, not BPM/density. **Feeling:** `düster` → dark, minor-key, Exclude `cheerful, pop`; `traurig` → melancholic, sparse; `wütend` → aggressive, snarling; `entspannt` → laid-back, warm; `euphorisch` → bright, powerful chorus. Missing hardness (rap/rock) = 3; missing feeling from theme **(practice)**. **Repeat shorthand fails:** `[Chorus x2]` ignored or sung as times two — paste full chorus; `[End]` last or model picks stop.

## 7. Parentheses and typography

- `[brackets]` silent; `(parentheses)` **sung** (backing vocals, echoes, ad-libs, call-and-response); `(softly)` becomes a backing singer singing softly. Keep 1–5 words. **Ad-libs opt-in per section, never in Style:** sparse parenthetical ad-lib or one `[Ad-lib]` section where wanted; if none wanted write none; if model adds them exclude the drift you hear. `(Nehmen!)` is sung backing/ad-lib, not a silent direction. **Never stage directions in parentheses:** `(whispered)` is a lyric; put in header.
- **Formatting as delivery:** CAPS = louder/more intense (once or twice, never wall); `...` pause/trailing; `—` break; line breaks = breath points; stretched vowels nudge held notes (`looove`). Standard spelling first; spoken contractions (`geh'n`, `hab'`, `auf'm`) consistent across repeats; keep clean reader copy. Elision is a request, not guaranteed (`core-craft.md` §6).

## 8. Exclude

- **Positive vocal descriptor** for vocal songs (e.g. `dry close-mic male lead`); never `no vocals`/`without vocals` in STYLE (`check_song.py` warns). Unwanted layers → Exclude; instrumental: `instrumental` in Style + `vocals, singing` in Exclude.
- **Concrete comma list or omitted** (`autotune, trap`); never meta labels, placeholders (`[mood]`, `Gefühl & Energie`, `Szenen-Grund`, `template`, `Stimmung:`), or story/content constraints from the brief (can prime them). Bracketed cues only in lyrics; `check_song.py` warns.
- **No official term list** (checked 2026-12-24): help says enter unwanted elements under Advanced Options; 2024-09-19 note suggests specific instruments/styles/vocal styles. Terms here are practice, not official. Plain terms (not `no piano`); ~2–5 specific items (some guides under 10; no official count); never exclude what Style asks for; change one exclusion per round; Exclude rarely fixed drift alone — positive Style did the work (585-generation test reports Style negations act as ingredients — practitioner report).
- **Cases:** spoken/rapped hook → `sung chorus` first; without Exclude, header+Style must carry it and render is a sketch. Dry solo hook → add `sung chorus` if rapped; exclude only actual drifts — a long stacked-vocal list didn't prevent human-heard crowd in the controlled v6.1 run and isn't default. Short steers, long dilutes; Exclude is a steer, not a guarantee; if an element returns, remove what attracts it from Style.

## 9. Package format and pre-flight

For Suno deliver `TITLE:` one line; `STYLE:` sound-only paragraph; `EXCLUDE:` short comma list; lyrics with headers, cues and `[End]`, no commentary inside. Assumptions only where you decided for the user; shape/size line (mark estimate if no checker ran; never invent count). `jobs.json` + runbook only when someone else renders (§10).

**Pre-flight:** v6.1 default + clean-lead checklist and retries budgeted; Custom for exact words; validated package unchanged via §10; Style one lead genre/tempo/3–5 instruments/voice/production/mood, 120–300 chars, concrete traits not artist names, no negations/section directions, positive solo vocal target with lift in instruments; hook one dry lead or stated stack, no `ad-libs` in Style, no stack/hall cue on clean chorus unless intended, no parentheses in lyric; two concrete details per verse, no stat recital, chorus identical; tags every section headed, cues direct change, `[End]` present, delivery changes per `core-craft.md` §6; Exclude 2–4; length 1,200–2,500; numbers sourced.

## 10. Render workflow: gate, read-back, logs, repair

**Path first:** exact words → Custom (Style+Lyrics, v6.1); vibe/reference no words → Simple then Custom; only words change → Edit Lyrics or Replace Section (10–30 s); existing song → Extend/Replace Section/Remaster/Cover; melody upload → Cover; same voice → Voices (Style Persona)/Voice; stems/MIDI → Studio (Premier+).

**Render gate — every generation** (drafting/feedback/style ideas are free; a generation is not):
1. **Quote the go:** an explicit user yes that already exists and is about this render. Feedback, a new style prompt, silence or the tool's own go-ahead wording is not a go.
2. **State the price first:** Create = 2 takes = 10 credits; Max Mode reported 20 (app label; verify charge); some references cost more; Edit Lyrics returns 2 new songs; Suno publishes no per-action price for Edit Lyrics/Replace Section/Cover/Extend/Remaster — say price not published, read balance before and after, never promise −10/−20. State generations and expected total; default one.
3. **One go = the count named;** another generation needs a fresh go and stated price. A go for a render is not a go for a retry: a deviation stops delivery.
4. **Record `credits <before> → <after>`;** compare Create against expected −10 or −20 × generations; for edits/covers/extends report actual delta without prediction; count only takes your calls returned. Larger drop or foreign songs in Library → stop and report before spending again.

### Exact-text delivery gate

Validated package = single source of truth. Observations: own paid v6.1 runs 2026-12-25 via Suno MCP, one account; not a vendor contract; interface can change.

**Mapping (Custom only; Simple is never used for a validated package):** `TITLE`→`title`; `STYLE`→`style` (never `description`); `EXCLUDE`→`negative_style` (with `style`; advanced-controls grant); lyric body→`lyrics` (body only, never `TITLE:`/`STYLE:`/`EXCLUDE:` lines; headers, cues, spelling, umlauts/ß, punctuation, capitals, line breaks unchanged); model→`model`; `variety`→`controls.variety` (0–4); `weirdness`/`style_influence`→`controls.*` (MCP 0–1: divide 0–100 by 100; grant needed); `max_mode`→`max_mode`; runbook key→`idempotency_key`. On 403/no grant retry plain — title, style, lyrics, model — never drop style/lyrics. Unsent field = not delivered (`not sent / Unverified`); treat as sketch. Free = v6-mini. `check_jobs.py --strict` is a precondition, not delivery evidence.

**Before the call:** freeze canonical file; don't edit after hashing (change = revalidate/rehash/new version). Record SHA-256 + UTF-8 byte/character length (`Get-FileHash -Algorithm SHA256 <file>` / `sha256sum <file>`), keep field values, build arguments from the file programmatically — never retype/improvise. Handoff renderer verifies received payload/hash/length before calling; mismatch/missing → stop/report. Text-only song: no invented file/hash; in-conversation package is canonical — copy fields programmatically, report `hash: none (no package file)`; read-back is the check. **Hash proves** canonical bytes/transfer integrity only — not receipt/retyping/Suno storage or singing. No remote hash exists in our evidence; matching hash/STYLE says nothing about other fields.

**After the call — read back every readable field** (`audio-wait` metadata + read-only retrieval; exact path unrecorded; `audio-lyrics-alignment` untested). Compare canonical vs stored: `title`, `style`, `negative_style` (where sent), `lyrics` (character-for-character incl. spelling, umlauts/ß, punctuation, capitals, brackets, line breaks), `model`, controls where exposed. Per field: **Verified** (equal or recorded title edit), **Deviation** (differs), **Unverified** (not returned/not sent). Matching STYLE verifies nothing else; **exact-verified** only if every transmitted text field is Verified and model/controls too where exposed; any Unverified transmitted field → name it, report partially verified. No read-back access → hand comparison to account owner or mark Unverified; never fill from sent. Missing/empty stored style = styles-less call: failed render. **Deliberate title edits** (free `audio-edit`) are metadata only, create no takes and don't re-sing; record/read back; never excuses other deviations. **Read-back proves** stored metadata/text, not sung audio/pronunciation/timing/mix/every line; `audio-listen`/`audio-analysis` are estimates.

**If a readable field differs: stop, name field and concrete difference.** Not exact delivery — don't call it a clean master, send it for listening as one, or report delivered. Preserve canonical source; never edit it to match a defective clip or silently rewrite lyric to what was sung (wrong canonical text = new validated version). Keep defective clips out of accepted masters; don't download/publish/deliver as master. **Title only:** free `audio-edit` + read-back + log, no new generation. **Lyrics, STYLE, EXCLUDE, model or controls:** generation defects; `audio-edit` doesn't re-sing; display-only edits can't make a corrupted-text take a clean master — rerender clean from frozen canonical package. Wrong model = no metadata fix. **No new paid generation without fresh explicit consent:** report defect/remedy, cost (10 credits; Max reported 20) and generations requested; feedback or the go that produced the defect is not consent. New attempt = new package version/corrected payload with own idempotency key. **Unverified is not a deviation and not a pass:** don't rerender for it alone, don't call it verified; get read-back or report Unverified.

### Generate, judge, repair, v2, handoffs

- **Generate/judge:** write both fields, validate lyric, finish delivery map first. Judge across at least two generations (four takes) — two takes can differ more than a prompt change; one lucky take proves nothing. Pick by hardest to fix (chorus melody/overall sound; lyrics/arrangement edit later; weak hook usually can't). Stop when takes agree: most miss same way → prompt problem; one close → prompt fine.
- **Generate/judge:** write both fields, validate lyric, finish delivery map first. Judge across at least two generations (four takes) — two takes can differ more than a prompt change; one lucky take proves nothing. Pick by hardest to fix (chorus melody/overall sound; weak hook usually can't be edited later). Stop when takes agree.
- **Listen, one pass per take:** hook (singable after one listen? else stop) → vocal/right accent → pronunciation → arrangement/delivery (arc, energy, pocket, breath, planned change) → emotional effect. First listen low volume for hook; second on headphones for pronunciation/mix. **A/B:** one change per generation; compare same section; write verdict before reading other notes; keep at most one take per generation. **Take log:** one row/take, five words/reason — Take / Model+mode / One change / Hook / Vocal+accent / Pronunciation / Arrangement+delivery / Keep; words not scores.
- **Fix without rerolling:** Edit Lyrics (web) for word changes; in-place plain-language edits (v6) for one section; Replace Section (Pro+) on 10–30 s; Extend → `Get Whole Song`; Song Editor (Pro+); Remaster (mix/pronunciation); Cover (major transformation); Inspo/Inspire (own songs as reference).
- **Feedback → v2:** don't regenerate first. Name target (text/style/both); ambiguity → one question or split. State edit level. Rebuild the complete package (brief, TITLE/STYLE/EXCLUDE/full lyric, delivery map, assumptions, generation settings, evidence); mark unchanged fields `unchanged`; show diff; re-run `check_song.py`; deliver with `changed from v1: …` and full evidence, repeated even if only STYLE changed. v2 is a new render through the gate.
- **Troubleshooting:** pop drift → lead with genre + `pop` in Exclude + higher Style Influence; rap turns melodic → positive dry/raw cues, `sung chorus` in Exclude, never `no autotune` in Style; weak hook → rewrite chorus; one word wrong → check two takes, respell, then Edit Lyrics/Replace Section.
- **Handoff to another account:** hand over canonical package unchanged (file + SHA-256 + length, or exact text) + `jobs.json` (array; required `order`, `id`, `title`, `style`, `lyrics`, `model`, `settings` {`variety`, `weirdness`, `style_influence`, `max_mode`}; optional `negative_style`, `source`, `optional`; validate `check_jobs.py --strict`) + runbook: check balance; unique `idempotency_key`; `audio-create` → wait → per-field read-back → report → judge/download; save takes + `out/manifest.json`; never re-render released songs/publish; no spend without owner.
- **Plans, downloads, rights, Free realities:** see `limits.md` §4.

## 11. Pronunciation and performance copy

Judge two generations before changing text; standard spelling first; consistently wrong → respell **one word**, hyphenate only in performance copy, keep a clean reader copy; contractions (`geh'n`, `hab'`, `auf'm`) same every repeat; numbers as words. **German:** keep umlauts/ß (`schön`, `Straße`), English tags (`[Strophe]` gets sung), German lines German; `sch`/`tsch` expensive; lead Style with `sung in German, Deutschrap` + vocal; English-looking words (`Handy`, `cool`) may flip accent — respell/isolate; `english accent` in Exclude is a nudge. **Heteronyms:** `live`, `read`, `wind`, `lead`, `tear` — respell that word only (`lyve`, `red`).
