# Field notes from v6.1: what moved the needle in hard German rap

These are working notes from our own paid Suno v6.1 standard renders, not a
controlled study or a promise. They are the field evidence behind the hard
street / gangster-rap lane in [`genres.md`](../skills/taktwerk/references/genres.md)
and the palette controls in the README. One listener on one account judged the
takes by ear; the songs, titles and account details stay private.

**Scope:** six paid v6.1 standard jobs, twelve takes, on two German
gangster-rap songs. The first three jobs (six takes) were experimental: a
boom-bap job, a trap job and an organ-led "organic" job. A defective two-job
batch (four takes) then repeated the approved direction, and one clean rerender
(one job, two takes) followed. Four takes were accepted — two from the first
boom-bap job and the two from the clean rerender. The other eight were rejected
or not accepted as masters. Earlier v6 renders were made on the wrong model and
are not counted as v6.1 evidence.

## What landed

A dark 1990s boom-bap brief at 88 BPM — hard boom-bap drums, dusty clipped
snare, a sparse eerie minor-key sampled piano, cold upright bass, and a close
dry male rap vocal with snarling delivery and a rapped hook — produced **two
takes the listener accepted**. Both were good to him; he named one his
favourite. No vocal stacking rescue was needed. The win was not a long tag list:
it was one hard rhythm core, one dark melodic voice, and dry, aggressive rap
delivery that matched the song's scene.

## What missed

- **Too electronic.** A trap version at 140 BPM with a heavy distorted 808,
  hard clipped trap drums and a dark minor bell melody was rejected outright as
  "too electro". The vocal target stayed the same; the beat palette did not
  belong to the sound the listener wanted.
- **Organic, but less gangster.** We replaced trap with dusty break, upright
  bass, organ and muted guitar at 94 BPM. The listener said it was **not
  electro anymore**, and that the **rap was good and still gangster**. But the
  beat was "less gangster", too organ-heavy and sounded like a "funny rap beat".
  The take was not accepted. "Organic" is not a mood; an instrument word is a
  foreground instruction, not a quiet garnish.

## What landed after the misses

We kept the rap formula the listener liked — aggressive male rap vocal in
German, hard clipped delivery, dry close-mic, rapped hook — and rebuilt only the
beat: **dark 2000s German gangster rap at 94 BPM, heavy dusty boom-bap drums,
fat gritty bass, dark ominous low strings, sparse muted guitar, menacing**.
Organ was removed from the sound and added to Exclude. The listener's ear
approved this direction: **gangster enough, organ gone, rap good, hook clear**
("gangster genug, orgel ist weg, rap auch gut"). That is the practical lesson:
return to a hard rhythm core and dark, low melodic weight; do not chase
"organic" with novelty instruments.

That approved direction first went out in a defective batch. Two jobs (four
takes) were generated; one of them was an unauthorized duplicate. The listener
approved the sound, but the earlier batch with that sound reached Suno with
transcription errors and was not accepted as a master. The lyrics had been
hand-transcribed with typos: a hook word was misspelled, and another word was
misspelled every time it recurred. The stored lyric text showed the deviations
against the canonical package. None of the four clips is an accepted master.
Display-only text or title edits would have been cosmetic: they do not re-sing
sung audio. `audio-listen` had reported no defects on the authorized takes and
named the correct word — it missed the corrupted text, another reason automated
listen reports are not proofreaders.

The clean rerender came from the hash-checked canonical package through an
exact-text gate: the package file's SHA-256 was checked before the single
`audio-create` call. After rendering, the stored fields were read back and
compared with the canonical source: title, STYLE, EXCLUDE and lyrics matched
with **zero deviations**, and model v6.1 and controls matched too. This is a
comparison of stored metadata and text against the canonical package; there is
no remote hash to compare, and the pre-call file hash does not prove what Suno
received. The take titles were then changed with the free `audio-edit` and read
back. The listener accepted **both takes**: "both pass as gangster rap; they
sound good." Both are the approved co-masters. Both songs now have ear-approved
v6.1 takes.

The zero-deviation read-back applies to this clean final pair, not to the
earlier defective batch. It verifies what Suno stored as metadata and text, not
the sung audio or vocal pronunciation; `audio-listen` and `audio-analysis` are
not exact-text proofreaders. The delivery procedure is in
[`suno-workflows.md`](../skills/taktwerk/references/suno-workflows.md) §4.

## What follows for prompts

1. **Pick a palette, not a costume box.** Name the drums, bass and one dark
   melodic voice that create the intended weight. If a timbre would sound out
   of place in the target scene, leave it out of `STYLE`; do not add a novelty
   instrument and hope another descriptor balances it.
2. **Separate the vocal from the beat when reading feedback.** "The rap is good,
   the beat is wrong" is actionable. Do not rewrite delivery cues that already
   worked while changing only the instrumental bed.
3. **Use a human ear as the verdict.** Automated `audio-listen` called the
   organ-led takes trap/digital with hi-hat rolls and 808-like bass; the human
   listener said explicitly it was not electro and objected to the organ-heavy
   comic beat instead. `audio-analysis` was neutral. Automated labels can notice
   a wrong feel yet misname its cause.
4. **Budget one controlled job per hypothesis.** One generation is two takes
   (10 credits, Max Mode off). Involve the listener after each job and stop if
   the direction is wrong; feedback on an old take is not consent to re-render.
5. **Verify the exact text that goes into the render.** A clean mechanics check
   on the canonical file did not stop transcription errors from entering paid
   takes (misspellings that a mechanics checker does not catch). Use one
   canonical validated package as the only source for the render: pass its
   fields unchanged to the render tool — never a retyped or reconstructed copy.
   For a file-backed package, record the file's SHA-256 before the call and have
   any independent renderer verify the received payload's length and hash
   before calling `audio-create`; the hash fixes the source, it does not prove
   what Suno received. After rendering, read back each readable field — title,
   STYLE, EXCLUDE, lyrics, plus model and controls where the interface exposes
   them — and compare it with the canonical source. In our clean rerender that
   read-back showed zero deviations for the final pair and both takes were
   accepted; the earlier defective batch is not part of that result. If any
   readable field differs, the take is not exact delivery and not a clean
   master: name the field and difference, keep the canonical source unchanged,
   keep the clip out of accepted masters, and do not start another paid
   generation without fresh explicit consent. The checker is not a proofreader;
   an exact-text gate belongs in the delivery workflow.

## Limits

- Small, early evidence: one account, one human listener, same model family,
  six paid v6.1 jobs (twelve takes) on 2026-12-25; no blind A/B, no repeat
  listeners, no independent native-reviewer certification and no controlled
  comparison against other prompts. The prompt-and-text evidence comes from our
  own renders and may not transfer to another account, lyric or listening room.
- The accepted boom-bap song is one song, not proof Taktwerk always produces a
  hit. The failed palettes are lessons about this listener's brief, not a
  universal ban on trap or organ.
- Taktwerk remains a method and a mechanical linter. Every render needs a fresh
  explicit budget go; every take still needs ears. The full dated evidence
  register is in [`known-issues.md`](../skills/taktwerk/references/known-issues.md).
