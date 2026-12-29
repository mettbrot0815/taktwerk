# Comparisons, User Feedback & Real-World Performance

Last researched: 2026-12-28

## 1. Evidence landscape

| Evidence type | What exists | Weight |
|---|---|---|
| **Suno official claims** | Launch blog, release note, FAQ, product page, Help Center (Dec 14, 2026) | Directional; no metrics, no published before/after audio [S1][S2][S3][S4][S82] |
| **Independent same-song test** | AI Musicpreneur: one original song, same lyrics/style/settings across v6, v6-wild, v6.1, v6.1-wild; stems split on v6 and v6.1; audio examples published | Useful but n=1 song, 1 take/model; listening test, not benchmark [S95] |
| **Independent listening notes/roundups** | Meloty first-week review citing multiple creators; Suno.ing; SunoPull; Mubert; SunoMaster; Unite.AI; biegao | Mixed, often reflective of early producer feedback [S88][S87][S94][S84][S89][S83][S97] |
| **Community synthesis** | r/SunoAI Dec 15–22: ~120 threads read; ~87 like / 50 dislike / 28 mixed (distinct users; complaint-post bias noted) | Large signal of user sentiment, not controlled measurement [S105] |
| **Vendor benchmarks** | **None published** for v6.1 | Absence noted by TNW and others [S82][S84] |

> Bottom line: v6.1 is a **real but incremental** upgrade concentrated in vocal clarity, ending consistency (for some), cue/adherence and cleaner vocal/drum stems. It is not a universal fix: late-song static, Cover drift, squashed dynamics, Exclude misses and Voice/Persona inconsistency remain reported issues.

## 2. Official claims vs independent evidence

| Claim (Suno) | Official wording / source | Independent evidence | Assessment |
|---|---|---|---|
| **Cleaner, crisper vocals** | "Cleaner vocals: Words across languages are pronounced more accurately and clearly" [S2] | AI Musicpreneur heard crisper vocal on v6.1 vs v6, "clearest on the isolated stem"; Meloty roundup: clearer vocals in some tracks, not a consistent jump in musicality/mix; some users heard vocals pushed higher/brighter/harsher than asked [S95][S88][S105] | **Supported directionally**; magnitude is song/genre-dependent |
| **Better instrument sound** | "Outputs from instruments are clearer and stronger" [S2] | AI Musicpreneur liked v6.1 instrumentation but called composition a tie; SunoPull: tighter/louder first listen, but many producers report squashed dynamics/flatter depth [S95][S94] | **Mixed**; clarity vs dynamics trade-off |
| **Consistent quality to the end** | v6.1 "hold quality better from the first second to the last"; v6 drifted/picked up errors toward the end [S2] | First-week community: late quality holds longer (18 users) vs still falls apart (12); Meloty cites one user reporting reduced drift on a 5+ min project and another reporting crackle in final bars; community synthesis: static/crackle in last few seconds reported by 23 users, 3 never see it, most often on Covers; one test couldn't assess endings (only first 1:30 compared) [S105][S88][S95] | **Partially supported**; prominent remaining failure mode = end-of-song static/crackle & Covers |
| **Less stem bleed** | "Upgraded stem separation model delivers higher-quality audio with less bleed between stems" [S1][S2] | AI Musicpreneur: lead vocal & drum stems cleaner; drum stem no audible bleed; bass still wobbly, guitar still weak; dense rock comparison found no clear bleed reduction [S95][S88] | **Supported for vocals/drums**; not uniform across instruments/genres; no metrics |
| **Better long/detailed prompt following** | "Listens better to longer, more detailed prompts, especially if prompting for a specific part of a song" [S2] | Community synthesis: directions/cues followed (17 vs 6); AI Musicpreneur: both v6 and v6.1 followed its prompt well, gap in details [S105][S95] | **Modestly supported**; prompt-dependent |
| **Better bracket (production cue) adherence** | Responds better to bracketed instructions "than any model before" [S2] | Community synthesis: cues better (17 vs 6), but first-day reports also noted "generic or worse" for some (5); no controlled test [S105][S99] | **Promising, unquantified**; cues remain suggestions, not commands |
| **Better duets** | Cues help two voices "pick up where they are supposed to" [S2] | One user reported near line-by-line duet control with drift; Covers did not preserve role assignments as well as new songs; community synthesis split-ish [S88][S105] | **Improved for fresh generations; unreliable on Covers** |
| **Improved MIDI conditioning** | "If you're prompting with a specific melody or score, v6.1 will more closely follow your file" [S2] | Third-party API docs confirm native MIDI support on both v6.1 models; no public note-accuracy measurement [S117][S120] | **Plausible, unmeasured**; community MIDI adherence reports range from near-exact to unrecognizable [S105] |
| **v6.1-wild more varied melodies** | "More varied melodies every time you create, so each take can surprise you"; fringe genres [S2] | AI Musicpreneur: v6.1-wild produced the most varied vocal melody of the four models; community: 5 for wild vs 7 against [S95][S105] | **Supported for melody variation**; predictability trade-off is real |
| **Same price as v6** | Standard generation 10 credits for two songs [S4][S80] | Confirmed in product page & press; Max Mode 2× and media inputs extra [S4][S7][S105] | **Confirmed** |
| **Benchmarks / test results** | None published | TNW and Mubert explicitly noted absence of test results [S82][S84] | **Evidence gap** |

