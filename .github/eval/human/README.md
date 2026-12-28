# Human validation runbook

Everything needed to run the native-review sessions with friends. Three sessions,
about two hours total, preferably on separate days so the same person does not
see the same texts twice.

These are one-time evidence sessions. They are not part of the song workflow,
they are not repeated per track, and QUICK/DEEP never call them.

This is maintainer tooling under `.github/eval/`; it is not packaged with the
skill. All forms are local and export files the participant sends back;
nothing is uploaded unless the facilitator configured the session page's
optional form endpoint (see the hosting note below session.html).

**`session.html` is facilitator-first**: it opens in the guided
**Sitzungsleitung** view (P1–P4, embedded ranking pack and rhyme pairs,
collapsed setup). Participants do not need that page. For round 2 each
listener gets a personal self-contained page — `T04.html`, `T05.html` or
`T06.html` — built locally from their own pack with
`python archive/eval-harness-2026-12/pilot/r2/make_listener_page.py --send-dir out/blind-test-r2/send`
and sent privately like the pack: confirm the eligibility line, tap A or B
for the five tasks, save `T04.md`, send it back. The page fills only the
answer block of that same pack (stimuli unchanged), so `decode.py` is
unchanged.

A quick opinion round without assigned roles is still available behind the
toggle at the top: enter any code (e.g. T01), load one round-2 pack
(T04.md/T05.md/T06.md from the facilitator), and vote Text 1/Text 2 on take
pairs — tiered (first 15 pairs use every take exactly once, then the
remaining 30), briefs interleaved, orientation randomized, sticky vote bar
with undo, finish screen at 45 instead of silent reshuffling; votes download
as one JSON (`ab-<code>-<timestamp>.json`, explicit take identities) whenever
the participant taps “Meine Stimmen speichern”. That mode is *not* the
pre-registered round-2 protocol — the per-set vote there stays the official
one.

For running all three sessions with one small pool (4 people: P1/P2 label
rhymes, P3 adjudicates, P4 reviews; everyone ranks, P1–P3 vote blind first),
use **`session.html`** in this folder (the default **Komplette Session**
view): one self-contained page (open it in any browser, no server) with
guided, locked-order stages, big controls, completeness checks before every
export, and progress saved in the browser.
Exports match the existing pipelines exactly (completed round-2 pack file,
`labels-P*.csv`, `adjudikation.csv`, `taktwerk-rank-*.json`, B1 markdown).
The separate-days preference above still applies to *reading the same texts
twice*; the page enforces stage order per person but cannot enforce days —
space the sittings when you can, and never discuss round-2 choices before
all votes are in.

**Hosting it (free, temporary):** `docs/session.html` is generated from the
template `.github/eval/human/session.html` by `make_session_page.py` (same
folder) and served by GitHub Pages from `main` at
`https://mettbrot0815.github.io/taktwerk/session.html` (enable once under
Settings → Pages → Deploy from branch `main` `/docs` if it is not live yet).
Edit the template, then run `python .github/eval/human/make_session_page.py`
and commit both files; CI enforces the generated copy (`--check`) plus the
generator's `--self-test`. The generated page embeds the sanitized rhyme
pairs (safe columns only — never the stratum answer key) and the frozen
example ranking pack, so strict sessions 1–2 need no file loads; loading
other datasets still works and overrides the embedded ones. Static hosting
collects **no** data by itself — participants still download their export
files and send them back. If you want answers to arrive automatically,
create a free form endpoint (e.g. Formspree), paste its URL into
`FORM_ENDPOINT` at the top of the template's script, regenerate, and
commit; exports then additionally POST each stage's answers there (the
download stays as the participant's copy). Tell participants before the
session which of the two paths is active. The page itself contains no
blinding key and no round-2 texts — round-2 pack files still go to each
listener person-to-person (never embed them while round 2 is uncollected).
The per-listener `T04.html`–`T06.html` pages are generated locally in
`out/blind-test-r2/send/` and are not committed either; they contain that
one listener's texts, so send each only to its listener.

## What this produces

| Session | People | Time | Output |
|---|---|---|---|
| 1. Ranking | 4–6 | 20 min each | `taktwerk-rank-*.json`; mean ranks, ratings, cuts, topic means, Kendall's W |
| 2. Rhyme labels | 2 (+1 adjudicator) | 45 min each | `labels-A.csv`, `labels-B.csv`; agreement and Cohen's kappa |
| 3. Blind A/B | 3 | 30–40 min each | A/B choices; arm table and "which line would you cut" |

