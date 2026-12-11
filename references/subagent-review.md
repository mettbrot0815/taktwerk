# Second reader

A fresh-context subagent is the last text check before a lyric goes to Suno. It
is a second pair of eyes, not a judge and not a native ear.

## Why a fresh context

The writer has already decided what the lines mean. A fresh context has not, so
it can catch the line that explains the image, the hook that only repeats the
title, the objective that arrives late, or the detail that is stock. It can also
be wrong. Treat its verdict as a diagnosis, not a score.

## When to run it

- Every finished song before the user spends credits.
- Every L2 or L3 rewrite before you show the result.
- Not for a one-line question or a title list. For an eight-bar rap draft, use
  the five-pass review in `rap.md` §10 first; a second reader is optional.

## What to pass

Pass only:

1. The brief: who sings, to whom, frame, genre and tempo, language, length, the
   one number, the real detail.
2. The exact text: `TITLE / STYLE / EXCLUDE / lyrics`.
3. The checker output, not your summary of it.
4. The mode for rap: battle, storytelling, street, trap.
5. The edit level and what must survive verbatim.

Do not pass your own diagnosis, the lines you are proud of, or the changes you
already plan. That anchors the reader.

## The prompt

```text
You are a hostile second reader for a lyric. You have not seen the writer's
reasoning. Diagnose; do not rewrite.

BRIEF:
...

MODE / GENRE:
...

MUST SURVIVE:
...

CHECKER OUTPUT:
...

Read the text once as a listener, once as an editor. For German rap, inspect
the actual spoken language, not only spelling or grammatical acceptability.
Check case and verb government, collocations, word order, particles, register,
regional vocabulary and whether the speaker would plausibly use the phrase.
Treat dialect and deliberate stylisation as context-dependent; do not label an
unfamiliar variety an error.

For each rhyme block, inspect the spoken ending from its last stressed nucleus
through the coda. Mark the intended relationship as exact, near, assonance,
homophone/wordplay or unknown. Do not infer a rhyme from spelling. If you have
not heard the intended accent or used a pronunciation source, say so. For
multis, note which additional stressed sound groups correspond. For flow, check
phrase boundaries, syntax, breath and the intended pocket, but do not claim to
hear beat placement or delivery from text alone.

Return exactly:

VERDICT: SHIP / REVISE / REJECT (one line)
HARD ERRORS: only clear factual, grammatical or structural breaks
GERMAN IDIOM RISKS: line N — phrase; why it may sound unnatural / regional / deliberate / uncertain
RHYME MAP: line pairs — audible pattern or UNKNOWN; do not certify from spelling
FLOW / PERFORMANCE RISKS: line N — likely stress, breath, phrase or density issue
FIRST THREE FIXES:
1. line N — highest-impact repair and reason
2. line N — next repair and reason
3. line N — next repair and reason
ONE LINE THAT WORKS: line N — one sentence why
NEEDS A SOURCE OR NATIVE EAR: facts, regional idiom, pronunciation, accent
CANNOT JUDGE FROM TEXT: actual stress realisation, pocket, timing, breath, rhyme in the take

If a section does not apply, write NONE. Do not invent a defect to fill a field.
A deliberate deviation is not an error merely because it breaks a default.
Do not rewrite a line or give a score. If it is good, say SHIP and stop.
```

## How to use the answer

- Fix the hard errors.
- For each of the three failures, diagnose before editing. The reader may be
  wrong; it has no beat and no native ear.
- If it returns a full rewrite, discard it and ask for line numbers again. A
  rewrite hides the diagnosis and breaks the no-silent-rewrite promise.
- If it says SHIP, still run the checker, still read the text aloud, and still
  get a native ear for pronunciation.
- Report the verdict and what you rejected.

## Hosts

- OpenCode: the `subagent` tool, with a fresh child session.
- Claude Code: the Task tool.
- Codex, Cursor, Gemini CLI and others: use a fresh-context reviewer if the host
  has one.
- No subagent: run the same prompt in a separate conversation, or use the
  diagnosis order in `review.md` §2 and the keep-list in §5, and say which one
  you did.

## Limits

This is practice, not a measured quality gain. Two passes of the same model can
share blind spots; two models agreeing is not a native ear. A text-only reviewer
can flag likely German idiom and rhyme risks, but cannot certify regional
naturalness, performed rhyme, stress, pocket, pronunciation or whether a take
sounds good. Use independent native German rap listeners for those judgements.
