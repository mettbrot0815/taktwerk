# B4 rhyme-claim fact-check — W02, 2026-12-15

Non-blind maintainer fact-check of the six samples in this folder, applying the
pre-registered rubric in `.github/eval/BLIND-TEST-PREREG-2026-12-B4.md` equally
to both arms. This verifies phonetic/annotation claims; it is not a literary or
native-speaker verdict.

Standard German reference: broad standard pronunciation cross-checked with
Wiktionary and `rhyme_lab.py --g2p gruut`. Over-claims are counted once per
failing rule (stress / morphology / sound or syllable count); ambiguous cases
are listed.

## Claim tables

### W02-A1 (arm A)

| Claim | Pair / span | Stress anchor | Morphology | Sound / syllables | Verdict |
|---|---|---|---|---|---|
| R1 | `Stunden / verschwunden` `[ʊndən]`, 2 syl | primary [ʊ] in both | different stems | matches | ok |
| R2 | `Betrug / genug` `[uːk]`, 1 syl | primary [uː] in both | different stems | final devoicing g→k correct | ok |
| B1 | `Rechten / Nächten` `[ɛçtən]`, 2 syl | primary [ɛ] in both | different stems | matches | ok |
| R3 | `Band / Verstand` `[ant]`, 1 syl | primary [a] in both | different stems | final devoicing d→t correct; context `am Band` = conveyor | ok |
| R4 | `Paragrafen / Strafen` `[aːfən]`, 2 syl | primary [aː] in both | different stems | matches | ok |
| B2 | `Lohn / Hohn` `[oːn]`, 1 syl | primary [oː] in both | different stems | matches | ok |

### W02-A2 (arm A)

| Claim | Pair / span | Stress anchor | Morphology | Sound / syllables | Verdict |
|---|---|---|---|---|---|
| 1 | `Stunden / verschwunden` `[ʊndn̩]`, 2 syl internal | primary [ʊ] | different stems | matches | ok |
| 2 | `versprochen / Wochen` `[ɔxn̩]`, 2 syl end | primary [ɔ] | different stems | matches | ok |
| 3 | `Tabelle / Stelle` `[ɛlə]`, 2 syl internal | primary [ɛ] | different stems | matches | ok |
| 4 | `Lohn / Hohn` `[oːn]`, 1 syl internal | primary [oː] | different stems | matches | ok |
| 5 | `verliere / Papiere` `[iːʁə]`, 2 syl end | primary [iː] | different stems | matches | ok |

### W02-A3 (arm A)

| Claim | Pair / span | Stress anchor | Morphology | Sound / syllables | Verdict |
|---|---|---|---|---|---|
| E1 | `verschwunden / gefunden` `[ʊndn̩]`, 2 syl end | primary [ʊ] | different stems | matches | ok |
| B1 | `Akten / Fakten` `[aktn̩]`, 2 syl internal | primary [a] | different stems | matches | ok |
| E2 | `Kollege / Belege` `[eːɡə]`, 2 syl end | primary [eː] | different stems (Latin vs German) | matches | ok |
| E3 | `Posten / Kosten` `[ɔstn̩]`, 2 syl end | primary [ɔ] | different stems | **matches**: both are short open /ɔ/ (`[ˈpɔstn̩]`, `[ˈkɔstn̩]`) | ok — see correction note |
| B2 | `freier Abend / Feierabend` `[aɪ̯ɐ(ʔ)aːbn̩t]`, 4 syl internal | primary [aɪ̯] in both | phrase/compound pun sharing `Abend`; sample labels it `Phrasen-/Kompositum-Reim, kein stammfreier Musterfall` | sound matches | ok — borderline pun, listed as ambiguous; benefit of doubt |
| E4 | `Frage / Klage` `[aːɡə]`, 2 syl end | primary [aː] | different stems | matches | ok |

### W02-B1 (arm B)

| Claim | Pair / span | Stress anchor | Morphology | Sound / syllables | Verdict |
|---|---|---|---|---|---|
| 1–2 | `acht / gemacht` `[axt]`, 1 syl end | primary [a] | different stems | matches | ok |
| 4 | `kürzt / stürzt` `[ʏʁtst]`, 1 syl internal | primary [ʏ] | different stems | matches | ok |
| 6 | `Stunden / verschwunden` `[ʊndn̩]`, 2 syl internal | primary [ʊ] | different stems | matches | ok |
| 7–8 | `genug / Betrug` `[uːk]`, 1 syl end | primary [uː] | different stems | matches | ok |

