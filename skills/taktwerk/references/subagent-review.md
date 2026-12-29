# Second reader

A fresh-context subagent is an **optional DEEP tool**: a second pair of eyes for
a text that feels uncertain or risky, a review/audit, an explicit request, or a
render about to be paid for. It is not a judge and not a native ear. A good,
clear DEEP text may be delivered without one — say `second reader skipped:
<reason>` in the evidence line instead of staying silent.

QUICK runs no subagent. Do not start a reader for a normal verse, 16er, hook or
straightforward rewrite, and do not turn a QUICK request into a DEEP workflow
just to obtain one. When your host offers a choice of model, use a different
model family for the reader. If you run one, do it on the checker-clean
candidate text before delivery. If the host has no subagent, a run errors out,
or a completed reply is truncated and lacks `VERDICT`, follow the
partial-response rule below (one resend request to the same reader), then use
the Hosts fallback and disclose it in the evidence line — a stated skip, not a
silent one.

## Contents

Why a fresh context · When to run it · What to pass · The prompt · How to use the answer
· Hosts · Limits

## Why a fresh context

The writer has already decided what the lines mean. A fresh context has not, so
it can catch the line that explains the image, the hook that only repeats the
title, the objective that arrives late, or the detail that is stock. It can also
be wrong. Treat its verdict as a diagnosis, not a score.

## When to run it

- A DEEP new song whose text still feels risky, dense or uncertain — run on the
  checker-clean candidate before delivery.
- A DEEP review, audit or benchmark of a finished text, or a render the user is
  about to pay for.
- An explicit second opinion the user asked for, or an L2/L3 rewrite where the
  request is already DEEP or the user asked for a check before the result.
- **Not required** for every DEEP song. For a clear, good text, skip it, do the
  checker and your own diagnosis, and record `second reader skipped: <reason>`.
- Not for a QUICK draft (including a direct fragment request — hook, verse,
  16er, chorus — which goes QUICK without the mode line or wizard), a one-line
  question or a title list. For an eight-bar rap draft, use the five-pass
  review in `rap.md` §10 first; the reader attaches to the full DEEP package,
  not to fragments.
- Edits after the reader: re-run the checker at minimum, and the reader again
  if the hook or shape changed — or disclose the post-reader edits in the
  evidence line. A verdict on an intermediate draft does not cover the
  delivered text.

## What to pass

Pass only:

1. The brief: who sings, to whom, frame, genre and tempo, language, length, the
   one number, the real detail, and the writer's intended delivery map
   (section pockets/energy/emotion and contractions) if one exists.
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

Read the text once as a listener, once as an editor. Judge the hook: a claim
or image that survives repetition, or the premise/title restated? For each
stanza: what changes (want, stakes, knowledge, role)? Flag filler stanzas,
event lists without escalation, and props or details that are introduced
and never paid off. For German rap, inspect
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
phrase boundaries, syntax, breath, natural speech contractions (`geh'n`,
`hab'`, `auf'm` — plausible for this speaker and consistent, or forced /
missing / dialect costume) and the intended pocket, but do not claim to hear
beat placement or delivery from text alone.

Also run the delivery pass from `delivery.md` on paper: does the song/section
have a pocket and energy, at least one deliberate contrast or development, a
clear emphasis in each bar, a concrete emotional direction rather than a mood
label, a place to breathe, and section cues that agree with STYLE? Flag a
single flat flow, an all-CAPS wall, contradictory cues, missing breath room,
or an emotional colour that never changes. Judge the written plan only; you
cannot hear whether the voice lands it.

Write the verdict in the language of the lyrics (German text → German
verdict; the field labels below may stay English). A verdict in another
language loses the idiom judgement it exists for.

Return exactly:

