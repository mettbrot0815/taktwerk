# Provenance - blind test round 2, 2026-12-14

- **Design:** `.github/eval/BLIND-TEST-PREREG-2026-12-R2.md`, committed at
  `7d1a02d` before the first sample existed.
- **Model:** `opencode/deepseek-v4.1-flash-free`, the same model as round 1.
- **Skill commit:** `7d1a02d278fab33a8e3f2aafe1ce753bbe343eab`. No file under
  `SKILL.md` or `references/` changed between this commit and round 1's
  `e56aee2`, so the two rounds test the same skill text.
- **Samples:** 30/30, `B01`-`B05` x `A`/`B` x 3 takes. Every sample succeeded on
  the first attempt; no retry, no re-run, no dropped slot.
- **Skill arm:** 15/15 loaded the skill and read `references/rap.md`; two also
  read another reference (`german-rap-quality.md`, `craft.md`).
- **Baseline arm:** 15/15 used no tools and read no file. The only difference
  between the arms is the wrapper paragraph fixed in the pre-registration.
- **Cleanup:** `out/blind-test-r2/extraction.json` is signed off. 18 samples
  were extracted automatically; 12 were cleaned by hand because the answer
  carried notation (B02), a stray agent line (B03-A2), a hook label or a
  production note (B04). Each override was checked mechanically against the raw
  lyric region: letters-only comparison, case and notation ignored, so no word
  could be added, dropped or changed. `verify_overrides.py` is local tooling.
- **Key:** rotated before distribution after the first commitment printed its
  seed. The current seed is never printed or committed. SHA-256
  `6186409700B00479BDCF51FBD6CA8DB03FF883A687B807EC618A80CB76DF0E47`,
  recorded in `KEY.sha256` before distribution. `key.json` itself is committed
  only after all three returned files are in. The owner confirmed on
  2026-12-14 that no listener had received a pack built from the withdrawn key.
- **Balance:** 7 skill-first and 8 baseline-first judgments overall; every brief
  2/1; T04 3/2, T05 2/3, T06 2/3.
- **Pack stimuli SHA-256:**
  - T04 `4C3BC6679255A0CB63658E71554430AB32EB2F179E05D021BD9A741C2FB38E6E`
  - T05 `6333E088299ADD16EDE2F46FDDFFCE3A027D2620F072172881C999B1648E60DB`
  - T06 `EEAA2CB22B51D7480BFE391425FAD9666E71A21DA51830A47E19EF54D498F511`
- **Packs:** one file per listener, 18,057 characters each. The three files
  differ only in the A/B side, the take order and the declared listener code.
- **Names:** no listener name is in the repository. Listeners are T04-T06.

## What is not evidence

- The generated samples are model output, not native-speaker writing.
- The extraction overrides are a maintainer edit of notation only; the verifier
  proves the letters are unchanged, not that the line breaks are ideal.
- The confidence ratings are self-reported and optional.
