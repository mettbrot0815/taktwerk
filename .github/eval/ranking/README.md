# Tester ranking form

A self-contained form for beta testers, plus a stdlib scorer. The form runs in
the browser, keeps answers in `localStorage`, and exports one JSON file per
tester. Nothing is sent to a server.

This is a one-time validation exercise, not a per-song step. It is not part of
QUICK or DEEP, and it is not repeated for every track.

This is maintainer tooling under `.github/eval/`; it is not packaged with the
skill and core scripts never import it.

## Build a form

Default pack: the four 8-bar examples in `references/rap-examples.md` and the
16-bar `Zeugenzeile`.

```sh
python .github/eval/ranking/make_pack.py
```

Output:

```text
dist/ranking/rank.html   # send this one file
dist/ranking/pack.json   # labels and item ids, for scoring
```

Add the full `Kaliber` song:

```sh
python .github/eval/ranking/make_pack.py --with-kaliber --out dist/ranking-with-kaliber
```

The default is the 5-item pack (`examples-<date>`). `--with-kaliber` is the
6-item pack (`examples-kaliber-<date>`); use a separate output directory so the
two HTML files and their JSON results do not collide.

Use a custom pack:

```sh
python .github/eval/ranking/make_pack.py --pack my-pack.json --out dist/ranking
```

## Send it to testers

Host `rank.html` anywhere static (GitHub Pages, Netlify Drop, an internal
server) or send the file directly. The tester opens it, enters a short code
(`T01`), ranks the texts, picks the weakest line in each, and clicks
**Ergebnis als JSON speichern**. They send the downloaded JSON back.

A short German message:

```text
Hi! Für die nächste Taktwerk-Stufe: Öffne den Link, gib einen Tester-Code ein
(z. B. T01) und sortiere die Texte — oben der stärkste, unten der schwächste.
Wähle pro Text die schwächste Zeile. Am Ende speicherst du eine JSON-Datei und
schickst sie mir zurück. Dauert etwa 15 Minuten. Danke!
```

## How the data gets back

The form never uploads anything. On export it creates one JSON file (about 2 KB).
The tester can:

- save it and send it by email, DM, WhatsApp, Discord or Telegram;
- use **Teilen** on a phone to hand the file to another app;
- use **JSON kopieren** and paste the JSON into the chat.

For a group session, a shared folder (Dropbox/Drive/iCloud link) is the
lowest-friction collection point: each tester drops the file there and you score
the folder. There is no backend to run and no account to create.

If you ever want automatic submission, add a POST endpoint (Formspree, a
Cloudflare Worker, a Google Apps Script) and say so in the consent line. That
would be a network call and is not part of this form.

## Score the results

```sh
python .github/eval/ranking/score_rankings.py results/ \
  --pack dist/ranking/pack.json \
  --out out/ranking
```

`results/` is a folder of the testers' JSON files (or pass individual paths).
The scorer writes:

- `summary.md` — ranking table, weakest lines, pairwise results, Kendall's W.
- `summary.csv` — item, label, mean rank, median, top-1 count, Borda count.
- `cuts.csv` — line-cut counts per item.
- `pairs.csv` — A/B/tie counts and majority share, if the pack has pairs.

Lower mean rank is better. Kendall's W near 1 means the testers agree on the
order; near 0 means they do not. Report W with the tester count, never as a
quality score by itself.

## Pack schema

```json
{
  "id": "examples-2026-12-13",
  "title": "Taktwerk — Beispiel-Ranking",
  "intro": "One short paragraph for the tester.",
  "items": [
    {
      "id": "laufzettel",
      "label": "Laufzettel",
      "context": "Battle, 8 bars, 90 BPM",
      "lines": ["[Verse 1]", "Du kommst mit deinem Lebenslauf …", "[End]"]
    }
  ],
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

- `items` need at least two entries; each needs at least four lyric lines.
- Lines starting with `[` render as section tags and are not offered as cuts.
- `pairs` is optional. Use it for blind A/B: the key that maps A/B to arms
  stays outside the form.
- Item ids should be lowercase slugs (`a-z`, `0-9`, `-`).

## Privacy and limits

- No network call, no analytics, no account. Answers stay in the browser until
  the tester exports them.
- `localStorage` autosaves; a reload keeps the work. **Zurücksetzen** clears it.
- The form does not verify that the tester read carefully. Ranking and cut data
  are opinions, not native certification; report the tester count and the
  disagreement.
- For the rhyme gold set, use a separate labelling sheet, not this form. This
  form ranks texts and finds weak lines; it does not label rhyme pairs.
