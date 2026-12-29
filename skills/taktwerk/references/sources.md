# Sources and confidence

What this skill claims, where it comes from, and how much to trust it. When you
change a claim, change its row. The model and pricing rows were rechecked on
2026-12-22 and the v6.1/v6 availability statement on 2026-12-25; download
limits and rights rows were rechecked on 2026-12-11. Some
help pages were last edited earlier; their dates are recorded below. Suno ships
fast, so recheck anything that decides a purchase.

Time-sensitive rows — models, plans, downloads, rights — carry the date checked
and are rechecked when Suno changes a model, a plan or the terms. When two help
pages disagree, record both rather than choosing the convenient one.

## Contents

Verified — Suno's own documentation · Reported — independent tests, guides and pricing
pages · Context — German market · Context — German rap history · Data — public catalog
analysis · Tooling — optional · Craft — songwriting and language · Research — German
word stress and rap flow · Research — lyrics and popularity · Format — Agent Skills

## Verified — Suno's own documentation

| Claim | Source | Notes |
|---|---|---|
| The v6 FAQ lists `v6` and `v6-wild` for Pro and Premier, and `v6-mini` for all plans. The live pricing page (checked 2026-12-22) lists `v6`, `v6.1`, `v6-wild` and `v6.1-wild` for Pro, Premier and Platinum, and `v6-mini` as Free's model; the older FAQ names neither v6.1 nor Platinum | https://help.suno.com/en/articles/13924481 ; https://suno.com/pricing | Official; FAQ edited 9 Sep 2026; pricing page checked 2026-12-22 |
| Models before v6 are retired for new generations; old songs stay playable, remixable, coverable, remasterable | same | Official |
| v6.1 / v6.1-wild roll out to subscribers with cleaner/crisper vocals (more accurate word pronunciation across languages), more consistent fidelity over longer songs, less stem bleed, better following of longer/detailed and part-specific prompts, improved MIDI conditioning, and better adherence to bracket production cues including duet voice pickup; v6.1-wild adds more varied melodies per take | https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration | Official announcement checked 2026-12-14; Medium-high for the feature claims (vendor-reported, partly contested same-day by community reports of persisting end-of-song quality drift, r/SunoAI 2026-12-14) |
| v6.1 and v6.1-wild FAQ: v6.1 is built on v6 for cleaner sound/control, clearer vocals, consistent quality, less stem bleed, closer prompt/MIDI/bracket-cue adherence and better duets; v6.1 is the precision model and v6.1-wild the exploration model. Its "Can I still use v6?" answer is "Yes! v6 models are still available in the model picker." On 2026-12-22 a Premier account's picker and `allowed_models` included `v6`, `v6-mini`, `v6-wild`, `v6.1` and `v6.1-wild`; one live picker on 2026-12-18 showed no v6, account tier unrecorded - verify your own picker | https://help.suno.com/en/articles/15140993 | Official Suno FAQ, rechecked 2026-12-25 for the v6 availability answer; picker observations disagree (2026-12-18 picker lacked v6; 2026-12-22 Premier picker included it) |
| Suno publishes no account default model. The v6.1 and v6 FAQs document the paid/free lineup and availability in the picker; the research pack records that selection persists. Taktwerk's v6.1 default is a product policy | https://help.suno.com/en/articles/15140993 ; https://help.suno.com/en/articles/13924481 ; archive/suno-v6-1-research/docs/01-models-and-access.md | Official pages reviewed 2026-12-29 state no default; policy label is Taktwerk's |
| One generation = 2 takes = 10 credits; v6 costs the same as previous models. Official pages say Max Mode costs "more credits" and many image/video references cost more; they publish no multiplier. The app info label reads "Costs 2x credits per song" (Premier UI check 2026-12-22; Create button showed no price before submit), reported as 20 credits per generation | same | Official for 10 credits and "more credits"; 2x/20 reported from app label/third-party, actual charge unverified |
| Official v6 FAQ: reduce Variety to 0 to retain full control of style tags. Five stops (0 Off, 1 Normal, 2 High, 3 Extra, 4 Max) and 0 keeping the style text unchanged are observed/third-party, not stated word-for-word by the FAQ | https://help.suno.com/en/articles/13924481 ; https://musicprompt.ai/guides/suno-variety-slider ; https://www.npmjs.com/package/@usedhonda/suno-cli | Official for reduce-to-0; observed/third-party for stops and word-for-word behaviour |
| Max Mode: songs over two minutes, close covers, style transfer, voice consistency | same | Official |
| Plain-language in-place editing of a section or one lyric line | same | Official |
| Simple mode accepts songs, playlists, audio, images and video as references and can pick the workflow | same | Official |
| Current help-centre plans article names three paid plans (Pro, Premier, Platinum) and says all three include commercial-use rights; Studio is included with Premier and Platinum | https://help.suno.com/en/articles/14617153 ; https://suno.com/pricing | Official; help article edited 17 Nov 2026, rechecked 2026-12-29; pricing page checked 2026-12-22 |
| An older help article still says there are only two paid plans (Pro and Premier); it predates Platinum and conflicts with the current plans article/live pricing page | https://help.suno.com/en/articles/2417089 | Official but stale; edited 19 Dec 2025, rechecked 2026-12-29 |
| Top paid tier: 15,000 song credits/month, 20,000 visual credits and 120 downloads/month. Help names it Platinum; the public billing plan-description JSON keys the same 15,000/20,000/120 package as `artist` | https://help.suno.com/en/articles/14617153 ; https://studio-api-prod.suno.com/api/billing/usage-plan-descriptions | Official help edited 17 Nov 2026 and plan JSON checked 2026-12-29; pricing cards not machine-read; key-vs-label mismatch unverified. The old citation 14878337 returned 404 on 2026-12-29 |
| Free plan: 50 credits/day and personal, non-commercial use; Suno's ownership FAQ says Suno retains ownership of songs made on Free | https://help.suno.com/en/articles/9601601 ; https://help.suno.com/en/articles/2416769 | Official; ownership page edited 7 Jan 2026 |
| Pro 2,500 song credits/month; Premier 10,000; top tier 15,000 | https://help.suno.com/en/articles/14617153 ; https://studio-api-prod.suno.com/api/billing/usage-plan-descriptions | Official; help edited 17 Nov 2026 and plan JSON checked 2026-12-29; pricing cards not machine-read |
| Downloads: Free has 0 monthly download credits; help pages conflict on trials — two say up to 7 one-time lifetime trial downloads for personal/non-commercial use, while https://help.suno.com/en/articles/13876865 limits that to free users who joined before 2026-09-03 and says newer users may occasionally receive trial downloads; Pro 20/month; Premier 60/month; Platinum 120/month. The help FAQ explicitly says Pro/Premier allowances reset on billing date and unused downloads do not roll over; one song counts once across formats/stems; Studio workflows are exempt. The current pricing page lists Platinum's monthly allowance | https://suno.com/pricing ; https://help.suno.com/en/articles/13926401 ; https://help.suno.com/en/articles/13926209 ; https://help.suno.com/en/articles/13876865 | Official pages conflict on Free trials (rechecked 2026-12-23); pricing page and download FAQs rechecked 2026-12-11; Platinum reset wording not separately confirmed |
| Rights pages describe different aspects, not a single download trigger: pricing lists commercial-use rights for Pro, Premier and Platinum; paid-rights help pages say songs made while subscribed on a paid plan receive commercial-use rights; the ownership FAQ specifically names Pro/Premier for song ownership. Free output is non-commercial; Free trial downloads do not add commercial rights. Do not conflate ownership, commercial-use permission, download quota and copyrightability; check current Terms and the song/account record | https://suno.com/pricing ; https://help.suno.com/en/articles/9601665 ; https://help.suno.com/en/articles/9601985 ; https://help.suno.com/en/articles/2416769 ; https://help.suno.com/en/articles/13926401 | Official pages; older help pages do not name Platinum consistently, so tier-specific ownership wording remains uncertain |
| A remix of another creator's song is not eligible for commercial use; your own paid-plan song can be | https://help.suno.com/en/articles/5663873 ; https://help.suno.com/en/articles/9604993 | Official |
| Weirdness is Safe ↔ Chaos with 50% normal; Style Influence is Loose ↔ Strong; Audio Influence appears with an upload | https://help.suno.com/en/articles/6141377 | Official |
| Exclude sits under Advanced Options as free text for unwanted elements (instruments, styles, vocal styles); no official term list or controlled vocabulary is published. Release note 2024-09-19: "Try excluding specific instruments, specific styles, or even specific vocal-styles"; official tip: `[female vocals]` in Lyrics + `male vocals` in Exclude Styles. Concrete community term lists are practice, not official | https://help.suno.com/en/articles/3161921 ; https://suno.com/release-notes/exclude-styles | Official (checked 2026-12-24); community lists are practice, not official |
| Suno's official Music Glossary lists general music terms (genres, instruments, vocal techniques, production effects), not Exclude terms | https://help.suno.com/en/articles/9010177 | Official (checked 2026-12-24); general vocabulary, not Exclude-specific |
| Community practice/report for Exclude: plain comma-separated terms without "no"; working default around 2-5 specific items (other guides say under 10; no official item count); never exclude what Style asks for; one change per take; it is a steer that can be ignored; field logs say it rarely fixed drift alone; v6 treats negatives in Style as ingredients | https://heho.ai/blog/suno-exclude-field ; https://usesuno.com/guide/negative-prompts ; https://bumbee.asia/blog/en-suno-exclude-styles-how-to-use-negative-prompts ; https://roo.beehiiv.com/p/suno-exclude-styles-guide ; https://songsmith.studio/blog/suno-negative-prompts-guide ; https://music2prompt.app/blog/suno-exclude-styles | Practice/community reports, low-medium confidence; not official spec, not our controlled test; checked 2026-12-24 |
| v6.1 and v6.1-wild give closer adherence to detailed prompts, MIDI and `[bracket]` production cues, including better duets; blog: bracketed instructions are production cues and v6.1 adheres to them better when placed at a specific moment | https://help.suno.com/en/articles/15140993 ; https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration | Official Suno pages, checked 2026-12-24 |
| Community style-tag order practice: early descriptors carry more weight; genre and mood first, then instruments/vocals/tempo/production; one feeling + one energy word, concrete delivery/production directions beat vague mood adjectives | https://music2prompt.app/blog/suno-v5-5-style-prompt-formula ; https://songsmith.studio/blog/suno-tag-priority-ordering ; https://songluna.com/learn/suno-prompts ; https://sunomarket.com/guides/directorial-dynamics | Practice/community guides, low-medium confidence; not official Suno spec; checked 2026-12-24 |
| Mood representation: valence-arousal circumplex is the common dimensional model, discrete music-emotion scales (GEMS) supply plain emotion terms, and mood-interface studies find two-dimensional/plain-label selection workable while numeric mood meters/sliders add cognitive load without adding meaning | https://psu.pb.unizin.org/psych425/chapter/circumplex-models/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10644370 ; https://musemap.org/resources/gems ; https://ieeexplore.ieee.org/document/6890678 | Research/design evidence (affect models + interface evaluations), not a Suno claim; plain-label wording is practice/judgement; checked 2026-12-24 |
| Remaster variation strength: Subtle, Normal (default), High; not for new lyrics or a new style | https://help.suno.com/en/articles/8105281 | Official |
| Song Editor: replace section, edit lyrics, extend, crop, fade, move sections | https://help.suno.com/en/articles/6141505 | Official |
| Replace Section is Pro and up; the highlighted region must be 10–30 seconds; two versions are generated. Premier UI check 2026-12-22 showed the selected range as 01:22.5–01:52.5 (30 s); no "10–30 s" text was visible | https://help.suno.com/en/articles/3271873 ; release note 10 Oct 2024, https://suno.com/release-notes | Official; range UI observed 2026-12-22 |
| Extend then Get Whole Song stitches the new part | https://help.suno.com/en/articles/2409601 | Official |
| Inspire takes a playlist of your own songs; 3–5 works best | https://help.suno.com/en/articles/6882753 | Official |
| Personas are public by default | https://help.suno.com/en/articles/3484161 | Official |
| Voices: 15 s–4 min source, pick the best two minutes, spoken verification, 18+, location-gated, Voice model in the selector | https://help.suno.com/en/articles/11362369 ; https://help.suno.com/en/articles/11362433 | Official |
| Audio uploads: pricing page and public plan-description JSON say Free up to 8 min and paid plans up to 30 min; the older help article https://help.suno.com/en/articles/6141569 says Basic 60 s and Pro/Premier 8 min. Official pages conflict; verify your upload dialog | https://suno.com/pricing ; https://studio-api-prod.suno.com/api/billing/usage-plan-descriptions ; https://help.suno.com/en/articles/6141569 | Official pages conflict; pricing/plan checked 2026-12-11 and plan JSON 2026-12-23; help article older |
| Users retain ownership and rights to their original lyrics input into Suno, regardless of plan | https://help.suno.com/en/articles/2415873 | Official; edited 19 Dec 2025 |
| Edit Lyrics (web, Dec 2026) reopens Create in Advanced with the original settings, generates two new songs, is designed to keep melody/vocals/arrangement but other parts may differ, and saves a new version. Official help publishes no per-action price. Premier UI check 2026-12-22: the button label was only "Edit lyrics" (no "2 new versions / 10 credits" text visible) | https://help.suno.com/en/articles/15021953 ; https://suno.com/release-notes | Official; button label observed 2026-12-22; price not published |
| Suno MCP (official; launched as beta 2026-10-28) connects Suno to Claude, ChatGPT, Claude Code and other MCP clients; creates songs conversationally, covers/extends/remixes, edits sections, splits stems, converts MIDI and makes visuals; all plans including Free; no API key; uses account credits. Current help/marketing pages (Nov 2026) present it as available without the beta label | https://suno.com/release-notes/suno-mcp-beta ; https://help.suno.com/en/articles/14486145 ; https://help.suno.com/en/articles/14551361 | Official; release note dated 2026-10-28, rechecked 2026-12-29 |
| Suno MCP endpoint is `https://api.suno.com/mcp`; connect by signing in and authorising, no API key; all plans including Free, some features need a paid plan; songs save to the Library | https://help.suno.com/en/articles/14551361 ; https://help.suno.com/en/articles/14551425 | Official |
| Suno MCP `audio-create` has two modes that must not be mixed (400): Simple = `description` alone (Suno writes lyrics+style); Custom = `lyrics` + `style` + `title`. `negative_style` only alongside caller-supplied style and needs the advanced-controls grant (403 without); `controls` sliders are 0–1 fractions except `variety` (whole 0–4, not a paid feature when signed in); on 403 paths the documented retry is to drop the gated field, never the style/lyrics | Connector schema observed account-side on 2026-12-15 (`audio-create`); not public and not archived in the repo | Observed connector schema, medium confidence; re-check before spending and treat grant/unit changes as drift |
| The Voices button replaced Personas in the Create menu; Style Personas remain inside the Voices menu | https://help.suno.com/en/articles/11362433 | Official |
| Studio Clip Settings can shift a clip's pitch in semitones.cents (1 semitone = 100 cents; examples: 2 = +2 semitones, 2.38 = +2 semitones 38 cents, 0.15 = +15 cents; the negative-value example is still a placeholder in the help page) and Time-stretching changes timing without changing pitch. Premier UI check 2026-12-22: entering -0.32 in the Semitones field displays -0.32 (aria "0 semitones, -32 cents"); entering -32 in the Cents field is displayed as +0.32 - use the Semitones field and verify the sign | https://help.suno.com/en/articles/14557185 ; https://help.suno.com/en/articles/14556673 | Official help pages plus Premier UI check 2026-12-22; Studio included with Premier and Platinum (pricing row above) |