Do not use LLM judges as native evidence. They can find defects; they cannot
certify idiom, rhyme or performance.

## Three questions, three methods

| Question | Method |
|---|---|
| Are the teaching examples any good? | Session 1 ranking, weakest line and topic interest |
| Does Taktwerk beat a plain prompt? | Session 3 same-brief A/B, **not** the example ranking |
| Do two native labellers agree on a rhyme label? | Session 2 stratified labels and kappa |

Session 2 has two separate outputs. `score_rhyme_gold.py` measures inter-rater
agreement. `score_rhyme_tool.py` compares `rhyme_lab` with the adjudicated
labels. Neither is native review, and a tool score is not a quality verdict.
Without adjudication, the tool scorer falls back to the sampling key and is a
calibration check only.

The example ranking is editorial calibration. It cannot answer whether the skill
writes better rap, because the topics differ and the set is small.

## If you only have two testers

Treat it as a first pass, not a sample. Say "n=2, convenience" wherever the
numbers appear.

- **Session 1:** use the per-item ratings (naturalness, craft, voice,
  memorability, topic) and the weakest lines. The overall rank is a weak signal
  with two people; do not headline it.
- **Session 3:** use 6 briefs, not 10. Both testers see the same pairs in
  different orders; report each brief separately.
- **Session 2:** the 50 anchors are enough for a first kappa. The 120 stratified
  set is a later session; `check_rhyme_set.py` shows the gap.
- Do not report Kendall's W as agreement with n=2; the scorer adds an
  `n < 4` caveat.

## Before the session

- Decide the tester codes (`T01`…`T06`). No names in the files.
- Ask each person to use headphones or read aloud in a quiet room.
- Say plainly: this is not a test of them, there are no right answers, and they
  can stop at any time.
- For paid sessions, agree the amount and method before they start.
- Keep a shared folder (Dropbox/Drive/iCloud) for the returned JSON/CSV files.

A consent line in the message is enough for a friends session:

```text
Die Angaben bleiben auf deinem Gerät; du schickst mir am Ende eine Datei.
Ich speichere nur deinen Tester-Code, keine Kontaktdaten, und nutze die
Auswertung für die Taktwerk-Qualitätsprüfung.
```

## Session 1 — ranking the examples

**Materials:** `dist/ranking/rank.html` (5 items) or
`dist/ranking-with-kaliber/rank.html` (6 items).

Build them from the repo:

```sh
python .github/eval/ranking/make_pack.py
python .github/eval/ranking/make_pack.py --with-kaliber --out dist/ranking-with-kaliber
```

Send the HTML file or a link. The tester enters a code, sorts the texts with
↑/↓, picks the weakest line in each, and rates naturalness, craft, voice,
memorability and topic interest (1–5 each). They export JSON and can send the
file, use **Teilen** on a phone, or **JSON kopieren** and paste it.

Tell them: **rank the execution, not the topic.** The form asks "Thema
interessant?" separately; that rating is reported next to the rank, not folded
into it.

Score a folder:

```sh
python .github/eval/ranking/score_rankings.py results/ \
  --pack dist/ranking/pack.json --out out/ranking
```

Report the tester count, the mean ranks, the cut counts, the topic means and
Kendall's W. W near 1 means they agree on the order; W near 0 means they do not.
If a high-topic item wins, say so; do not read it as craft.

The scorer's **Data checks** flag an inverted rank/rating pattern or missing
weakest lines. Ask the tester before using a file with a warning; do not silently
reverse it.

## Session 2 — rhyme labels

**Materials:** `rhyme-gold/rubric.md`, `rhyme-gold/labels-A.csv`,
`rhyme-gold/labels-B.csv`.

Give each labeller the rubric and one label file. Do **not** give them
`rhyme-gold/pairs.csv`: it carries the `stratum` column, which is the sampling
answer key. The context phrase they need is already in the label sheet. They
must work independently and must not see the skill, the checker output or each
other's sheet. They read each pair aloud and choose one of six labels:
`perfect`, `near`, `assonance`, `stem`, `suffix`, `not`. Then confidence 1–3 and
line-end `yes`/`no`.

