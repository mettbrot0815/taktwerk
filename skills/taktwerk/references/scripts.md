# Script contracts

Core scripts are stdlib-only, Python 3.12+. They live in `scripts/` and are
tools the host agent may run; the skill cannot grant itself shell access. If
the host blocks Python, validation is skipped and must be reported as skipped,
never faked. `doctor.py` reports the Python version, OS support tier and
optional packages; run it before relying on a script. Each script's `--help` is
its full reference. Run commands from inside the skill folder; if the host runs
shell commands in the project/workspace cwd, prefix the path with the skill's
absolute base directory (or the skill-base variable your host provides), for
example `<skill-dir>/scripts/check_song.py`. Never run a workspace `scripts/...`
file by accident.

## check_song.py

```sh
python scripts/check_song.py song.txt [more.txt ...]
python scripts/check_song.py --lyrics-only draft.txt
python scripts/check_song.py --verse-only verse.txt
python scripts/check_song.py --rap verse.txt
python scripts/check_song.py --facts source.txt song.txt
python scripts/check_song.py --json song.txt
python scripts/check_song.py --self-test
```

- `--lyrics-only` reviews a pasted lyric without requiring TITLE or STYLE;
  `--verse-only` accepts a bare verse without a chorus or package. EXCLUDE is
  optional in every mode (recommended, never an error when empty). Missing
  sections are warnings in both relaxed modes, not errors.
- `--rap` forces the rap profile; on a package-less draft it also acts as
  `--verse-only`, so `--rap verse.txt` works without extra flags. It belongs only
  to this script; `rhyme_lab.py` and `flow_check.py` reject it as an unknown
  option.
- `--facts source.txt` checks whether detected number tokens occur in the
  source text. It is token presence only: digits, years, and common cardinal
  words and German compounds (`dreihundertfünfzig`, `zweitausend`,
  `zwölfhundert`), not every spelling, fraction, ordinal or inflected form. It
  does not link a token to a claim, verify the source or check truth.
- `--json` prints one object per file.

It checks limits, structure, chorus/hook consistency, line length, syllable and
number density, filler/slop, Style negations, repeat shorthand, overlong cues,
sung parentheses and text after `[End]`. It also warns on suspected style tags
(bracket directions in lyrics or STYLE, unknown style-like headers), v6.1
clean-lead risk words (explicit terms plus contextual production phrases such
as `big room` or `wide chorus`; bare `big`/`room` in ordinary prose is not
flagged), full songs whose headers carry no delivery/arrangement cue,
breath-like unknown tags, transliterated umlauts at common stems, dropped
umlauts on a short common-word list, English-leaning lines or a full English
line, a Style that never says `German vocals` (and an English-leaning lyric
under `German vocals`), German section tags, `du` plus clear formal address
(`Ihnen`; `Ihr` before a lowercase finite verb), a few word-order
calques, `weil` verb order, clichés and stock phrases at word boundaries,
tuning claims in STYLE (frequency/concert-pitch words; prompt text is not a
tuning control - exact A=432 Hz needs about -31.8 cents pitch shift in post),
placeholder/template tokens in STYLE or EXCLUDE (bracketed tokens belong in
lyrics only; `Gefühl & Energie`, `Szenen-Grund`, `freitext`, `template`, bare
`Stimmung:` labels), empty lyric sections (for example an empty `[Verse 2]`),
two verse sections with identical lyrics, strongly imbalanced verse line counts
(one verse at least twice as long as another and 4+ lines apart), and
years/digits/number words.
Title occurrences are reported as a `title mentions`
statistic, not a warning: repeating or placing the title is craft guidance
(`craft.md`, `rap.md`), not a checker rule.

Syllable counts are approximate: a short list of written vowel pairs, doubled
long vowels and a brief list for hiatus/loanwords (`Feuer`, `Familie`, `Ruine`,
`Museum`, `beenden`, `Money`, `Ocean`), not every pronunciation. The language
checks are spot checks over short lists, never complete detection. Only hard
limits and missing required sections are errors; warnings are judgement calls.
The script does not analyse rhyme.

Files are read as UTF-8, then Windows-1252 with a warning; UTF-16 is rejected.
Input over 5 MiB is rejected. Exit 0 = no errors (warnings allowed), 1 = errors,
2 = bad usage.

## rhyme_lab.py

```sh
python scripts/rhyme_lab.py song.txt
python scripts/rhyme_lab.py --internal song.txt
python scripts/rhyme_lab.py --index study/
python scripts/rhyme_lab.py --g2p phonemizer song.txt
python scripts/rhyme_lab.py --json song.txt
python scripts/rhyme_lab.py --self-test
```

Candidate finder, never a verdict. The default is orthographic: groups by
written vowel, quantity and unknown stress. Optional G2P backends
(`--g2p phonemizer|epitran`) use IPA and anchor at the last marked stress when
the backend supplies it; phonemizer + eSpeak NG is the maintained default, while
epitran has no stress marks so stress is reported unknown. The archived gruut
backend was removed in 5.26.0. Shared prefixes/stems, productive suffixes and
compound elements are reported as echo hints (`stem`, `suffix`, `element`)
instead of `exact`; the ear decides whether a rhyme works in performance.
`--rap` is not accepted.

