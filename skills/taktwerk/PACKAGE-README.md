# Taktwerk

German lyrics that sound like a person. A checker is there for when you want a
mechanical pass; it is not run automatically and it does not certify quality.

This is the tester package. It contains the skill, its references, the checkers
and the optional tools; the maintainer handover and CI are not included.

Read `references/known-issues.md` before a paid render or any quality claim. It
is the dated register of model-picker changes, v6.1 vocal stacking, open
evidence gaps, checker limits and credit costs.

Repository: <https://github.com/mettbrot0815/taktwerk>

## Install

From the public repo, with the [Skills CLI](https://github.com/vercel-labs/skills)
(needs Node.js >=22.20):

```sh
npx skills add mettbrot0815/taktwerk@v5.29.0 --global
```

To follow `main` instead of the pinned release (not recommended for a stable setup): `npx skills add mettbrot0815/taktwerk --global`.

The installer detects supported clients and prompts for the target. For a
non-interactive install (agents, CI, no TTY), pass `--agent <client>` (or
`--agent '*'` for every supported client) together with `-y`; without them the
installer needs an interactive prompt. OpenCode is one supported option among
several, not a requirement. Python 3.12+ is needed only for the checkers.

Or unzip this package. You get one folder named `taktwerk`.

1. Move it into the skills directory your client reads. Common locations
   (examples; the client's own docs are authoritative):
   OpenCode:    `~/.config/opencode/skills/taktwerk`
   oh-my-pi:    `~/.omp/agent/skills/taktwerk` (seen on omp 19.8.14, 2026-12-28; project path not checked)
   Claude Code: `~/.claude/skills/taktwerk`
   Codex:       `~/.agents/skills/taktwerk`
   Cursor:      `~/.cursor/skills/taktwerk`
   Gemini CLI:  `~/.gemini/skills/taktwerk`
   Other clients that read the Agent Skills format work too; use the directory
   they scan for skills.
2. If the skill does not appear, reload your client (for example `/reload` or
   `opencode reload` in OpenCode V2, or any reload command your client offers)
   or restart it; start a new session for the first task. Ask: `Which skill did
   you use?` If the answer is `none`, the folder is in the wrong place.
3. Read `TESTING.md` for the 15-minute session and the report form.

The Skills CLI may install into a shared compatibility directory instead of a
client's native path; trust the path it reports. The list above is for manual
installs; a client's own docs are authoritative.

Codex CLI 0.176.0+ omits skill descriptions from the initial list by default:
invoke `$taktwerk` or set `omit_skill_descriptions = false` under `[features]`
in `~/.codex/config.toml` if it does not auto-trigger. Client-specific extras
like that one are optional hints. Taktwerk requires no particular host: any
client that reads Agent Skills can load it, and OpenCode is one supported
option. Load and behaviour vary by client and model; no host certification or
two-host claim is made, and earlier loading records were gathered on OpenCode
only (see `references/known-issues.md`).

Platform support: Windows is official; Linux is best effort (experimental)
for the core checkers; macOS is not supported. Optional tools are supported
on Windows only and require Python 3.13. Python 3.12+ is needed for the core
checkers. The core needs no packages. Optional G2P, audio and transcription
tools install into `tools/.venv` on Windows after an explicit yes (the install
uses the network; `--all` also extracts the pinned portable eSpeak NG MSI when
no system eSpeak is found):

```sh
python scripts/setup_tools.py --all --dry-run
python scripts/setup_tools.py --all
```

That never touches your system Python. The core checkers still run without it.

## Updating

Check what you have first:

```sh
python scripts/check_update.py
```

It is read-only and compares the local version, `SKILL.md` and shipped-files
manifest with `main` (or `--ref vX.Y.Z` for a release tag). Exit 0 means
current, 1 means an update exists (including different skill text or shipped
files at the same version), 2 means it could not check (offline, timeout).
The check is advisory; update from a pinned tag or verified zip.

**From this zip.** Download the new package plus `SHA256SUMS` from the GitHub
Release, run `sha256sum -c SHA256SUMS` and
`gh attestation verify taktwerk-<version>.zip --repo mettbrot0815/taktwerk`,
then replace the whole `taktwerk` folder. Do not merge old and new files.

**With the Skills CLI.**

```sh
npx skills add mettbrot0815/taktwerk@v5.29.0 --global
```

A release tag is reproducible; omit the tag only if you intend to track `main`.
Add `--agent <client> -y` to choose a client without the interactive prompt.

**From a git clone.** The repository keeps the skill in `skills/taktwerk/`;
pull the repository, then refresh your copy or link to that folder:

```sh
git -C ~/taktwerk pull
```

A symlink or junction to the repository's `skills/taktwerk/` folder should
always use `git pull`. The installer tracks a content hash and can report an
update for a current dev copy.

## What is inside

```
taktwerk/
├── README.md             # this file
├── INSTALL.txt
├── SKILL.md              # the method, loaded on use
├── TESTING.md               # first session and report form
├── references/           # core craft/rap/delivery, lookup notes, anti-slop, voices, vocabulary, review, optional reader, genres, Suno, workflows, scripts, sources
├── scripts/              # checkers, rhyme_lab, flow_check, pronunciation_sheet,
│                         # setup_tools, doctor, check_update, validate_skill
├── tools/                # optional G2P and audio; install into tools/.venv
├── THIRD-PARTY.md
└── LICENSE
```

## What it does not do

- No Suno API client and no keys. It writes text; renders happen only through
  your host's Suno tooling (for example Suno MCP) after an explicit go, or you
  paste the text into Suno. The core's one opt-in network call is
  `python scripts/check_update.py`, a read-only version, text and
  shipped-files manifest check. Optional tool installs use the network only
  after your explicit yes.
- No hidden renders or charges. Every generation needs a fresh explicit go
  after the agent names the cost and count; the reply reports credits
  before → after and stops to ask when the drop is larger than expected.
  These are workflow rules, not technical enforcement; the host's tool
  approvals remain the enforcement layer.
- It does not promise that a tag will be obeyed.
- Syllable counts are approximate. `check_song.py` does not analyse rhyme and
  its language warnings are spot checks over short lists. `rhyme_lab.py` finds
  spelling- or IPA-based candidates but cannot judge a performed rhyme; shared
  stems and suffixes are echo hints, not exact rhymes. Its IPA parser is a
  candidate heuristic, not a phonological authority. `flow_check.py` estimates
  density against editorial syllables/second presets and warns above or below
  the target; it cannot hear pocket, syncopation or breath.
- Annotated rap examples are teaching drafts, not native-perfect reference
  lyrics. The package ships no example lyrics; the audit checklist in
  `references/audit-checklist.md` is the review instrument. Repository fixtures
  are evaluation material and are not shipped.
- No lyric is native-speaker certified and no superiority or performance
  verdict is claimed; see `references/known-issues.md` for the dated list.
- Bar adherence in a German rap render is take-dependent; one of two baseline
  takes dropped lines.

## Check it

```sh
python scripts/doctor.py
python scripts/validate_skill.py .
python scripts/check_song.py --self-test
python scripts/check_jobs.py --self-test
python scripts/check_update.py --self-test
python scripts/rhyme_lab.py --self-test
python scripts/flow_check.py --self-test
python scripts/pronunciation_sheet.py --self-test
python scripts/setup_tools.py --self-test
python tools/audio/take_check.py --self-test
```

Expected: valid, and every self-test passes. The audio self-test skips cleanly
if the optional tools are not installed.
