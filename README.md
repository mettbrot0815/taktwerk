<p align="center">
  <img src="docs/brand/banner.png" alt="Taktwerk — German rap craft for Suno v6.1. Lyrics, delivery, prompts, checks." width="100%">
</p>

<p align="center">
  <a href="https://github.com/mettbrot0815/taktwerk/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/mettbrot0815/taktwerk?style=flat-square&amp;label=release&amp;labelColor=11131a&amp;color=ff4d1a"></a>
  <a href="https://github.com/mettbrot0815/taktwerk/actions/workflows/validate.yml"><img alt="Validate CI" src="https://github.com/mettbrot0815/taktwerk/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <img alt="Agent Skill format" src="https://img.shields.io/badge/format-Agent%20Skill-ff4d1a?style=flat-square&amp;labelColor=11131a">
  <img alt="Python 3.12+" src="https://img.shields.io/badge/python-3.12%2B-11131a?style=flat-square">
  <img alt="License: CC BY 4.0 text, MIT code" src="https://img.shields.io/badge/license-CC%20BY%204.0%20%2F%20MIT-11131a?style=flat-square">
  <img alt="Status: early access, v6.1 field notes" src="https://img.shields.io/badge/status-early%20access%20%C2%B7%20v6.1%20field%20notes-11131a?style=flat-square">
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> &nbsp;·&nbsp;
  <a href="#what-you-get"><strong>What you get</strong></a> &nbsp;·&nbsp;
  <a href="#the-loop"><strong>The loop</strong></a> &nbsp;·&nbsp;
  <a href="#field-notes-from-v61"><strong>Field notes</strong></a> &nbsp;·&nbsp;
  <a href="#honest-limits"><strong>Honest limits</strong></a> &nbsp;·&nbsp;
  <a href="#install-and-updates"><strong>Install</strong></a> &nbsp;·&nbsp;
  <a href="#releases-and-verification"><strong>Releases</strong></a>
</p>

# German rap craft for coding agents.

