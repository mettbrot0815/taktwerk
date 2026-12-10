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
- Not for a one-line question, a title list or an eight-bar draft; use the
  diagnosis order in `review.md` §2.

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

Read the text once as a listener, once as an editor. Return exactly:

VERDICT: SHIP / REVISE / REJECT (one line)
HARD ERRORS: only from the checker or a clear factual/structural break
FIRST THREE FAILURES:
1. line N — one sentence why
2. line N — one sentence why
3. line N — one sentence why
ONE LINE THAT WORKS: line N — one sentence why
NEEDS A SOURCE OR A NATIVE EAR: numbers, claims, names, pronunciation
CANNOT JUDGE FROM TEXT: stress, rhyme, take, accent

Do not rewrite a line. Do not give a score. If it is good, say SHIP and stop.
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
share blind spots; two models agreeing is not a native ear. It catches
over-explanation, stock detail and late objectives better than it catches
pronunciation, stress or whether a take sounds good.