## Reported — independent tests, guides and pricing pages

| Claim | Source | Confidence |
|---|---|---|
| Style 1,000 / lyrics 5,000 / exclude 1,000 chars; title 80 is the common API/MCP cap (live form may allow 100; one MCP observation recorded 256). Premier Custom (labeled Advanced) UI check 2026-12-22: Lyrics 0/5000, Styles 0/1000, Exclude maxlength 1000 (no visible counter) | MusicPrompt v6 guide (limits read off the live form, Sep 2026), https://www.musicprompt.ai/guides/suno-v6-prompt-guide ; SunoAPI docs, V6 family: style 1,000, lyrics 5,000, negativeTags 1,000, title 80, https://docs.sunoapi.org/suno-api/generate-music ; Skyloop fields guide, checked 2026-10-21, https://skylooprecords.com/en/suno/fields-limits ; Premier UI check 2026-12-22 | Medium-high for style/lyrics/exclude; Suno publishes no table, three independent 2026 sources and one live UI check agree. Title 80 is a portability cap, contested by 100/256 observations; check_song enforces 80 |
| Weirdness and Style Influence use a 0–100 range; Variety is a five-stop control (0 Off, 1 Normal, 2 High, 3 Extra, 4 Max) | MusicPrompt, https://musicprompt.ai/guides/suno-variety-slider ; suno-cli, https://www.npmjs.com/package/@usedhonda/suno-cli ; v6 FAQ names only 0, https://help.suno.com/en/articles/13924481 | Medium-high; two independent sources, matches the form |
| Some API wrappers cap `negative_style` at 200 and reject it on free accounts | AI Music API limits, https://api.sunoapi.com/en/blog/suno-ai-prompt-character-limits | Medium (third-party, not Suno) |
| Free-plan render: a job sending `negative_style`, sliders and forced vocal gender was rejected with `feature_not_on_plan`; the plain title/style/lyrics/model retry worked; two `v6-mini` takes cost 10 credits | Our test, 2026-12-10 | Observed; one Free account |
| Suno MCP read-back and title edit (own v6.1 standard runs, 2026-12-25, one account): `audio-wait` metadata echo matched `style`, `negative_style` and `lyrics` in the first round and `title`, `style`, `negative_style`, `controls` and `lyrics` in the v6.1 control round; read-only stored-clip checks exposed `title`, `style`, `negative_style`, `lyrics`, `model` and `controls`; the clean rerender's read-back matched title, STYLE, EXCLUDE and lyrics with zero deviations, plus model and controls; free `audio-edit` changed titles and was read back (metadata only, no re-sing); `audio-lyrics-alignment` was listed but not used, so its output is unverified; `audio-listen` reported no defects on takes whose stored lyric text was corrupted | Our runs, 2026-12-25; repository field records (not shipped) | Observed; one account, low confidence, vendor interface can change; read-back covers stored metadata and text, not sung audio |
| Independent v6.1-vs-v6 review: v6.1 followed bracket cues better on drums/duet timing but still doubled single-singer lines, missed some cues, and added an unprompted crowd sound near the end of a duet with no crowd in the prompt; the reviewer recommends re-running the same lyrics and style on v6 if the chorus falls flat | YouTube review "Suno Said They Listened... v6.1 Says Otherwise." (2026-12-16), https://www.youtube.com/watch?v=Wzi4GyoufPw | Reported, single independent tester; corroborates the v6.1 doubling/crowd drift seen in our runs |
| Clean-lead community workflow: positive solo target in Style ("one clear lead singer, intimate and centered", chorus lift from instruments), solo-vocal cues on pre-chorus/chorus/bridge/final chorus, Exclude `choir, crowd vocals, backing vocals, group vocals, gang vocals, call-and-response, stacked vocals, vocal harmonies`; risk words include anthemic/stadium/festival/arena/crowd/choir/harmonies/call-and-response; stop after 2-4 failed batches and simplify; use Replace Section/Song Editor for one bad section; stems may not isolate blended backing voices | Jack Righteous, "Stop Suno Adding Choirs, Crowd Vocals & Backing Voices" (updated 2026-09-25), https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/stop-suno-adding-crowd-vocals-choirs-backing-voices | Practice, not Suno-official; V6-era guide, not v6.1-tested; source for the risk-word and solo-cue heuristics in the clean-lead protocol; its Exclude list is listed for the record, not shipped as a default |
| Suno Studio "Remove Effects" right-click action returns two dry lanes by stripping reverb and compression baked into a generated clip | AI Musicpreneur, "How to mix a track in Suno Studio with all 7 audio effects" (2026-08-19), https://www.aimusicpreneur.com/ai-tools-news/how-to-mix-in-suno-studio | Reported practice; Studio is plan-gated; strips reverb/FX, not extra blended voices |
| v6.1 vocal stacking ("Falsch, aber richtig", "Endlosschleife"): `ad-libs` in Style/headers plus parenthetical ad-libs gave 0/10 clean takes (R1); removing them and widening Exclude gave 4/10 fully clean on v6.1 by `audio-listen` (R2), while the same packages on v6 gave 10/10 clean in the earlier run (R3); `doubled`/`harmony stack`/wide reverb on sung hooks gave 0/10 clean on v6.1 (R4). Treat 4/10 vs 10/10 as a lead, not a result: R1/R2 sliders were not logged, several prompt pieces changed together, the earlier v6 takes were not human-checked for crowd, and a later human listening pass (2026-12-18) heard crowd in 12/12 takes that `audio-listen` passed as crowd-free. `doubled`/`double-tracked`/`harmony stack`/`layered harmonies`/`wide`/`cathedral`/`hall` reverb or `ad-libs` in Style or hook cues can render a choir/crowd/hall stack | Single external tester runs, 2026-12-17 and 2026-12-18; full styles, cues and recorded sliders in the repo research note (not shipped with the skill) | Reported, single-tester observation; low-medium confidence; a design caution, not a universal law |
| Max Mode costs 2× credits: 20 credits for a generation of 2 takes instead of 10; Max Mode entitlement is on Pro, Premier and Platinum; help centre gives no multiplier. Premier UI check 2026-12-22 confirmed the info label "Costs 2x credits per song"; no render was made and the Create button showed no per-submit price | Third-party report citing Suno's app string table ("Costs 2x credits per song") and billing plan payload, https://sunowatermark.com/blog/suno-max-mode/, checked 2026-12-22; Premier UI check 2026-12-22 | Reported; third-party analysis plus one account-holder UI check; no measured charge; check the charge the app shows |
| Tuning keywords in STYLE: a third-party 20-generation spectral test reported no measurable pitch change from typing "432Hz" in Suno prompts; frequency words act as style signals, not a tuning control | Alex Hustler, "432Hz vs 440Hz: I Ran the Same Suno Prompt at Both..." (Medium; search excerpt, full page could not be fetched), https://alex-hustler.medium.com/432hz-vs-440hz-i-ran-the-same-suno-prompt-at-both-and-compared-the-output-99b180737150, checked 2026-12-22 | Reported, single tester, low-medium confidence; Suno publishes no A4-reference control; verify with a tuner |
| A4=432 Hz is about 31.77 cents below A4=440 Hz: 1200*log2(432/440) = -31.7667 cents; ratio 432/440 = 0.981818 (resample speed -1.818%, duration +1.85%); A432 is a tuning reference, not a health claim | PitchDetector explainer, https://pitchdetector.com/432-hz-vs-440-hz, checked 2026-12-22 | Arithmetic/tuning explainer; high for the formula, health framing not endorsed |
| Negatives in Style are unreliable; move them to Exclude | 585-generation test reported by MusicPrompt / HookGenius | Medium |
| Section headers with a direction are the main v6 lever | Session Sheet, https://sessionsheet.com/blog/suno-v6-meta-tags | Medium-high |
| Musical emotion separates into valence (dark↔bright) and arousal (intensity) as independent dimensions; arousal is strongly predicted by musical structure while valence is only weakly explained acoustically | Pring et al., Scientific Reports 2024 (750 excerpts, 1,513 raters), via PMC11557968 | Fact, high (instrumental excerpts, US raters; transfer to lyrics/prompting is judgement) |
| Text-to-music systems convey high-arousal emotions most accurately and bias toward neutral/pleasant renditions | Go et al., AImoclips, arXiv:2509.00813 (2025), 12 emotion intents, 6 systems, 111 raters | Reported, medium (not Suno-specific) |
| Fully-labelled 5-point scales suit non-expert respondents; concrete production directions (named drums, delivery verbs) beat abstract mood adjectives in Suno prompts, and swapping drums is the fastest hardness lever | TASO Likert guidance (Artino & Gehlbach); SunoMarket directorial-dynamics and rap guides 2026; ReplayedStudio v6 guide; RaoMusic 10-take test Oct 2026 | Practice, low-medium to medium-high per item (survey methodology transfers as judgement; guides are commercial/single-song tests) |
| `[End]` prevents a fade or a bonus chorus | same | Medium |
| Parentheses are sung (backing/ad-lib), not instructions | Session Sheet; Suno Songsmith metatag reference | Medium-high (two independent sources agree) |
| Repeat shorthand (`[Chorus x2]`) is unreliable; paste the chorus | Session Sheet | Medium |
| Chorus words identical across repeats lock the melody | Session Sheet; Suno Songsmith | Medium |
| Artist names as style touchstones | Community practice (Songsmith, field guide) vs Suno Help "Does Suno moderate songs?", https://help.suno.com/en/articles/3198209 | Low for name use: official moderation page (checked 2026-12-23) says songs may not generate with names of well known artists or people; translate names into era/instrument/vocal/production traits instead |
| Take variance on v6 can exceed a prompt change | HookGenius, cited by MusicPrompt | Medium; single experiment |
| Weirdness default 50 is "normal"; Style Influence default 50; Variety Off keeps the text as written | RaoMusic, 10 v6 takes, Oct 2026, https://raomusic.com/blog/suno-v6-prompts | Medium; single test |
| Style Influence ~40–60 with a detailed prompt | suno-song-craft, https://github.com/wpowen/suno-song-craft | Medium-low; practice, not tested |
| Genre reliability ordering (pop/rock/hip-hop strongest; avant-garde and non-Western weakest) | Synthesis of community reports; no controlled test | Low; a starting expectation |
| Language comes from the lyrics; `German vocals` in Style can steady the accent; abbreviations are often read as words; write numbers out; hyphenate long words as a last resort; keep one spelling; editing displayed lyrics does not change audio | Skyloop Records, Aussprache & Sprache, 21 Oct 2026, https://skylooprecords.com/suno/aussprache | Medium; German practice guide |
| `sung in German` + regional tradition at the front of Style; tags in English; `english accent` in Exclude | music2prompt, 24 Nov 2026, https://music2prompt.app/de/blog/suno-prompts-auf-deutsch | Low for the Exclude claim: undocumented, worth trying |
| Hard/street German rap style practice: one street/gangster identity, a male rap vocal explicitly `in German`, concrete raw drums/bass/piano-or-bell behavior and positive hard/dry delivery cues; broad `Deutschrap` + `Gangster-Rap` tags with polish/singer cues (`punchy`, `crisp`, `one solo male lead`) were reported to snap to polished pop-rap or generic trap. No controlled test isolates any tag | r/SunoAI "V6 prompt help" 2026-09-14, https://www.reddit.com/r/SunoAI/comments/1wghdpr/v6_prompt_help/ ; LyroMusic Deutschrap guide updated 2026-09-26, https://lyromusic.com/de/prompts/deutschrap-prompt ; HookGenius German prompts (pre-v6, updated May 2026), https://hookgenius.app/learn/suno-german-prompts ; removed r/SunoAI Deutschrap workflow 2026-06-20 (search snippets only), https://www.reddit.com/r/SunoAI/comments/1ub4zss/my_deutschrap_prompt_workflow_finally_clicked | Practice/community reports, low-medium confidence; vendor examples unverified, one removed promotional post and pre-v6 posts marked as leads, not results |
| Rap delivery drift: aggressive male rap prompts still turn melodic/autotuned, especially hooks or verse 2; adding `no autotune` in Style reported to worsen it. Positive dry/raw/spoken/percussive wording, short consonant endings and section repair/extend are community suggestions | r/SunoAI 2026-11-13, https://www.reddit.com/r/SunoAI/comments/1xvfy1s/how_do_you_stop_suno_from_turning_aggressive_rap/ ; r/SunoAI 2025-08-11, https://www.reddit.com/r/SunoAI/comments/1orki24/why_does_suno_keep_turning_rap_into_melodic ; r/SunoAI 2026-04-28, https://www.reddit.com/r/SunoAI/comments/1sy2e6x/how_can_i_reliably_get_suno_to_speakrap_lyrics/ | Single-user anecdotes, low confidence; song-dependent, not a controlled recipe |
| First-week v6.1 community reports are mixed: cleaner vocals/stems and better prompt following praised by some; one user reported better timing on some rap prompts; others report continued late-song artifacts or more generic output. No controlled German-rap test published | r/SunoAI official-team thread 2026-12-14, https://www.reddit.com/r/SunoAI/comments/1ykqppu/meet_v61_better_sound_more_control/ ; r/SunoAI "Audio drift is no more, mostly" 2026-12-18, https://www.reddit.com/r/SunoAI/comments/1ynxfly/audio_drift_is_no_more_mostly/ ; r/SunoAI first impressions 2026-12-14, https://www.reddit.com/r/SunoAI/comments/1ykvv34/v61_standard_wild_first_impressions/ ; r/Suno 2026-12-14, https://www.reddit.com/r/Suno/comments/1ykxaqf/what_are_the_improvements_in_suno_v61/ | Early anecdote/community reports, low confidence; not our test, no effect measured |
| Mixed German/English flips the accent; `[DE]`/`[EN]` tags helped some users; English-looking words trigger switches; naming the vocal helps | r/SunoAI, 20 Nov 2026, https://www.reddit.com/r/SunoAI/comments/1y1bewp/ | Low; anecdotes |
| Translated section tags (`[Strophe]`, `[Refrain]`) are sung as words; English tags help hold the accent | Suno glossary, https://brahmstorm.com/blog/glossary ; r/SunoAI, https://www.reddit.com/r/SunoAI/comments/1pap675 | Low–medium; two reports |

