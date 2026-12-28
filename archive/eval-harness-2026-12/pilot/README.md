# W01-W05 matched pilot

Maintainer tooling for the smallest honest version of the German-rap benchmark:
five registered cases, two arms, three generations each, blind page scoring.

The five cases and the 15-judgment listener design are fixed in
`../BLIND-TEST-PREREG-2026-12.md`. `make_blind.py` builds model-judge packs for
W01-W05; the native-listener A/B packs use the separate set-of-three design
described in the pre-registration.

This folder is **not** part of the skill. It is not packaged, it is not imported
by anything under `scripts/`, and a failed run here never affects the release
gates. Its only job is to make one claim checkable: does a Taktwerk run look
better or worse than the same model answering the same brief with no method?

## What the two arms are

| Arm | Prompt body | What it measures |
|---|---|---|
| A | "Lade zuerst die Skill `taktwerk` … arbeite strikt nach ihrer QUICK-Route. Liefere nur das fertige Ergebnis." + the registered brief | The method, with loading forced. This is **not** a trigger test. |
| B | "Du bist ein erfahrener deutscher Rapper und Songwriter. Antworte direkt als Text. Nutze keine Werkzeuge und lade keine Skills." + the same brief | A competent neutral baseline. |

Both arms use the same model, the same brief, a fresh empty working directory,
a fresh archived session and the same call. The only deliberate difference is
the paragraph above the brief.

## Run it

```sh
pip install --upgrade opencode   # or use an existing install
python .github/eval/pilot/run_pilot.py --out out/pilot --model opencode/deepseek-v4.1-flash-free
python .github/eval/pilot/make_blind.py --samples out/pilot --seed <private>
```

`run_pilot.py` writes `<tag>.md` (the answer), `<tag>.jsonl` (the event stream),
`<tag>.prompt.txt` (the exact prompt sent) and `run-meta.json` (model, skill
commit, exit code, tool list, read paths, session id, attempts). A run is accepted
at exit 0 with at least `--min-chars` characters (default 40), so a short W04 hook
is not rejected. `--seed` is required and private. `make_blind.py` writes two
blind packs per case (forward and reverse order) into the samples folder (or
`--out`; an explicit output folder must be empty or hold only earlier blind
packs) and the key outside it (default sibling `out/pilot-key/key.json`;
override with `--key-out`).

`--briefs <file.json>` replaces the built-in W01-W05 cases with a JSON object of
`{"case id": "brief"}`, in iteration order. Round 2 uses this with
`r2/briefs.json`; the built-in cases stay the round-1 set.

The free endpoint can hang for minutes on a single call, and the runner is
sequential. For a batch, run each tag as its own process with its own output
directory — this is what the recorded 2026-12-11 run did:

```sh
for tag in W02-A2 W02-A3 W02-B1 W02-B2 W02-B3; do
  python .github/eval/pilot/run_pilot.py --out "out/pilot/par/$tag" \
      --only "$tag" --timeout 300 --attempts 4 &
done
wait
```

Each call that hits its timeout is retried; a slot that never produces an answer
is reported as failed. A short cap is not free: in the recorded run, W02-A3 hit
a 300 s cap four times in a row and then succeeded first time at 900 s. The
cause of that delay is not recorded. Do not explain it as "the skill arm reads
references first": the W02 arm-A runs list only `skill` and no read. Use a cap
generous enough for the slowest observed call, and record any sample that needed
a second cap as such.

Then give a fresh agent exactly two files — `judge-brief.md` and one pack — and
nothing else.

## Rules that make the result worth anything

- **Keep every generation.** A weak sample stays in the set. A crashed call is
  retried and the attempt count is recorded; a slot that never succeeds is
  reported as failed, not deleted.
- **Record what each run read.** `run-meta.json` carries a `reads` list. An empty
  list means the run loaded no reference file, whatever its answer claims. A rap
  run with an empty `reads` list measured `SKILL.md` alone. Entries written before
  5.12.0 have no `reads` key; there the `tools` list is the record, and `skill`
  with no `read` means no file was opened.
- **Never re-run a sample because it is bad.** Only re-run a slot that produced
  no usable answer, and say so.
- **Never present blind page scoring as native review.** The judge is a language
  model. It can find defects; it cannot certify idiom, and it cannot hear a beat.
- **No composite score.** Report per dimension. A single number invites the
  claim the data cannot support.
- **Publish the key.** Blindness protects the judge during scoring; afterwards
  the mapping belongs in the ledger so anyone can re-check the arithmetic.

## Known harness limits

- The free endpoint fails often. Retries are part of the run, and a sample that
  needed four attempts is still one sample.
- Prompts are passed as one argument to the real executable. Going through
  PowerShell/`cmd` double-encoded German umlauts in an earlier batch; that batch
  was discarded as a harness defect.
- A sample may prepend agent narration ("I'll load the skill first."). That line
  is not lyric and one variant names the method, so `make_blind.py` drops
  matching narration lines for every sample alike and records which tags were
  hit. Raw answers stay untouched.
- The judge model is the host default and is not pinned by these scripts. State
  that limitation wherever the scores are reported.
