# Independent repeatability pre-registration (2026-12-26)

**Status: COMPLETE — BORDERLINE (preferred Take 1).**

On 2026-12-26 at ~01:58 local (00:58 UTC) the owner confirmed the inputs below:
an eligible independent listener (identity and contact stay owner-side and are
not named in this repository), a fresh budget cap of at most **20 credits**
with one controlled v6.1 standard job = 2 takes = 10 credits first, and the
frozen owner-side package recorded in the outcome log.

One controlled job then ran on 2026-12-26 at ~01:06–01:07 UTC: exactly one
Custom `audio-create` on v6.1 standard, 10 credits spent (no retry, Max Mode,
download or second job); both takes completed; stored title, STYLE, EXCLUDE,
lyrics, model and controls matched the canonical fields with **0 deviations**
before title edits, and the title edits (`Hinterhof Clip 1` / `Hinterhof Clip 2`)
were read back. Both links and the fixed questions were handed to the
owner-side listener connection at 01:08:44 UTC with no preference disclosed.
The independent listener returned: Q1 ja, Q2 ja, Q3 vielleicht, preferred
**Take 1**, a positive overall impression and two lines flagged as
linguistically unusual. Under the fixed scoring no take was reported as a
full PASS; preferred Take 1 meets Q1 ja + Q2 ja + Q3 vielleicht, so the song
is **BORDERLINE**. Q1–Q3 were returned as one set and recorded against
preferred Take 1; Take 2 was not separately rated (recorded as a measurement
limitation). No second job was run; 10 credits were spent within the
20-credit cap. The confirmation authorizes only this pre-registered test.

The two inputs confirmed before any generation:

1. **An eligible independent listener** — a German-speaking adult who was not
   part of the 2026-12-25 build, has not heard its two finished songs and has
   not followed the prompt discussion. Identity and contact stay owner-side and
   are never committed to this repository or included in public field notes.
2. **A fresh explicit owner budget** — confirmed cap at most **20 credits**:
   one controlled v6.1 standard job = 2 takes = 10 credits first; at most a second
   job only under the one-axis stop rule below. No Max Mode, retry or download.
   Old accounting stays closed and is not reopened. Read the fresh balance
   before any call.

If either input were missing, the status would stay NOT STARTED and no render,
title edit or listener session would happen. Older songs and the existing
one-listener field notes are prior evidence and are not part of this test.

## Question

Does the released **Taktwerk v5.25.34** workflow, starting from a fresh brief,
produce one new original hard German street/gangster-rap song that an
independent German-speaking listener accepts under the fixed questions and
scoring below — with the exact validated text delivered and verified?

This is one listener, one song, one account, one session. It is **not** a blind
A/B against a baseline, a powered trial, independent native-rapper
certification, or evidence for "better songs", hit potential or a general
guarantee. A clean negative result is a valid result and is reported the same
way; it is never reframed as a win.

## What is fixed here, and what is not

Fixed by this file before any generation: the brief, listener eligibility, the
acceptance questions and scoring, package rules, the exact-text delivery gate,
the budget cap, stop rules, reporting and deviation handling.

Not fixed here: the lyric text, style prompt and generation settings. They are
produced with the released v5.25.34 skill from the brief and frozen before the
call — canonical file SHA-256 and length recorded. Lyric drafting may begin
before the listener is confirmed; **no audio may be generated or played to
anyone for this test until both inputs are confirmed** and the package is
frozen. No line, figure, title or rhyme may be copied from the 2026-12-25
songs or from `references/` examples.

## Frozen brief — "Hinterhof" (2026-12-26)

- **Working title:** `Hinterhof`.
- **Lane:** hard German street / gangster rap, German lyrics (English loanwords
  only where natural in the scene). Not comedy, party or horrorcore.
- **Who / where:** a young relief bouncer at a Ruhr-area pub; late night, rain
  in the backyard, neon light, beer crates, wet wall.
- **Situation / conflict:** the man who ran over his sister two years earlier
  and drove off suddenly stands at the door. The bouncer lets him in because
  people are inside and asks him out to the backyard. He does not want a fight —
  he wants an honest apology and a commitment to pay for the damage. The man
  laughs at first, then falls silent when his phone rings; the last line stays
  open. No weapons or assault instructions.
- **Stance:** hard, dry, tired, watchful; quiet threat instead of bluster;
  concrete backyard details (drain, cigarette, neon tube, crate beer); no
  invented wealth, no brand names, no real persons.
- **Form:** two verses (8 lines each), a rapped hook (4 lines) twice, short
  outro; target about 2 minutes; no singing and no ad-libs needed.
