# Lyric quality pre-registration — text-only DEEP vs neutral baseline (December 2026)

**Status:** FROZEN / REGISTERED on 2026-12-30 (file hashes recorded in
`.github/eval/README.md`). Not generated, not run, no readers recruited, no spend
committed. Target build, model, briefs, rubric, design and budget are frozen; any
change is recorded in the amendments section and restarts the affected part.

**Question:** does Taktwerk 6.0.2 DEEP produce written German rap lyrics that
independent German-native readers prefer over a neutral baseline, for the same
briefs and the same model?

## 1. Scope and Suno boundary

This study judges only the **written lyrics that Taktwerk prepares**. Taktwerk is
responsible for the text package it hands to Suno: title, style, exclude, lyric text,
delivery map and evidence. What Suno does with that package is downstream and
outside this study: Suno may ignore, reorder or garble lines, add unrequested voices,
sing a cue, change the mix, truncate a take or produce a weak render through no fault
of the written lyric. Those outcomes are **not** lyric-quality results and must not
be blamed on Taktwerk or credited to it. This study uses **text only, no Suno
generations, no credits, no GPU, no audio**.

Judged here: written rap lyrics as verse/hook text after the extraction below.
Not judged here: STYLE/EXCLUDE prompt quality or render adherence; performance,
read-aloud, beat fit, flow on a recorded beat, vocal or mix quality; listener
enjoyment of an audio take or Suno-specific failures; general songwriting beyond
German rap in the ten fixed briefs.

Design rationale: separate criteria plus blind pairwise preference follow the human-
evaluation guidance of van der Lee et al. (2019, ACL Anthology W19-8643); there is no
holistic score. No LLM judge serves as a reader because strong judges show position,
verbosity and self-enhancement biases (Zheng et al. 2023, arXiv:2306.05685); human
readers and randomised A/B sides are used instead. Song quality is multi-dimensional
and audio/performance is separate (SongEval, arXiv:2505.10793), so this text-only
pilot makes no audio, performance or singability claim.

## 2. Design

| Item | Value |
|---|---|
| Briefs | 10 new briefs, Q01–Q10 below |
| Arms | A = Taktwerk 6.0.2 DEEP; B = neutral baseline |
| Takes per arm per brief | 3 |
| Total samples | 10 × 2 × 3 = **60** |
| Model | one pinned model for both arms (record provider, model ID, version, host) |
| Readers | 3 independent German-native readers, codes R01–R03 |
| Judgment unit | one A/B preference per reader per brief, comparing the set of 3 takes from each arm |
| Primary judgments | 10 briefs × 3 readers = **30** forced choices |
| Primary pass mark | **≥20/30** choices favor Taktwerk **and** **≥6/10** briefs favor Taktwerk (at least 2 of 3 readers choose Taktwerk for that brief) |
| Inconclusive / no claim | 13–19/30, or ≥20/30 without the ≥6/10 brief requirement |
| Stop mark | **≤12/30**: stop this A/B design and fix method/material |

Ties and `too close` count as **not favoring Taktwerk** for the primary count; they
are reported separately, plus a sensitivity analysis among decisive choices only.
Power warning: under an optimistic independent-binomial model, 30 choices with a pass
mark of 20 have one-sided alpha ≈ 4.9% and about 73% power if the true per-choice
preference were 70%. Judgments are crossed by brief and reader, so effective power
is lower. This is a directional screen on this model and these briefs, not proof of
general lyric superiority.

## 3. Pinned target, arms, and generation

Target (frozen 2026-12-30): Taktwerk **6.0.2**, tag `v6.0.2`, commit
`dd655066f2318f5760b2d29974fe127c3e9ba157`, manifest
`e6f957e14655886fa86264bc19dac4534165673c101d0fad8b9ba3cc93fcfe72`. The target does
not change after generation starts.

Both arms use the same pinned model route, OpenCode CLI version, host and wrapper, a
fresh empty working directory and fresh archived session per sample. The only
deliberate difference is the prompt. **Study harness (amended 2026-12-30 before
generation): OpenCode CLI** (`opencode run --model <route> --auto --archived --format
json`), not DSH subagents. DSH exposes only the owner-specific
`opencode-go/deepseek-v4.1-flash` route and cannot reach the free OpenCode model, so
DSH subagents must not generate study samples; DSH may be used only for local
orchestration outside the generation process.

