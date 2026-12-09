# Sources and confidence

What this skill claims, where it comes from, and how much to trust it. When you
change a claim, change its row.

## Verified — official documentation

| Claim | Source | Notes |
|---|---|---|
| v6 family: `v6`, `v6-wild` (Pro/Premier), `v6-mini` (all plans) | Suno v6 FAQ, https://help.suno.com/en/articles/13924481 | Official |
| All models before v6 are retired for new generations | same | Official |
| One generation = 2 songs = 10 credits | same | Official |
| Variety adjusts/updates style prompts; 0 = full control | same | Official |
| Max Mode: longer songs, covers, style transfer, voice consistency | same | Official |
| In-place editing of a section or a lyric line | same | Official |
| Simple mode accepts references (songs, playlists, audio, images, video) and multi-step plain-language requests; v6 picks the workflow | same | Official |
| Users retain rights to their own lyrics | https://help.suno.com/en/articles/2415873 | Official |

## Reported — independent tests and guides

| Claim | Source | Confidence |
|---|---|---|
| Style ~1,000 / lyrics ~5,000 / exclude ~1,000 chars; title 80 safe | MusicPrompt v6 guide (limits read off the live form, Sep 2026), https://www.musicprompt.ai/guides/suno-v6-prompt-guide | Medium-high |
| Some APIs cap `negative_style` at 200 | AI Music API limits page, https://api.sunoapi.com/en/blog/suno-ai-prompt-character-limits | Medium (third-party API, not Suno) |
| Negatives in Style are unreliable; move to Exclude | 585-generation test reported by MusicPrompt / HookGenius | Medium |
| Section headers with a direction are the main v6 lever | Session Sheet, https://sessionsheet.com/blog/suno-v6-meta-tags | Medium-high |
| `[End]` prevents a fade or a bonus chorus | same | Medium |
| Parentheses are sung (backing/ad-lib), not instructions | Session Sheet; Suno Songsmith metatag reference | Medium-high (two independent sources agree) |
| Repeat shorthand (`[Chorus x2]`) is unreliable; paste the chorus | Session Sheet | Medium |
| Chorus words identical across repeats lock the melody | Session Sheet; Suno Songsmith | Medium |
| Artist names are filtered or rewritten; describe the sound | MusicPrompt; Songsmith | Medium-high |
| Take variance on v6 can exceed a prompt change | HookGenius, cited by MusicPrompt | Medium; single experiment |
| v4.5 rewarded comma tags, v5+ narrative prose — no controlled test | MusicPrompt explicitly labels this untested | Low; do not rely on it |
| Weirdness default 50 is "normal"; Style Influence default 50; Variety Off keeps the text as written | RaoMusic, 10 v6 takes, Oct 2026, https://raomusic.com/blog/suno-v6-prompts | Medium; single test |
| Style Influence ~40–60 with a detailed prompt | suno-song-craft, https://github.com/wpowen/suno-song-craft | Medium-low; practice, not tested |

## Data — public catalog analysis

Dataset: `wren11ws/suno_trends` catalog, Hugging Face, snapshot dated
2026-09-17, 21,087 songs (model mix of v3–v5.5; pre-v6). Metrics below are from
its `tags` / `derived_*` fields, whose extraction method is not documented.

| Observation | Number | Use |
|---|---|---|
| Descriptors per song | median 9, p75 15 | Working range 6–12; more only if each constrains something |
| Style string length | median ~185 chars | 120–300 is a sane target |
| High-traction vs low-traction style length | 185 vs 282 chars | Weak signal that shorter steers better; not causal |
| Style prompts using a negative prompt | 703 of 21,087 (3.3%) | Exclude is under-used, not unnecessary |
| Lyrics length | median 235 words, ~48 lines | Supports 1,200–2,500 characters |
| Structure tags | verse 81%, chorus 79%, pre-chorus 37%, bridge 30% | Verse+chorus is the default shape |
| Top descriptors | rap, emotional, pop, cinematic, female vocals, melodic, dark, piano, edm, tape saturation | Vocabulary basis for `genres.md` |

Caveat: this is engagement metadata, not a quality study. Do not present any of
it as proof.

## Craft — songwriting and language

- Show, don't tell; concrete detail — BMI, https://www.bmi.com/advice/showdont_tell_3_steps_to_writing_better_lyrics
- Comedy song architecture, punchline on the rhyme — Melodara, https://www.melodara.app/guides/how-to-write-comedy-songs
- Rock anthem structure, riff first, quiet-loud — Melodara rock edition, https://melodara.app/guides/how-to-write-a-rock-song
- Song structure as storytelling — Rexius Records, https://www.rexiusrecords.com/song-structures/
- Rhyme types, masculine/feminine, forced rhyme (German) — Zoundroom, https://zoundroom.com/de/blog/reimarten-im-songtext
- Stress on strong beats, open vowels on long notes, breath — Vocaler `prosody-checker` skill, MIT, https://github.com/Vocaler-AI/music-skills
- Rhyme by sound, multisyllabic and internal rhyme — Vocaler `rhyme-checker` skill, MIT, same repo
- German AI slop patterns — iplaw.lol, https://www.iplaw.lol/ki-floskeln/ ; Korrektureule, https://www.korrektureule.de/ki-texte-erkennen/
- Stock "specific" details as the newer AI tell — Suno Songsmith `anti-ai-cliches.md`, MIT, https://github.com/RealBombi/suno-songsmith
- Performance copy vs reader copy, numbers as words, spaced acronyms — suno-song-craft, https://github.com/wpowen/suno-song-craft ; skill-suno-premium, https://github.com/cassiomc1/skill-suno-premium (practice, not tested)

## Format — Agent Skills

- Directory layout, frontmatter constraints, progressive disclosure —
  https://agentskills.io/specification
- Skill authoring rationale (evaluation first, scripts as deterministic tools) —
  Anthropic, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