- **Production:** derive the palette with the released v5.25.34 method for hard
  German street/gangster rap; do not copy an old song prompt. v6.1 standard, not
  wild, Max Mode off. The 2026-12-25 field note (dark boom-bap core, no organ or
  novelty timbres) may inform the palette, but this is not a copy of the
  accepted prompt.
- **Origin:** fully new.

If the owner replaces the brief before the test starts, record the replacement
version and time before any generation; do not optimise the brief after hearing
takes.

## Fixed acceptance questions and scoring

Give the listener **both takes** (audio links; no lyric sheet needed at first)
and these plain-German questions. Do not tell them which take the operator
prefers, the prompt, the brief's private details or earlier feedback; do not
say "this is supposed to be great". They may add free comments.

1. **Rap-Stimme:** Ist die Stimme für dich klar als Rap auf Deutsch zu erkennen?
   (ja / nein / unsicher)
2. **Beat:** Wirkt der Beat für dich wie harter deutscher Straßen-/Gangster-Rap?
   (ja / nein / unsicher)
3. **Würdest du den Take so hören?** (ja / nein / vielleicht)
4. **Welcher Take ist besser?** (1 / 2 / beide gleich / keiner)
5. **Ein Satz:** Was fällt dir positiv oder negativ auf? (optional, in eigenen
   Worten; notiere auffällige Wörter oder Hookzeilen)
6. **Optional on request only:** "Gibt es eine Zeile, die für dich sprachlich
   komisch klingt?" Record verbatim; this is listener feedback, not
   native-rapper certification.

### Pre-registered scoring (per take)

- **PASS take:** Q1 = ja **and** Q2 = ja **and** Q3 = ja.
- **Song PASS:** at least one take is PASS.
- **BORDERLINE:** no PASS take, but at least one take has Q1 = ja, Q2 = ja and
  Q3 = vielleicht.
- **FAIL:** no take is PASS or BORDERLINE.
- The listener's preferred take (Q4) is recorded separately from the label.
- A pass means only that this listener accepted this song under these fixed
  questions. It does not validate other genres, hit potential or universal
  quality.

## Execution rules

1. **Confirm inputs first.** Record listener eligibility (owner-side only), the
   fresh budget cap and time, and the brief version before writing the final
   package or calling any tool that spends credits.
2. **Build one DEEP package with released v5.25.34:** follow `SKILL.md`,
   `rap.md`, `delivery.md`, the hard-street lane in `genres.md` and the
   exact-text delivery gate in `suno-workflows.md` §4. Include TITLE, STYLE,
   EXCLUDE, lyrics in Suno format and the delivery map. Run `check_song.py --rap`,
   `flow_check.py` at the chosen BPM/profile (recorded before generation) and
   `check_jobs.py --strict`; fix or explicitly record every warning.
3. **Freeze the canonical file.** Record its SHA-256 and UTF-8 byte/character
   length. Any edit after hashing means re-validate, re-hash and a new package
   version.
4. **One controlled job.** Custom mode (never description-only), model `v6.1`
   standard, `max_mode` off, settings variety 0 / weirdness 20 /
   `style_influence` 85 unless a different justified setup is recorded before
   generation. Transfer fields from the canonical file programmatically using
   the exact-text gate: `TITLE`→`title`, `STYLE`→`style`, `EXCLUDE`→
   `negative_style`, lyric body→`lyrics`; a fresh idempotency key (for example
   `hinterhof-v61-20261226-01`). Exactly one `audio-create` = 2 takes = 10
   credits. Read the balance before and after; expected delta −10; note
   external changes separately. On a plan/grant 403, retry plain only as the
   workflow says and mark unsent fields Unverified / the result a sketch, not
   exact delivery.
5. **Read back before the listener sees anything.** Compare stored title,
   STYLE, EXCLUDE and lyrics — plus exposed model and controls — with the
   canonical source; **zero deviations** are required. Deliberate title-only
   edits to `Hinterhof Clip 1` / `Hinterhof Clip 2` are made with free
   `audio-edit` and read back; record the intended titles. If any readable field
   differs or is unreadable, stop: do not send links to the listener, report
   the field and difference, preserve the canonical file and do not start a new
   paid generation without fresh explicit approval.
6. **Listener session.** Send both links with the fixed form and nothing that
   leads the listener. Ask the questions once, record answers verbatim with
   timestamp, and do not coach, argue or reveal preferred take. No lyric sheet
   unless the listener asks; optional Q6 on request only.
7. **Stop / one-axis second job.** If the first job is PASS, stop. A second job
   runs only if all are true: the first job is at least style-fit but has one
   named fixable axis (for example palette or one delivery issue); the fresh
   balance covers it and the 20-credit cap still holds; the owner explicitly
   approves a second job before the call. Change one axis only, keep the lyric
   frozen, use a fresh key, one call. No third job, no retries, no Max Mode, no
   download. If any condition fails, stop and report.
