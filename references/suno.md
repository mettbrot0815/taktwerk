# Suno fields, v6 tags, and render packages

Load this before writing a style prompt, formatting a lyric for Suno, or handing
work to someone else's account.

## 1. The v6 landscape

As of late 2026 the v6 family replaced every older model for new generations:

| Model | Who has it | Use |
|---|---|---|
| `v6` | Pro / Premier | Default. Polished, follows direction, finished-sounding |
| `v6-wild` | Pro / Premier | Exploration, genre switches, texture, less predictable |
| `v6-mini` | All plans | Fast and free; sketches and lyric tests |

- One generation = **2 takes = 10 credits**, same as before v6.
- **Max Mode** costs more and is worth it for songs over two minutes, covers,
  style transfer, and keeping a voice consistent across a track.
- **Variety** rewrites/updates your style prompt. Set it to 0 when you need full
  control and when you compare two prompts.
- **In-place editing** changes one section or one lyric line in plain language
  without regenerating the song. Use it before rerolling.
- **Take variance is large**: two takes from one generation can differ more than
  a deliberate prompt change does. Judge a prompt across several takes, never
  one lucky one.
- Old songs stay playable; any new iteration renders on v6.

## 2. Modes, control systems, sliders

**Simple mode** takes a plain-language request and can reference Suno songs,
playlists, audio uploads, images and video; v6 then picks the workflow (cover,
remix, extend) itself. Use it for a vibe, a reference, or a mashup where the user
does not want to write words. **Custom mode** is the two-field form this skill
writes for: style text, lyrics, model, sliders. You cannot control lines or
pronunciation in Simple mode, so do not send a finished lyric there.

The four control systems:

1. **Style field** — genre, tempo, instruments, voice, production, mood.
2. **Lyrics field** — words plus `[bracketed]` section headers and cues.
3. **Model + sliders** — v6/v6-wild/v6-mini, Variety, Weirdness, Style Influence,
   Max Mode.
4. **Edits** — plain-language fixes to one section or line.

A great style with flat headers underperforms; great lyrics with a vague style
underperform. Address all four.

### Slider values that hold up

| Control | Default | Use | Confidence |
|---|---|---|---|
| Variety | Normal | 0 / Off keeps the style text as written; use it for A/B tests | Official; default reported |
| Weirdness | 50 ("normal") | 50 unless the user asks for risk; lower is safer, higher explores | Reported, 10 takes |
| Style Influence | 50 | 40–60 with a detailed style prompt; higher obeys the text more strictly | Reported, practice |
| Max Mode | Off | Songs over two minutes, covers, style transfer, voice consistency | Official |

Change one slider per comparison. Two changed at once and the take tells you
nothing.

## 3. Field limits

| Field | v6 working limit | Notes |
|---|---|---|
| Title | 80 chars | Safe across app and API |
| Style | 1,000 chars | 120–300 is the working range; 6–12 descriptors |
| Exclude | 1,000 chars on the v6 form | Some APIs cap `negative_style` at 200; stay under 200 if unsure |
| Lyrics | 5,000 chars | 1,200–2,500 sings best; over ~3,000 gets rushed |

Tags and line breaks count against the lyric limit. A heavily annotated song
spends 200–400 characters on headers alone.

## 4. Section tags

Recognised tags: `[Intro]`, `[Verse]`, `[Verse 1]`, `[Pre-Chorus]`,
`[Post-Chorus]`, `[Chorus]`, `[Hook]`, `[Bridge]`, `[Break]`, `[Breakdown]`,
`[Build]`, `[Drop]`, `[Interlude]`, `[Instrumental]`, `[Guitar Solo]`,
`[Final Chorus]`, `[Outro]`, `[End]`.

**Directed headers are the main lever in v6.** Add a short cue after a colon or
pipe; three to twelve words, one or two directions:

```
[Verse 1: dry close-mic vocal, muted guitar, no drums]
[Pre-Chorus: kick enters, vocal climbs]
[Chorus: full band, doubled vocal, big open drums]
[Bridge: piano only, half-whispered, slower]
[Final Chorus: key change up, gang vocals, everything in]
[End: clean ending]
```

Rules that keep cues working:

- Direct **changes**, not the obvious: "drums drop out", "half-time", "guitar
  only" — not "emotional", "epic", "catchy".
- Under ~12 words. Long headers get ignored or sung.
- Do not fight the style field; a header cannot turn a drill beat into folk.
- Repeat the cue you care about most in the style prompt too. Two signals land.
- Plan the arc before the headers, so the quietest and loudest sections exist.

## 5. Brackets, parentheses, and typography