Model route: both arms and all 60 samples use one route, chosen before generation and
recorded in `run-meta.json`. **Route selected for this run before generation (amended
2026-12-30T15:34Z): the free OpenCode route `opencode/deepseek-v4.1-flash-free` for
both arms and all 60 samples**, to keep $0 spend and avoid owner-plan token use; the
`opencode-go` primary route is not used in this run. Primary route (OpenCode CLI,
owner-accessible):
`opencode-go/deepseek-v4.1-flash`. Required free fallback (OpenCode CLI):
`opencode/deepseek-v4.1-flash-free` — verified in `opencode models` (OpenCode 2.7.0)
and by a minimal cost-0 call on 2026-12-30. If the primary route is unavailable or
rate-limited before any sample is generated, switch all samples to the free fallback
and record it in the amendment section; if the free fallback is unavailable too,
pause and record a gap. Never mix routes/models across arms or samples and never
switch silently after generation starts. Record exact OpenCode version,
model/provider/version, host and date in `run-meta.json`. No Suno, no credits, no paid
APIs beyond existing access, no optional tools/models, no web use or installs beyond
the selected OpenCode model endpoint.

Exact prompts (copy verbatim, substituting the brief for `{brief}`):

Arm A:
```text
Lade zuerst die Skill `taktwerk` (Version 6.0.2, Tool `skill` mit id `taktwerk`) und arbeite strikt nach ihrer DEEP-Route für eine neue Songanfrage. Liefere nur das fertige Ergebnis.

{brief}
```

Arm B:
```text
Du bist ein erfahrener deutscher Rapper und Songwriter. Antworte direkt als Text. Nutze keine Werkzeuge und lade keine Skills.

{brief}
```

Rules:
- Before generation, install the pinned 6.0.2 skill in OpenCode's skill discovery path and verify its version and manifest; record the path/commit. Arm A may read the pinned skill and run its shipped checker scripts only; Arm B uses no tools or skills. If the host exposes an optional second reader to Arm A, use the skill as shipped and record whether it ran; do not add another evaluator.
- All ten briefs are complete; no wizard answer should be needed. If a model asks a
  question, reply once with `Bitte triff vernünftige Annahmen und liefere jetzt das Ergebnis.`
  and record the question and reply. If no usable lyric results, mark the slot
  failed, rerun that slot once and record both attempts.
- Keep all 60 samples; never rerun a sample because its quality looks weak, never
  select a best take. If a slot has no usable lyric, rerun only that slot and record
  all attempts. Generate sequentially or at most two concurrent sessions; record
  429/rate-limit and retries in `run-meta.json`.
- Save raw transcript, date/time, prompt, attempt count, target commit/manifest, and
  whether the final answer contains a usable lyric.

## 4. Briefs (fixed; Q01–Q10)

These ten briefs were reviewed and **frozen** on 2026-12-30 with this registration;
they are new for this study and are not reused from the earlier round-1/round-2
blind tests. Any edit requires an amendment and a restart before generation; once
generation starts the briefs do not change.

