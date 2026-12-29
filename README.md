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

# German rap craft for coding agents.

**Taktwerk** is an open [Agent Skill](https://agentskills.io) for writing, reviewing and checking **German rap for Suno's v6.1 model**. It turns a brief or your own draft into a `TITLE` / `STYLE` / `EXCLUDE` / lyrics package, with a per-section delivery map and local mechanics checks before you spend credits.

It is an early-access workflow and a linter, not a hit generator. The core is local and offline; any Suno render happens only through your host's Suno tooling (for example Suno MCP) after a fresh explicit go — or you paste the text into Suno yourself. Unofficial; not affiliated with Suno.

## Who it is for today

- **It fits you if** you work with an Agent Skills client that has shell and file tools (for example Claude Code, Codex, Cursor, OpenCode, Gemini CLI or Copilot), and you want a repeatable German-rap brief → package → check workflow.
- **It can work for a non-coder** only with an assistant that installs and runs it; the install itself is still a coding-agent step. There is no point-and-click app.
- **It is not for you if** you need guaranteed Suno results, native-speaker certification, a general grammar checker, English-first songwriting, another music engine, or a finished hit.

## See what it does

**Before — one brief.**

```text
Write a German rap song about clearing out my father's flat and finding something I can't keep:
16er, hook, 16er, hook, end, boom-bap at 90 BPM.
```

**After — a package excerpt.** (From the audit's DEEP run; editorial illustration, not a controlled result or a gold standard.)

```text
TITLE: Hektor

STYLE: German vocals, dark 1990s underground Deutschrap at 90 BPM, hard boom-bap drums, dusty clipped snare, eerie minor-key sampled piano, cold driving upright bass, sparse arrangement, close dry male rap vocal, measured verses, hard clipped projected rapped hook, claustrophobic mix, brooding

EXCLUDE: trap, autotune, sung chorus, ad-libs, cheerful, pop

[Verse 1: dry close-mic, laid-back behind the beat, sparse drums]
Die Heizung läuft noch, doch die Wohnung ist kalt.
Sein Zeug steht noch da, und ich werd' hier nicht alt.
Seit März ist er im Heim, ein paar Straßen von hier.
Jetzt räum' ich seine Wohnung aus, die Schlüssel sind bei mir.

[Hook: dry solo male lead, hard clipped on-beat rapped, hard drums enter]
Ich räum' die Wohnung aus, ich pack' in Kisten,
was er hier gelassen hat – und du stehst mittendrin.
Ich kann dich nicht behalten.
Hektor, ich kann dich nicht behalten.
```

The full DEEP reply adds the remaining verses, a delivery map, checker results, references read and — if the optional second reader was run — its verdict, otherwise a stated reason it was skipped. `clean` means the mechanical checks passed — not that the lyric is good, native-perfect, or proven better. Audio was not rendered or heard for this example.

## What you get

| | |
|---|---|
| **Write / rework** | German rap lyrics from a short brief, or your own draft at a stated edit level. Changes are shown before words are replaced; replacements are never silent. |
| **Direct the delivery** | Pocket, energy, emotion, focus, breath and contractions for each section, carried into `STYLE` and lyric cues. |
| **Steer Suno** | Concrete `STYLE` / `EXCLUDE` prompts with **v6.1 as the Taktwerk default**; Suno publishes no account default, so check the picker. Model changes only on your explicit request. |
| **Check mechanics** | A local Python checker flags structure, length/density outliers, filler, prompt-syntax traps and more. It reports mechanics, not quality. |
| **Protect the budget** | Policy: every generation needs a fresh explicit go after the price and count are stated. These are workflow rules, not technical enforcement; host approvals remain the enforcement layer. |
| **Pick your pace** | **DEEP** (default): full package, checks, and an optional fresh-context second reader (different model family when available). **QUICK**: one fast draft and one focused self-check. |

**The loop:** brief → write → check → package → explicit go → human ears. Taktwerk handles the first four; the last two stay with you. Taktwerk cannot hear stress, pocket, rhyme in performance or whether a line sounds native.

## Honest limits

> [!IMPORTANT]
> **Taktwerk is an early-stage workflow and does not claim better songs.** Read the dated [known issues and evidence limits](skills/taktwerk/references/known-issues.md) before a paid render.

- **A linter, not a judge.** `check_song.py` and `flow_check.py` flag mechanics and outliers. Syllable counts are approximate; warnings are judgement calls. No rhyme analysis, no audio, no proofreading guarantee.
- **Not a proven win.** The only blind listener A/B was on skill **5.23.0**, QUICK arm, one model, page-only, three listeners: **7/15**, inside its pre-registered stop-claim band. The current DEEP default has never been compared with a baseline; round 2 was generated but never collected. Claims of superiority wait for a positive listener result.
- **Examples are fixtures, not gold standards.** The lyrics in `examples/`, the audit excerpt above and the four annotated 8-bar drafts are editorial candidates and regression material. They are not shipped in the package and have no independent native-rapper or performance certification.
- **Suno is probabilistic.** A tag is a request, not a guarantee. Taktwerk defaults to v6.1; Suno publishes no account default and selection can persist, so check the picker. v6.1 has documented clean-lead/vocal-stacking cautions, and no prompt trick guarantees a clean take.
- **No invented facts.** Number claims must trace to a source you supply. `--facts` checks whether detected number tokens appear there; it does not verify truth or attach a number to a claim.
- **No lyrics from existing songs ship.** Repository fixtures are original. Quotations, where present, follow `AGENTS.md` and `THIRD-PARTY.md`.

## Who can use it / requirements

| Need | Requirement |
|---|---|
| Agent | Any Agent Skills client that can run shell/file tools (DEEP may use an optional second reader; it records skipped work). Manual/other clients can load `SKILL.md`, but tools and second readers vary. |
| Installer | **Node.js ≥22.20** for `npx skills` (Skills CLI 1.12.2) — or manual copy, which avoids Node. |
| Checkers | **Python 3.12+**, stdlib only. If Python is blocked, validation is reported as skipped, not faked. |
| OS | **Windows is official**; Linux core checks are best-effort/experimental; **macOS is unsupported**. |
| Optional stack | G2P/audio/transcription: **Windows + Python 3.13 only**, network and model downloads, explicit yes first. Not needed for writing or mechanical checks. |

For a non-coder: hand this README and a brief to someone with a coding agent, or use an agent that can install it for you. Do not expect an unaided non-coder to install it from a terminal.

**Copy-paste handoff (non-coder).** Send your coding agent this message:

> Read https://github.com/mettbrot0815/taktwerk and install the pinned release using its README command for my client. Then ask me for the song brief one question at a time and write it in DEEP mode. Explain any file or command you need from me before running it.

**Plain-language map.** `TITLE` / `STYLE` / `EXCLUDE` are the three labels you paste into Suno; **DEEP** is the full package with checks, **QUICK** is one fast draft; the **delivery map** says how each section should be performed; the **checker** is a mechanical lint, not a quality verdict. The **second reader** is an optional extra pair of eyes when your agent has subagents.

## Quick start

**1. Install** the pinned release. In a normal terminal or an agent that supports prompts:

```sh
npx skills add mettbrot0815/taktwerk@v5.29.0 --global
```

Non-interactive installs (agents, CI, no TTY) must choose a client:

```sh
npx skills add mettbrot0815/taktwerk@v5.29.0 --agent <client> --global -y
# or every supported client:
npx skills add mettbrot0815/taktwerk@v5.29.0 --agent '*' --global -y
```

Without `--agent`, the installer asks a question and fails in a non-TTY shell. `<client>` is any client id the Skills CLI supports — for example `opencode`, `claude-code`, `codex`, `cursor`, `gemini-cli`, `github-copilot`, `cline`, `windsurf` or `hermes-agent`. Python is not needed to install the skill text; it is needed only for the checkers. See [Install and updates](#install-and-updates) for manual installs, other clients and upgrade commands.

**2. Ask your agent for a song:**

```text
Write a German rap song about clearing out my father's flat and finding something I can't keep:
16er, hook, 16er, hook, end, boom-bap at 90 BPM.
```

The agent asks one line — `DEEP` or `QUICK` — then at most four short content questions and works autonomously. For DEEP it returns the finished package, delivery map, checker results, and — when the optional second reader is run — its verdict (otherwise it records `second reader skipped: <reason>`). To review your own text instead:

```text
Tighten these lyrics without changing the story:
<paste your draft>
```

**3. Listen before you spend.** Rendering is always a separate, explicit step. One generation is **2 takes = 10 credits**; Max Mode is reported at **20 credits** (app label “Costs 2x credits per song”, observed 2026-12-22; official pages say only “more credits” — check the app's charge). A check request or feedback on an old take never counts as a render go.

## Install and updates

<details>
<summary><strong>Supported agents, manual install, updates and no-Node checks</strong></summary>

Taktwerk follows the open Agent Skills format. **Any client that reads Agent Skills can use it; no particular host is required, and OpenCode is one supported option among several.** Host load and behaviour vary by client and model; no host certification or two-host claim is made, and earlier loading records were gathered on OpenCode only. The core is offline and stdlib-only except the opt-in `check_update.py` GET.

```sh
# pinned release, interactive (needs a TTY):
npx skills add mettbrot0815/taktwerk@v5.29.0 --global

# non-interactive: choose one client, or '*' for every supported client
npx skills add mettbrot0815/taktwerk@v5.29.0 --agent <client> --global -y
npx skills add mettbrot0815/taktwerk@v5.29.0 --agent '*' --global -y

# optional: follow main instead of the pinned release
npx skills add mettbrot0815/taktwerk --agent <client> --global
```

The skill lives in its own folder, `skills/taktwerk/`; the installer does not copy `.github/`, handovers, maintainer scripts or fixtures. The CLI owns the client list and install paths; common locations:

| Agent | Project | Global |
|---|---|---|
| OpenCode | `.agents/skills/taktwerk` | `~/.config/opencode/skills/taktwerk` |
| oh-my-pi | not checked | `~/.omp/agent/skills/taktwerk` (seen on omp 19.8.14, 2026-12-28) |
| Hermes Agent | `.hermes/skills/taktwerk` | `~/.hermes/skills/taktwerk` |
| Codex | `.agents/skills/taktwerk` | `~/.agents/skills/taktwerk` |
| Claude Code | `.claude/skills/taktwerk` | `~/.claude/skills/taktwerk` |
| Cursor | `.agents/skills/taktwerk` | `~/.cursor/skills/taktwerk` |
| Gemini CLI | `.gemini/skills/taktwerk` | `~/.gemini/skills/taktwerk` |
| GitHub Copilot | `.agents/skills/taktwerk` (also `.github/skills/`, `.claude/skills/`) | `~/.copilot/skills/taktwerk` (also `~/.agents/skills/`) |
| Cline | `.cline/skills/taktwerk` | `~/.cline/skills/taktwerk` |
| Windsurf / Devin Desktop | `.devin/skills/taktwerk` (`.agents/skills/` and legacy `.windsurf/skills/` also read) | `~/.config/devin/skills/taktwerk` (`~/.agents/skills/` also read) |

The Skills CLI may install into a shared compatibility directory instead of the native path shown (for example, it installs OpenCode under `~/.agents/skills/taktwerk`, which OpenCode reads). Trust the path the installer reports; the table is for manual installs and native locations — check your client's docs if unsure.

**Manual install (no Node):** clone the public repo and copy or link only `skills/taktwerk/` into the skills directory your client reads. Never copy the repository root as the skill folder.

```sh
git clone https://github.com/mettbrot0815/taktwerk.git ~/taktwerk
cp -r ~/taktwerk/skills/taktwerk <your-client-skills-dir>/taktwerk
```

On Windows: `mklink /J "<your-client-skills-dir>\taktwerk" "%USERPROFILE%\taktwerk\skills\taktwerk"`.

Notes: **Codex CLI 0.176.0+ omits skill descriptions from its initial list by default** — invoke `$taktwerk` or set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml` if it does not auto-trigger. Reload or restart your client; start a new session and ask `Which skill did you use?` if unsure. If your client does not auto-load skills, tell it to read `skills/taktwerk/SKILL.md` first.

**Keep it current:**

```sh
npx skills check -g --source mettbrot0815/taktwerk    # read-only; exit 1 = update
npx skills update -g --source mettbrot0815/taktwerk   # apply
```

For a manual clone or symlink/junction, run `git -C ~/taktwerk pull` instead. `npx skills update` is the wrong tool for a symlinked dev copy because it tracks a content hash and may report an update when files are current. From inside the skill folder, `python scripts/check_update.py` is a no-Node, read-only advisory check of the installed version, `SKILL.md` and manifest hash against `main` or `--ref <tag>`. A higher version, changed skill text or changed manifest is reported as an update. Exit codes: `0` current/ahead, `1` update available, `2` could not check. It sends one GET to raw.githubusercontent.com; the rest of the core stays offline.

</details>

## Modes and edit levels

<details>
<summary><strong>DEEP, QUICK, L0–L3 and new versions</strong></summary>

- **DEEP** is the default for a new full song: brief/hook work, full lyric and delivery map, checks, and an optional fresh-context second reader (different model family when available) who diagnoses but never rewrites. Evidence lines state what was read, checked, rejected or skipped.
- **QUICK** runs on explicit request or for a direct fragment (a hook, verse, 16er or chorus returns that text without the wizard): one draft, one focused self-check, no checker-script sweep or second reader. It never quietly downgrades a DEEP request.
- **Your own text** is handled at a stated edit level: **L0** formatting only; **L1** line polish keeping story and most lines; **L2** rewrite of specified sections; **L3** new lyric from the same brief. The agent states the level and shows replacements before applying them.
- **A new version is a full delivery again:** it re-fills brief, package and generation settings rather than swapping only `STYLE`, marks unchanged values, reports what changed, and needs fresh review evidence.

</details>

## What the checker looks for

<details>
<summary><strong>Mechanics and spot checks — not quality</strong></summary>

Run checks on request or during DEEP; QUICK does not call them by default. Run from the installed skill folder (or use the absolute path to it):

```sh
python scripts/check_song.py song.txt
python scripts/check_song.py --lyrics-only draft.txt
python scripts/check_song.py --verse-only verse.txt
python scripts/check_song.py --rap verse.txt
python scripts/check_song.py --facts source.txt song.txt
python scripts/check_song.py --json song.txt
python scripts/check_jobs.py --strict jobs.json
```

`--lyrics-only` reviews a bare draft without `TITLE` / `STYLE` / `EXCLUDE`; `--verse-only` accepts a bare verse; `--rap` forces the rap profile and acts as a bare-verse check on a package-less draft; `--facts` cross-checks number tokens against a supplied source; `--json` is for agents. `clean` means no errors and no warnings — not that the lyric is good.

The full checker reports title, hook/repeated line, chorus shape, section order, optional style/exclude and lyric sizes, approximate syllable average/max and number tokens. It warns on:

- missing or odd structure, a verse number used twice, missing `[End]`, text after `[End]`, a chorus/hook that never repeats, or most repeated lines sitting outside the chorus;
- section headers with no delivery/arrangement cue, overlong cues, unknown tags, German section tags likely to be sung, breath-like tags such as `[breath]`;
- suspected style tags or bracket directions inside the lyrics or `STYLE`, and `TITLE:` / `STYLE:` / `EXCLUDE:` lines leaking into the lyric body;
- style negations, placeholder/template tokens, default tuning claims (`432 Hz`, `440 Hz`, `concert pitch` — style cues, not a tuning control), and suspected v6.1 clean-lead risk words or contextual phrases such as `big room` or `wide chorus`;
- too-short or overlong `STYLE`, and `EXCLUDE` longer than some APIs' 200-character cap;
- duplicate verses, strongly imbalanced verse line counts, a long line in the rap profile, filler, some clichés/stock phrases, abstract-noun stacking, number density and years written as digits;
- short-list German-language spot checks: transliterated or dropped umlauts, `du` mixed with clear formal address, a few word-order calques, `weil` verb order, English-leaning lines or a full English line, and a German lyric whose `STYLE` never names German vocals (also the reverse mismatch).

**That is a spot-check list, not complete language detection.** It is not a grammar checker, cannot reliably detect word-level code-switching or stress, and never certifies rhyme or quality. `rhyme_lab.py` returns candidate rhyme groups and stem/suffix/element echo hints — not exact-rhyme verdicts. `flow_check.py` is a tempo-aware density profile: `flow_check.py --bpm 90 --profile boom-bap-relaxed verse.txt` warns only on lines more than ±1.5 syllables/second from the chosen target; profiles are editorial starting points, not genre laws. Pass `--rap` only to `check_song.py`.

The package checker (`check_jobs.py`) also verifies `jobs.json` fields, unique ids/orders, settings, and that each lyric source matches its job or warns on drift. `--strict` treats warnings as failure for a handoff.

</details>

## Optional G2P, rhyme and audio tools

<details>
<summary><strong>Windows + Python 3.13 only — not needed to write or check</strong></summary>

The core is stdlib-only. Optional tools install into `tools/.venv` on Windows only, require Python 3.13 for the optional install, use the network and require your explicit yes. Preview with `--dry-run`:

```sh
python scripts/setup_tools.py --all --dry-run
python scripts/setup_tools.py --all
python scripts/doctor.py
```

- `phonemizer` + eSpeak NG — the maintained default G2P for `rhyme_lab.py --g2p phonemizer`; stress marks are used where supplied, otherwise stress is labelled unknown. `--all` installs `phonemizer` and, when no system eSpeak NG is found, extracts the SHA-256-pinned official 1.52.0 MSI into `tools/espeak/` without admin. The archived `gruut` backend was removed in 5.26.0.
- `epitran` — optional G2P alternative (`--g2p epitran`); its German model has no stress marks. On Windows + Python 3.13 it needs **Microsoft C++ Build Tools** (`editdistance==0.8.1` has no cp313 wheel; pip builds the sdist). Skip it if you lack Build Tools; phonemizer is the default.
- `librosa` + `soundfile` + `numpy` — `tools/audio/take_check.py` for duration, tempo and beat-grid outliers against written bars; WAV and MP3 work without system ffmpeg.
- `faster-whisper` + `av` — optional timestamped transcript and word alignment of a supplied render; model downloads need `--allow-model-download`. `--device auto` tries CUDA float16 when CTranslate2 reports a CUDA device and retries CPU int8 only on a recognised CUDA/library failure (missing cuBLAS/cuDNN, CUDA driver/decode error); a missing/corrupt model or bad audio surfaces immediately, and if both attempts fail the CPU error keeps the CUDA error as its cause. On the 2026-12-29 RTX 3060 proof the CTranslate2 CUDA path lacked `cublas64_12.dll`, so auto fell back to CPU. Explicit `--device cuda` does not fall back.
- `demucs` — optional vocal separation for `take_check.py --separate`, installed into its own `tools/.venv-separate` (`--separate`, not part of `--all`); CUDA torch is the default when an NVIDIA GPU is present, CPU-only is the fallback (`--cpu-only`/`--gpu` override); `--device auto` prefers GPU. CUDA separation verified on Windows 11 + RTX 3060 (2026-12-29, `torch 2.16.0+cu132`). Torch-scale; downloads its model on first use.

See [`skills/taktwerk/tools/README.md`](skills/taktwerk/tools/README.md) and the G2P/audio READMEs.

</details>

## Research note — not product guidance

The maintainer's historical Suno v6.1 research pack — including unofficial third-party API providers and community claims — is archived at [`archive/suno-v6-1-research/README.md`](archive/suno-v6-1-research/README.md). It is **not shipped with the skill and is not supported product guidance**. Taktwerk ships no API client and handles no keys; the pack's provider information is research only and may be stale. Verify official Suno sources before spending.

## Evidence so far

<details>
<summary><strong>What the v6.1 field notes and blind tests do and do not show</strong></summary>

**v6.1 field notes.** Six paid v6.1 jobs (12 takes) on two songs, one listener, one account. Four takes were accepted: two from a dark 1990s boom-bap brief at 88 BPM, two from the clean rerender of a darker 94 BPM direction. A 140 BPM trap version was rejected as too electronic; an organ-led “organic” retry was heard as less gangster. The clean pair came from a hash-checked canonical package and matched on read-back with zero deviations. This is low-confidence own-run field evidence, not a controlled trial. The dated story and limits are in [the field notes](docs/field-notes-v6.1.md).

**Blind A/B.** One pre-registered round, skill 5.23.0 QUICK, five briefs, three page-only listeners, one model: 7/15, inside the pre-registered 0–8 no-superiority band. Round 2 was generated but never collected. **No current-version outcome study exists; the DEEP default has never been compared with a baseline.** The 95% interval at n=15 is wide; this is “not shown”, not proof of no effect.

**Native review.** Independent review exists only as silent page/unspecified page-only records on unshipped fixtures; no independent native read-aloud/rap or render-listening study has been completed. The checker's precision and recall are unmeasured.

</details>

## Releases and verification

Releases are cut from `main` through PRs and CI. Each annotated `v*` tag triggers a release workflow that checks the tag against `metadata.version`, builds the allowlist zip from `skills/taktwerk/`, writes `SHA256SUMS`, attests provenance, publishes the GitHub Release, then re-downloads the published assets to verify checksum/attestation/self-tests/clean install and attaches `release-evidence.json` with a verification block in the release notes. **Current release: [`v5.29.0`](https://github.com/mettbrot0815/taktwerk/releases/tag/v5.29.0).**

```sh
sha256sum -c SHA256SUMS
gh attestation verify taktwerk-5.29.0.zip --repo mettbrot0815/taktwerk
```

The manifest hash inside the zip catches stale shipped files; the release checksum and attestation are the provenance record. Prefer a pinned tag or verified release zip over an unpinned branch install. The latest release notes and full history are in [`CHANGELOG.md`](CHANGELOG.md) and [`HANDOVER.md`](HANDOVER.md).

## Security, feedback and license

- **Security:** see [`SECURITY.md`](SECURITY.md) for the trust model, release verification and private vulnerability reporting. Never post tokens, private repository names, personal data or exploit details in a public issue.
- **Feedback:** open an [issue](https://github.com/mettbrot0815/taktwerk/issues). Useful reports say which agent and model loaded the skill, the prompt, the output, and which rule or tag failed. Issues are public: share at most one line of your own lyric and a few style keywords — never a whole lyric, anyone else's lyrics, or account credentials.
- **Contributing:** read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`AGENTS.md`](AGENTS.md); run the canonical checks in [`RELEASE.md`](RELEASE.md) §3 before a PR.
- **License:** text and documentation **CC BY 4.0**; scripts and configuration **MIT**. Third-party quotations remain with their authors and are excluded from the CC BY grant. See [`LICENSE`](LICENSE) and [`THIRD-PARTY.md`](THIRD-PARTY.md).

<details>
<summary><strong>Repository map</strong></summary>

```text
skills/taktwerk/             # installable skill (this folder only goes into your agent)
├── SKILL.md                 # the method, loaded on use
├── references/              # core craft/rap/delivery, on-demand lookup notes, anti-slop, voices,
│                            # vocabulary, review, optional reader, genres, Suno, workflows, scripts, sources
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
