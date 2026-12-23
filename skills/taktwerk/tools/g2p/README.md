# German G2P for the rhyme lab

`scripts/rhyme_lab.py` is orthographic by default. With `--g2p`, it uses IPA:
the vowel group and coda come from a pronunciation model instead of spelling.
The Gruut backend requests its eSpeak phoneme mode so stress marks are included
where the installed language data provides them.
When the backend emits a primary or secondary stress mark, the tool anchors the
candidate at the last marked stressed vowel. A backend without stress marks
falls back to the last vowel and labels the stress unknown.

```sh
python scripts/rhyme_lab.py song.txt
python scripts/rhyme_lab.py --g2p gruut song.txt
```

## Default (legacy): gruut (upstream archived 2025-10-06)

`gruut` + `gruut-lang-de` is the current default backend on Windows (kept for
compatibility; upstream was archived on 2025-10-06 and `phonemizer` + eSpeak NG
is the maintained alternative): a German
lexicon and G2P model, no system binary; it pulls Python dependencies
(`python-crfsuite`/NumPy). The upstream GitHub repository is archived and gets
no fixes, so treat the default as legacy and evaluate the maintained
alternatives below.

```sh
python scripts/setup_tools.py --g2p gruut
# or, into the venv:
tools/.venv/Scripts/python.exe -m pip install gruut gruut-lang-de
tools/.venv/Scripts/python.exe scripts/rhyme_lab.py --g2p gruut song.txt
```

## Alternative: phonemizer + eSpeak NG

**eSpeak NG is a system speech synthesizer**, not a Python package.
`phonemizer` uses it as a G2P backend. It is only needed for this alternative;
`gruut` does not use it.

Windows is the only supported platform; Linux and macOS are not supported.

```sh
winget install --id=eSpeak-NG.eSpeak-NG -e
python scripts/setup_tools.py --g2p phonemizer
```

The wizard prints the system command but does not run it: the MSI needs an
interactive elevation prompt, and a silent install fails with exit 1602 when
Windows cannot show it.

### Portable eSpeak on Windows (no admin)

```sh
python scripts/setup_tools.py --g2p phonemizer --espeak-portable
```

This downloads the official eSpeak NG 1.52.0 MSI, verifies its SHA-256, and
extracts it to `tools/espeak/` with `msiexec /a`; no installer and no elevation.
`rhyme_lab.py` auto-detects `tools/espeak/eSpeak NG/libespeak-ng.dll` and sets
both the library and the data path. The extracted `espeak-ng.exe` is not used and
may exit with an access violation in this layout; the phonemizer DLL path is
tested.

## Alternative: epitran

```sh
python scripts/setup_tools.py --g2p epitran
tools/.venv/Scripts/python.exe scripts/rhyme_lab.py --g2p epitran song.txt
```

Epitran's German model is `deu-Latn`; some languages need Flite, but the wizard
installs the Python package only. If the model is missing, the script says so.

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

Sources: gruut README and `gruut-lang-de` on PyPI; phonemizer installation docs;
epitran README. All optional and outside the core.