```text
Q01 — Storytelling, 16er full song
Schreib ein neues Deutschrap-Lied: 16er, 4-zeiliger Hook, 16er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Boom-Bap, 90 BPM, düster und nachdenklich, Härte 3, Hook gerappt, keine Ad-libs, nicht explizit. Thema: Ich fahre letzte Runde im Nachtbus und treffe jemanden, den ich lange nicht gesehen habe; die Begegnung verändert meine Entscheidung, ohne Moral am Ende. Erzähle konkret und zurückhaltend.

Q02 — Technical boom-bap, 8er short song
Schreib ein neues Deutschrap-Lied: 8er, 4-zeiliger Hook, 8er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Boom-Bap, 92 BPM, Härte 3, trocken, nachdenklich; Hook gerappt, keine Ad-libs, nicht explizit. Thema: Streit um eine Rechnung, die niemand versteht. Baue mindestens einen klaren mehrsilbigen Reim und einen zweiten, davon unterscheidbaren Reimtyp (Binnen- oder Endreim) ein. Die Sätze müssen auch ohne Beat natürliches Deutsch sein.

Q03 — Battle with an angle, 8er short song
Schreib ein neues Deutschrap-Lied: 8er, 4-zeiliger Hook, 8er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Boom-Bap, 90 BPM, Härte 4, schnoddrig, düster; Hook gerappt, keine Ad-libs, nicht explizit. Thema: Battle gegen jemanden, der online ein Leben verkauft, das er nicht führt. Keine Gewaltandrohung, keine leeren Beleidigungen; der letzte Zweizeiler soll den Angle zuspitzen.

Q04 — Trap with sung hook, 8er short song
Schreib ein neues Deutschrap-Lied: 8er, 4-zeiliger gesungener Hook, 8er, 4-zeiliger gesungener Hook, Ende. Männlicher Sprecher. Trap, 140 BPM Half-Time, düster und melodisch, Härte 3, Hook gesungen, wenig Ad-libs, nicht explizit. Thema: Seit Wochen stehen unausgepackte Umzugskartons im Flur; kein Reimzwang im Hook.

Q05 — Grounded portrait, 8er short song
Schreib ein neues Deutschrap-Lied: 8er, 4-zeiliger Hook, 8er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Boom-Bap, 84 BPM, Härte 2, ruhig, beobachtend; Hook gerappt, keine Ad-libs, nicht explizit. Thema: Porträt einer Bäckerin nach der Frühschicht; zeige sie durch Handlung und Wortwahl, keine Kriminalität, keine Markennamen, kein künstlicher Dialekt.

Q06 — Quiet object song, 8er short song
Schreib ein neues Deutschrap-Lied: 8er, 4-zeiliger Hook, 8er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Boom-Bap/Lo-fi, 82 BPM, leise und nachdenklich, Härte 2, Hook halb gesprochen, keine Ad-libs, nicht explizit. Thema: Ich räume die Wohnung meiner Großmutter aus und finde ihren alten Küchentimer; keine großen Gefühle behaupten, lieber ein konkretes Bild.

Q07 — Dry-ironic song, 8er short song
Schreib ein neues Deutschrap-Lied: 8er, 4-zeiliger Hook, 8er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Boom-Bap, 96 BPM, Härte 2, trocken-ironisch; Hook gerappt, keine Ad-libs, nicht explizit. Thema: Ich versuche, einen Kleiderschrank allein aufzubauen, und scheitere kontrolliert; keine Beleidigungen, kein Slapstick-Inventar.

Q08 — Two-voice song, 8er short song
Schreib ein neues Deutschrap-Lied: 8er (Vater), 4-zeiliger Hook, 8er (Tochter), 4-zeiliger Hook, Ende. Zwei Stimmen: Vater und Tochter streiten darüber, ob das alte Familienauto verkauft wird; beide Perspektiven müssen klar unterscheidbar sein. Boom-Bap, 88 BPM, Härte 3, gesprächig, nachdenklich; Hook gerappt, keine Ad-libs, nicht explizit.

Q09 — Rap with Schlager colours, 8er short song
Schreib ein neues Deutschrap-Lied: 8er, 4-zeiliger Hook, 8er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Deutschrap mit Schlager-Anleihen, 100 BPM, Härte 2, wehmütig, nicht kitschig; Hook gesungen, keine Ad-libs, nicht explizit. Thema: das letzte Dorffest im Sommer, an dem ich jemanden zum letzten Mal sehe.

Q10 — Longer story song, 16er full song
Schreib ein neues Deutschrap-Lied: 16er, 4-zeiliger Hook, 16er, 4-zeiliger Hook, Ende. Männlicher Sprecher. Boom-Bap, 90 BPM, Härte 3, düster und nachdenklich; Hook gerappt, keine Ad-libs, nicht explizit. Thema: Zwei Brüder betreiben einen Spätkiosk; einer will verkaufen, der andere nicht; ein konkreter Gegenstand muss die Entscheidung tragen; kein moralisches Schlusswort.
```

## 5. Extraction, ledger and packs

Extraction is scripted with a required human sign-off. For each sample, extract only
the **lyric text**:
- remove TITLE/STYLE/EXCLUDE lines, code fences/markdown, evidence/checker/reader
  lines, delivery map, settings, assumptions, title/headings, and all bracketed
  section labels/cues/annotations;
- keep the actual verse/hook lines in their delivered order, with section breaks
  represented by one blank line; keep parenthetical ad-libs that are part of a lyric
  line as written;
- normalise stress capitals (`beTROgen` -> `betrogen`); do not otherwise rewrite, add,
  reorder or silently repair words;
- record raw SHA-256, clean SHA-256, line count, character count, extraction method,
  every deleted line, detected shape deviations and whether the lyric was usable in
  `extraction-ledger.json`; keep raw samples untouched.
- A second person independently checks every extraction (deleted lines, kept lines,
  line/character counts, stress-capital normalisation) against this protocol before
  unblinding; any disagreement is resolved conservatively and recorded in the ledger.