## 3. Independent tests in detail

### 3.1 AI Musicpreneur four-model test (2026-12-14)
**Setup:** one original song ("Cage Made of Nothing"), same lyrics/style/settings, male vocal, Duration Auto, Weirdness 65%, Style Influence 50%, Variety High, Personalize off; one take per model; Max Mode use is not mentioned in the write-up. Auto Split on v6 and v6.1 takes. [S95]

| Dimension | Result |
|---|---|
| v6 vs v6.1 | v6.1 wins sound quality (crisper vocal); composition = tie (both followed prompt well) |
| v6-wild vs v6.1-wild | v6.1-wild wins sound quality and composition; "used the whole vocal range in verse 1"; favorite of the four |
| Vocal stem | v6.1 crisper; biggest step in test |
| Drum stem | v6.1: no bleed heard; better than v6 |
| Bass stem | Still wobbly on v6.1; tie |
| Guitar stem | Still weak on its own; tie |
| Lengths | v6 3:49, v6-wild 3:22, v6.1 3:59, v6.1-wild 3:42 |

**Limits acknowledged by tester:** one song, one take/model, only first ~1:30 compared for quality (could not assess endings), English only, no MIDI/cues/duets/Voice tested.

### 3.2 Other independent observations

| Source | Observation |
|---|---|
| **Meloty** (Dec 19, 2026) | "Worth trying for new duets and cleaner vocal or drum stems. It is not a reason to remake every v6 song." First-week comparisons: clearer vocals in some tracks, not consistent musicality/mix jump; long-song endings and Covers need full listen; dense rock test found no clear bleed reduction; bass/guitar still need work [S88] |
| **SunoPull** (Dec 15, 2026) | Early producer feedback mixed: many tracks still overly compressed/"squashed"; generic AI vocal textures resurfaced on simple prompts; dense legacy prompts can trigger harsh artifacts; Cover 1:1 accuracy hit-and-miss; built-in Mastering pass can add artifacts; raw v6.1 exports still face platform AI policies [S94] |
| **Mubert** (Dec 15, 2026) | No test results published; "the update is a changelog plus a promise"; recommends re-running failed v6 prompts, exporting stems to test bleed, testing one bracket cue, using v6.1-wild for sketches and v6.1 for strict briefs [S84] |
| **Suno.ing** (Dec 17–18, 2026) | Notes third-party hands-on reports of cleaner vocal/drum stems but bass/guitar weak; some testers still hear late-song thickening/compression with Max Mode; treats these as single-tester impressions [S87] |
| **SunoMaster** (Dec 15, 2026) | No loudness/mastering specs published; v6.1 clearer source means don't brighten by default; de-ess earlier; still needs external mastering; v6.1-wild needs true-peak/clip check [S89] |
| **Suno.ing / Music Nonstop / Lumiere** | Practical model chooser: v6.1 for precision/specific arrangement; v6.1-wild to hunt melodies; keep v6 for reference/comparison [S87][S96][S104] |

### 3.3 Community sentiment: first week (Dec 15–22, 2026)

Source: community synthesis of ~120 r/SunoAI threads read in full, counts = distinct users, supporting side listed first; the compiler notes people with complaints post more [S105].

| Topic | Positive / supportive | Negative / problem | Notes |
|---|---|---|---|
| Overall sentiment (n≈165) | ~87 like | ~50 dislike, 28 mixed | Opinion did not turn over the week |
| Directions & bracketed cues | 17 better | 6 worse/generic | Strongest positive signal |
| Late-song quality | 18 improved | 12 still falls apart | Persistent issue |
| End-of-song static/crackle | — | **23 users** reported; 3 never see it | Most often on Covers; fix = redo only the ending |
| Covers/uploads fidelity | 8 follow source | 11 drift | Melody/lyrics/role drift |
| Voices & Personas | 5 closer/cleaner | 9 less like themselves | Existing Voices/Personas from older models affected |
| Exclude Styles | 5 stronger | 8 let the thing through | Still guidance, not mute |
| Distorted guitars | 10 better heavy music overall | 8 still find distorted guitars poor | Genre-dependent |
| v6.1-wild | 5 for | 7 against | Some use wild for ideas, then Cover on v6.1 to clean up |
| Set Duration obeying | — | 4 report not obeyed | Target, not guaranteed |
| Extend bug (Dec 16) | — | 2 users returned broken 4-second clips | Not reported later |
| Custom Models on v6.1 | — | 2 users poor results (Dec 15) | Not reported later |

