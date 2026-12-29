# Testing Taktwerk

Taktwerk is an unfinished public project. Install it from the link below.

You are testing a method and a checker, not a prompt pack.

**The current test scope is deliberately narrow:** German rap, and the question of
whether a line that looks right sounds wrong. The skill can do other genres, but
this test scope covers German rap only. It is one unfinished project: there is no
separate release build or launch date.

The promise being tested: **German that sounds German.**

## What you need

- Any Agent Skills-compatible client: OpenCode, Claude Code, Codex, Gemini CLI,
  Cursor, GitHub Copilot, Cline, Windsurf, oh-my-pi or any other client that reads the
  [Agent Skills](https://agentskills.io) format. No particular client is
  required; OpenCode is one supported install option among several.
- Windows is the official supported platform. Linux is best effort
  (experimental): core checks run there in CI, optional tools are supported on
  Windows only. macOS is not supported.
- Python 3.12+ if you want the validator. The core is stdlib only; no packages
  to install. Run `python scripts/doctor.py` to check first (Windows:
  `py -3.12 scripts/doctor.py` if plain `python` resolves older). It reports
  the OS support tier and whether the Python is new enough for optional tools.
- Optional, Windows-supported and Python 3.13: `python scripts/setup_tools.py
  --all --dry-run` previews what `--all` would install into `tools/.venv`:
  German IPA (`phonemizer` + eSpeak NG), audio take analysis (`librosa`) and
  transcription (`faster-whisper`). `--all` extracts the pinned portable eSpeak
  MSI if no system eSpeak is found. The install uses the network and asks for
  your explicit yes; skip it and the core still works.
- A Suno account only if you want to render. The skill writes text; it never
  calls the API.

## Install

Use the public repo: <https://github.com/mettbrot0815/taktwerk>

With the Skills CLI, pinned to a verified release:

```sh
npx skills add mettbrot0815/taktwerk@v5.29.0 --global
```

The installer detects supported clients and prompts for the target; pass
`--agent <client>` (or `--agent '*'` for every supported client) and `-y` for a
non-interactive install. `--agent opencode` is one option, not a requirement.

Or clone the repository and copy only its `skills/taktwerk/` folder into the
skills directory your client reads:

```sh
git clone https://github.com/mettbrot0815/taktwerk.git ~/taktwerk
cp -r ~/taktwerk/skills/taktwerk <your-client-skills-dir>/taktwerk
```

On Windows, copy the folder or create a junction with `mklink /J`. Do not use
the repository root as the skill folder: it contains maintainer and eval files.

If your client is not on the Skills CLI list, use whatever directory it scans
for skills and keep the folder name. If you already have an older copy, replace
it; do not merge. Taktwerk follows the open Agent Skills format and requires no
particular host. Load and behaviour vary by client and model; earlier loading
records were gathered on OpenCode only, and no host certification or two-host
claim is made.

Start a new session for the first task so no older loaded skill text lingers.
Then ask your agent `Which skill did you use?` after the first task. If the
answer is `none`, the folder is in the wrong place. To pick up a changed skill,
use your client's reload command if it has one (OpenCode V2, for example,
offers `/reload` or `opencode reload`) or restart it.

Optional, from inside the folder:

```sh
python scripts/setup_tools.py --all --dry-run
python scripts/setup_tools.py --all
```

The preview lists the pinned packages and paths. The install uses the network,
creates `tools/.venv` and asks for an explicit yes before downloading; it never
touches your system Python. Optional tools are supported on Windows only and
require Python 3.13. On Windows use `tools/.venv/Scripts/python.exe` for
`rhyme_lab.py --g2p phonemizer` and `tools/audio/take_check.py`.

## Keeping it current

If you installed with the Skills CLI:

```sh
npx skills check -g --source mettbrot0815/taktwerk
npx skills update -g --source mettbrot0815/taktwerk
```

`check` is read-only and exits 1 when an update exists. If you cloned the repo
or linked its `skills/taktwerk/` folder, update with `git -C ~/taktwerk pull`
instead; the installer tracks a content hash and can report an update for a
current dev copy.

No Node? From inside the skill folder:

```sh
python scripts/check_update.py
```

It compares the local version, `SKILL.md` and shipped-files manifest with `main`
and never installs anything. Equal versions with different upstream skill text
or shipped files still count as an update.

### After an update: sessions and reload

Clients differ in when they pick up an updated skill: some list and reload it at
each model step, while others cache it at startup. Updated `references/*.md`
files are read from disk on demand, so they take effect the next time the agent
reads them. Skill text and conversation history already loaded in an existing
session do not change - start a fresh session for a clean run.

To pick up an update, use your client's reload command if it has one (OpenCode
V2, for example, offers `/reload` or `opencode reload`) or restart the client.
Running sessions may keep old services until the next step boundary, so a new
session is the reliable choice.

To signal an update inside a session: state the installed `metadata.version`
and `manifest_sha256`, reload the client, then load the skill again (or better,
start a new session). Long-lived bridge/bot sessions should be reset after an
update.

## First session, 15 minutes

1. **A German rap song, no brief.** Say only: "Use Taktwerk. I want a German rap
   song." It should ask one line first — DEEP or QUICK, with DEEP as the default
   (silence means DEEP) — then at most four short questions: theme and who
   sings to whom, mood/genre/tempo, hook sung or rapped plus ad-libs yes/few/no,
   and anything else you care about (or "egal"). You define the song; it must
   not choose the topic or scene before asking. If it writes without the
   wizard, that is the bug. The first draft comes back DEEP: hook candidates
   tested internally, checker pass, second look — then read the result aloud
   and note the first line that sounds like paper rather than speech.