## flow_check.py

```sh
python scripts/flow_check.py --bpm 90 --profile boom-bap-relaxed verse.txt
python scripts/flow_check.py --bpm 90 --profile boom-bap-technical --bars 16 verse.txt
python scripts/flow_check.py --bpm 140 --profile trap-conversational song.txt
python scripts/flow_check.py --bpm 90 --target-sps 6.2 --bars-per-line 0.5 verse.txt
python scripts/flow_check.py --bpm 90 --syllables-per-bar 16 verse.txt
python scripts/flow_check.py --json --bpm 90 verse.txt
python scripts/flow_check.py --self-test
```

Estimates syllables per second from an approximate syllable count and the
seconds available in each line's bar allocation against an explicit pocket
profile (`boom-bap-relaxed`, `boom-bap-technical`, `boom-bap-dense`,
`trap-half-time`, `trap-conversational`, `trap-fast`) or a custom
`--target-sps`. Profiles are editorial starting points, not genre standards. It
warns only on outliers more than 1.5 syllables/s above or below the selected
target; the tolerance band absorbs approximate counts and overlapping pockets.
It cannot hear stress placement, subdivision, syncopation, breath or whether
the performer sits ahead of or behind the beat. The legacy
`--syllables-per-bar` option is an explicit fixed-capacity override. Exits 1
when the input has no lyric lines.
`--rap` is not accepted.

## Other scripts

- `pronunciation_sheet.py` — clusters, umlauts, English-looking words,
  abbreviations and numbers a take may blur. A checklist, not a prediction;
  exits 1 on unreadable input.
- `check_jobs.py [--strict] jobs.json` — validates a render package (shape,
  keys, models, settings, in-package sources); each lyric is checked with
  `check_song.py`. `--strict` makes warnings fail, for accepting a handoff.
- `check_update.py [--ref TAG] [--json]` — the core's one opt-in network call:
  a single read-only GET comparing local `metadata.version`, `SKILL.md` and
  `metadata.manifest_sha256` (SHA-256 over the other shipped files on a closed
  allowlist: paths plus LF-normalised content; local venvs/caches, generated
  `INSTALL.txt` and unknown user files ignored) with `main`, or with
  `--ref TAG` (a release tag). Exit 0 = current
  (or ahead), 1 = update (including equal versions with different skill text
  or shipped files), 2 = could not check. Run only when the user asks whether
  the skill is current. The result is advisory: update from a pinned tag/zip
  and verify the release checksum/attestation. `--url` is an HTTPS override
  and cannot be combined with `--ref`. `--manifest` prints the local hash (no
  network) after changing shipped files; `--self-test` fails if the `SKILL.md`
  field is stale.
- `setup_tools.py --all|--g2p <backend>|--audio|--transcribe` — installs
  optional tools (`phonemizer` + eSpeak NG, `epitran`, `librosa` +
  `soundfile` + `numpy`, `faster-whisper` + `av`) into `tools/.venv` from the
  hashed lockfiles in `tools/locks/`. Optional tools require Windows and
  Python 3.13; the core stays Python 3.12+. `--all` installs phonemizer,
  audio and transcription and plans the pinned portable eSpeak NG MSI
  extraction when no system eSpeak is available; `--dry-run` lists that plan.
  Other flags: `--separate` (Demucs 4.1.0 into `tools/.venv-separate`; CUDA
  torch 2.16.0+cu132 by default when NVIDIA is detected, CPU-only torch
  2.16.0 fallback; `--gpu`/`--cpu-only` force it; not in `--all`),
  `--espeak-portable` (force the
  pinned portable MSI without admin), `--venv <path>`, `--upgrade` and
  `--yes` (skips the prompt; pass it only after the user's explicit yes).
  Every optional install — including phonemizer in DEEP — needs an explicit
  yes after naming the tool, its pinned lockfile, the target venv and the
  network/download it needs. System binaries are never installed silently; on
  Windows use `tools/.venv/Scripts/python.exe` for optional tools. Epitran on a
  non-UTF-8 Windows code page needs `PYTHONUTF8=1` for its panphon data load.
  `tools/audio/take_check.py` reads a rendered take against the written grid
  (`--transcribe` for a transcript, `--align` for word alignment, `--device
  auto|cpu|cuda`; auto tries CUDA then falls back to CPU, with faster-whisper
  retrying CPU int8 only on a recognised CUDA/library failure (missing
  cuBLAS/cuDNN, CUDA driver or decode error; bad audio/missing model surfaces,
  both-fail chains the CUDA cause) and Demucs choosing CUDA/cpu from the
  separate venv's torch; explicit `cuda` never silently falls back;
  `--separate` follows the same policy) and is an estimate, not a native ear.
