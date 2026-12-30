# Lyric quality rubric — written German rap (text-only pilot, December 2026)

**Status:** FROZEN 2026-12-30 companion to [`LYRIC-QUALITY-PREREG-2026-12.md`](LYRIC-QUALITY-PREREG-2026-12.md)
(hash recorded in `README.md`). Not validated, not run. For the three independent
readers of the text-only pilot only; do not use as a general quality score.

## Scope — judge the written lyric, not Suno

You are judging **written German rap lyrics** and nothing else. Taktwerk prepares the
written package; Suno is a separate downstream service and cannot be controlled by
the writer or the skill. Do not imagine or judge a Suno render, a beat, a voice, a mix,
a sung performance or an audio take. A weak Suno render is not a lyric failure; a
good render is not lyric evidence. Read the text on the page, in your head, as a
native German speaker familiar with rap. Work at your own pace; take breaks when you
need them, and do not rush.

Do not judge STYLE or EXCLUDE fields, checker output, package formatting, title
format or evidence lines; those are outside this rubric. Do not reward length or
punish brevity by itself. Do not use AI or any tool while judging.

## Task per brief

For each brief you receive two anonymous sets, `Set A` and `Set B`; each set contains
three takes written for the same brief. Read all six takes, then:

1. Choose the **stronger written lyric set overall** for this brief:
   `A / B / tie / too close`. Taktwerk-arm side is hidden and randomised; `A` and `B`
   do not mean any particular version. Use `tie` or `too close` only if you genuinely
   cannot separate them; otherwise choose one.
2. Answer the five comparative criteria below separately, each with
   `A / B / tie / too close`. Do not average them into a total score. A set can win
   the overall choice while losing an individual criterion. Do not go back and change
   your overall choice to make it match the criteria; criteria may legitimately disagree.
3. Optionally give a confidence 1–3 on the overall choice and quote at most one
   decisive lyric line (no title, no model/arm name).

The overall preference is the primary judgment. The criteria are diagnostic and
exploratory; they do not override your overall judgment.

## The five criteria

### 1. German naturalness and voice

Does this read like German a strong rap writer would actually say, with a consistent
speaker and register? Consider grammar and case government, natural word order and
collocations, particles and contractions, idiom, line-to-line syntax, and whether the
contractions belong to this voice. Deliberate regional colour or stylisation is not
an error when the brief asks for it; inconsistent costume is. Ask: **would a native
speaker wince, or nod?**

- Stronger: idiomatic, speakable German; consistent register and persona; natural
  contractions; syntax serves the voice.
- Weaker: translated-sounding or calqued phrasing, stiff or unnatural word order,
  case/preposition/verb errors, forced rhyme syntax, inconsistent slang or dialect
  costume, slippage between speakers.

### 2. Prosody and rhyme on paper

Judge what the text itself shows about stress, breath and rhyme. This is **not** a
judgement of beat placement or a performance you cannot hear. Consider whether
lexical word stress survives the phrasing, whether lines have room to breathe, whether
line endings and internal rhymes sound like rhymes from the stressed vowel onward,
whether multi-syllable rhymes are real rather than suffix echoes or stem repeats, and
whether natural sentence stress supports the emphatic words.

- Stronger: stress patterns that follow the spoken words; controlled line lengths and
  breath points; rhymes that land on meaningful words and are honestly exact, near,
  assonant or absent as intended; rhythm that varies with the meaning.
- Weaker: stress forced onto the wrong syllable, filler syllables to fill the bar,
  breathless lines, rhyme chosen before meaning, false labels (an assonance or suffix
  ending passed off as exact), monotonous line lengths, forced word order at a line end.

### 3. Imagery and freshness (anti-slop)

Does the lyric show concrete things, actions and situations rather than label
feelings? Are the details earned and specific to this speaker, or interchangeable
stock material? Judge **clichéd use**, not vocabulary bans: a literal kitchen fire,
hospital monitor, night shift or rain is not slop; using `Feuer` to mean passion is.
This rubric never asks you to remove a concrete topic noun merely because it appears
in any slop example list.

- Stronger: observed details that a camera could film and that carry meaning; fresh
  images or plain exact words; specificity that belongs to this scene; restraint.
- Weaker: abstract noun stacks, generic mood labels, stock phrases used as emotional
  shorthand, forced profundity, a list of props that never does anything, an image
  that explains itself.

### 4. Structure, hook and payoff

Does the requested shape hold, and does each section do a job? Consider whether the
hook is a repeatable claim or image rather than a plot summary or receipt, whether the
verses develop or escalate instead of restating, whether the turn or reveal lands,
and whether the ending stops at the right moment. Respect the brief's requested
sections; do not reward an unrequested Outro, Bridge or other added section, and do
not punish a requested section.

- Stronger: a hook you could remember and say again; distinct sections with a change
  in stakes, knowledge, role or energy; a payoff prepared by earlier lines; an ending
  with weight.
- Weaker: hook that merely summarises the plot or repeats the title without a claim;
  verses that paraphrase each other; an unearned twist or moral; a long wind-down after
  the real ending; added sections the brief did not ask for.

### 5. Brief fit and constraints

Does the lyric satisfy the actual brief? Check topic and who speaks to whom, requested
sections and approximate length, genre/tempo/feeling as reflected in wording and
delivery cues (not merely in a style field outside the lyric), hook sung or rapped,
ad-libs requested or forbidden, language, required details, explicit-language setting
and any prohibition. Judge only constraints the brief states; do not invent extra
requests or penalise choices the brief left open.

- Stronger: the lyric clearly serves the requested scenario, shape, voice, length and
  constraints without becoming a checklist; no unrequested extra section.
- Weaker: wrong topic, speaker or POV drift, missing required detail, forbidden
  element present, wrong shape or length, added unrequested section, or a lyric that
  ignores the emotional/tone request.

## Answer block per brief

Return the pack file with only the answer block edited, in this exact form:

```text
Q01 overall: A / B / tie / too close
Q01 confidence: 1-3 (optional)
Q01 naturalness: A / B / tie / too close
Q01 prosody: A / B / tie / too close
Q01 imagery: A / B / tie / too close
Q01 structure: A / B / tie / too close
Q01 brief_fit: A / B / tie / too close
Q01 decisive line: (optional, max one lyric line)
```

Repeat for Q02–Q10 in the order of your pack. Replace only the `_` placeholders and
leave everything else unchanged. If you leave a field blank, it stays missing; do not
let anyone fill it in for you. Do not discuss the packs with other readers until all
three have returned.

## Reminders

- Judge the written set of three takes as a whole, not the single best line in it.
- `clean` mechanics from any checker and the absence of warnings are not quality.
- Do not award points for paragraph length, markdown, extra titles, a style prompt,
  fake dialect, or references to the brief's wording.
- A text may be simple rather than ornate and still be the stronger written rap.
- If you cannot judge a criterion (for example, a criterion you cannot assess from
  the page), answer `too close` or leave an explanatory note; do not guess a score.
