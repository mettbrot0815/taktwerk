# Field notes from v6.1: what moved the needle in hard German rap

These are working notes from our own paid Suno v6.1 standard renders, not a
controlled study or a promise. They are the field evidence behind the hard
street / gangster-rap lane in [`genres.md`](../skills/taktwerk/references/genres.md)
and the palette controls in the README. One listener on one account judged the
takes by ear; the songs, titles and account details stay private.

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

After the exact-text gate was added, the clean pair came back with zero
metadata deviations and the listener accepted **both takes**: "both pass as
gangster rap; they sound good." Both songs now have ear-approved v6.1 takes.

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
   takes (misspellings that a mechanics checker does not catch). The final clean
   render was sent only after the exact package was hash-checked and compared
   byte-for-byte after rendering; both clips then showed **zero deviations**.
   The checker is not a proofreader; an exact-copy gate belongs in the delivery
   workflow.

## Limits

- Small, early evidence: one account, one human listener, same model family;
  no blind A/B, no repeat listeners, no independent native-reviewer
  certification and no controlled comparison against other prompts. The
  prompt-and-text evidence comes from our own renders and may not transfer to
  another account, lyric or listening room.
- The accepted boom-bap song is one song, not proof Taktwerk always produces a
  hit. The failed palettes are lessons about this listener's brief, not a
  universal ban on trap or organ.
- Taktwerk remains a method and a mechanical linter. Every render needs a fresh
  explicit budget go; every take still needs ears. The full dated evidence
  register is in [`known-issues.md`](../skills/taktwerk/references/known-issues.md).
