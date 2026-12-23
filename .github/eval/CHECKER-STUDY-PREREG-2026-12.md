# Checker study pre-registration: native-labelled warning precision and rule coverage - December 2026

**Status:** pre-registered design, **not run**. Needs 2-3 independent native
German speakers and owner approval before labelling starts. No credits are
involved.
**Question:** when `check_song.py` raises one of its German language
spot-check warnings on a lyric line, is the flagged wording actually a fault in
context according to independent native speakers - and does each short list
catch the phenomenon it names?
**Gates:** the checker wording in `skills/taktwerk/references/known-issues.md`
§3 and `README.md`. Today the public claim is limited to "short-list spot
checks". This study may add a measured warning-precision number for one fixed
sample; it cannot certify naturalness, rhyme or flow.
**Relation to other records:** no earlier native-labelled checker study exists
(`HANDOVER.md`, claims and evidence ledger). Self-tests and audit probes are not
a substitute.

This file fixes the design. Record any change in an amendment (§9) before the
affected step.

## 1. Why this study exists (facts checked 2026-12-23)

- `check_song.py` checks mechanics, structure and text heuristics. It does not
  analyse rhyme, and syllable counts are spelling heuristics.
- Its German language checks are spot checks over short lists: transliterated
  umlaut stems, dropped umlauts on a short word list, a few word-order calques,
  `weil` verb order, and stock phrases and clichés matched at word boundaries
  (`known-issues.md` §3).
- No precision or recall against native judgements has been measured; the
  public claims were narrowed in 5.25.0 to "short-list spot checks".

## 2. Scope: what is tested and what is not

**In scope - the five lyric-line language warning families** (text only):

| Family | Checker warning text | Short list in `check_song.py` |
|---|---|---|
| F1 | `transliterated umlaut: '<word>'` | transliterated ä/ö/ü stems (`ae/oe/ue` forms) and `strasse/grosse/heisst` |
| F2 | `dropped umlaut: '<word>'` | `DROPPED_UMLAUT` word list (7 entries) |
| F3 | `calque: '<phrase>'` | `CALQUES` phrase patterns |
| F4 | `suspected verb order after 'weil'` | `WEIL_V2_RE` (subject + finite verb after `weil`) |
| F5 | `possible stock phrase: '<phrase>'` / `possible cliché: '<phrase>'` | `SLOP` and `CLICHE` phrase lists |

**Out of scope:** style and risk warnings (stacking, clean-lead risk words,
tuning claims), section-tag and structure warnings, syllable and line-length
warnings, number-token statistics and `--facts` token presence, filler /
abstract-noun / language-mix / `du`-vs-`Sie` / year-digit warnings. They are
not graded here and no claim about them is added.

## 3. Sample: 40 lines, frozen before labelling

- **Unit:** one target line of German lyric text (no section tag, no
  surrounding lines). The labeller sees one line per item.
- **Size:** 40 lines: **20 control lines** plus **20 probe lines** (4 per
  family F1-F5).
- **Controls:** 20 unmodified lines drawn by seeded shuffle from all eligible
  lines of the shipped German examples at the study commit
  (`examples/example-de.txt` 40 lines, `examples/example-de-rap-16.txt` 16,
  `examples/example-de-pop.txt` 33; headers, `TITLE:`, `STYLE:`, `EXCLUDE:` and
  blanks excluded). No edit is applied. All three example files run clean under
  `check_song.py` at the study commit, so controls carry no warning.
- **Probes:** 20 lines written or minimally edited by the study facilitator so
  that each carries exactly one planted phenomenon from its family: a listed
  `ae/oe/ue` transliteration (F1), a listed dropped-umlaut word (F2), a listed
  calque (F3), a `weil` clause with subject + finite verb (F4), or a listed
  stock phrase / cliché (F5). Where a source line from the eligible example
  pool can be edited minimally, it is used; otherwise the probe is written as a
  fresh natural-sounding lyric line. Each probe must read as ordinary lyric
  German apart from the planted phenomenon; a second German-proficient person
  (not the facilitator) checks this before freezing.
- **Verification before freezing:** run `check_song.py --lyrics-only` on the
  frozen file. Each probe must trigger its intended family warning; no control
  may trigger one of F1-F5. If a control triggers a warning it stays in the
  sample and is reported as an incidental warning, not removed.
