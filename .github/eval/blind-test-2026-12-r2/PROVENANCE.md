# Provenance - blind test round 2, 2026-12-14

- **Design:** `.github/eval/BLIND-TEST-PREREG-2026-12-R2.md`, committed at
  `8b36c87` before the first sample existed.
- **Model:** `opencode/deepseek-v4.1-flash-free`, the same model as round 1.
- **Skill commit:** `8b36c87c3a776c3d42c139075b10d6d23d38890e`. No file under
  `SKILL.md` or `references/` changed between this commit and round 1's
  `199a3d0`, so the two rounds test the same skill text.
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
  `12FDB5E85FF594204CBE5126472F18CC2FDC2D9FD0C9721310CE0FCAA421D60F`,
  recorded in `KEY.sha256` before distribution. `key.json` itself is committed
  only after all three returned files are in. The owner confirmed on
  2026-12-14 that no listener had received a pack built from a withdrawn key.
- **Balance:** 8 skill-first and 7 baseline-first judgments overall; every brief
  2/1; T04 3/2, T05 3/2, T06 2/3.
- **Pack stimuli SHA-256:**
  - T04 `E4CBF6BAB65EC61FB313335023B9B602AE21537F3CD99479630CB7814D27E5C5`
  - T05 `B4DE10606044F179EA3283C573C9F0BE6C6482DDE43EE9FD2CE3D09BA5FFFCCD`
  - T06 `B6AC52B921139AB784F21B9B432CD347A6D81D35595117E3C6F44827F1CF847D`
- **Packs:** one file per listener, 18,057 characters each. The three files
  differ only in the A/B side, the take order and the declared listener code.
- **Names:** no listener name is in the repository. Listeners are T04-T06.

## What is not evidence

- The generated samples are model output, not native-speaker writing.
- The extraction overrides are a maintainer edit of notation only; the verifier
  proves the letters are unchanged, not that the line breaks are ideal.
- The confidence ratings are self-reported and optional.
