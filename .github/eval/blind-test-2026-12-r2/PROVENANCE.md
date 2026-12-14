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
- **Key:** seed `657632110`; SHA-256
  `775AA47EC05D0D7735928693F19A3CC03FAA04630D64B33C9FA773DC81F33C6A`,
  recorded in `KEY.sha256` before distribution. `key.json` itself is committed
  only after all three returned files are in.
- **Balance:** 7 skill-first and 8 baseline-first judgments overall; every brief
  2/1; T04 2/3, T05 3/2, T06 2/3.
- **Pack stimuli SHA-256:**
  - T04 `0F010E47C15FEAF2983EEABC262D44DA891D247CE7E0158BE46AE29DAB29D1F9`
  - T05 `A3F7FCCC4C3FA495F3B90971407DC2D9B4FD22EE98EBD11BBF99E8B504D926DE`
  - T06 `6987BE78FE612D03F419196015274FD1598F24ABC664D27E75F816997C24FE88`
- **Packs:** one file per listener, 18,057 characters each. The three files
  differ only in the A/B side, the take order and the declared listener code.
- **Names:** no listener name is in the repository. Listeners are T04-T06.

## What is not evidence

- The generated samples are model output, not native-speaker writing.
- The extraction overrides are a maintainer edit of notation only; the verifier
  proves the letters are unchanged, not that the line breaks are ideal.
- The confidence ratings are self-reported and optional.