The starter set has 50 anchors and is deliberately skewed toward the disputed
cases; it is a regression set, not a balanced sample. Check the balance:

```sh
python .github/eval/human/rhyme-gold/check_rhyme_set.py
```

Add line-ending pairs from the writer's own songs until each of the six strata
has about 33 (a total of roughly 200). The `stratum` column is for sampling
balance only and is never shown to the labellers; `labels-A.csv` and
`labels-B.csv` have no stratum column. Keep the `source` column so the anchors
stay identifiable.

Score:

```sh
python .github/eval/human/rhyme-gold/score_rhyme_gold.py \
  --labels-a .../labels-A.csv \
  --labels-b .../labels-B.csv \
  --out out/rhyme-gold
```

Report agreement, Cohen's kappa and the disagreement list. If a third person
adjudicates, put their labels in `adjudication.csv` with a reason and re-run.
Do not average the two labels; keep the disagreement visible.

Then check the tool against the adjudicated labels:

```sh
python .github/eval/human/rhyme-gold/score_rhyme_tool.py \
  --adjudication .github/eval/human/rhyme-gold/adjudication.csv
```

It prints a confusion matrix, per-label precision and recall, and the errors.
`unknown` means the orthographic fallback could not decide; it is not a rhyme
verdict. Without `adjudication.csv` it falls back to the `stratum` sampling key
and says so — do not cite that run as validation.

## Session 3 — blind A/B and line cuts

This is the skill-quality gate: the **same brief** written by two arms, shown
blind, A/B/tie. The example ranking cannot do this because the topics differ.

Build a spec with one pair per brief (at least 10 briefs, mixed modes):

```json
{
  "id": "gate-2026-12",
  "title": "Taktwerk — blinder A/B-Test",
  "arms": {"left": "Taktwerk", "right": "Baseline"},
  "pairs": [
    {
      "id": "b01",
      "brief": "W02 Arbeitszeit, 90 BPM",
      "left": ["Taktwerk line 1", "Taktwerk line 2"],
      "right": ["Baseline line 1", "Baseline line 2"]
    }
  ]
}
```

```sh
python .github/eval/ranking/make_pairs_pack.py --spec pairs.json --out dist/pairs --seed <private>
```

Each pair is randomly assigned to A/B. `--seed` is required and private. The
form shows only A/B; the key holds the mapping and stays outside the form
folder (default sibling `dist/pairs-key/key.json`; override with `--key-out`).
Give each listener a different seed order where possible, and never show the
key.

Score:

```sh
python .github/eval/ranking/score_rankings.py results/ \
  --pack dist/pairs/pack.json \
  --key dist/pairs-key/key.json \
  --out out/pairs
```

The `pairs.csv` keeps A/B counts; the `Arms` table maps them back to
Taktwerk/Baseline. Report the listener count and the per-brief disagreement.
Do not pool briefs into one score without showing the spread.

## What counts as a result

- Two independent labellers on the same pairs, with disagreements recorded.
- A rhyme set that is stratified across the six labels, not only anchors; report
  the target and any shortfall.
- A ranking with at least four testers, the tester count and the topic means
  reported separately from the rank.
- Same-brief A/B choices from at least three listeners, with randomized order
  and the key kept outside the form.
- A named region/variety for each listener (DACH matters).
- A note on what was page-only and what was read aloud or rapped.

The ranking is editorial calibration, not a superiority claim. Only the
same-brief A/B speaks to "does Taktwerk write better than a plain prompt?".
A green CI run, a model judge or a checker self-test closes none of this.

## Checklist

- [ ] Tester codes assigned; no names in files.
- [ ] Consent line sent; payment agreed.
- [ ] Ranking form link/file sent; results folder ready.
- [ ] Topic means collected; testers told to rank execution, not topic.
- [ ] `check_rhyme_set.py` run; six strata near target.
- [ ] Two labellers get the rubric and separate label files.
- [ ] The labellers do not see the checker, the stratum column or each other's sheet.
- [ ] At least 10 same-brief pairs built; `key.json` kept hidden.
- [ ] Three listeners get the blind packs in different orders.
- [ ] Results scored; `summary.md` and CSVs stored under `out/`.
- [ ] Tool scored with `score_rhyme_tool.py`; confusion matrix stored.
- [ ] `RESULTS.md` updated with n, method, agreement, tool accuracy and limits.
- [ ] Disagreements kept, not averaged away.
