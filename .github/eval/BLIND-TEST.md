# Blind evaluation: Taktwerk vs a plain prompt

The question is whether Taktwerk improves German rap text, not whether a
reviewer likes one particular subject or style. Text quality and rendered
performance are separate outcomes and must be recorded separately.

## 1. Pre-register the comparison

Before generation, write down:

- One brief with speaker, scene, objective, mode, BPM, target length and any
  factual constraints.
- The model, date, host, account plan/tier (Free, Pro, Premier or Platinum),
  temperature/settings (where exposed), and whether tools are available.
- The requested edit level and whether the output is a verse, hook or full song.

Use at least two different briefs before drawing a general conclusion. One
pair is a pilot, not evidence that the method wins.

## 2. Create the pair

- A: write with Taktwerk loaded and use its documented workflow.
- B: use the same model with a plain prompt that does not see this repository.
  Do not cripple the baseline: give it the same brief, length and creative
  freedom, but no Taktwerk rules or references.
- Use the same model, account tier and generation settings for A and B. Generate
  them in fresh, comparable sessions. Record any deviation.
- A Free-plan comparison is valid in its own right: run both A and B on Free and
  judge the resulting text/audio under those same conditions. Do not compare a
  Free Taktwerk render against a paid-plan baseline and attribute the difference
  to the writing method. Treat another plan as a separate experiment.
- Do not let either writer see the other output.
- Remove titles, labels, metadata and tool artefacts. Give the pair random
  identifiers and randomise presentation order for each listener.

Do not train the baseline on the skill, and do not silently give Taktwerk a
longer brief. The only intended difference is the method.

## 3. Text reviewers

Use at least three independent reviewers:

1. An active German rap listener who can judge scene/register.
2. A German-language writer, rapper or editor.
3. A native German speaker outside the writing process.

Where possible, include different DACH language backgrounds relevant to the
brief. No reviewer should have watched either generation or know which text is
A. Ask reviewers to read both aloud before scoring. A printed score must not
pretend to measure a beat performance.

## 4. Text scorecard

Score each category from 1 to 5. Use whole numbers. The weights below are this
project's evaluation design, not an industry standard.

| Criterion | Weight | 1 — fails | 3 — usable | 5 — exceptional |
|---|---:|---|---|---|
| Natural German and register | 25% | Calques, wrong case/idiom, borrowed voice | Mostly idiomatic; a few stiff or regionally odd lines | Sounds like a believable speaker in the chosen region and register |
| Speakability / lexical stress | 25% | Frequent stress collisions, breathless or unsayable lines | Mostly speakable; some stress-sensitive phrases need edits | Natural spoken phrasing, plausible lexical stress and manageable breath groups; no claim about beat placement |
| Originality and specificity | 20% | Generic claims and interchangeable images | Some memorable, grounded details | Details belong to this character and move the scene or argument |
| Rhyme craft | 15% | Forced, false or meaning-led-by-rhyme | Coherent scheme with some weak or predictable matches | Multis/internal/split rhymes support meaning and land on audible stresses |
| Structure and payoff | 10% | No progression or earned ending | Clear shape, uneven development | Objective, turn and payoff feel inevitable but not predictable |
| Grammar and spelling | 5% | Errors repeatedly interrupt meaning | Mostly correct; small slips | Correct and controlled without flattening voice |

For every score below 3 or above 4, ask for a line number and a short reason.
Do not score rhyme from spelling alone: ask the reviewer to say the candidate
pair aloud. A technically complex rhyme that makes the line unnatural should
lose, not gain, points.

Calculate the weighted mean for each text and the paired difference by
criterion. Also record forced preference (A / B / tie) and the two strongest
and weakest lines, without storing full lyrics in the public repository. Label
this a text-only score. Rap pocket, timing, syncopation and beat fit belong only
to the optional rendered-audio comparison or a separately documented live
performance test.

## 5. Optional rendered-audio comparison

Do this only when credits and consent permit. Text performance cannot be
certified by a page.

- Render both lyrics with the same model, style brief, tempo, section structure,
  and number of generations. Keep the beat/arrangement as similar as the tool
  permits; record every deviation.
- Give reviewers anonymous audio IDs. Do not show the source lyric or identify
  which writing method produced the take until their scores are locked.
- Score each take independently, then compare the paired results. Do not select
  one lucky take from A and the worst take from B. Keep all takes or use the
  same pre-declared selection rule for both.

| Audio criterion | What to listen for |
|---|---|
| German pronunciation | Vowels, consonants, compounds, final devoicing, names and regional diction |
| Lexical stress / beat fit | Word stress remains audible; displacement sounds intentional, not like stress was moved to rescue a rhyme |
| Pocket and timing | Subdivision, syncopation, laid-back/ahead placement, line endings and transitions |
| Breath and intelligibility | Can the words be understood at performance speed without clipping or gasping? |
| Character and delivery | Does the voice fit the speaker, mode and emotional turn? |

Record audio scores separately from text scores. Suno take variance is part of
the result, not a reason to cherry-pick.

## 6. Interpretation

A useful signal requires:

- At least two briefs, three independent listeners and a blind presentation.
- A higher weighted text score for Taktwerk on both briefs, or a mixed result
  clearly reported as such.
- No major regression in natural German or prosody hidden by high rhyme scores.
- Line-level reasons that can be converted into a rule, an example or a test.

Do not call a single majority preference a win. Report the sample, score
distribution, tie rate, brief/model conditions and limitations. A small panel
is directional evidence, not proof of superiority.

## 7. Record

| Date | Model / host / plan | Brief ID | Reviewers | Text score A/B | Preference | Audio tested? | Notes |
|---|---|---|---:|---:|---|---|---|
| | | | | | | | |

Keep scores and anonymised brief IDs, not complete lyrics or private source
material. Obtain permission before sharing reviewer comments.

## Limits

This test measures a particular model, prompt, version and reviewer sample. It
does not establish that Taktwerk is better for every German rap mode, every
regional voice or every performer. Re-run after major changes to rap.md,
check_song.py, rhyme_lab.py or flow_check.py.