## Context — German market

| Claim | Source | Confidence |
|---|---|---|
| First AI-generated song in the German singles chart: Butterbro, `Verknallt in einen Talahon`, made with Udio, a 1960s/70s Schlager pastiche sung by the fictional La Chaya, #48 for two weeks in August 2024; criticised for racist stereotypes. Not used in the skill body; it corrects a claim once made in `HANDOVER.md` | ksta, https://ksta.de/kultur-medien/verknallt-in-einen-talahon-ki-song-schafft-es-in-die-charts-844641 ; Wikipedia, https://de.wikipedia.org/wiki/Butterbro ; detektor.fm, https://detektor.fm/musik/popfilter-wie-butterbro-es-mit-ki-und-rassistischen-klischees-in-die-charts-schafft | Reported, three sources agree |

## Context — German rap history

| Claim | Source | Confidence |
|---|---|---|
| German rap has been a subculture since the early 1980s; local scenes in Hamburg, Munich, Stuttgart, Heidelberg, Berlin, Düsseldorf, Cologne and the Ruhr; 1990s establishment, 2000s battle/gangsta, 2010s internet/charts, 2020s drill/melodic/pop crossover | Wikipedia, "Deutscher Hip-Hop", https://de.wikipedia.org/wiki/Deutscher_Hip-Hop ; Deutschlandfunk, "Geschichte des Deutsch-Rap", https://www.deutschlandfunk.de/geschichte-des-deutsch-rap-wie-die-kuechenschabe-nach-dem-100.html ; Goethe-Institut, "Rap spricht", https://goethe.de/ins/in/de/kul/lak/glc/-/23474982.html | Secondary overviews; dates for named records checked against their entries |
| 1980 G.L.S. United "Rapper's Deutsch"; 1983 Die Toten Hosen "Hip Hop Bommi Bop"; 1989 Fresh Familee "Ahmet Gündüz"; 1992 Advanced Chemistry "Fremd im eigenen Land" and Die Fantastischen Vier "Die da!?!"; 2001 Aggro Berlin; 2003 Bushido *Vom Bordstein bis zur Skyline* | German Wikipedia, "Deutscher Hip-Hop", and the named artist/track entries | Dates checked 2026-12-10; secondary |
| Women and the DACH scene named in the shelf (Cora E., Sabrina Setlur, Tic Tac Toe, Big Zis, Steff La Cheffe, Mieze Medusa, Badmómzjay, Shirin David, Haiyti, Paula Hartmann) are listening references, not a ranking | Named artist entries and scene overviews | Names only; no technique claimed |
| Kollegah — "Armageddon" (2013 freetrack, prod. Phil Fanatic, Hookbeats & Sadikbeatz) is a user-nominated listening benchmark, not a universal definition of skill; use it to examine rhyme architecture, breath control and long-form construction, not to claim a technique without listening | User nomination, 2026-12-10; release context: hiphop.de, https://hiphop.de/magazin/hintergrund/in-12-songs-kollegahs-weg-an-deutschrap-spitze-297141 ; video, https://youtu.be/JAE0KtU0tuc | Judgement; verify by ear |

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