- **Freezing:** the 40 items, the build script or edit log and the seed are
  committed in `.github/eval/checker-study/` with a SHA-256 in an amendment
  (§9) before the first labeller sees any item. The probes' family labels are
  not shown to labellers.

## 4. Labellers

- **2 independent native German speakers minimum; 3 preferred.** Not the
  repository owner; never owner + one. Independent of this study's authorship.
- They have not seen the checker's word lists, the sample build rules, this
  pre-registration's results or each other's answers. They are not told which
  lines are probes or how many families exist.
- They work alone, without AI tools, and do not discuss items before all forms
  are returned. Each rates all 40 lines; each item takes a few seconds.
- Each labeller returns one fixed form file (item IDs in the same shuffled
  order for all labellers); the facilitator does not retype answers.

## 5. Labeller rubric (per line)

The form shows a line and asks:

1. "Ist diese Zeile als deutscher Songtext sprachlich in Ordnung?"
   - `in Ordnung` (natural or acceptable colloquial lyric German)
   - `grenzwertig` (not wrong, but awkward or doubtful)
   - `fehlerhaft` (a fault a careful writer should fix)
2. If not `in Ordnung`: tick every reason that applies (at least one) and quote
   the spot:
   - A: `Rechtschreibung / Umlaut` (e.g. umlaut written wrongly or dropped)
   - B: `unübliche Wortstellung` (word order sounds off)
   - C: `englisch beeinflusste / unnatürliche Wendung`
   - D: `abgedroschene oder leere Phrase`
   - E: `etwas anderes` (one line)
3. Optional: one line on what exactly is wrong.

A family warning is **confirmed** when the line is `fehlerhaft` and the
matching reason box is ticked: F1/F2 -> A, F3 -> C, F4 -> B, F5 -> D.
**Strict confirmation** requires every labeller to confirm; **lenient** requires
at least one. With 3 labellers, majority is reported alongside.

## 6. Analysis

For each family F1-F5, computed from the frozen sample and the checker run:

- **Rule coverage (probe recall)** = probe lines planted for F that trigger an
  F warning / 4. Report the warning text for any miss.
- **Warning precision (strict)** = lines with an F warning that every labeller
  confirms / all lines with an F warning. Lenient precision (at least one)
  alongside. Report counts as n/N, not only percentages.
- **Control warnings** = control lines (20) with any F1-F5 warning (false
  positives of the spot checks as a set), and any probe line with an unintended
  extra warning from another family.
- **Labeller agreement:** count of lines with identical overall verdict; every
  disagreement listed with both verdicts. No kappa or significance test at
  n = 40.
- **Overall:** total F warnings, confirmed count, probes detected.

## 7. Reading and claim rules

- Publish every count whichever way it comes out, including misses and false
  alarms. A failing family is a finding, not a reason to drop the line.
- A public sentence may report the measured numbers only with the sample
  described: "on a fixed 40-line probe set built from the shipped teaching
  examples, n/N warnings were confirmed by |labellers| native German
  speakers". It is never written as a general accuracy rate.
- If all families reach strict precision 4/4 or better and probe recall 4/4,
  the report may add one sentence of confirmed spot-check examples; otherwise
  the public wording stays "short-list spot checks".
- The existing caveat stays: the checker reports mechanics, not quality, and
  language checks are spot checks over short lists, not complete language
  detection.

## 8. Limits

- The probes are constructed, not a natural error distribution; four probes per
  family cannot estimate a stable rate, only show whether each list catches its
  own phenomenon and how warnings read in context.
- Recall is measured only on the probe set, not over all possible German errors
  or unseen spellings outside the lists.
- The source examples were used while the lists were built, so control and
  source-line recall is an upper bound.
- 2-3 labellers, single target line without broader context, German only; no
  claim about English or other languages.
- Nothing here validates rhyme, flow, singing, syllable counts, structure
  warnings or the `--facts` token check.

## 9. Amendments

Record every change here with date and reason. Freeze the 40-item sample and
its SHA-256 before the first labeller starts.

- Pre-registered 2026-12-23, not run.

## 10. Checklist

- [ ] Owner approved labellers; 2-3 independent native German speakers named
      by code only (no names in the repository).
- [ ] 40-line sample built, probe verification run, sample + SHA-256 frozen in
      an amendment.
- [ ] Labellers confirmed they have not seen the lists or the sample rules.
- [ ] Forms returned unedited; answers recorded verbatim.
- [ ] Coverage, strict/lenient precision, control warnings and agreement
      reported; all counts published.