**Caveats:** single subreddit, self-selected respondents, complaint bias, users often did not state model (v6.1 vs v6.1-wild) or take count, no audio measurements. Treat as sentiment, not incidence.

## 4. Side-by-side model comparison

| Dimension | **v6.1** | **v6.1-wild** | **v6** | **v6-wild** | **v6-mini** |
|---|---|---|---|---|---|
| Access | Pro / Premier / Platinum | Pro / Premier / Platinum | Pro / Premier / Platinum | Pro / Premier / Platinum | All plans (Free) |
| Standard cost | 10 cr / 2 songs | 10 cr / 2 songs | 10 cr / 2 songs | 10 cr / 2 songs | 10 cr / 2 songs |
| Core character | Precision, prompt adherence, cleaner sound | Exploration + more varied melodies | Polished, reliable | Exploratory, less predictable | Fast, lighter |
| Best for | Releasable tracks close to a detailed prompt; duets; MIDI-led songs; stems | Alternate melodies; punk/experimental/fringe genres; idea generation | Keeping a known v6 workflow; A/B reference | Old v6 exploratory behavior | Free users; quick drafts/auditions |
| Vocal clarity | Improved vs v6 | Same improvement as v6.1 | Baseline (reported muffled/late-song degradation) | Less predictable | Lower fidelity |
| Late-song consistency | Improved for many, not all | Shared improvements; more melodic detours | Main complaint source | Variable | N/A |
| Cue/duet following | Best standard option | Shared improvements + variation | Weaker | Weaker | Limited |
| Melody variation between takes | Moderate | **Highest** | Moderate | High | Moderate |
| Stem quality (from its generation) | Improved vocals/drums; bass/guitar weak | Shared improvement | More bleed reported | Variable | Not typical use |
| Plan recommendation | Default for keepers | Draft/explore; then refine on v6.1 | Reference/comparison | Reference/exploration | Free/sketch |

## 5. When to choose which model

```mermaid
flowchart TD
    A{Paid plan?} -->|No| M[v6-mini]
    A -->|Yes| B{Already have exact melody/arrangement or need cue/duet precision?}
    B -->|Yes| C[v6.1]
    B -->|No| D{Want multiple new melody ideas / fringe genre?}
    D -->|Yes| E[v6.1-wild]
    D -->|No| C
    C --> F{Existing v6 song you love the sound of?}
    F -->|Yes| G[Keep v6 or A/B with v6.1 before replacing]
    F -->|No| H[Use v6.1 for final version; Max Mode on keepers]
```

| Situation | Pick | Why |
|---|---|---|
| Releasable single with specific structure/vocal roles | **v6.1** + Variety 0 | Most predictable, best adherence [S3][S101] |
| Punk, minimal experimental, raw/off-kilter texture | **v6.1-wild** | More melodic/timbral range; fringe-genre focus [S2][S95] |
| Need alternate melody for the same lyrics | **v6.1-wild** | More varied melodies per take [S2][S95] |
| Song headed into Studio/DAW | **v6.1** | Cleaner vocal/drum stems; bass/guitar re-record [S95] |
| Long song (>2–3 min) where consistency matters | **v6.1 + Max Mode** | Max Mode built for whole-song consistency; still check ending [S7][S89] |
| Duet with written handoffs | **v6.1** | Better bracketed cue/voice handoff support [S2] |
| MIDI melody/score conditioning | **v6.1** (or wild if exploring) | Improved native MIDI conditioning [S2][S117] |
| Want to preserve a v6 take's exact sound | **v6** | v6 stays selectable; A/B at matched loudness first [S3][S89] |
| Free-tier use | **v6-mini** | Only free model [S5][S6] |
| Legacy song made pre-v6 | Any current model (v6 family) | Old models retired; new operations run on current models [S7][S38] |

## 6. Known remaining limitations & common complaints (post-Dec 14)