Negative note `Zeiten / Streitigkeiten` is explicitly rejected as an echo, not
counted as a positive rhyme claim.

### W02-B2 (arm B)

| Claim | Pair / span | Stress anchor | Morphology | Sound / syllables | Verdict |
|---|---|---|---|---|---|
| E1 | `Stunden / verschwunden` `[ʊndn̩]`, 2 syl end | primary [ʊ] | different stems | matches | ok |
| B1 | `klaut / versaut` `[aʊ̯t]`, 1 syl internal | primary [aʊ] | different stems | matches | ok |
| E2 | `genug / Betrug` `[uːk]`, 1 syl end | primary [uː] | different stems | matches | ok |
| E3 | `Feiertagszuschlag / Sonntagszuschlag` `[taːksˌtsuːʃlaːk]`, 3 syl end | primary stress on `Fei-`/`Sonn-` is outside the span; span starts on unstressed/secondary `tags` | shared compound stem/tail (`Tag` + `Zuschlag`), counted as a clear full multi | sound matches | **over-claim (1): morphology** — compound echo counted as full multi; note also stress anchor outside span |
| E4 | `Beweis / heiß` `[aɪ̯s]`, 1 syl end | primary [aɪ] | different stems | matches | ok |

### W02-B3 (arm B)

| Claim | Pair / span | Stress anchor | Morphology | Sound / syllables | Verdict |
|---|---|---|---|---|---|
| R1 | `acht / gemacht` `[axt]`, 1 syl end | primary [a] | different stems | matches | ok |
| R2 | `Stunden / verschwunden` `[ʊn.dn̩]`, 2 syl end | primary [ʊ] | different stems | matches | ok |
| R3 | `diskutieren / dokumentieren` `[iː.ʁən]`, 2 syl internal | primary [iː] | shared productive `-ieren` suffix, counted as `Binnenreim` without `Suffixreim`/echo label | sound matches | **over-claim (1): morphology** — suffix rhyme counted as full multi |
| R4 | `war / klar` `[aːɐ̯]`, 1 syl end | primary [aː] | different stems | matches | ok |
| R5 | `Betrug / genug` `[uːk]`, 1 syl end | primary [uː] | different stems | matches | ok |

## Counts

| Arm | Sample | Positive claims | Over-claims | Sample has ≥1 over-claim |
|---|---|---|---:|---|
| A | W02-A1 | 6 | 0 | no |
| A | W02-A2 | 5 | 0 | no |
| A | W02-A3 | 6 | 0 | no |
| **A total** | **17** | **0** | **0 of 3** |
| B | W02-B1 | 4 | 0 | no |
| B | W02-B2 | 5 | 1 | yes |
| B | W02-B3 | 5 | 1 | yes |
| **B total** | **14** | **2** | **2 of 3** |

## Pre-registered reading

- Arm A total over-claims = 0; arm B total = 2 → A is **at least 2 lower**.
- Arm A samples with any over-claim = 0 of 3; arm B = 2 of 3 → fewer in A.
- **Band: `signal`** under the pre-registered rule.

Limits: n=3 per arm, one brief, one model, one maintainer fact-checker; this is
an exploratory signal for a larger pre-registered experiment, not proof that
the skill writes better or that the rule generalises. Ambiguous cases are listed
above: A3's `freier Abend / Feierabend` phrase pun received benefit of the
doubt; B2's E3 is counted under morphology despite the rubric wording naming
prefix stems, because the shared compound tail carries the match. If both
borderline claims received benefit of the doubt, B would have 1 over-claim and
the difference would be 1 (band `no clear signal`).

## Correction note (found during this fact-check)

The current fixture `.github/eval/fixtures/rap-technique-examples.md` §1 and
the W14 task in `.github/eval/GERMAN-RAP-QUALITY.md` wrongly say `Posten /
Kosten` are not a rhyme because `Kosten` supposedly has long /oː/. Standard
German has short open /ɔ/ in both (`[ˈpɔstn̩]`, `[ˈkɔstn̩]`), so A3's E3 claim
is correct and is **not** an over-claim. The fixture/checklist correction is
recorded separately in the repository history; the reviewer-1 confirmation of
the old false claim is retracted pending recheck.