2. **Your own text.** Paste four lines you wrote and say `prüf das` (or `check
   this`). That is a DEEP request: it should diagnose and run the checker, not
rewrite. If your agent supports subagents, it may also run an optional
fresh-context second reader; the reviewer gives a verdict and line numbers, not
a rewrite. A good, clear text may skip it and state why.
   If it rewrites, that is a bug worth reporting.
3. **One unstated choice.** Ask for "a bigger chorus" without saying how. Note
   whether it asks or decides and tells you what it decided.
4. **Optional: one render.** Free-plan `v6-mini` is a valid test target. Record
   pronunciation, omissions, rushing, timing and whether you would keep the take.
   Your preference matters too, but keep it separate from measurable issues.
5. **Another rap mode.** Ask for a battle, storytelling, street or trap version
   and see whether it changes the diagnosis, not just the adjectives. German rap
   only in this test scope.
6. **Matched baseline pilot (optional).** Give the same brief to the same model
   without Taktwerk, using the same account plan and settings. Compare the
   outputs under anonymous labels if possible. One brief and one listener are a
   useful pilot, not a blind study and not evidence that Taktwerk wins. For a
   proper comparison with multiple briefs and independent reviewers, use
   `.github/eval/BLIND-TEST.md`.

## What to send back

Open an issue: <https://github.com/mettbrot0815/taktwerk/issues>

Paste this and fill it in. Short is fine.

```text
Agent + model:
Host + OS:
Prompt (verbatim):
Output summary (do not paste a full lyric; at most one line of your own work):
What I expected instead:
Asked before rewriting? yes/no
Ran the checker? yes/no
Second reader? yes/no
Hook: lands on an image / only explains / sung chorus
Render: pronunciation / timing / take quality
German variety / region (optional):
Reviewer role (writer / rapper / listener / other; optional):
One thing that would make me use it again:
```

A failure report is worth more than praise. "It was good" cannot be fixed; "it
rhymed `Herz` with `Schmerz` and I asked for punk" can.

## What the checker cannot do

Tell us if the skill pretends otherwise.

- **The checker reports mechanics, not quality.** Its language checks are
  spot checks over short lists (common umlaut stems, selected calques, stock
  phrases at word boundaries, explicit/contextual risk phrases, common cardinal
  number words and compounds), so they miss variants and can still flag
  innocent lines; a risk word needs a production term, and a stem or suffix
  match is labelled as an echo hint. Syllable counts are approximate, including
  a short spelling list for hiatus and loanwords. It does not analyse rhyme or
  hear stress. Warnings are judgement calls.
- **The main checker does not analyse or score rhyme.** `rhyme_lab.py` finds
candidates: orthographic mode uses spelling; `--g2p phonemizer`/`--g2p epitran`
use IPA and anchor at a marked stress nucleus when the
  backend supplies one. An unmarked stress is reported as unknown. It can
  inspect a pronunciation model's stress marks, but cannot hear how a rapper
  performs the word, final devoicing, accent, cadence or whether the rhyme
  works in context. Shared stems and productive suffixes are reported as echo
  hints, not exact rhymes. A native ear still decides.
- **The flow checker is not a flow judge.** `flow_check.py` estimates
  syllables/second against editable rap-pocket presets or a custom target and
  warns when a line falls above or below it. The presets are editorial starting
  points, not genre standards; the tool cannot hear syncopation, subdivisions,
  breath or delivery. `--rap` belongs to `check_song.py`; unknown options exit 2.
- **Bar adherence is take-dependent.** First baseline, two takes: one held all 16
  lines, one dropped four and rushed three. Judge two takes.
- **The take check is an estimate.** Tempo and beat tracking can double or halve;
  the transcript is a model output and can mishear. It picks a take worth
  listening to, not a winner.
- **A second reader is not a native ear.** A fresh subagent catches
  over-explanation and stock detail; it does not hear stress or a take.
- **It cannot tell you the line sounds native.** Only a German speaker can.

## What happens with it

A recurring complaint becomes one commit: the reference edited, the version
bumped, a line in `CHANGELOG.md`. A single preference does not. The skill cannot
be everyone's taste, and it should not try.

Two results are especially useful:

- **A false positive**: the checker or the skill complains about something that
  is correct. Name the line and why it is right.
- **A silent rewrite**: it changed your words without saying at which level.
  That breaks the one promise the skill makes loudest.

## What we will not add

Other languages, other music engines, moralising or extra restrictions beyond
applicable safety requirements. We also do not sand off profanity that belongs
to a character. Suno's v6 family is the target; German is the first language and
English the second. Everything else is out of scope until someone native tests
it.

## Privacy

Your lyrics stay yours. Issues are public: do not paste a whole lyric, anyone
else's lyrics, private paths, your Suno login, API keys or downloads. One line
you wrote is enough to show the problem; a line number and a short description
are usually better.

The core makes one optional network call: `python scripts/check_update.py`
performs a single read-only GET to `raw.githubusercontent.com` to compare the
version, skill text and shipped-files manifest. It sends no local data beyond
the request, installs nothing and has no telemetry. Every other core script
runs offline. The optional installer `setup_tools.py` downloads packages only
after your explicit yes.

## Share

Send the link, not a zip:

> I am testing Taktwerk, an open Agent Skill for German rap lyrics and
> Suno prompts. Install it with `npx skills add mettbrot0815/taktwerk
> --global` (pick your client; OpenCode is one option, not a requirement) and
> run a 15-minute session. The guide is in `TESTING.md`:
> <https://github.com/mettbrot0815/taktwerk>

Testers with a different host than yours are the most useful ones: triggering
and review behaviour are host- and model-dependent.