## Tooling — optional

| Claim | Source | Confidence |
|---|---|---|
| `gruut` 2.4.0 was removed from the shipped optional tools in 5.26.0: `rhasspy/gruut` is archived (last push 2024-11-15; PyPI 2.4.0 from 2024-07-03 was still latest; 29 open issues) and had no maintenance path | https://github.com/rhasspy/gruut ; https://pypi.org/project/gruut/ | Archived status/PyPI rechecked 2026-12-28; removed from defaults, `--all`, locks and docs |
| `phonemizer` 3.6.0 is the default G2P and uses eSpeak NG; 3.6.0 is the latest PyPI release (2026-11-02), and eSpeak NG 1.52.0 (2024-12-12) is the newest release while its repo remains active; both are GPL-3.0+, so keep them optional and separate from the MIT core | phonemizer install docs, https://bootphon.github.io/phonemizer/install.html ; https://github.com/espeak-ng/espeak-ng/releases ; PyPI/GitHub metadata checked 2026-12-28 | Official docs; versions, licences and activity rechecked 2026-12-28; phonemizer + eSpeak runtime proof recorded in 5.26.0 evidence |
| eSpeak NG winget id `eSpeak-NG.eSpeak-NG`; ffmpeg id `Gyan.FFmpeg` | winget package metadata, used in the wizard | Package IDs checked 2026-12-10 |
| Portable eSpeak: `msiexec /a` extracts the official MSI without admin; phonemizer needs both `set_library` and `set_data_path`; the extracted `espeak-ng.exe` is not used; the MSI hash is verified | eSpeak NG release 1.52.0; local test with phonemizer 3.6.0 | Tested on Windows, 2026-12-10 |
| faster-whisper 1.2.1 is still the latest PyPI release (2025-10-31) and passes `metadata_errors` to `av.open`; PyAV 19 removed it; the fix is merged upstream (PR #1495, 2026-09-30) but unreleased; pin `av==18.1.1` | SYSTRAN/faster-whisper issue #1589/#1738 and PR #1495, https://github.com/SYSTRAN/faster-whisper/issues/1738 ; PyPI checked 2026-12-28 | Tested: av 18.1.1 transcribes, av 19.0.2 fails; recheck on every faster-whisper release |
| librosa beat tracking is an estimate, not a tempo measurement | librosa docs; local 90 BPM click-track test | Tooling note; not a songwriting claim |
| faster-whisper output is model text, not a native ear | faster-whisper README, https://github.com/SYSTRAN/faster-whisper | Tooling note |
| Demucs 4.1.0 uses the CUDA lock (`torch 2.16.0+cu132`, numpy 2.5.5) by default when an NVIDIA GPU is detected, else the CPU-only lock (`torch 2.16.0`); `take_check.py --device auto` selects CUDA when the separate venv's torch reports it usable, `--device cpu|cuda` forces one; `--gpu`/`--cpu-only` choose the install lock | PyTorch cu132 wheel index; local Windows 11/Python 3.13/RTX 3060 TESTENV GPU proof 2026-12-29 (v5.28.2 head, fixed `take_check.py`, CUDA lock installed through wizard); raw logs `.github/eval/evidence/gpu-proof-2026-12-29/` | Verified 2026-12-29 (own-run): `torch 2.16.0+cu132`, `torch.cuda.is_available() True`, RTX 3060; auto selected `cuda`; CUDA Demucs produced vocals (`vocal_active_share 1.0`; 5.72 s direct, 12.5 s full separate+transcribe). No Suno render/credits. Raw redacted logs archived; own-run, not independently reproduced |
| faster-whisper 1.2.1 / CTranslate2 4.9.5 CUDA path: CTranslate2 reports 1 CUDA device but the CUDA 13 torch/cu132 environment has no CUDA 12 `cublas64_12.dll`/cuDNN, so actual CUDA transcription fails to load the library. `take_check.py --device auto` retries CPU/int8 only on a recognised CUDA/library failure (stderr note); explicit `--device cuda` fails with the library error; bad audio/missing model surfaces and both-fail chains the CUDA cause | local Windows 11/Python 3.13/RTX 3060 TESTENV GPU proof 2026-12-29; raw logs `.github/eval/evidence/gpu-proof-2026-12-29/` | Verified (own-run): auto transcribe 7.8 s, 2 segments; auto full separate+transcribe 12.5 s; auto align 7.6 s, 19/19 matched, share 1.0; explicit `--device cuda` exit 1 with `Library cublas64_12.dll is not found or cannot be loaded`. CPU path succeeds; no CUDA transcription quality claim. Raw redacted logs archived; own-run, not independently reproduced |
| Epitran 1.36.0 needs Python UTF-8 mode (`PYTHONUTF8=1`) on Windows with a non-UTF-8 (cp1252) code page because panphon loads its data through pandas without an explicit encoding | local Windows/Python 3.13 TESTENV run 2026-12-28 | Verified 2026-12-28: raw load fails under cp1252; succeeds with `PYTHONUTF8=1`; `rhyme_lab.py` now emits a clear hint |
| Epitran 1.36.0 on Windows + Python 3.13 requires Microsoft C++ Build Tools: `editdistance==0.8.1` (via `panphon==0.22.2`) has Windows wheels only up to cp312 and no cp313 wheel | https://pypi.org/project/editdistance/0.8.1/ ; pip `--only-binary=:all:` cp313 check 2026-12-28; issue #292 | Verified 2026-12-28: cp313 win_amd64 wheel lookup finds none; pip must build the sdist; no shim shipped |

## Craft — songwriting and language

- Show, don't tell; concrete detail — BMI, https://www.bmi.com/advice/showdont_tell_3_steps_to_writing_better_lyrics
- Comedy song architecture, punchline on the rhyme — Melodara, https://www.melodara.app/guides/how-to-write-comedy-songs
- Rock anthem structure, riff first, quiet-loud — Melodara rock edition, https://melodara.app/guides/how-to-write-a-rock-song
- Song structure as storytelling — Rexius Records, https://www.rexiusrecords.com/song-structures/
- Rhyme types, masculine/feminine, forced rhyme (German) — Zoundroom, https://zoundroom.com/de/blog/reimarten-im-songtext
- German word stress, unstressed affixes, compound stress and the stress minimal
  pair — IDS Grammis 2346, 2347, 2348, 2344,
  https://grammis.ids-mannheim.de/systematische-grammatik/2346
- German sentence accent (topic/focus) — IDS Grammis 4893,
  https://grammis.ids-mannheim.de/kontrastive-grammatik/4893
- German sounds: ich/ach, final devoicing, `-en` reduction, r-vocalisation —
  Wikipedia, Aussprache der deutschen Sprache,
  https://de.wikipedia.org/wiki/Aussprache_der_deutschen_Sprache
- Masculine (stumpf), feminine (klingend) and rich (gleitend) cadence; pure and
  eye rhyme — Wikipedia, Kadenz (Verslehre) and Reim,
  https://de.wikipedia.org/wiki/Kadenz_(Verslehre) ;
  https://de.wikipedia.org/wiki/Reim ; standard accounts: Ivo Braak, *Poetik in
  Stichworten*, pp. 111–114; Otto Paul / Ingeborg Glier, *Deutsche Metrik*.
- German years in words, number spelling — Duden,
  https://www.duden.de/sprachwissen/sprachratgeber/Schreibung-von-Zahlen
- Swiss orthography uses `ss` for `ß`; the Bundeskanzlei Rechtschreibleitfaden is
  the official guide —
  https://bk.admin.ch/dam/de/sd-web/GApRW2tzdhqZ/rechtschreibleitfaden-2017.pdf ;
  Wikipedia, ß, https://de.wikipedia.org/wiki/ß . Official guide plus
  encyclopaedia.
- Austrian/Swiss vocabulary (`Jänner`, `Marille`, `Erdäpfel`, `Sackerl`, `Velo`)
  — Duden entries for `Marille` and `Erdapfel`,
  https://www.duden.de/rechtschreibung/Marille ;
  https://www.duden.de/rechtschreibung/Erdapfel ; DACH vocabulary list,
  https://lingoda.com/blog/de/deutsche-dialekte-hauptunterschiede-des-vokabulars .
  Dictionary and language-school sources, not a corpus study.
- German rap as performed poetry: flow is treated as an individual rhythmic
  shaping of rhymed language, with rhyme positions, on/off-beat accents and
  internal rhyme interacting with the musical grid — Johannes Gruber (2016),
  `Performative Lyrik und lyrische Performance: Profilbildung im deutschen Rap`,
  https://doi.org/10.1515/9783839436202 . The book applies a flow-analysis
  method to more than 600 German rap tracks; it is descriptive research, not a
  universal rulebook.
- Flow as rhythmic shaping of rhymed language: on-beat and off-beat accents,
  rhyme placement across different positions in the bar and links between
  internal rhyme and rhythm — FU Berlin, `Rhythmicalizer: Flows`,
  https://www.geisteswissenschaften.fu-berlin.de/v/rhythmicalizer/erlaeuterungen/flows/index.html
  (summarises Kautny 2009 and Pfleiderer 2006).
- Reduction of unstressed German `-en`: the ending may surface with schwa or a
  syllabic nasal; reduction varies with phonetic context and speaking style —
  Bernd Pompino-Marschall (1996), `Articulatory reduction in fluent speech: A
  pilot study on syllabic [n] in spoken Standard German`,
  https://doi.org/10.21248/zaspil.7.1996.747 ; Ralph Degen (2022), `Häufigkeit
  der Elision des Schwa in der en-Endung im Deutschen`, Keio University,
  https://koara.lib.keio.ac.jp/xoonips/modules/xoonips/download.php/AA12043414-20220000-0047.pdf .
- Lexical word stress and phrase-level pitch accent are distinct in German;
  focus can place a pitch accent on a syllable without primary lexical stress
  when information structure requires it — Féry et al. (2009), `The tonal
  structure of German`,
  https://www.sfb632.uni-potsdam.de/downloads/publications/A1_fery_2009.pdf ;
  IMS Stuttgart, `Word stress in German`,
  https://www2.ims.uni-stuttgart.de/EGG/pagel2.htm .
- German rap performance as an interaction of text rhythm, spoken delivery
  and musical beat; flow varies alignment and non-alignment, and pauses,
  breathing and tempo changes are integrated into the musical structure —
  Rebecka Dürr (2026), *Zur sprechkünstlerischen Gestaltung von Live-Lyrik:
  Lesung, Slam und Rap*, ch. 4, especially pp. 233–242,
  https://doi.org/10.1515/9783112238806-004 ; full book,
  https://doi.org/10.1515/9783112238806 . Open-access interdisciplinary study
  of German live lyric, slam and rap; its analyzed performances are case
  studies, not a universal rulebook.
- Flow phrasing and meter in hip-hop: text, syntax, articulation and body
  interact with beat grouping; both alignment and non-alignment contribute to
  variety — Ben Duinker (2021), "Segmentation, Phrasing, and Meter in Hip-Hop
  Music", *Music Theory Spectrum* 43(2), 221–245,
  https://doi.org/10.1093/mts/mtab003 . General hip-hop study, not German-only.
- Stress/beat alignment in a small American sample: Casey Tait, Marija Tabain
  and Ingrid Sykes (2014), "Stress-Meter Alignment in American Hip Hop",
  Proceedings of the 14th Australasian International Conference on Speech
  Science and Technology. Six artists show a general relationship between
  stressed syllables and strong metrical positions, with artist-specific
  variation and stress shifts. Comparative evidence, not a German norm:
  https://assta.org/proceedings/sst/SST-14/8.A.%20PROSODY/2.%20TAIT.pdf
- `Tonbeugung` and `schwebende Betonung` are terms from verse theory, not
  automatic labels for rap syncopation — Universität Münster, Metrik-Glossar,
  https://www.uni-muenster.de/MhdMetrikOnline/sites/glossar/glossar_t.php ;
  https://www.uni-muenster.de/MhdMetrikOnline/sites/glossar/glossar_b.php .
  The terms describe conflict between natural word accent and metre, and one
  traditional way of negotiating that conflict in recitation.
- Stress on strong beats, open vowels on long notes, breath — Vocaler `prosody-checker` skill, MIT, https://github.com/Vocaler-AI/music-skills
- Rhyme by sound, multisyllabic and internal rhyme — Vocaler `rhyme-checker` skill, MIT, same repo
- German AI slop patterns — iplaw.lol, https://www.iplaw.lol/ki-floskeln/ ; Korrektureule, https://www.korrektureule.de/ki-texte-erkennen/
- Stock "specific" details as the newer AI tell — Suno Songsmith `anti-ai-cliches.md`, MIT, https://github.com/RealBombi/suno-songsmith
- Performance copy vs reader copy, numbers as words, spaced acronyms — suno-song-craft, https://github.com/wpowen/suno-song-craft ; skill-suno-premium, https://github.com/cassiomc1/skill-suno-premium (practice, not tested)
- German false friends: `bekommen` = receive, `Handy` = mobile phone, `heiß` =
  sexually aroused or enthusiastic — Duden entries,
  https://www.duden.de/rechtschreibung/bekommen ;
  https://www.duden.de/rechtschreibung/Handy ;
  https://www.duden.de/rechtschreibung/heisz . Verified.
- `Sinn machen` is colloquial, not wrong; `Sinn ergeben` / `sinnvoll sein` is
  the written form; the Anglicism claim is disputed — Duden via Annika Lamer,
  https://www.annika-lamer.de/lehnubersetzungen-anglizismen-im-deutschen-gewand/ ;
  NZZ, https://www.nzz.ch/international/sinn-und-unsinn-ld.1292586 . Duden
  label reported by Lamer; origin disputed.
- Rap bars: one bar carries one line, the 16-bar verse, 8-bar hook, bar/second
  lengths at 90 BPM, punchline on the last bar of a 4- or 8-bar block, cut every
  word you have to rush — Zoundroom, *Rap-Text schreiben*,
  https://zoundroom.com/de/blog/rap-text-schreiben . Practice guide, not a study;
  the bar counts are arithmetic, the punchline rule is convention.
- `Vers` = one line, `Strophe` = the block; `Refrain` = the section, `Hook` = the
  memorable element; `Prosodie` = how melody and text interlock — Zoundroom
  glossary, https://zoundroom.com/de/blog/songwriting-glossar ; the prosody
  wording follows SAT1, *1x1 des Songwritings*,
  https://sat1.de/serien/the-voice-kids/news/das1x1-des-songwritings-mit-diesem-musik-wissen-bist-du-bereit-deinen-ersten-eigenen-song-zu-schreiben-345157 .
  Terminology, not a tested claim.
- `Tonbeugung` (stress against the metre) and `schwebende Betonung` as the
  deliberate form — Wikipedia, https://de.wikipedia.org/wiki/Tonbeugung ;
  standard accounts: Gero von Wilpert, *Sachwörterbuch der Literatur*, 7th ed.
- German `sch`/`tsch` density renders poorly in AI vocals; swap a word before
  respelling — ki-musik-erstellen.de, *Songtexte mit KI schreiben*,
  https://ki-musik-erstellen.de/songtext-ki . Reported practice, one German
  guide, no controlled test.
- AI text is uniform, semantically repetitive, explains instead of showing, and
  "not chaotic enough"; uniform paragraph length is a tell — Korrektureule,
  *KI-Texte erkennen*, https://www.korrektureule.de/ki-texte-erkennen/ .
  Practitioner checklist, not a study.
- AI lyrics are strung-together phrases; AI describes what people do, while
  professionally written lyrics tell stories and use metaphors — NWZ, *Chart-Hit
  "Movin' To The Sun"*,
  https://nwzonline.de/digital/chart-hit-movin-to-the-sun-wie-ki-musik-eine-branche-spaltet-X2GQPM73SVFYNFMFWRC3TGIYRM.html .
  One case, journalistic.
- Instapoesie criticism: banal, generalising, sentimental, built on simple and
  widespread metaphors — Wikipedia, https://de.wikipedia.org/wiki/Instapoesie .
  Summary of the reception, not an experiment.
- Standardisation and seriality make lyric texts computable; the "form" reading
  of Instapoetry — N. Penke, *Form und Formular. Über eine Differenz der
  Formularisierung lyrischer Texte am Beispiel der Instapoetry*,
  https://doi.org/10.1007/978-3-662-64084-5_18 . Academic, single chapter.
- The Schlager "Wortkiste" (`Herz`, `Schmerz`, `Sehnsucht`, `für immer`,
  `Ewigkeit`, `Meer`, `Sternenhimmel`), and the rule to keep the feeling but
  change the image rather than intellectualise the genre — Evelin Vordermeier,
  https://evelinvordermeier.com/de/2025/12/03/die-kunst-schlagertexte-zu-schreiben-ohne-in-die-klischeefalle-zu-tappen/
  . Working texter, opinion.
- Schlager conventions: `Herz`, `Sterne`, `Sonne`, `Meer`, direct `Du` address,
  title in the chorus, paired rhymes, repetition — starnewsfabrik,
  https://starnewsfabrik.de/schlager-geschichte/schlagertexte-verstehen .
  Genre description, secondary.
- Genitive metaphor and personification as school-grammar categories, with
  `der Strom des Lebens` as the stock example —
  https://zum.de/Faecher/D/BW/gym/interpretation/index_3.htm . Textbook
  definition; the "kitsch engine" reading is ours.
- Strong verbs over adjectives, sensory detail, flip a cliché instead of avoiding
  it — Songwriting Coach Fabian,
  https://songwriting-coach.de/bessere-songtexte-schreiben . Practice.
- A precise situation beats a general claim — Lala Music,
  https://www.lala-music.at/beitrag/emotionale-deutsche-songtexte-ohne-klischees-schreiben .
  Practice.
- The anti-slop method in `references/anti-slop.md` (six tests, mechanisms,
  repair ladder) is our synthesis of the rows above. No study tests it; the
  evidence is that it names what the sources describe and produces a rewrite a
  German reader can check.
- The hook rule in `craft.md` §2 and `rap.md` §9 (not a plot summary; end on an
  image or a cost; spoken hooks are valid) is our practice. It comes from the
  Kaliber render on 2026-12-10: a four-line summary hook was sung, and a spoken
  cue plus the oil image read better to Suno's listening agent. No controlled
  test; a native ear still decides.
- Contiguous (immediate) repetition and familiarity drive earworms; choruses
  are the usual carrier — E. Schubert, "Why do some songs get stuck in our
  heads so easily?" *The Conversation*, 2025-10-08, summarizing Jakubowski et
  al. and the involuntary-musical-imagery review (PMC7704448).
  https://theconversation.com/why-do-some-songs-get-stuck-in-our-heads-so-easily-the-science-of-earworms-265863
  Research summary; pop context. Checked 2026-12-14. Supports repeating the
  hook fragment without delay; it does not guarantee any given hook sticks.
- Hook-candidate workflow (10-20 candidates, say/hum/recall tests, title at
  hook start or end, final-line payoff) — Lyric Cloud, "How to Write a Strong
  Song Chorus", 2026-11-19. https://lyric.cloud/how-to-write-a-song-chorus
  Practitioner framework, opinion. Checked 2026-12-14.
- Sung-chorus syllable budgets (roughly 5-8 per line in pop contexts,
  fewer than the verse), open vowels on sustained notes, read-aloud test —
  SOUNDSLANKA, "Suno Lyrics: Write Words AI Sings Well", 2026-11-13.
  https://soundslankamusic.com/2026/11/suno-lyrics-writing-guide.html
  Practitioner guide for Suno specifically; ranges are genre-relative
  starting points, not measurements. Checked 2026-12-14.
- The fresh-context second reader in `references/subagent-review.md` is our
  practice, not a measured quality gain. It catches anchoring, over-explanation
  and stock detail better than stress or pronunciation; two model passes can
  share blind spots. No controlled study.
- The delivery/flow pass in `references/delivery.md` (per-section pocket map,
  named low/medium/high energy levels relative to the track, a deliberate
  contrast, emotion-to-direction rows, emphasis, breath and natural speech
  contractions) is our synthesis of practice and judgement. It is grounded in
  the flow research above (Gruber 2016; Kautny/Pfleiderer via Rhythmicalizer;
  Dürr 2026; Duinker 2021), the German `-en` reduction and word-stress sources,
  and the reported Suno cue/formatting rows; `check_song.py` bare-header and
  breath-tag warnings are string heuristics. No controlled test shows that a
  particular cue, pocket map or contraction reliably changes a take; only a
  listener can judge delivery. The energy anchors, hardness-meter anchors and
  emotion-to-direction rows are editorial starting points, not measured
  effects. Checked 2026-12-22.


## Research — German word stress and rap flow

| Claim used in the method | Source | Scope / limit |
|---|---|---|
| German word stress (stress potential) is distinct from realised intonational accent; a word form has one main stress position and may have secondary stress positions; inflectional `-e` and `-en` endings are unstressed | IDS Grammis, *Grundbedingungen der Wortakzentuierung*, https://grammis.ids-mannheim.de/systematische-grammatik/2346 | German phonology reference; stress position does not dictate a rapper's chosen beat emphasis |
| In ordinary German determinative compounds, the first constituent carries the compound's main stress; secondary accents can also occur | IDS Grammis, *Hauptakzentstellen bei komplexen Wörtern*, https://grammis.ids-mannheim.de/systematische-grammatik/2348 | Establishes the default pattern, not every loanword or performance |
| Flow is not syllable count alone: rhyme placement, accented-syllable placement, syntactic alignment with measures and syllables per beat are all metrical dimensions; articulation and microtiming are harder to quantify | Komaniecki (2017), *Analyzing Collaborative Flow in Rap Music*, https://mtosmt.org/issues/mto.17.23.4/mto.17.23.4.komaniecki.html | Music-theory analysis; cited to show the dimensions a density checker cannot measure |
| A corpus of 124 Billboard Top 100 rap tracks (1980–2015) is summarised as having a typical delivery pace near 4.5 syllables/second | Condit-Schultz (2016), cited in Komaniecki (2017), same source | US/English chart sample; only a reference point, not a German rap norm and not a target for every style |

## Research — lyrics and popularity

| Claim | Source | Confidence |
|---|---|---|
| More lexical repetition in a song's lyrics increases processing fluency and market success: in an analysis of #1 hits, more repetition meant less time to reach #1 and better odds of debuting in the Top 40 | Nunes, Ordanini & Valsesia (2015), *Journal of Consumer Psychology*, https://doi.org/10.1016/j.jcps.2014.12.004 | Peer-reviewed; chart correlation, one market, not a causal law |
| English lyrics 1970–2020 (353,320 songs, five genres) became simpler and more repetitive, more personal and more negative; the repeated-line ratio is a top descriptor in pop, rock, rap and R&B | Parada-Cabaleiro et al. (2024), *Scientific Reports*, https://www.nature.com/articles/s41598-024-55742-x | Peer-reviewed; English-language Western pop only |
| Concreteness of popular lyrics fell from the mid-1960s to the 1990s and rose afterwards | Choi & Downie (2019), DLfM, https://doi.org/10.1145/3358664.3358673 | Peer-reviewed; English, trend not monotonic |
| Songkorpus: more than 15,000 contemporary German pop lyrics, POS/lemma/NER annotated, public research portal and KorAP instance; copyright-protected, not redistributable | Schneider (2020), LREC, https://aclanthology.org/2020.lrec-1.105 ; https://songkorpus.de/ | Academic corpus; available for future calibration, not used in the skill |

- Rap bar/flow/syllable ranges, the `-en` threshold (`rap-lookup.md` §5),
  punchline distribution and the slang ranking in `rap.md` are **editorial judgement**, not measured scene
  standards. The file labels them; do not promote them to facts in `sources.md`.
- The listening shelf in `rap-lookup.md` §14 spans 1980–2025 and several lineages; it
  is an orientation, not a canon. A track's existence is not evidence that a
  named technique occurs in it, and no timestamps are invented. Individual dates
  follow the named artist's Wikipedia entry or the release listing; the overview
  follows the German Wikipedia "Deutscher Hip-Hop" article and Deutschlandfunk's
  oral-history review.
- Kollegah case study: two-, three-, four- and five-syllable end rhymes,
  doubletime and double-rhyme rapping, analysed as virtuosity — *Popular Music*
  (2019), https://cambridge.org/core/journals/popular-music/article/kollegah-the-boss-a-case-study-of-persona-types-of-capital-and-virtuosity-in-german-gangsta-rap/AB0B18BF98A43B9B60E55D8AE9819F0D .
  Peer-reviewed case study of one artist, not a scene survey.
- German rap as communication and youth culture — Tina Zeise, *Worte und Vinyl.
  Kommunikative Aspekte der Rapmusik in Deutschland*, LMU Munich dissertation,
  https://edoc.ub.uni-muenchen.de/5625 . German-language dissertation.
- Youth language: Turkish and Arabic influence, with `Çüş`, `Yallah`, `Wallah`
  as current examples — tagesschau,
  https://tagesschau.de/wissen/forschung/sprache-jugendwort-veraenderungen-100.html .
  Reported; not a survey of all speakers.

## Research — creativity evaluation

| Claim | Source | Confidence |
|---|---|---|
| Human creativity ratings of human- and AI-written short stories misalign substantially with LLM-as-a-judge and automatic metrics: LLM judges systematically preferred AI-generated stories, and common automatic metrics had near-zero alignment with human ratings across 11 creativity dimensions | Tutone, Franceschelli & Musolesi, *The Limits of Automatic Evaluation of Creativity in Large Language Models*, arXiv:2608.23705 (v2, 27 Aug 2026), https://arxiv.org/abs/2608.23705 | arXiv preprint, checked 2026-12-19; short stories, not lyrics (transfer is judgement) |

## Format — Agent Skills

- Directory layout, frontmatter constraints, progressive disclosure —
  https://agentskills.io/specification (checked 2026-12-15: keeping
  SKILL.md under 500 lines and ~5,000 tokens is *recommended*, not a host
  cap; Anthropic's largest official skill bodies measure ~7,000-7,300
  cl100k tokens. One concrete mechanism at 5,000: Claude Code re-attaches
  only the first 5,000 tokens of a skill body after compaction —
  https://code.claude.com/docs/en/skills#skill-content-lifecycle)
- Skill authoring rationale (evaluation first, scripts as deterministic tools) —
  Anthropic, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Skills CLI install options: `--agent <client>` selects client(s), `--agent '*'`
  targets every supported client, and omitting `--agent` uses the last selection
  or detected clients; install scope is project by default and `--global` is
  user-level — `npx skills@1.12.2 --help` and
  https://github.com/vercel-labs/skills, checked 2026-12-28
- Fremdwort pronunciation/rhyme notes in `references/wortschatz.md` — Duden
  online and German Wiktionary entries (which cite Duden *Aussprachewörterbuch*
  and De Gruyter) spot-checked 2026-12-29: 18/22 anchors sound at family level,
  corrected `-ɪst`, `-ɛːʁə`, `Känguru` (not `-uː`), `Chiffre/Ziffer/Schiffer`,
  `Telefon`, `Balkon`, `Beton`; native-word rows `Nische`, `Aderlass`,
  `Kleinod`, `Plunder`, `Gelüst` plus register/tail-rhyme notes corrected from
  the same dictionary check; regular members not individually fetched;
  craft/practice, not native-listener certification.
