# German G2P for the rhyme lab

`scripts/rhyme_lab.py` is orthographic by default. With `--g2p`, it uses IPA:
the vowel group and coda come from a pronunciation model instead of spelling.
When the backend emits a primary or secondary stress mark, the tool anchors the
candidate at the last marked stressed vowel. A backend without stress marks
falls back to the last vowel and labels the stress unknown.

```sh
python scripts/rhyme_lab.py --g2p phonemizer song.txt
python scripts/rhyme_lab.py --json song.txt
```

Optional G2P tools require Windows and Python 3.13; the core stays stdlib-only
on Python 3.12+.

## Default: phonemizer + eSpeak NG

`phonemizer` 3.6.0 with eSpeak NG is the maintained default G2P path. eSpeak NG
1.52.0 is the newest release (2024-12-12; upstream repo remains active); the
official MSI is SHA-256-verified and the extracted DLL hash is checked. eSpeak
NG is GPL-3.0+, `phonemizer` is GPL-3.0+.

```sh
# system eSpeak via winget, or let the wizard extract the pinned portable MSI:
python scripts/setup_tools.py --g2p phonemizer --yes
# explicit portable extraction (already automatic with phonemizer when needed):
python scripts/setup_tools.py --g2p phonemizer --espeak-portable
tools/.venv/Scripts/python.exe scripts/rhyme_lab.py --g2p phonemizer song.txt
```

`--all` also installs phonemizer and plans the portable MSI extraction when no
system eSpeak NG is available. The wizard's `--dry-run` lists the download and
extraction before anything happens; `--yes` skips the confirmation prompt.

`rhyme_lab.py` sets the eSpeak library and data path to
`tools/espeak/eSpeak NG/` when that portable copy is present. The extracted
`espeak-ng.exe` is not used and may exit with an access violation in this
layout; the phonemizer DLL path is tested.

## Alternative: epitran

```sh
python scripts/setup_tools.py --g2p epitran
tools/.venv/Scripts/python.exe scripts/rhyme_lab.py --g2p epitran song.txt
```

Epitran 1.36.0 is active and MIT-licensed; its German model `deu-Latn` does not
mark stress, so stress anchors are always unknown. It is a lower-confidence
alternative, not the default.

On Windows with a legacy (non-UTF-8) console code page, Epitran's panphon data
load needs Python's UTF-8 mode. Set `PYTHONUTF8=1` before running (PowerShell:
`$env:PYTHONUTF8='1'`); otherwise `rhyme_lab.py` stops with a clear hint naming
that variable. `phonemizer` has no such requirement.

On Windows + Python 3.13, Epitran also needs **Microsoft C++ Build Tools**
installed: its dependency `editdistance==0.8.1` has no cp313 Windows wheel, so
`pip` builds the sdist (C++ extension). The wizard prints this requirement
before installing and hints at it if pip fails. If you lack Build Tools, skip
Epitran (`--all` does not install it) and use the default `phonemizer`.

## Removed: gruut (archived)

`gruut` 2.4.0 / `gruut-lang-de` 2.0.1 was removed as a backend and lock in
5.26.0. `rhasspy/gruut` is archived (last push 2024-11-15; PyPI 2.4.0 from
2024-07-03 remains latest, rechecked 2026-12-28). Do not re-add it as a default;
use `phonemizer` + eSpeak NG.

## What it improves

- Diphthongs, vowel quantity and the available stress marks are read from IPA,
  not spelling.
- Codas that differ (`t` against `b`) are visible without guessing.
- `Miete`/`Liebe` and `Stadt`/`Staat` separate by length and coda.
- Unmarked stress stays explicitly unknown rather than being presented as a
  confident lexical-stress analysis.

## What it does not do

- It cannot hear the performance. IPA stress marks are a pronunciation-model
  prediction, not a measurement of the rapper's chosen emphasis.
- If the backend does not supply stress marks, the fallback is deliberately
  low-confidence.
- It cannot hear final devoicing, accent-specific realisation or a vowel the
  performer collapses.
- It does not decide whether a rhyme works; it groups candidates.
- It does not replace the native ear. Read the line aloud.

Sources: phonemizer installation docs (https://bootphon.github.io/phonemizer/),
eSpeak NG releases (https://github.com/espeak-ng/espeak-ng/releases), epitran
README, gruut archival status checked 2026-12-28.