- `[brackets]` are **silent instructions**: section, arrangement, voice, ending.
- `(parentheses)` are **sung**: backing vocals, echoes, ad-libs, call-and-response.
  `(softly)` becomes a backing singer singing "softly". Never put stage
  directions in parentheses. `check_song.py` warns when a parenthetical looks
  like a direction (`spoken`, `guitar solo`, `x2`), so catch it before a render.
- **Title case of the tag is irrelevant**; `[CHORUS]` = `[chorus]`.
- **Formatting as delivery:** CAPS reads as louder/more intense (use once or
  twice); `...` reads as a pause or a trailing note; `—` as a break; line breaks
  as breath points; stretched vowels nudge a held note (`looove`).
- **Repeat shorthand does not work.** `[Chorus x2]` may be ignored or sung as
  "times two". Paste the full chorus every time.
- **Keep chorus words identical** across repeats: that is what locks the melody.
  Change weight around it; change at most one line in the final chorus.
- **End the lyric with `[End]`** (optionally `[End: clean ending]`), otherwise
  the model chooses where the song stops — often a long fade or a bonus chorus.

## 6. Exclude

- Put unwanted elements in the **Exclude** field, never as negations inside
  Style. A "no reverb" style test across hundreds of generations was not honored
  and sometimes produced the opposite.
- Two to four concrete drifts, in the model's vocabulary: `pop, autotune,
  ballad, clean vocals`.
- For an instrumental: `instrumental` in Style, `vocals, singing` in Exclude.
- Do not list everything you dislike. A short list steers; a long one dilutes.

## 7. Iteration loop (don't burn credits blindly)

1. Write both fields, validate the lyric, then generate.
2. Judge across at least two generations (four takes) before changing the prompt.
3. When something is off, fix the smallest thing:
   - wrong section energy → header cue, not a new chorus
   - wrong instrument → Style, one descriptor
   - wrong pronunciation → respell the single word, not the song
   - wrong arrangement detail → in-place edit
4. Compare with **Variety at 0** and only one variable changed; otherwise the
   comparison tells you nothing.
5. Keep the winning take's id and the exact prompt that produced it.

**Pronunciation and umlauts:** write standard `öäüß`. If a word is sung wrong,
respell only that word (`schön` → `schoen`) and add `authentic German
pronunciation, umlauts and CH correct` to the style prompt. Never rewrite the
whole lyric for one bad vowel. Numbers, acronyms and forced syllables follow the
same rule; see the performance-copy section in `craft.md`.

## 8. Render packages for someone else's account

Downloads are owner-only: a Pro friend cannot download your clips, but can
render their own. So hand over **text plus a runbook**, never audio you expect
them to fetch.

### `jobs.json`

```json
[
  {
    "order": 1,
    "id": "song-slug",
    "title": "Song Title",
    "style": "German vocals, Oi! street punk at 168 BPM, ...",
    "negative_style": "pop, autotune, ballad",
    "lyrics": "[Verse 1]\n...",
    "source": "lyrics/song-slug.txt",
    "optional": false
  }
]
```

- `id` is stable and unique; reuse it in the idempotency key.
- `negative_style` may be rejected on free plans (403). The runbook says: retry
  once without it, do not change anything else.
- Keep optional work (alternate genres, addons, experiments) in **separate job
  files** so a tired agent cannot burn the budget on comparisons.

### Runbook rules

1. Check the credit balance first; one job = 2 takes = 10 credits.
2. `idempotency_key: "<project>-<id>-v1"`. Reuse it on timeout; a new key means a
   real new attempt.
3. Create → wait for all clip ids → optionally listen/judge → download only the
   chosen take.
4. Downloads can consume download credits: ask the owner before
   `confirm: true`.
5. Save `out/<order>_<id>_take<A|B>.wav` and write ids, chosen take and filename
   to `out/manifest.json`.
6. Never re-render released songs; never publish; do not switch model or enable
   Max Mode without the owner.
7. Report back: songs done, credits left, failures.

### Free-plan realities

- `v6-mini` only; no advanced sliders; `negative_style` may be rejected.
- MP3 downloads only unless the account is paid; WAV export is a Pro feature.
- Expect more artifacts on `v6-mini`: quantized drums, heavy compression, a
  stacked mechanical lead, little room spill. Judge realism with that in mind,
  and keep the best take rather than the loudest.

## 9. Quality checklist before spending credits

- Style: one lead genre, tempo, 3–5 instruments, voice, production, mood.
- Lyrics: hook line identifiable, two concrete details per verse, no stat
  recital, no filler, chorus identical on repeat.
- Tags: every section headed, cues direct a change, `[End]` present.
- Facts: every number traceable to the source; one number maximum.
- Length: 1,200–2,500 characters of lyrics; style under 300.
