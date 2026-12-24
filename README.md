# Taktwerk

![Taktwerk — metronome T with orange pendulum](docs/brand/banner.png)

**German rap songwriting for Suno, with a checker.**

![license: CC BY 4.0 / MIT](https://img.shields.io/badge/license-CC%20BY%204.0%20%2F%20MIT-blue)
![python: 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB)

Taktwerk is an **Agent Skill for coding agents**: OpenCode, Claude Code, Codex,
Cursor, Gemini CLI, GitHub Copilot, Cline, Windsurf and any other client that
reads the open [Agent Skills](https://agentskills.io) format.

It writes and reviews German rap lyrics, builds Suno v6-family style prompts,
and can validate the text before you spend credits. It is not a prompt pack, and
it is not an API client: it produces text you paste into Suno.

Read `references/known-issues.md` before a paid render or any quality claim:
model-picker changes, v6.1 vocal stacking, open evidence gaps, checker limits
and credit costs, dated and labelled by confidence.

> Unofficial. Not affiliated with Suno.

## Why Taktwerk

- **German rap first.** Compounds, umlauts, word stress and the pronunciation
  failures Suno actually makes are the centre of the method. English words
  inside German lyrics are fine; an English-language song only on explicit
  request.
- **A method, not a word list.** A five-question wizard (mode line plus up to
  four content questions), seven craft answers, three gates (concrete detail,
  spoken language, hook), and an anti-slop repair ladder that names the
  mechanism instead of banning words.
- **A delivery pass, not just a lyric.** Every song gets a per-section map of
  pocket, energy, emotion, space and contractions (`references/delivery.md`),
  so the vocal changes on purpose instead of reading flat.
- **Spend guardrails.** The agent asks before every generation, states what it
  costs (one generation = 2 takes = 10 credits; Max Mode 20, app label
  "Costs 2x credits per song", observed 2026-12-22) and
  reports credits before → after; feedback on a take never counts as a render go.
  Project instruction files guide craft but never override consent, spending or
  safety rules.
- **Bring your own text.** A draft, an existing lyric, a translation or a poem
  is reviewed at a stated level **L0–L3**, with the changes shown before
  anything is replaced.
- **A checker you call when you want one.** Limits, structure, chorus
  consistency, line length, syllable density, number density, filler, slop,
  Style negations, repeat shorthand, overlong cues, sung parentheses and text
  after `[End]`. It reports the title, hook, chorus shape and section order.
  Ordinary writing does not run it by default; an explicit check request or a
  DEEP task does.
- **Rap as the lead wedge.** A mode-relative diagnosis (battle, storytelling,
  street, trap), a high-skill axis table and a scene map instead of a canon.
  Repository evaluation material also holds four annotated 8-bar rap drafts:
  editorial candidates, not shipped in the package, not native- or
  performance-certified.
- **A second reader for DEEP work.** For DEEP new songs, reviews and audits,
  when your agent supports subagents, a fresh context checks the text; it
  diagnoses, never rewrites. QUICK never spawns one.
- **Optional power tools.** IPA-based rhyme candidates (stress-aware when the
  G2P backend supplies stress), tempo-aware rap-pocket density profiles that
  flag outliers more than 1.5 syllables/s above or below the chosen target, a
  pronunciation sheet, and a take check with an optional Whisper transcript.

## Quick start

Install the skill once:

```sh
npx skills add mettbrot0815/taktwerk --agent opencode --global
```

Then ask your agent:

```text
Write a German rap song about clearing out my father's flat and finding something I can't keep: 16er, hook, 16er, hook, end, boom-bap at 90 BPM.
```

The agent loads `SKILL.md`, asks one line - DEEP (default) or QUICK - then at
most four short content questions, and works in **DEEP**: hook candidates,
checker pass and a fresh-context second reader when your host supports
subagents, delivering `TITLE / STYLE / EXCLUDE / lyrics`, the per-section
delivery map, one render note and the evidence lines - then asks before
rendering. Ask for QUICK to get one fast draft with one self-check and no
checker run or second reader.

You can also hand it your own words:

```text
Tighten these lyrics without changing the story:
<paste your draft>
```

A check request is diagnosis plus validator output, not an unsolicited rewrite.
The agent states the edit level before changing a line.

## QUICK and DEEP

**The agent asks for the mode first, every new full song** — unless your
request already settles it. `prüf`, `check`, `review` or `audit` is DEEP;
explicit `QUICK` or "kurz" switches. A direct request for just a hook, verse,
16er or chorus skips the mode line and wizard and returns that text as QUICK.
Otherwise you get one line: DEEP or QUICK, with DEEP named as the default —
silence, "egal" or just answering the content questions means DEEP. Then at
most four short questions (theme + who sings to whom; genre/subgenre +
feeling word, plus hardness 1–5 only for rap or rock; hook sung or rapped
plus ad-libs yes/few/no; anything else optional), and the agent writes
autonomously.

**DEEP is the default for new full songs**: draft, internal hook candidates,
rhyme and checker pass (`check_song.py`, `rhyme_lab.py`, `flow_check.py`),
line-level diagnosis and — if your agent supports subagents — a
fresh-context second reader, delivered as one finished package. A DEEP
delivery reports the reader's verdict and what was rejected, or states why no
reader ran; a pending reader is not a finished second look. It lists every
checker warning one per line with its reason or fix and repeats the evidence
block on every version.

**A new version of the same text is a full delivery again.** It re-fills every
brief, package and generation box - carrying unchanged values over and marking
them `unchanged` - instead of swapping only the STYLE line, and states what
changed from v1. **Rendering is always a separate, explicit step:** the agent
names the price and generation count, quotes your fresh go, runs only the
generations you agreed to, and reports credits before → after. Feedback or a
new style idea is direction, not a render go.

**QUICK runs on request or for a direct fragment**: one draft, one focused
self-check, deliver. If one QUICK pass cannot fix a material problem cleanly,
it names the limit and offers DEEP instead.

You can name a mode at any time. The agent does not silently turn a DEEP
request into a QUICK pass; if a real limitation remains, it says so briefly
instead of quietly downgrading.

## Install

Requirements: an Agent Skills-compatible agent. Python 3.12+ for the checkers;
the core uses no network by default, no API key and no music account. The core's
one opt-in network call is `scripts/check_update.py`, which only reads public
skill text. Optional tools are a separate install: they use the network, download
packages (and some models), and run only after an explicit yes.
**Platform support: Windows is official. Linux and macOS are best effort
(experimental).** Core stdlib checks run on all three in CI; optional G2P/audio
tools are supported on Windows only.

The one command with the [Skills CLI](https://github.com/vercel-labs/skills),
pinned to a release tag (recommended):

```sh
npx skills add mettbrot0815/taktwerk@v5.25.31 --agent opencode --global
```

Omit `@v5.25.31` to follow `main`; a pinned tag is reproducible and can be
checked against the release's `SHA256SUMS` and build attestation (below).

The skill lives in its own folder, `skills/taktwerk/`, so the CLI installs only
that folder - not `.github/`, the handover, maintainer scripts or fixtures. It
detects your agents and asks where to install. Skip the prompts with
`--agent opencode --global` (or `hermes-agent`, `claude-code`, `codex`,
`cursor`, `gemini-cli`, `github-copilot`, `cline`, `windsurf`).

**Manual install.** Clone the public repo, then copy or link only its
`skills/taktwerk/` folder into your agent's skills directory:

```sh
git clone https://github.com/mettbrot0815/taktwerk.git ~/taktwerk
cp -r ~/taktwerk/skills/taktwerk ~/.config/opencode/skills/taktwerk
```

On Windows, copy the folder or create a junction:
`mklink /J "%USERPROFILE%\.config\opencode\skills\taktwerk" "%USERPROFILE%\taktwerk\skills\taktwerk"`.
Never copy the repository root as the skill folder.

| Agent | Project | Global |
|---|---|---|
| OpenCode | `.agents/skills/taktwerk` | `~/.config/opencode/skills/taktwerk` |
| Hermes Agent | `.hermes/skills/taktwerk` | `~/.hermes/skills/taktwerk` |
| Codex | `.agents/skills/taktwerk` | `~/.agents/skills/taktwerk` |
| Claude Code | `.claude/skills/taktwerk` | `~/.claude/skills/taktwerk` |
| Cursor | `.agents/skills/taktwerk` | `~/.cursor/skills/taktwerk` |
| Gemini CLI | `.agents/skills/taktwerk` | `~/.gemini/skills/taktwerk` |
| GitHub Copilot | `.agents/skills/taktwerk` (also `.github/skills/`, `.claude/skills/`) | `~/.copilot/skills/taktwerk` (also `~/.agents/skills/`) |
| Cline | `.cline/skills/taktwerk` | `~/.cline/skills/taktwerk` |
| Windsurf / Devin Desktop | `.devin/skills/taktwerk` (`.agents/skills/` and legacy `.windsurf/skills/` also read) | `~/.config/devin/skills/taktwerk` (`~/.agents/skills/` also read) |

Notes: **Codex CLI 0.176.0+ omits skill descriptions from the initial list by default** — invoke `$taktwerk` or set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml` if it does not auto-trigger. Only OpenCode has recorded load and behaviour runs so far; the other hosts are format-compatible but untested here (`references/known-issues.md` §4).

Reload OpenCode (or restart it), then ask `Which skill did you use?` after the
first task. If the answer is `none`, the folder is in the wrong place. If your
client does not auto-load skills, tell it to read `SKILL.md` at the start of a
songwriting session.

### Verify a release

Every `v*` tag is built by `.github/workflows/release.yml` from that tagged
commit and publishes three assets: `taktwerk-X.Y.Z.zip`, `SHA256SUMS`, and a
GitHub build attestation. To verify a package you downloaded:

```sh
sha256sum -c SHA256SUMS
gh attestation verify taktwerk-5.25.12.zip --repo mettbrot0815/taktwerk
```

The zip's `metadata.manifest_sha256` still catches stale shipped files, but the
release checksum and attestation are the provenance record: prefer a pinned tag
(`@v5.25.31`) or the verified zip over an unpinned branch install.

## Keeping it current

If you installed with the Skills CLI, its lock file tracks the commit:

```sh
npx skills check -g --source mettbrot0815/taktwerk   # read-only; exit 1 = update
npx skills update -g --source mettbrot0815/taktwerk  # applies it
```

For a manual clone, or a symlink/junction to the repository's
`skills/taktwerk/` folder, pull the repository instead:

```sh
git -C ~/taktwerk pull
```

`npx skills update` is the wrong tool for a symlinked dev copy: the installer
tracks a content hash, so it can report an update even when the files are
current. Use `git pull` there.

The skill also carries a read-only version check that needs no Node. Run the
command examples in this section and the next two from inside the skill folder
(`skills/taktwerk/` in a checkout, or your installed `taktwerk` folder). On
hosts that run commands in the session shell's working directory (Claude Code
documents this), qualify script paths with the skill's base directory
(`${CLAUDE_SKILL_DIR}/scripts/check_song.py` on Claude Code) rather than a bare
`scripts/...` when you are not actually inside the skill folder; do not let a
workspace `scripts/` folder shadow the skill's scripts.

```sh
python scripts/check_update.py
python scripts/check_update.py --json
```

It compares the local `metadata.version`, `SKILL.md` and
`metadata.manifest_sha256` (a SHA-256 over every other shipped file in the
folder) with `main` (or `--ref v5.25.31` for a tag), and never downloads or
installs anything. A higher upstream version is an update; at an equal
version, differing upstream skill text or a differing shipped-files manifest
is also reported as an update, so reference-only, doc-only or post-tag commits
cannot hide fixes. Exit 0 = current (or this copy is ahead), 1 = update
available, 2 = could not check (offline, timeout, unreadable response). It
sends one GET to raw.githubusercontent.com; `--url` is an explicit override
for another HTTPS mirror, and cannot be combined with `--ref`. The check is
advisory: install a pinned tag or zip and verify its checksum/attestation. The
rest of the core stays offline.

## The checker

Run these from inside the skill folder (`skills/taktwerk/`) on an explicit check
request or in DEEP; a QUICK pass does not call them.

```sh
python scripts/check_song.py song.txt
python scripts/check_song.py lyrics/*.txt
python scripts/check_song.py --lyrics-only draft.txt
python scripts/check_song.py --verse-only verse.txt
python scripts/check_song.py --rap verse.txt
python scripts/check_song.py --facts source.txt song.txt
python scripts/check_song.py --json song.txt
python scripts/check_song.py --self-test
```

`--lyrics-only` reviews a bare draft without `TITLE` / `STYLE` / `EXCLUDE`;
`--verse-only` accepts a bare verse without a chorus or package; `--rap` forces
the rap profile and, on a package-less draft, acts as a bare-verse check (so
`--rap verse.txt` works without extra flags); `--facts` checks whether detected
number tokens appear in a source file (it does not verify meaning or truth);
`--json` is for agents.

Syllable counts are approximate: the checker handles listed vowel pairs,
doubled long vowels and a short spelling list for hiatus and loanwords (`Feuer`,
`Familie`, `Ruine`, `Museum`, `beenden`, `Money`, `Ocean`), not every
pronunciation. The checker does not analyse rhyme; use `rhyme_lab.py` for
candidate groups and echo hints (shared stems, suffixes and compounds are
labelled `stem`, `suffix` or `element`, not called exact), and the ear for the
verdict. Besides structure and limits, it warns on suspected style tags
(bracket directions inside lyrics or STYLE, unknown style-like headers),
suspected v6.1 clean-lead risk words (explicit terms plus contextual phrases
such as `big room` or `wide chorus`; bare `big`/`room` in ordinary prose is not
flagged), full songs whose section headers carry no delivery cue, breath-like
unknown tags such as `[breath]`, transliterated or dropped umlauts on short
word lists, lines leaning English by a small stop-word heuristic, a Style that
never says `German vocals`, German section tags, `du` plus formal address
(`Ihnen`, `Ihr…`), a few
word-order calques, `weil` verb order, clichés and stock phrases, tuning
claims in STYLE (frequency/concert-pitch words; prompt text is not a tuning
control), and years, digits and common German cardinal number compounds.
Warnings
are judgement calls to surface and accept with a reason, never rules; the
language checks are spot checks over short lists, not complete detection. It
cannot reliably detect word-level code-switching. `flow_check.py` warns only on
outliers more than 1.5 syllables/s above or below the selected target.
`rhyme_lab.py` and
`flow_check.py` reject unknown options such as `--rap` with exit 2; pass `--rap`
only to `check_song.py`.

Validate a render package with:

```sh
python scripts/check_jobs.py --strict jobs.json
```

## Optional power tools

From inside the skill folder: the core is stdlib-only. The optional tools
install into `tools/.venv`; the host Python stays clean. They are supported on
Windows only. Every install needs your explicit yes (and uses the network);
preview with `--dry-run`:

```sh
python scripts/setup_tools.py --all --dry-run
python scripts/setup_tools.py --all
python scripts/doctor.py
```

- `gruut` + `gruut-lang-de` — German phonemes for `rhyme_lab.py --g2p gruut`;
  stress marks are used where supplied, otherwise the tool labels stress unknown.
- `librosa` + `soundfile` — `tools/audio/take_check.py` for duration, tempo and
  a beat grid against the written bars.
- `faster-whisper` — an optional timestamped transcript of a rendered take.

`phonemizer` is the alternative G2P backend and needs the eSpeak NG system
binary. `epitran` is a third backend without stress marks (results stay
`unknown` stress). On Windows, `python scripts/setup_tools.py --g2p phonemizer
--espeak-portable` extracts the official MSI into `tools/espeak/` without admin.
The wizard prints system install commands instead of running them.

See `tools/README.md`, `tools/g2p/README.md` and `tools/audio/README.md`.

## What is inside

```text
skills/taktwerk/             # the installable skill (Skills CLI copies this folder)
├── SKILL.md                 # the method, loaded on use
├── references/              # craft, delivery, anti-slop, rap, review, second reader, genres, Suno, workflows, scripts, sources, known issues
├── scripts/                 # checkers, rhyme_lab, flow_check, pronunciation_sheet,
│                            # setup_tools, doctor, check_update, validate_skill
├── tools/                   # optional G2P and audio
├── TESTING.md               # 15-minute tester session and report form
├── PACKAGE-README.md        # package README, shipped as README.md in the zip
├── THIRD-PARTY.md
└── LICENSE

# repository only (not installed by the Skills CLI, not in the package zip)
scripts/                     # maintainer tools: package, ranking_form, check_rap_examples
examples/                    # fixtures; not shipped in the package
.github/                     # CI, eval harness/fixtures and results summaries
docs/                        # maintainer notes and research
archive/                     # historical handover, backlogs and superseded reports
README.md, AGENTS.md, CLAUDE.md, HANDOVER.md, RELEASE.md, CONTRIBUTING.md,
CHANGELOG.md, pyproject.toml
```

## Status and limits

Taktwerk is an unfinished project. The repository is public; there is no
separate release build or launch date. Interfaces and checks may change.

- **A careful, opinionated workflow.** Taktwerk is a method and spot-check
  checker, not a proven way to make better songs. The one blind listener A/B
  (QUICK arm, pre-5.25.8, one model, page-only) finished 7/15, inside its
  pre-registered stop-claim band; no performance verdict exists. Superiority
  wording waits on a positive pre-registered listener result.
  See `references/known-issues.md`.
- **The checker reports mechanics, not quality.** Warnings are judgement calls.
  It cannot hear stress, rhyme or whether a line sounds native. The German rap
  examples are editorial candidates until native-speaker and performance checks
  are recorded.
- **Suno controls are probabilistic.** A tag is a request, not a guarantee.
- **No facts are invented.** Number claims must trace to a source you gave it.
  `--facts` checks whether detected number tokens occur in that source; it does
  not link a number to a particular claim or verify the source's truth.
- **No lyrics from existing songs ship.** Repository example fixtures are
  original. They are evaluation material, not part of the package. A reference
  may quote up to two bars for criticism with source and notice; those
  quotations are marked in `THIRD-PARTY.md` and excluded from the CC BY grant.
- **No Suno API client.** It writes text; you paste, your agent sends, or Suno
  MCP (beta) creates from the same fields.
- **No silent spending.** One generation costs 10 credits (2 takes); Max Mode
  costs 20 (app label "Costs 2x credits per song", observed 2026-12-22; the
  Create button shows no price, so check the app's charge), and some references cost more.
  Every generation needs a fresh explicit go after the agent names the cost and
  count; the reply reports credits
  before → after and stops to ask when the drop is larger than expected.
- **No moralising.** Hard language and profanity stay when the character and
  genre carry them; the skill does not sand them off or add them as decoration.
- **A second reader is advisory and DEEP-only.** Two models agreeing is not a
  native ear, and a clean checker is not a hit.

## Security

See [`SECURITY.md`](SECURITY.md) for the trust model, release verification,
reporting a vulnerability and the OWASP Agentic Skills Top 10 self-check. Never
post tokens, private repository names or exploit details in a public issue.

## Feedback

Open an issue: <https://github.com/mettbrot0815/taktwerk/issues>.

Useful reports say which agent and model loaded the skill, the prompt, the
output, which rule failed (hook, concreteness, prosody, tags, style prompt), and
what the take actually did. Issues are public: share at most one line of your
own lyric and a few style keywords, never a whole lyric, anyone else's lyrics,
your Suno login or API keys. If the full example is private, say so without
pasting it and ask for a private channel. `TESTING.md` has a 15-minute first
session.

## Contributing

Read `CONTRIBUTING.md` and `AGENTS.md` for the layout, claim rules and
verification commands. One concern per commit; stage by path; keep `SKILL.md`
under 500 lines.

## License

Text and documentation: CC BY 4.0. Scripts and configuration: MIT. Third-party
quotations, where present, remain with their authors and are excluded from the
CC BY grant. See `LICENSE` and `THIRD-PARTY.md`.