8. **Report regardless of outcome.** Record PASS/BORDERLINE/FAIL under the
   fixed scoring, both takes, preferred take, listener comments, jobs used,
   credits before→after, metadata diffs, elapsed time and any incident. Publish
   an anonymised result in `.github/eval/RESULTS.md` (or a clearly linked
   record) even when borderline or fail. Listener identity/contact, private
   lyrics and clip links stay owner-side; no screenshots with personal data and
   no private messages in the public repo.
9. **Deviations.** Any change to these rules after the first generation or
   listener contact is a deviation, recorded with time and reason and reported
   with the result; the label is still computed by the fixed scoring. If the
   listener heard a take before a zero-deviation read-back, the test is void
   and reported as void, not as a pass.
10. **Claims.** A PASS supports only: "accepted by one independent listener in
    one pre-registered single-song check", with the one-listener/one-song/no-A/B
    caveat. No "better songs", native-certified, hit or universal guarantee.
    The public badge stays "early access · v6.1 field notes" unless the owner
    explicitly approves a change after reviewing the recorded result.

## Outcome log (public aggregate only)

| Field | Value |
|---|---|
| Status | COMPLETE — BORDERLINE (preferred Take 1); one job, 10 credits spent within the 20-credit cap; no second job |
| Listener eligible / confirmed (owner-side; no identity here) | Yes — owner-confirmed 2026-12-26 ~01:58 local (00:58 UTC); identity/contact owner-side |
| Budget cap approved (credits, time) | 20 credits max; first controlled job 10 credits; owner-confirmed 2026-12-26 ~01:58 local (00:58 UTC) |
| Brief version frozen (time) | "Hinterhof" v2; owner-approved and frozen 2026-12-26 ~01:58 local (00:58 UTC) |
| Package file SHA-256 / length | File: `87ba5372c3f3f777dc12902adff0045a799564e38ed2e2d7ed1fa0aac84dbbe4` / 1,928 UTF-8 bytes (1,876 chars). Routed payload after the chat transport stripped the single final newline: 1,927 UTF-8 bytes (1,875 chars); field hashes for title, style, negative_style and lyrics all matched (transport hash recorded owner-side). |
| Fresh idempotency key | `hinterhof-v61-20261226-01-standard` — used exactly once |
| Job(s): time, key, model, settings, credits before→after | 2026-12-26 ~01:06–01:07 UTC; one Custom `audio-create`; model `v6.1` standard; max_mode off; variety 0 / weirdness 0.2 / style_influence 0.85; 10 credits spent; no retry, Max Mode, download or second job |
| Clips: titles after recorded edits; metadata deviations | Two takes complete; title edits `Hinterhof Clip 1` / `Hinterhof Clip 2` read back; title, STYLE, EXCLUDE, lyrics, model and controls matched canonical with 0 deviations before title edits (details owner-side) |
| Listener answers Q1–Q6 | Q1 ja; Q2 ja; Q3 vielleicht; Q4 Take 1 preferred; Q5 positive overall (strong, cool street atmosphere, tension, imagery — like a short menacing film scene); Q6 two lines flagged as linguistically unusual (details owner-side). Returned as one Q1–Q3 set, recorded against preferred Take 1; Take 2 not separately rated. |
| Pre-registered label (PASS / BORDERLINE / FAIL) | **BORDERLINE** — no full PASS reported; Q1 ja + Q2 ja + Q3 maybe on preferred Take 1 meets the pre-registered BORDERLINE condition; not PASS, not FAIL |
| Preferred take | Take 1 |
| Jobs used / credits spent / elapsed | 1 job / 10 credits spent (within 20-credit cap) / job ~1 minute; listener answers received 2026-12-26 ~09:35 local (08:35 UTC) |
| Deviations and incidents | The chat transport strips the message's final newline: canonical file `87ba5372…be4` (1,876 chars / 1,928 bytes) vs routed payload `4258f673…d4cb1a` (1,875 chars / 1,927 bytes); all four field hashes matched and no field differed. The earlier unrouted raw copy (01:04:32 UTC) was transport-only and not used. Q1–Q3 returned as one set, not per take; conservatively scored against preferred Take 1 with Take 2 not separately rated; no PASS reported. No other deviations; read-back 0. |

## Related records

- `skills/taktwerk/references/suno-workflows.md` §4 — exact-text delivery gate.
- `skills/taktwerk/references/known-issues.md` — dated evidence register and
  its limits (this test does not change them by itself).
- `.github/eval/RESULTS.md` — where the anonymised result is recorded.
- Earlier one-listener field notes: `docs/field-notes-v6.1.md`.
