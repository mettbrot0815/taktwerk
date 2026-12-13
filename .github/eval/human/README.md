# Human validation runbook

Everything needed to run the native-review sessions with friends. Three sessions,
about two hours total, preferably on separate days so the same person does not
see the same texts twice.

These are one-time evidence sessions. They are not part of the song workflow,
they are not repeated per track, and QUICK/DEEP never call them.

This is maintainer tooling under `.github/eval/`; it is not packaged with the
skill. All forms are local: they export JSON and never upload anything.

## What this produces

| Session | People | Time | Output |
|---|---|---|---|
| 1. Ranking | 4–6 | 15 min each | `taktwerk-rank-*.json`; mean ranks, cuts, Kendall's W |
| 2. Rhyme labels | 2 (+1 adjudicator) | 45 min each | `labels-A.csv`, `labels-B.csv`; agreement and Cohen's kappa |
| 3. Blind A/B | 3 | 30–40 min each | choice logs; "which line would you cut" |

Do not use LLM judges as native evidence. They can find defects; they cannot
certify idiom, rhyme or performance.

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
↑/↓, picks the weakest line in each, and exports JSON. They can send the file,
use **Teilen** on a phone, or **JSON kopieren** and paste it.

Score a folder:

```sh
python .github/eval/ranking/score_rankings.py results/ \
  --pack dist/ranking/pack.json --out out/ranking
```

Report the tester count, the mean ranks, the cut counts and Kendall's W. W near
1 means they agree on the order; W near 0 means they do not. Do not turn a rank
into a quality score without saying n.

## Session 2 — rhyme labels

**Materials:** `rhyme-gold/rubric.md`, `rhyme-gold/pairs.csv`,
`rhyme-gold/labels-A.csv`, `rhyme-gold/labels-B.csv`.

Give each labeller the rubric and one label file. They must work independently
and must not see the skill, the checker output or each other's sheet. They read
each pair aloud and choose one of six labels: `perfect`, `near`, `assonance`,
`stem`, `suffix`, `not`. Then confidence 1–3 and line-end `yes`/`no`.

The starter set has 50 anchor pairs. To reach the audit's ~200, add 150
line-ending pairs from the writer's own songs to `pairs.csv`, then regenerate
the label templates (or add the IDs to both files). Keep the `source` column so
the anchors remain identifiable.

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

## Session 3 — blind A/B and line cuts

Use the existing blind packs from the pilot or build a custom ranking pack with
`pairs` (see `.github/eval/ranking/README.md`). Each listener gets the same
materials in a different order, chooses A/B/tie, and names one line they would
cut from each text.

For a custom pack, keep the key outside the form:

```json
{
  "id": "ab-2026-12",
  "title": "Taktwerk — blind comparison",
  "pairs": [
    {
      "id": "p01",
      "context": "8 bars, 90 BPM",
      "a": {"label": "A", "lines": ["…"]},
      "b": {"label": "B", "lines": ["…"]}
    }
  ]
}
```

The scorer counts A/B/tie and prints the majority share. Map A/B to arms only
after scoring; never show the mapping to the listener.

## What counts as a result

- Two independent labellers on the same pairs, with disagreements recorded.
- A ranking with at least four testers and the tester count reported.
- A/B choices from at least three listeners, with the order randomized.
- A named region/variety for each listener (DACH matters).
- A note on what was page-only and what was read aloud or rapped.

A green CI run, a model judge or a checker self-test closes none of this.

## Checklist

- [ ] Tester codes assigned; no names in files.
- [ ] Consent line sent; payment agreed.
- [ ] Ranking form link/file sent; results folder ready.
- [ ] Two labellers get the rubric and separate label files.
- [ ] The labellers do not see the checker or each other's sheet.
- [ ] Three listeners get the blind packs in different orders.
- [ ] Results scored; `summary.md` and CSVs stored under `out/`.
- [ ] `RESULTS.md` updated with n, method, agreement and limits.
- [ ] Disagreements kept, not averaged away.