VERDICT: SHIP / REVISE / REJECT (one line)
HARD ERRORS: only clear factual, grammatical or structural breaks
GERMAN IDIOM RISKS: line N — phrase; why it may sound unnatural / regional / deliberate / uncertain
RHYME MAP: line pairs — audible pattern or UNKNOWN; do not certify from spelling
FLOW / PERFORMANCE RISKS: line N — likely stress, breath, phrase or density issue; whole-section — monotone pocket, flat energy/emotion, absent or overdone contractions, contradictory cues if present
HOOK & SHAPE: hook verdict (claim/image vs premise repetition); per-stanza change; unpaid props/details — or NONE
HIGHEST-IMPACT FIXES (up to three; NONE if there are no genuine repairs):
1. line N — highest-impact repair and reason
2. line N — next repair and reason (only if real)
3. line N — next repair and reason (only if real)
ONE LINE THAT WORKS: line N — one sentence why
NEEDS A SOURCE OR NATIVE EAR: facts, regional idiom, pronunciation, accent
CANNOT JUDGE FROM TEXT: actual stress realisation, pocket, timing, breath, rhyme in the take

If a section does not apply, write NONE. Do not invent a defect to fill a field.
A deliberate deviation is not an error merely because it breaks a default.
Do not rewrite a line or give a score. If it is good, say SHIP and stop. If
there are no genuine repairs, write `HIGHEST-IMPACT FIXES: NONE` — fewer than
three (including zero) is valid. Keep the report compact; never omit
`VERDICT`, `HARD ERRORS` or `HIGHEST-IMPACT FIXES`.
```

## How to use the answer

- **Partial reply / truncation.** A completed child message that lacks
  `VERDICT` (for example, only the last fields arrived because the host or
  provider truncated it) is **pending**, neither SHIP nor skipped. Ask the same
  subagent once to resend the report with every field, starting with
  `VERDICT`, `HARD ERRORS`, `HIGHEST-IMPACT FIXES`; do not deliver while waiting.
  If the resend still lacks `VERDICT`, disclose
  `second reader skipped: truncated response` and use the Hosts fallback. A
  provider error with no reply (e.g. "Provider blocked the response") is a host
  failure, not a verdict; retry once in a fresh subagent if available, else use
  the fallback with the reason.
- Fix the hard errors.
- For each reported fix, diagnose before editing. The reader may be
  wrong; it has no beat and no native ear.
- If it returns a full rewrite, discard it and ask for line numbers again. A
  rewrite hides the diagnosis and breaks the no-silent-rewrite promise.
- If it says SHIP, still finish the DEEP mechanics you started, read the text
  aloud, and still get a native ear for pronunciation.
- Report the verdict and what you rejected.
- The scope is not yours to narrow: a reader briefed only on language, wit or
  grammar, capped ("at most N pairs", "max 3 flat lines"), or run on an
  intermediate draft you then substantially edit does not count as the DEEP
  second look. Use the prompt above, in full, on the checker-clean text — or
  disclose the deviation in the evidence line.
- **If you run a reader, no pending delivery.** Do not present a DEEP package
  as finished while the reader is still running, and do not end the turn with
  "läuft noch"/"still running" or promise a verdict later. Wait for the
  reader's result in the task; if a complete-looking reply lacks `VERDICT`, use
  the partial-reply rule above first; if no `VERDICT` arrives after that retry
  or the host cannot wait, treat the second look as skipped, use the Hosts
  fallback below where it fits, and write `second reader skipped: <reason>` in
  the evidence line. A late verdict after delivery is a follow-up, not the
  pre-delivery read.

## Hosts

- If your client provides a subagent or task tool with a fresh child context,
  use it with the prompt above. Common examples are OpenCode's `subagent` tool
  and Claude Code's Task tool; other clients may name it differently.
- If it does not, run the same prompt in a separate conversation. The reviewer
  must be fresh: a reused session that already saw the draft or your reasoning
  is not a second reader.
- No subagent, provider error, or still no verdict after the one partial-reply
  resend: run the same prompt in a separate conversation, or use the diagnosis
  order in `review.md` §2 and the keep-list in §5, and say which one you did.

## Limits

This is practice, not a measured quality gain. Two passes of the same model can
share blind spots; two models agreeing is not a native ear. A text-only reviewer
can flag likely German idiom and rhyme risks, but cannot certify regional
naturalness, performed rhyme, stress, pocket, pronunciation or whether a take
sounds good. Use independent native German rap listeners for those judgements.