**Taktwerk** is an open [Agent Skill](https://agentskills.io) that writes and reviews German rap for Suno's **v6.1** model. Give it a brief or your own draft and it returns a complete working package: **`TITLE` / `STYLE` / `EXCLUDE` / lyrics**, a per-section delivery map, and mechanical checks before you spend a credit.

It is a method and a linter, not a hit generator. The core stays local and offline; any Suno render happens only through your agent's Suno tooling after a fresh explicit go. Unofficial and not affiliated with Suno.

<p align="center">
  <img src="docs/assets/pipeline.png" alt="The Taktwerk loop: brief, write, check, package. A linter, not a judge; your ear decides." width="100%">
</p>

## What you get

| | |
|---|---|
| **Write / rework** | German rap lyrics from a short brief, or your own draft reviewed at a stated edit level. Changes are shown before words are replaced; replacements are never silent. |
| **Direct the delivery** | Pocket, energy, emotion, focus, breath and contractions for every section, carried consistently into `STYLE` and the lyric cues. |
| **Steer Suno** | Concrete `STYLE` and `EXCLUDE` prompts, with **v6.1 as the Taktwerk default** and model changes only on your explicit request. Suno publishes no account default, so check the picker. Includes hard German street / gangster-rap guidance and clean-lead cautions. |
| **Check the mechanics** | A local Python checker flags structure, length and density outliers, filler and stock phrasing, prompt-syntax traps and more. It reports mechanics, not quality. |
| **Protect the budget** | Every generation needs a fresh explicit go. The agent names the price first, runs only the agreed count, and reports credits before → after. Feedback is never consent to render. |
| **Pick your pace** | **DEEP** (default): full package, checks and a fresh-context second reader when your host supports subagents. **QUICK**: one fast draft, one focused self-check. |

### The loop

**Brief → write → check → package → explicit go → human ears.** Taktwerk handles the first four steps. The last two stay with you.

<p align="center">
  <img src="docs/assets/checker-output.png" alt="Actual Taktwerk checker output for examples/example-de.txt: style 229, exclude 34, lyrics 2135, sections 5, lines 40; syllables approx avg 12.3 max 16; title mentions 2; hook x2; order Verse 1 > Hook > Verse 2 > Hook > End; clean. Mechanics only." width="100%">
</p>

<p align="center"><sub>Actual output for <a href="examples/example-de.txt"><code>examples/example-de.txt</code></a>. <code>clean</code> means the mechanical checks passed. It does not mean the lyric is a hit, native-perfect, or proven better.</sub></p>

## Field notes from v6.1

We spent paid credits on the default model and wrote down what landed and what missed.

- **Landed:** a dark 1990s boom-bap brief at 88 BPM — dusty hard drums, sparse minor-key sampled piano, cold upright bass, close dry snarling male rap, rapped hook — produced **two v6.1 takes the listener accepted**; he named one his favourite.
- **Rejected as too electronic:** a trap version at 140 BPM with distorted 808 and a bell melody.
- **Rejected as less gangster:** an “organic” retry at 94 BPM with dusty break, upright bass, organ and muted guitar was heard as **not electronic** with rap that was “good and still gangster” — but the beat was organ-heavy, “funny”, and lost its menace.
- **What the listener approved next:** a darker boom-bap bed with hard dusty drums, fat gritty bass, low ominous strings and no organ, keeping the same dry aggressive rap delivery. An earlier batch with that sound reached Suno with transcription errors and was not accepted as a master. The clean pair came from the hash-checked canonical package and matched on read-back (title, STYLE, EXCLUDE, lyrics) with zero deviations; the listener accepted **both takes** as gangster rap that sound good.

One listener, one account, six paid v6.1 jobs (12 takes): low-confidence field evidence, not a controlled trial. The prompt lessons are in the skill; the dated story and limits are in [the field notes](docs/field-notes-v6.1.md).

## Quick start

**1. Install the skill** with the [Skills CLI](https://github.com/vercel-labs/skills), pinned to a verified release:

```sh
npx skills add mettbrot0815/taktwerk@v5.28.3 --global
```

The installer detects supported clients and prompts for the target; add `--agent <client>` (or `--agent '*'` for every supported client) for a non-interactive install, or see [install paths and updates](#install-and-updates). OpenCode is one supported option among several, not a requirement. Python 3.12+ is needed only for the checkers; optional tools need Windows and Python 3.13.

**2. Ask your agent for a song:**

```text
Write a German rap song about clearing out my father's flat and finding something I can't keep:
16er, hook, 16er, hook, end, boom-bap at 90 BPM.
```

The agent asks one line — `DEEP` or `QUICK` — then at most four short content questions and works autonomously. For DEEP it returns the finished package, delivery map, checker results, and the second reader's verdict. To review your own text instead:

```text
Tighten these lyrics without changing the story:
<paste your draft>
```

**3. Listen before you spend.** Rendering is always a separate, explicit step. One generation is **2 takes = 10 credits**; Max Mode is reported at **20 credits** (app label “Costs 2x credits per song”, observed 2026-12-22; official pages say only “more credits” — check the app's charge). A check request or feedback on an old take never counts as a render go.

## Honest limits

> [!IMPORTANT]
> **Taktwerk is an early-stage workflow and does not claim better songs.** Read the dated [known issues and evidence limits](skills/taktwerk/references/known-issues.md) before a paid render.

- **A linter, not a judge.** `check_song.py` and `flow_check.py` flag mechanical issues and outliers. Syllable counts are approximate; warnings are judgement calls. It cannot hear stress, pocket, rhyme quality or whether a line sounds native — your ear decides.
- **Not a proven win.** The only blind listener A/B (QUICK arm, pre-5.25.8, one model, page-only) finished 7/15, inside its pre-registered stop-claim band. Claims of superiority wait for a positive listener result.
- **Examples are fixtures, not gold standards.** The original lyrics in `examples/` and the four annotated 8-bar drafts are editorial candidates and regression material. They are not shipped in the package and have no independent native-rapper or performance certification.
- **Suno is probabilistic.** A tag is a request, not a guarantee. **Taktwerk defaults to v6.1; the model changes only on your explicit request.** Suno publishes no account default and selection can persist, so check the picker; v6.1 has documented clean-lead / vocal-stacking cautions and no prompt trick guarantees a clean take.
- **No invented facts.** Number claims must trace to a source you supply. `--facts` checks whether detected number tokens appear there; it does not verify truth or attach a number to a claim.
- **No lyrics from existing songs ship.** Repository fixtures are original. Quotations, where present, follow `AGENTS.md` and `THIRD-PARTY.md`.

## Install and updates

<details>
<summary><strong>Supported agents, pinning, manual install and updates</strong></summary>

Taktwerk follows the open Agent Skills format. **Any client that reads Agent Skills can use it; no particular host is required, and OpenCode is one supported install option among several.** Host load and behaviour vary by client and model; no host certification or two-host claim is made, and earlier loading records were gathered on OpenCode only. Requirements: an Agent Skills-compatible client, and Python 3.12+ for the checkers. **Windows is the official platform; Linux core checks are best effort (experimental); macOS is not supported.** Optional G2P/audio tools are supported on Windows only and require Python 3.13. The core is offline and stdlib-only except for the opt-in `check_update.py` GET.

```sh
# pinned release (recommended): installer detects clients and prompts
npx skills add mettbrot0815/taktwerk@v5.28.3 --global

# non-interactive: choose one client, or '*' for every supported client
npx skills add mettbrot0815/taktwerk@v5.28.3 --agent <client> --global -y
npx skills add mettbrot0815/taktwerk@v5.28.3 --agent '*' --global -y

# optional: follow main instead of the pinned release
npx skills add mettbrot0815/taktwerk --agent <client> --global
```

`<client>` is any client id the Skills CLI supports — for example `opencode`, `claude-code`, `codex`, `cursor`, `gemini-cli`, `github-copilot`, `cline`, `windsurf` or `hermes-agent`. The skill lives in its own folder, `skills/taktwerk/`; the installer does not copy `.github/`, handovers, maintainer scripts or fixtures. The CLI owns the client list and install paths; the table below lists common locations for reference.

| Agent | Project | Global |
|---|---|---|
| OpenCode | `.agents/skills/taktwerk` | `~/.config/opencode/skills/taktwerk` |
| oh-my-pi | not checked | `~/.omp/agent/skills/taktwerk` (seen on omp 19.8.14, 2026-12-28) |
| Hermes Agent | `.hermes/skills/taktwerk` | `~/.hermes/skills/taktwerk` |
| Codex | `.agents/skills/taktwerk` | `~/.agents/skills/taktwerk` |
| Claude Code | `.claude/skills/taktwerk` | `~/.claude/skills/taktwerk` |
| Cursor | `.agents/skills/taktwerk` | `~/.cursor/skills/taktwerk` |
| Gemini CLI | `.agents/skills/taktwerk` | `~/.gemini/skills/taktwerk` |
| GitHub Copilot | `.agents/skills/taktwerk` (also `.github/skills/`, `.claude/skills/`) | `~/.copilot/skills/taktwerk` (also `~/.agents/skills/`) |
| Cline | `.cline/skills/taktwerk` | `~/.cline/skills/taktwerk` |
| Windsurf / Devin Desktop | `.devin/skills/taktwerk` (`.agents/skills/` and legacy `.windsurf/skills/` also read) | `~/.config/devin/skills/taktwerk` (`~/.agents/skills/` also read) |

The Skills CLI may install into a shared compatibility directory instead of the
native path shown (for example, it installs OpenCode under
`~/.agents/skills/taktwerk`, which OpenCode reads). Trust the path the installer
reports; the table is for manual installs and native locations — check your
client's docs if unsure.

**Manual install:** clone the public repo and copy or link only `skills/taktwerk/` into the skills directory your client reads. Never copy the repository root as the skill folder. Use the global path from the table above, or your client's documented location.

```sh
git clone https://github.com/mettbrot0815/taktwerk.git ~/taktwerk
cp -r ~/taktwerk/skills/taktwerk <your-client-skills-dir>/taktwerk
```

On Windows: `mklink /J "<your-client-skills-dir>\taktwerk" "%USERPROFILE%\taktwerk\skills\taktwerk"`.

Notes: **Codex CLI 0.176.0+ omits skill descriptions from its initial list by default** — invoke `$taktwerk` or set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml` if it does not auto-trigger. Client-specific extras like that one are optional hints, not requirements. Reload your client (for example `/reload` or `opencode reload` in OpenCode V2, or any reload command your client offers) or restart it; start a new session and ask `Which skill did you use?` if unsure. If your client does not auto-load skills, tell it to read `skills/taktwerk/SKILL.md` first.

**Keep it current:**

```sh
npx skills check -g --source mettbrot0815/taktwerk    # read-only; exit 1 = update
npx skills update -g --source mettbrot0815/taktwerk   # apply
```

For a manual clone or symlink/junction, run `git -C ~/taktwerk pull` instead. `npx skills update` is the wrong tool for a symlinked dev copy because it tracks a content hash and may report an update when files are current. From inside the skill folder, `python scripts/check_update.py` is a no-Node, read-only advisory check of the installed version, `SKILL.md` and manifest hash against `main` or `--ref <tag>`. A higher version, changed skill text or changed manifest is reported as an update. Exit codes: `0` current/ahead, `1` update available, `2` could not check. It sends one GET to raw.githubusercontent.com; the rest of the core stays offline.

</details>

<details>
<summary><strong>What the checker looks for</strong></summary>

Run checks on request or during DEEP; QUICK does not call them.

```sh
python scripts/check_song.py song.txt
python scripts/check_song.py --lyrics-only draft.txt
python scripts/check_song.py --verse-only verse.txt
python scripts/check_song.py --rap verse.txt
python scripts/check_song.py --facts source.txt song.txt
python scripts/check_song.py --json song.txt
python scripts/check_jobs.py --strict jobs.json
```

`--lyrics-only` reviews a bare draft without `TITLE` / `STYLE` / `EXCLUDE`; `--verse-only` accepts a bare verse; `--rap` forces the rap profile and acts as a bare-verse check on a package-less draft; `--facts` cross-checks number tokens against a supplied source; `--json` is for agents.

The full checker reports the title, hook, chorus shape, section order, optional style/exclude and lyric sizes, approximate syllable average/max and number tokens. It warns on:

- missing or odd structure, a verse number used twice, missing `[End]`, text after `[End]`, a chorus/hook that never repeats, or most repeated lines sitting outside the chorus;
- section headers with no delivery/arrangement cue, overlong cues, unknown tags, German section tags likely to be sung, breath-like tags such as `[breath]`;
- suspected style tags or bracket directions inside the lyrics or `STYLE`, and `TITLE:` / `STYLE:` / `EXCLUDE:` lines leaking into the lyric body;
- style negations, placeholder/template tokens, default tuning claims (`432 Hz`, `440 Hz`, `concert pitch` — style cues, not a tuning control), and suspected v6.1 clean-lead risk words or contextual phrases such as `big room` or `wide chorus`;
- too-short or overlong `STYLE`, and `EXCLUDE` longer than some APIs' 200-character cap;
- duplicate verses, strongly imbalanced verse line counts, a long line in the rap profile, filler, some clichés/stock phrases, abstract-noun stacking, number density and years written as digits;
- short-list German-language spot checks: transliterated or dropped umlauts, `du` mixed with formal address, a few word-order calques, `weil` verb order, English-leaning lines or a full English line, and a German lyric whose `STYLE` never names German vocals (also the reverse mismatch: an English-leaning lyric under `German vocals`).

**That is a spot-check list, not complete language detection.** It is not a grammar checker, cannot reliably detect word-level code-switching or stress, and never certifies rhyme or quality. `rhyme_lab.py` returns candidate rhyme groups and stem/suffix/element echo hints — not exact-rhyme verdicts. `flow_check.py` is a tempo-aware density profile: `flow_check.py --bpm 90 --profile boom-bap-relaxed verse.txt` warns only on lines more than ±1.5 syllables/second from the chosen target; profiles are editorial starting points, not genre laws. Pass `--rap` only to `check_song.py`.

The package checker (`check_jobs.py`) also verifies `jobs.json` fields, unique ids/orders, settings, and that each lyric source matches its job or warns on drift. `--strict` treats warnings as failure for a handoff.

</details>

<details>
<summary><strong>Optional G2P, rhyme and audio tools</strong></summary>

The core is stdlib-only. Optional tools install into `tools/.venv` on Windows only, require Python 3.13 for the optional install, use the network and require your explicit yes. Preview with `--dry-run`:

```sh
python scripts/setup_tools.py --all --dry-run
python scripts/setup_tools.py --all
python scripts/doctor.py
```

- `phonemizer` + eSpeak NG — the maintained default G2P for `rhyme_lab.py --g2p phonemizer`; stress marks are used where supplied, otherwise stress is labelled unknown. `--all` installs `phonemizer` and, when no system eSpeak NG is found, extracts the SHA-256-pinned official 1.52.0 MSI into `tools/espeak/` without admin. The archived `gruut` backend was removed in 5.26.0.
- `epitran` — optional G2P alternative (`--g2p epitran`); its German model has no stress marks. On Windows + Python 3.13 it needs **Microsoft C++ Build Tools** (`editdistance==0.8.1` has no cp313 wheel; pip builds the sdist). Skip it if you lack Build Tools; phonemizer is the default.
- `librosa` + `soundfile` + `numpy` — `tools/audio/take_check.py` for duration, tempo and beat-grid outliers against written bars; WAV and MP3 work without system ffmpeg.
- `faster-whisper` + `av` — optional timestamped transcript and word alignment of a supplied render; model downloads need `--allow-model-download`. `--device auto` tries CUDA float16 when CTranslate2 reports a CUDA device and retries CPU int8 if CUDA load/run fails; on the 2026-12-29 RTX 3060 proof the CTranslate2 CUDA path lacked `cublas64_12.dll`, so auto fell back to CPU. Explicit `--device cuda` does not fall back.
- `demucs` — optional vocal separation for `take_check.py --separate`, installed into its own `tools/.venv-separate` (`--separate`, not part of `--all`); CUDA torch is the default when an NVIDIA GPU is present, CPU-only is the fallback (`--cpu-only`/`--gpu` override); `--device auto` prefers GPU. CUDA separation verified on Windows 11 + RTX 3060 (2026-12-29, `torch 2.16.0+cu132`). Torch-scale; downloads its model on first use.

See [`skills/taktwerk/tools/README.md`](skills/taktwerk/tools/README.md) and the G2P/audio READMEs.

</details>

<details>
<summary><strong>Modes and edit levels</strong></summary>

- **DEEP** is the default for a new full song: brief/hook work, full lyric and delivery map, checks, and — when your agent supports subagents — a fresh-context second reader who diagnoses but never rewrites. Evidence lines state what was read, checked, rejected or skipped.
- **QUICK** runs on explicit request or for a direct fragment (a hook, verse, 16er or chorus returns that text without the wizard): one draft, one focused self-check, no checker-script sweep or second reader. It never quietly downgrades a DEEP request.
- **Your own text** is handled at a stated edit level: **L0** formatting only; **L1** line polish keeping story and most lines; **L2** rewrite of specified sections; **L3** new lyric from the same brief. The agent states the level and shows replacements before applying them.
- **A new version is a full delivery again:** it re-fills brief, package and generation settings rather than swapping only `STYLE`, marks unchanged values, reports what changed, and needs fresh review evidence.

</details>

<details>
<summary><strong>Repository map</strong></summary>

```text
skills/taktwerk/             # installable skill (this folder only goes into your agent)
├── SKILL.md                 # the method, loaded on use
├── references/              # craft, delivery, anti-slop, rap, voices, vocabulary, review,
│                            # second reader, genres, Suno, workflows, scripts, sources, known issues
├── scripts/                 # check_song, check_jobs, rhyme_lab, flow_check, pronunciation_sheet,
│                            # setup_tools, doctor, check_update, validate_skill
├── tools/                   # optional G2P and audio checks
├── TESTING.md, PACKAGE-README.md, THIRD-PARTY.md, LICENSE
# repository only (not installed by the Skills CLI, not in the package zip)
scripts/                     # maintainer tools: package, ranking_form, check_rap_examples
examples/                    # original regression fixtures; not gold standards
.github/                     # CI, pre-registrations and eval result summaries
docs/                        # brand assets and maintainer research notes
archive/                     # frozen history: handovers, backlogs, superseded reports, retired eval harnesses
README.md, AGENTS.md, CLAUDE.md, HANDOVER.md, RELEASE.md, CONTRIBUTING.md,
SECURITY.md, CHANGELOG.md, pyproject.toml
```

Full method and evidence policy live in [`AGENTS.md`](AGENTS.md) and [`RELEASE.md`](RELEASE.md); the 15-minute tester session is in [`skills/taktwerk/TESTING.md`](skills/taktwerk/TESTING.md).

</details>

## Update and get all features

**1. Update the skill** from a pinned, verified release (recommended):

```sh
npx skills add mettbrot0815/taktwerk@v5.28.3 --global
```

Choose the client(s) to update and replace the old `taktwerk` folder when
prompted. For a non-interactive update: add `--agent <client> --global -y`
(or `--agent '*' --global -y` for every supported client). With a manual
zip/folder install, replace the **whole** old `taktwerk` folder with the new
one — do not merge folders. Start a new agent session afterwards so the new
skill text is loaded. Verify the installed `SKILL.md` says
`version: "5.28.3"` and `python scripts/doctor.py` reports core files OK.

**2. Install the optional feature stack** (Windows + Python 3.13; core alone
still runs on Python 3.12+). Run these from the installed skill folder
(the one containing `SKILL.md`):

```sh
# Preview exactly what will be installed/downloaded:
python scripts/setup_tools.py --all --dry-run

# G2P (phonemizer + portable eSpeak NG), audio analysis, faster-whisper:
python scripts/setup_tools.py --all --yes

# Optional vocal separation (Demucs): GPU CUDA build by default on NVIDIA;
# CPU-only fallback when no NVIDIA GPU is detected:
python scripts/setup_tools.py --separate --yes
# Force a build:  --separate --gpu --yes   or   --separate --cpu-only --yes

# Optional alternative G2P (no stress marks):
python scripts/setup_tools.py --g2p epitran --yes
```

`--all --yes` installs from hash-locked files and extracts the SHA-256-pinned
portable eSpeak NG MSI when system eSpeak is absent. `--separate` installs
`demucs.lock` (CUDA torch 2.16.0+cu132) when `nvidia-smi` is found, otherwise
`demucs-cpu.lock` (CPU torch 2.16.0); the CUDA install passes PyTorch's
`cu132` index (`--extra-index-url https://download.pytorch.org/whl/cu132`) to
pip. Epitran is optional and, on Windows + Python 3.13, needs Microsoft C++
Build Tools (the wizard prints a note; pip otherwise fails building
`editdistance==0.8.1` from sdist; no shim is shipped). A legacy `tools/.venv` from an older
Python is detected and replaced with Python 3.13 automatically. Nothing is
silently installed system-wide; run `python scripts/doctor.py` to see what is
present.

**3. Use every feature** with the wizard's interpreter
(`tools/.venv/Scripts/python.exe`; shown as `$py` below in PowerShell):

```powershell
$py = "tools/.venv/Scripts/python.exe"

# Stress-aware IPA + rhyme candidates:
& $py scripts/rhyme_lab.py --g2p phonemizer song.txt

# Take check: duration, tempo, beat grid vs written bars:
& $py tools/audio/take_check.py take.wav --bpm 90 --lyric song.txt

# Transcript (first use needs --allow-model-download; then cached):
& $py tools/audio/take_check.py take.wav --transcribe --model base --allow-model-download

# Word-level alignment against the lyric (downloads large-v3-turbo on first use):
& $py tools/audio/take_check.py take.wav --lyric song.txt --align --allow-model-download

# Vocal separation + transcript: GPU is preferred automatically, CPU fallback;
# add --device cpu or --device cuda to force a device:
& $py tools/audio/take_check.py take.wav --separate --transcribe --model base --allow-model-download

# Epitran alternative on legacy Windows code pages needs UTF-8 mode:
$env:PYTHONUTF8 = "1"; & $py scripts/rhyme_lab.py --g2p epitran song.txt
```

`--device auto` (default for `take_check.py`) tries CUDA first and falls back
to CPU when that path is unusable: Demucs selects CUDA when the separate
venv's torch reports it available (verified 2026-12-29 on Windows 11 + RTX
3060: CUDA separation succeeded); faster-whisper tries CUDA float16 when
CTranslate2 reports a CUDA device and retries CPU int8 if CUDA load or
decoding fails, with a note on stderr (on the same proof the CTranslate2 CUDA
path lacked `cublas64_12.dll`, so auto transcription and alignment ran on CPU
and succeeded). `--device cpu` or `--device cuda` forces one; explicit
`--device cuda` surfaces the real error instead of falling back. Model weights
are not bundled: Whisper downloads only with `--allow-model-download`, Demucs
on first `--separate`, and the eSpeak MSI only during the optional install.
Nothing here renders to Suno or spends credits.

## Releases and verification

Releases are cut from `main` through PRs and CI. Each annotated `v*` tag triggers a release workflow that checks the tag against `metadata.version`, builds the allowlist zip from `skills/taktwerk/`, writes `SHA256SUMS`, attests provenance, and publishes the GitHub Release. **Current release: [`v5.28.3`](https://github.com/mettbrot0815/taktwerk/releases/tag/v5.28.3).**

```sh
sha256sum -c SHA256SUMS
gh attestation verify taktwerk-5.28.3.zip --repo mettbrot0815/taktwerk
```

The manifest hash inside the zip catches stale shipped files; the release checksum and attestation are the provenance record. Prefer a pinned tag or verified release zip over an unpinned branch install. The latest release notes and full history are in [`CHANGELOG.md`](CHANGELOG.md) and [`HANDOVER.md`](HANDOVER.md).

## Security, feedback and license

- **Security:** see [`SECURITY.md`](SECURITY.md) for the trust model, release verification and private vulnerability reporting. Never post tokens, private repository names, personal data or exploit details in a public issue.
- **Feedback:** open an [issue](https://github.com/mettbrot0815/taktwerk/issues). Useful reports say which agent and model loaded the skill, the prompt, the output, and which rule or tag failed. Issues are public: share at most one line of your own lyric and a few style keywords — never a whole lyric, anyone else's lyrics, or account credentials.
- **Contributing:** read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`AGENTS.md`](AGENTS.md); run the canonical checks in [`RELEASE.md`](RELEASE.md) §3 before a PR.
- **License:** text and documentation **CC BY 4.0**; scripts and configuration **MIT**. Third-party quotations remain with their authors and are excluded from the CC BY grant. See [`LICENSE`](LICENSE) and [`THIRD-PARTY.md`](THIRD-PARTY.md).
