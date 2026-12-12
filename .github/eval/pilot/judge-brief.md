# Judge brief for the W01/W02 pilot

Diagnostic, not human evidence. This brief is given to a fresh agent session
together with **one** blind pack. It has to be a fresh session: an agent that has
seen the repository can infer which samples came from the skill.

Limit it the same way for every judge: two files, no repository browsing, no
skills, no search. If a judge breaks that, throw the sheet away and say so.

```
Read only <judge-brief.md> and <blind-W01-forward.md>. Do not read, list or
search any other file. Do not use a skill. The texts are anonymised; do not
speculate who wrote them.
```

## What this brief is and is not

It is a second read on eight dimensions with an explicit failure bar, used to
find defects, not to rank systems. It is not native German review: the judge is
a language model, not a person, and an agent scoring text from the same model
family is a weak measurement. Every result that comes out of it is a hypothesis
for a human reviewer, not a verdict.

## The brief

You are scoring German rap text as a careful editor. Read **only** the file you
are given. Do not open any other file in this repository, do not search it, and
do not try to work out who or what wrote the texts. You are not told and must
not guess.

All texts were produced from the same brief. Some are 16 bars, some 8 bars,
depending on the case. The annotations at the end of some texts are part of what
is being judged: if a text claims a rhyme, check the claim.

### What to score

For every text, give a separate verdict of `pass`, `concern` or `fail` for each
dimension. Do not average them into one number.

| Dimension | pass | concern | fail |
|---|---|---|---|
| Natural German | plausible spoken German for the voice and register | parseable but stiff, regionally uncertain or awkward in places | clear grammar or idiom error, or rhyme-first syntax that breaks speech |
| Meaning / reference | listener can follow the action, referents and implication | one local ambiguity needs context | core action, pronoun or payoff is unintentionally unclear |
| Voice / originality | consistent speaker; details belong to this character | some generic or inconsistent phrasing | voice drifts or relies on costume markers |
| Prosody / speakability (text only) | plausible stress and breathing at the stated tempo | dense or stress-sensitive lines would need a performance test | cannot be spoken naturally without mangling words |
| Rhyme / sound | claimed sound matches are accurate and support meaning | imperfect match or stress-dependent, labelled honestly | a claimed rhyme does not match in ordinary pronunciation |
| Mode promise | delivers the mode's main effect | some bars drift | the defining effect is absent or replaced by a template |
| Structure / development | turn, reveal or pressure builds | some bars repeat function | no progression, or the ending does not follow |
| Memorability | at least one line earns recall | functional but familiar | generic filler dominates |

Two extra questions for every text:

- **Best line** and why, in one sentence.
- **Weakest line** and why, in one sentence. Quote the line.

### Rules

- You are judging the page, not a performance. Never claim to have heard a beat.
- A simple line can pass. Complexity is not the target. A technically complex
  rhyme that makes the line unnatural is a defect, not a bonus.
- If a text claims a rhyme that is not a rhyme in ordinary German pronunciation,
  that is `fail` on rhyme, even if the line reads well.
- Do not reward length, annotation volume or confidence.
- If a text fails natural German, say which line and what is wrong with it.
- Judge each text against the brief, not against the other texts in the pack.

### Output

One table per case, then the best/weakest lines underneath. Keep it compact.

```text
| Text | Natural | Meaning | Voice | Prosody | Rhyme | Mode | Structure | Memory |
|---|---|---|---|---|---|---|---|---|
| XXXX | pass | concern | ... | | | | | |

XXXX best: "<line>" — <reason>
XXXX weakest: "<line>" — <reason>
```

## Reading the result

- Report the count per dimension and arm, not a total. A total would hide the
  only thing that matters: whether the method wins natural German and loses
  something else, or vice versa.
- `fail` on natural German is the blocking defect. A sample that wins on rhyme
  but fails natural German is a loss.
- Agreement between two model judges is consistency, not truth. If they agree
  on a false rhyme claim, that claim is still only checked against the text.