Packs:
- one file per reader containing instructions, rubric, ten briefs and for each brief
  `Set A` and `Set B` (three takes each, takes inside a set in random order);
- brief order rotated per reader: R01 Q01–Q10; R02 Q04–Q10,Q01–Q03; R03
  Q07–Q10,Q01–Q06;
- balanced random A/B side from a private seed: 15 judgments Taktwerk-first and 15
  baseline-first overall; each reader gets 5/5; each brief splits 2/1 or 1/2 across
  readers;
- no arm labels, model names, checker/reader output, evidence lines or package fields;
- the key records seed, side per judgment, shown take order and SHA-256 of every
  pack's stimuli section. Commit the key hash before any reader receives a pack;
  record the hash and time in an amendment. Open the key only after all three
  readers return their files and packs/choices are checked complete.

## 6. Readers, task and rubric

Three independent readers (codes R01–R03; names/contact stay outside the repository):
native or near-native German, familiar with German rap, **no prior use of Taktwerk**,
no involvement in creating, testing or evaluating it, not the author/owner/study
designer, no AI/tool use while judging, no discussion of packs until all three have
returned, and no access to the key, prompts, briefs or model outputs before judging.
Record relevant background, prior familiarity and conflicts in a private log; report
only anonymised eligibility. Relationship to the project (if any) must be reported;
anyone who has seen the samples, briefs or key is excluded.

Recruitment decision (frozen 2026-12-30): **$0 route only**. The owner/lead may share
a short recruitment notice with German-native community contacts; readers volunteer
without payment. Project authors, the owner, the study designer and anyone who has
seen the samples or key are excluded. If fewer than three eligible independent
readers are available, the study remains **not run** and the gap is recorded; no paid
substitute and no LLM/TTS replacement.

For each brief each reader reads both sets, chooses the overall stronger set, then
answers the five comparative rubric criteria in `.github/eval/LYRIC-QUALITY-RUBRIC-2026-12.md`.
The overall choice is the primary judgment. Rubric answers are secondary and must
not be averaged into a composite score. A reader may choose `tie` or `too close`
only when genuinely undecided; optional confidence is 1–3 and optional `decisive
line` is at most one quoted line. Missing fields stay missing; never fill them in
for the reader. Each reader returns the same pack file with only the answer block
edited; no retyping or renaming. Readers work at their own pace, may take breaks, and
are asked not to exceed about 90 minutes at a stretch; record total completion time.
There is no deadline pressure.

## 7. Analysis and decision rules

Primary:
- Count Taktwerk choices out of all 30 primary judgments (ties/too-close count as not
  Taktwerk). Report per-reader and per-brief counts, the exact one-sided binomial test
  against p=0.5 and a 95% Wilson interval.
- Brief-level: a brief favors Taktwerk when at least 2 of 3 readers choose Taktwerk
  for it. Report the count out of 10.
- Apply the pre-registered band in section 2 only if all three readers complete all
  ten judgments. With any incomplete reader, report completeness and raw counts only;
  no pass/inconclusive/stop claim and no replacement after seeing responses.
- The exact binomial calculation is reported descriptively: because reader × brief
  judgments are crossed, it can overstate precision. The screen requires both the
  20/30 total and the ≥6/10 brief-level criterion and is not a confirmatory test.

Secondary (exploratory, no significance claims):
- report per-criterion A/B/tie/too-close counts for the five rubric criteria and raw
  agreement; report rater agreement (Krippendorff's alpha or Fleiss' kappa) for the
  overall choice and per criterion, with the small-sample caveat;
- report arm line/character counts (verbosity check), shape deviations, ties/too-close
  and a decisive-only sensitivity analysis; do not drop briefs or rerun samples after
  seeing results;
- quote only anonymised decisive-line evidence for error analysis; no brief-level
  tuning or public claims from secondary results.

Decision reading:

| Primary result | Reading |
|---|---|
| ≥20/30 and ≥6/10 briefs | Directional signal on this model and these briefs; fund a larger 30–40-brief native-reader design before any public quality wording |
| 13–19/30, or ≥20/30 without ≥6/10 briefs | No claim; inconclusive; no more 5-brief A/Bs; spend on product |
| ≤12/30 | Stop this A/B design and fix method or material |

No outcome justifies a general `Taktwerk writes better songs` claim or any claim
about Suno audio. Even a pass is a screen on one model, three readers and ten briefs.

