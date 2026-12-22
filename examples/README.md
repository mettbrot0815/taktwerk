# Example inventory and review status

These files are repository fixtures. They are **not shipped in the package**;
the package carries the method, the references and the checkers. The fixtures
exist for regression tests and render evidence. They are not teaching models.

These files serve different purposes. Passing CI means that a package can be
parsed and its structural expectations are met; it does **not** certify native
German, rhyme quality, rap flow, originality or performance quality.

| File | Purpose | What has been checked | What has not been established |
|---|---|---|---|
| `example-de.txt` (`Kaliber`) | Full German narrative-rap package and historical Free-plan render fixture | Package structure, checker mechanics, render-package consistency; the source lyric and `jobs-example.json` are kept in sync; reviewer-1 native read 2026-12-15 (two flagged lines revised; row not independent) | Independent native-rapper review of idiom, rhyme and performance; recheck of revised lines; review whether the final open-drawer image is sufficiently prepared |
| `example-de-rap-16.txt` (`Zeugenzeile`) | 16-line Free-plan `v6-mini` baseline from 9 Dec 2026; retain for render-adherence regression | 16 written lines and automated lyric checks; two historical takes were recorded in `HANDOVER.md`; line 21 revised after reviewer-1 native read 2026-12-15 (`um` added) | It is not a gold-standard lyric. Independent native review, recheck of the revised line, and a fresh performance read on the revised text remain open |
| `.github/eval/fixtures/rap-examples.md` | Four original 8-bar teaching drafts: battle, storytelling, trap/melodic and street portrait (repository-only evaluation material) | Each fenced package has one 8-line verse and an `[End]`; annotations describe intended rhyme choices; reviewer-1 native read 2026-12-15 (Laufzettel and Spätschicht lines revised) | No independent native German rap panel has certified the wording, sound or pocket; revised lines await native recheck |
| `example-de-pop.txt` | German pop fixture, not a rap benchmark | Package and song-structure checks; standard spelling | Native singer review and rendered melody/pronunciation |
| `example-en.txt` | English indie-folk fixture | Package and song-structure checks | Independent English-language songwriting review |
| `jobs-example.json` | Example render package containing `Kaliber` and an English song | Schema, source freshness and lyric/package consistency | Whether the style metadata and actual takes behave as intended on every account tier |

**Kaliber pocket.** At 90 BPM the verse lines run roughly 12-16 syllables per
bar. That fits `flow_check.py --profile boom-bap-technical`; the relaxed profile
flags only the two short spoken hook lines (`Sie liegt noch da`, `Sein Zettel
bleibt hier`), and the technical profile flags twelve hook and Verse 2 lines.
The STYLE does not name a pocket, so either the style or the lyric should move.
Until a native read decides, treat the file as a technical-pocket narrative, not
a relaxed one, and do not read the warning count as a defect count.

**Revision note (2026-12-15).** `Zeugenzeile` line 21 gained `um` and two
`Kaliber` lines changed (`Schuhe`, `’nen Tresen`) after reviewer-1 native
review. The Free-plan take notes in `HANDOVER.md` predate these line edits and
remain the historical baseline; the old text stays in git history (`7a94dbd`).
Record a fresh render check before attaching new performance claims to the
revised text.

## Free-plan evidence

The repository includes historical Free-plan `v6-mini` listening notes. The user
also reported a result as **"great for the Free version"** on 11 Dec 2026. That is
positive qualitative feedback and makes Free a valid target for evaluation; the
specific lyric, render, model and number of takes were not identified in that
conversation. Do not attach the feedback to a particular example or claim that
it proves superiority over a baseline.

Keep Free-plan writing/render tests matched against a plain-prompt baseline on
the same plan. Paid-plan behaviour is a separate experiment and is not part of
the current German-rap quality claim.

## What qualifies as a gold-standard rap example?

Before describing a passage as native-perfect or using it as a normative
reference, require:

1. At least three independent reviewers under the protocol in
   `.github/eval/BLIND-TEST.md`, including active German rap listeners who can
   judge register and regional idiom.
2. A line-by-line check of case, verb government, collocation, syntax,
   word stress, rhyme domain and intended regional variety.
3. A spoken read and a performed read over a declared beat/tempo. Text review
   alone cannot certify pocket, breath, pronunciation or stress realisation.
4. An annotation that distinguishes exact rhyme, near rhyme, assonance,
   homophone/wordplay and unknown rather than upgrading visual resemblance.

Until then, call examples teaching drafts or regression fixtures, not gold
standards. Do not rewrite a historical render fixture without recording a new
baseline and keeping the old result available for comparison.