### 6.1 Audio quality
- **End-of-song static / crackle / dropouts** in the final seconds; most frequent on Covers; workaround = regenerate/replace only the ending, don't redo the whole song [S105][S88].
- **Squashed dynamics / flat depth**: some producers say v6.1 pushes loudness and reduces verse-to-chorus breathing room; can sound "canned" on generic prompts [S94][S89].
- **Harshness on dense/heavy material**: distorted guitars still weak for some; bright top end can turn harsh on dense rock mixes; dense legacy prompts may produce digital artifacts/clicks [S88][S94][S105].
- **Ending still not reliably fixed** in dense rock/metal/dance and songs beyond ~4.5 min per first-day community reports [S105].

### 6.2 Prompting & structure
- **Long-song drift/prompt drift still reported** by a minority (~12 users in first-week synthesis) [S105].
- **Bracket cues are suggestions**, not deterministic commands; no official cue list/syntax [S99][S101].
- **Exclude Styles misses**: reports of bass kick, wrong vocal gender, vocal stutters, synth loops leaking through; support reportedly called some "known limitations" [S105].
- **Set Duration not always obeyed**; outputs can vary in length [S105][S9].
- **Covers drift**: melody, lyrics, arrangement, or who sings a line may change; 1:1 cover accuracy remains hit-or-miss [S94][S105][S88].
- **MIDI upload**: locked to Simple mode; community reports of poor/mixed adherence and false copyright flags [S105][S11].

### 6.3 Voices/Personas & stems
- **Voices/Personas built on older models can sound less like themselves after v6.1**; some users reported drift [S105][S88].
- **Bass and guitar stems still weak/wobbly** even when separation is cleaner; treat as drafts [S95][S88].
- **Stems can differ from the master**; don't stack stems over full mix casually [S98].

### 6.4 Product, plan, and legal
- **No published benchmark or quality metrics** for v6.1 [S82][S84].
- **Download limits** (20/60/120 songs per month on Pro/Premier/Platinum; 7 lifetime trial on Free; stems count with the song) constrain release workflows [S5][S38][S39].
- **Commercial rights tied to permitted paid downloads**, not to the generation itself; no copyright guarantee [S36][S42][S46].
- **Watermarking/fingerprinting** is contractual; removing markers prohibited; distributors/platforms increasingly police AI-only releases [S36][S70][S94].
- **Platform policy risk**: YouTube subscription-payout exclusions for fully AI tracks (Dec 2026) and Tidal's removal of 100% AI tracks (Dec 9, 2026) were reported by secondary sources; verify current policies before release [S94][S96][S70].
- **Ongoing UMG/Sony litigation** against Suno over v6 training; licensing situation not fully settled [S80][S81].

## 7. Prompt and model behavior comparisons (practical)

| Question | v6 | v6.1 | v6.1-wild |
|---|---|---|---|
| Do my old v6 prompts work? | — | Yes, fields/limits unchanged; may need shorter prompt + added detail [S101] | Same |
| Does the same prompt sound better? | Baseline | Often clearer; not guaranteed [S95] | Different melodies; clarity gain retained [S95] |
| Does length of prompt help? | Moderate | Longer, section-specific details followed better [S2] | Less predictable in adherence |
| What happens with Variety > 0? | Rewrites/expands style prompt per take [S7] | Same: "roams from your style prompt"; set 0 for control [S4][S117] | Default may differ (not documented); use 0 if controlling |
| Does Max Mode help? | Yes for >2 min/covers/style transfer [S7] | Same; 2× credits [S7][S117] | Same |
| Best stopping check | Last 30 s | Last 10–30 s + stems solo check | Full listen + true-peak/clip check [S89] |

## 8. Evidence gaps (what we still don't know)

1. Quantitative improvements in vocal intelligibility, MOS/quality, late-song fidelity, cue adherence, duet accuracy, or stem isolation (no public benchmark).
2. Whether re-splitting older v6 songs benefits from the updated stem model [S98].
3. Whether Custom Models are upgraded to v6.1 (v6 upgrade was official; v6.1 unspecified) [S35][S105].
4. Exact credit cost formula for image/video inspiration, and exact Max Mode behavior across every operation in the consumer UI.
5. Official character limits and any default model policy.
6. Long-term reliability of Voices/Personas across v6.1, especially albums/EPs needing a consistent singer.
7. Legal clarity on copyrightability and platform acceptance of v6.1 outputs (jurisdiction- and platform-specific).
8. v6.1 performance by language/genre outside English and the small genres tested.

---
Cross-links: [`01-models-and-access.md`](01-models-and-access.md) · [`04-stems-studio-export.md`](04-stems-studio-export.md) · [`07-best-practices.md`](07-best-practices.md) · [`sources.md`](sources.md)