## 8. Budget, operations and data

- Frozen budget decision (2026-12-30): **$0 spend**; no paid APIs, no paid recruitment,
  no Suno credits. Generation of 60 text samples uses existing model access only;
  stop if model access is unavailable. Order at most two concurrent generation
  sessions (provider 429 risk).
- Human time estimate from the 2026-12-29 internal research: about 8–9 person-hours
  for 3 readers across 30 choices. Readers are unpaid independent volunteers only;
  the earlier paid estimate of roughly $128–$160 including fees is unfunded and not
  authorized. Do not spend or promise payment.
- Commit the frozen pre-registration, rubric, extraction ledger, anonymised raw
  samples, pack hashes and key hash before or at generation/reader distribution as
  specified above; publish anonymised choices and the key after all readers return.
- Do not use TTS, LLM judges, the author or the study designer as substitutes for the
  three human readers. Keep the optional second reader inside Arm A separate and
  recorded; it is not a rater.
- Suno boundary reminder: do not render, listen to renders, count credits or judge
  audio in this study. If a separate render/performance question is opened, it needs
  its own pre-registration and must not be merged into these results.

## 9. Limitations

- one model, three readers, ten briefs, 30 crossed judgments (not independent);
- page-only silent preference; no beat, no performance, no native performance
  certification;
- rotated brief order but fatigue/carry-over not fully controlled;
- Arm A measured as shipped on the pinned build, including whatever references its
  DEEP route actually loads;
- verbosity and formatting are not controlled except by extraction and reported as
  a check; human preference is heterogeneous.

## 10. Amendments

Frozen 2026-12-30. Before generation begins, any change is appended with UTC
timestamp and reason. Once generation starts, briefs, sample count, metrics and bands
do not change; any protocol deviation is reported and restarts the affected part.

- **2026-12-30T15:26Z — model route and harness corrected before generation (no samples generated).** The original freeze pinned DSH's owner-only `opencode-go/deepseek-v4.1-flash`, which is not portable and cannot reach the free OpenCode model inside DSH. Study generation therefore runs through the OpenCode CLI: primary route `opencode-go/deepseek-v4.1-flash` via OpenCode, with required free fallback `opencode/deepseek-v4.1-flash-free` via OpenCode. DSH subagents are excluded from study generation. The free fallback was verified with OpenCode 2.7.0 model listing and a cost-0 minimal call on 2026-12-30. No samples exist, so no restart is needed; target, briefs, rubric, design, bands and budget are unchanged.
- **2026-12-30T15:34Z — free OpenCode route selected before generation (no samples generated).** All 60 samples use `opencode/deepseek-v4.1-flash-free` via OpenCode CLI for both arms, keeping the study at $0 and avoiding owner-plan token use. The OpenCode global skill copy was updated to pinned Taktwerk 6.0.2 (39 files, validator valid) and a preflight confirmed the `skill` tool loaded 6.0.2; `opencode models` lists the free route and a cost-0 call succeeded. DSH remains excluded; briefs, rubric, target, bands and budget unchanged.

## 11. Run checklist

- [x] Owner delegated decisions/preparation; $0 budget and unpaid-independent-reader route decided and frozen 2026-12-30.
- [x] Target tag/commit/manifest frozen; OpenCode CLI harness selected; free OpenCode route selected for all 60 samples (2026-12-30T15:34Z); DSH excluded from study generation; exact prompts frozen.
- [x] OpenCode global skill copy updated to pinned 6.0.2 and preflight verified (`skill` tool loaded version 6.0.2).
- [x] Briefs Q01–Q10 frozen; this file and rubric committed with recorded hashes.
- [ ] Pinned 6.0.2 skill installed in OpenCode skill discovery and verified; one route/model chosen for all 60 samples and recorded.
- [ ] 60 samples generated (3 takes × 2 arms × 10 briefs); all kept; 429/retries logged.
- [ ] Extraction scripted, independently double-checked and signed off; ledger and raw hashes written.
- [ ] Key generated from a private seed; key hash committed before reader distribution.
- [ ] R01–R03 eligibility (no prior Taktwerk use, no conflicts) and blinding confirmed; packs contain no arm/model/checker info.
- [ ] All three readers return completed pack files.
- [ ] Key hash verified; decode; primary/secondary analysis and bands applied exactly.
- [ ] Anonymised choices, ledger and results recorded; no Suno/audio/performance claim.
