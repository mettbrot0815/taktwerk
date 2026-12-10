# Testing Taktwerk

Private, by invitation. Taktwerk is in beta; you are testing a method and a
checker, not a prompt pack. Nothing here is public, and the repo link is not for
sharing.

**The beta is deliberately narrow:** German rap, and the question of whether a
line that looks right sounds wrong. Other German genres work, but rap is where
the method is sharpest and where we need your ear most. The whole project is the
beta: there is no separate beta build or launch date.

The promise being tested: **German that sounds German.**

## What you need

- An agent that reads Agent Skills: OpenCode, Claude Code, Codex, Gemini CLI,
  Cursor, GitHub Copilot, Cline, Windsurf or any other client that reads the
  [Agent Skills](https://agentskills.io) format.
- Python 3.12+ if you want the validator. The core is stdlib only; no packages
  to install.
- Optional: `python scripts/setup_tools.py --all` creates `tools/.venv` with
  German IPA (`gruut`), audio take analysis (`librosa`) and transcription
  (`faster-whisper`). Skip it and the core still works.
- A Suno account only if you want to render. The skill writes text; it never
  calls the API.

## Install

Copy the folder into your agent's skills directory. OpenCode:

```
~/.config/opencode/skills/taktwerk
```

Other hosts: use whatever directory that host scans for skills, and keep the
folder name. If you already have an older copy, replace it; do not merge.

Optional, from inside the folder:

```sh
python scripts/setup_tools.py --all
```

That creates `tools/.venv` and installs the optional G2P/audio tools there. It
never touches your system Python. On Windows use
`tools/.venv/Scripts/python.exe` for `rhyme_lab.py --g2p gruut` and
`tools/audio/take_check.py`; on macOS/Linux use `tools/.venv/bin/python`.

Check it loaded: ask your agent `Which skill did you use?` after the first task.
If the answer is "none", the folder is in the wrong place.

## First session, 15 minutes

1. **A 16er, if you listen to rap.** Ask for 16 bars at 90 BPM on a subject you
   know. Count the lines, read it aloud, and note the first line that sounds like
   paper rather than speech.
2. **Your own text.** Paste four lines you wrote and say `prüf das` (or `check
   this`). It should diagnose and run the checker, not rewrite. If it rewrites,
   that is a bug worth reporting.
3. **One unstated choice.** Ask for "a bigger chorus" without saying how. Note
   whether it asks or decides and tells you what it decided.
4. **Optional: one render.** v6-mini is enough. We care about pronunciation,
   timing and whether the take is usable, not whether you like the song.
5. **A genre outside rap.** One short request in Schlager, Deutschpop or punk,
   to check the method is not only rap-shaped.
6. **Blind baseline (5 minutes, optional).** Give the same brief to a plain model
   without Taktwerk. Keep both texts anonymous, decide which you would record,
   then tell us which one won and on which line. That comparison is worth more
   than any single review.

## What to send back

Paste this and fill it in. Short is fine.

```
Agent + model:
Host + OS:
Prompt (verbatim):
Output (paste, or the file path):
What I expected instead:
Asked before rewriting? yes/no
Ran the checker? yes/no
Render: pronunciation / timing / take quality
One thing that would make me use it again:
```

A failure report is worth more than praise. "It was good" cannot be fixed; "it
rhymed `Herz` with `Schmerz` and I asked for punk" can.

## What the checker cannot do

Tell us if the skill pretends otherwise.

- **Syllable counts are approximate.** It understands diphthongs and hiatus but
  cannot know every pronunciation.
- **It does not analyse rhyme.** `rhyme_lab.py` groups candidates by written
  vowel and quantity, or by IPA with `--g2p gruut`; it still cannot hear stress,
  final devoicing, or whether a near rhyme works. That is an ear task.
- **Bar adherence is take-dependent.** First baseline, two takes: one held all 16
  lines, one dropped four and rushed three. Judge two takes.
- **The take check is an estimate.** Tempo and beat tracking can double or halve;
  the transcript is a model output and can mishear. It picks a take worth
  listening to, not a winner.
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
applicable safety requirements. Suno's v6 family is the target; German is the
first language and English the second. Everything else is out of scope until
someone native tests it.

## Privacy

Your lyrics stay yours. Do not paste other people's lyrics into a report; one
line you wrote is enough to show the problem. Do not send your Suno login, API
keys or downloads.

## Invite someone

Forward this, or paste one of these:

**Deutsch**

> Ich teste gerade Taktwerk, einen Songwriting-Skill für Coding-Agents (OpenCode,
> Claude Code, Codex …). Er schreibt und prüft deutsche Songtexte und macht daraus
> fertige Suno-Prompts. Würdest du eine Session damit machen, 15 Minuten, und mir
> sagen, was passiert? Ich schicke dir den Ordner und die Anleitung.

**English**

> I am testing Taktwerk, a songwriting skill for coding agents (OpenCode, Claude
> Code, Codex …). It writes and checks German lyrics and turns them into Suno-ready
> prompts. Would you run one 15-minute session and tell me what happened? I will
> send the folder and the instructions.

Testers with a different host than yours are the most useful ones: triggering and
review behaviour are host- and model-dependent.

## Where to find them

- **MZEE** — hip-hop writers; rhyme and writing feedback. Recruit here for craft.
- **Recording.de** — songwriting and lyrics forums; good for mixed genres.
- **r/GermanRap** — scene and taste checks; good for spotting dated slang.
- **Your own band or studio contacts** — the only testers who will tell you the
  truth about a take.

Recruit writers and listeners separately. A fan can hear that a reference is
outdated without being able to say why a line is badly built.
