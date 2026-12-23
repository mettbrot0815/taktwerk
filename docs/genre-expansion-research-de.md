# Genre-Erweiterung in Taktwerk: Recherche-Notiz

> Historischer Hinweis: Die unten genannten `QUALITY-TODO.md` und
> `RESEARCH-TODO.md` wurden am 2026-12-22 archiviert als
> `archive/QUALITY-TODO-2026-12-22.md` und `archive/RESEARCH-TODO-2026-12-22.md`.

**Deutsche Übersetzung** der englischen Originalfassung
[`docs/genre-expansion-research.md`](genre-expansion-research.md), Stand 2026-12-19.

**Status:** Recherche-Notiz auf dem Branch `research/genre-expansion-2026-12-19`, geschrieben am 2026-12-19 gegen `main` `06d812b` (nach PR #158). Entscheidung offen. Nur Docs: keine Änderungen an Skill-Inhalt, Referenzen, Skripten, Renders, Credits oder Versionsnummer.

Die Labels folgen `AGENTS.md`:

- **Fakt** — im Repo, in Primärdokumentation oder in Daten, die wir einsehen können, verifiziert. Geprüft am 2026-12-19, sofern kein anderes Datum angegeben ist.
- **Praxis** — eine Arbeitsmethode, die Autor:innen oder Skill-Autor:innen mit einer Begründung nutzen.
- **Einschätzung** — Geschmack, Strategie oder Meinung; kein Beleg.
- **Berichtet** — eine Aussage aus Community, Anbieter oder Partnerschaft; das Vertrauensniveau wird angegeben.

## 1. Kurzantwort

**Sind mehr Genres in Taktwerk eine gute Idee?** Ja, aber als kuratierte *Referenzbreite* für Genres, die Nutzer:innen selbst nennen – nicht als Wettlauf um Vollständigkeit und nicht als nächste strategische Priorität. Das öffentliche Beta-Versprechen von Taktwerk ist bewusst eng (Deutschrap, „Deutsch, das deutsch klingt“), die Karten sind ausdrücklich Rezepte und keine validierten Genre-Kompetenzen, und die offenen Release-Lücken sind Evidenzlücken (unabhängiges Muttersprachler-Review, blinde Runde 2, ein angehörter Render) – keine fehlende Genre-Anzahl. Karten dazuzuschreiben ist billig; sie über Suno-Modellwechsel hinweg korrekt zu halten und mit Evidenz zu versehen, ist es nicht.

**Wäre ein separates Genre-Projekt besser?** Für dieses Ziel nicht. Die Genre-Wahl ist Teil davon, den Song und seinen Style-Prompt zu schreiben; Genre-Wissen gehört deshalb in den Songwriting-Skill. Ein zweiter Skill müsste separat installiert und aktualisiert werden, würde mit Taktwerk um dieselben Trigger konkurrieren und hat keine Abhängigkeitsmechanik in der Agent-Skills-Spezifikation; die geteilten Regeln (Style-Formel, Exclude, v6.1-Clean-Lead-Guard) bräuchten ein zweites Zuhause oder würden auseinanderdriften. Ein separates Projekt ergibt nur Sinn, wenn der Owner ein *anderes Produkt* für eine andere Zielgruppe will (z. B. Producer-/Instrumental-Genre-Prompting, keine Lyrics, mehrsprachig oder eine community-beigesteuerte Taxonomie) – mit eigenen Trigger-Tests, eigenem Marken-Check und eigenem Wartungsplan. Das ist eine Produktentscheidung, nicht der beste Weg, Genres zu Taktwerk hinzuzufügen.

**Bester Weg, mehr Genres aufzunehmen (Einschätzung):**

1. Eine kleine, gezielte Handvoll direkt in `references/genres.md` ergänzen – nur wenn die Antwort „ja, genau diese 1–5 Genres jetzt“ lautet. Ein Auswahl-Gate nutzen: Nachfragesignal, Passung zu Deutsch/Englisch und Suno, eigenständiges Rezept, sechs konkrete Produktionsbegriffe, keine erfundene Reliability-Behauptung.
2. Vor einer echten Erweiterung aufhören, eine flache Datei weiter wachsen zu lassen. `genres.md` hat bereits 445 Zeilen / ~25,9 KB / ~6,4k Tokens (Repo-Heuristik Zeichen/4) und wird bei jeder Genre-Anfrage komplett geladen. Aufteilen in einen Router/Index (Formel, Vokabular, BPM, Exclude, Adaption, Familienkarte) plus flache Familiendateien in `references/` (z. B. `genres-punk-metal.md`, `genres-german.md`, `genres-pop-dance-electronic.md`, `genres-hiphop.md`, `genres-roots-americana.md`, `genres-screen-cabaret.md`). Dem Agent sagen, welche Familiendatei er aus der Anfrage laden soll. Das ist gewöhnliche progressive Disclosure innerhalb eines kohärenten Skills, kein zweites Projekt.
3. Die Maschinerie aktualisieren, die ein Split berührt: `validate_skill.py` zählt heute `###`-Überschriften nur in `references/genres.md`; `package_beta.py` liefert nur `references/*.md` auf oberster Ebene (keine Unterordner); `AGENTS.md` sagt „under the right family“, obwohl es keine Familien gibt; Zahlen stehen in `SKILL.md` und `HANDOVER.md`; `README.md` nennt aktuell keine Zahl.
4. Einen Evidenzstatus pro Karte oder Familie ergänzen (`recipe` / `render-tested` / `native-checked`, mit Datum/Modell/Reviewer wo zutreffend). Heute wirken alle 36 Karten gleich autoritativ, obwohl nur wenige Familien aufgezeichnete End-to-End-Evidenz haben.
5. Ein Zuhause für geteilte Regeln behalten und die PR-/Release-Disziplin einhalten: Neue Karten sind beim Release eine Minor-Änderung, Docs/Research sind unter der aktuellen Post-Tag-Ausnahme nur Changelog, eine Beschreibungsänderung lässt Trigger-Cases neu laufen, und die kanonische Liste in `RELEASE.md` §3 läuft vor dem Push.

Die Frage nach dem separaten Projekt erst wieder aufgreifen, wenn eine dieser Bedingungen zutrifft: Der Genre-Inhalt dient einer anderen Zielgruppe oder einem anderen Workflow; er wird größer als die Songwriting-Methode selbst; ein anderer Owner/Maintainer/eine andere Marke betreibt ihn; oder der Owner will bewusst ein kommerzielles Genre-Pack und akzeptiert den überfüllten Markt (kommerzielle 10.000-Prompt-/200-Genre-Bundles kosten ungefähr 20–30 $).

## 2. Wie Taktwerk Genres heute behandelt

### 2.1 Produktform, die für die Entscheidung zählt

- **Fakt (Repo):** Taktwerk ist ein eigenständiger Agent Skill für deutsche und englische Lyrics und Suno-v6-Familien-Style-Prompts. Nur Suno; Deutsch zuerst, Englisch zweitens; andere Sprachen und Engines sind außerhalb des Umfangs, bis jemand Muttersprachler:in daran testet (`SKILL.md`, `BETA.md`, `HANDOVER.md`).
- **Fakt (Repo):** Die Beta ist bewusst eng: „German rap, and the question of whether a line that looks right sounds wrong. The skill can do other genres, but this beta tests German rap only“ (`BETA.md` §oben).
- **Fakt (Repo):** Die Q3 des New-Song-Wizards fragt nach Härte und *Rap*-Subgenres (Boom-Bap, Trap, Storytelling, Battle, G-Funk, Horrorcore, Melodic Rap) und sagt „nie Pop, außer der User will es“ (`SKILL.md` Zeilen 68–73). Die 36-Karten-Bibliothek ist daher überwiegend eine passive Referenz für Nutzer:innen, die ein anderes Genre nennen, plus der Adaptions-Workflow in `references/genres.md` §6; sie ist nicht das, was den Standard-Wizard antreibt.
- **Fakt (Repo):** Die `SKILL.md`-Beschreibung nennt „genre style recipes“ und „adapt a song to another genre“, Genre-Aufgaben triggern den Skill also.
- **Einschätzung:** Jede Erweiterung der Kartenbibliothek vergrößert die Lücke zwischen dem Deutschrap-Versprechen der Beta und dem, was der Skill mitbringt. Das kann als Referenzmaterial in Ordnung sein, aber die Docs sollten sagen, welches Versprechen getestet wird und welcher Teil unvalidierte Breite ist.

### 2.2 Die aktuelle Genre-Referenz (`references/genres.md`)

`references/genres.md` ist eine der größeren ausgelieferten Referenzen. Gemessen am 2026-12-19:

| Maß | Wert |
|---|---:|
| Bytes / Zeilen | 25.884 B / 445 Zeilen |
| Wörter / Zeichen | 4.086 Wörter / 25.800 Zeichen |
| Token-Schätzung (Repo-Heuristik Zeichen/4) | ~6.450 |
| Karten (`^### `-Überschriften) | 36 |
| Abschnittsstruktur | Contents, §1 Style-Formel, §2 Deskriptor-Vokabular, §3 36 Karten, §4 BPM-Tabelle, §5 Exclude, §6 Adaption eines bestehenden Songs |
| Proof-String-Länge | 112–229 Zeichen, Median 142,5 |
| Deskriptoren pro Proof-String | 6–11 Komma-Chunks, Median 8 |
| BPM im Proof-String | 52–205, Median 126 |
| Craft-Bullets pro Karte | 1–8, Median 2 |
| Exclude-Bullets pro Karte | 1–2; alle 36 haben mindestens einen |
| Karten mit Hinweis auf Opt-in-/bewussten Stack | 22 |

Die 36 Karten sind:

- Punk / Hard Rock / Metal: Oi! / street punk; Hardcore punk / D-beat; Pop-punk / emo; Arena rock / stadium anthem; Thrash / speed metal; Nu-metal; Doom / funeral doom; Post-rock; Industrial / NDH.
- Pop und deutschsprachige Szenen: Synth-pop / new wave; Deutschpop; Deutschrock; Hamburger Schule; Neue Deutsche Welle; Eurodance / rave; Schlager; Partyschlager / Ballermann; Karneval / Kölsche Musik; Deutschrap (+ Dark-Narrative-Variante).
- Rap / Ballade: Piano ballad; Boom-bap; Trap; G-funk; Horrorcore.
- Elektronik / Lo-fi: Drum'n'bass; House / techno; Gabber / hardstyle; Synthwave; Lo-fi / bedroom pop.
- Roots / Cabaret / Screen: Outlaw country; Folk / singer-songwriter; Blues / swing; Ska / reggae; Dark cabaret / waltz; Cinematic / orchestral; Mittelalter-Rock.

Strukturaudit (Fakt, Keyword-Prüfung am 2026-12-19):

- Jede Karte hat einen Proof-String, Tempo in BPM, mindestens ein Instrument, einen Gesangs-Deskriptor, mindestens ein Craft-Bullet und eine Exclude-Zeile.
- Zwei Proof-Strings nennen kein Drum-/Perkussions-Wort: **Outlaw country** und **Ska / reggae**. Einer nennt kein Mix-/Produktions-Wort: **Post-rock**. Das kann bewusst sein (sparsames akustisches Arrangement, Song-first-Rezept) oder Drift; laut `AGENTS.md`-Liste „When adding a genre“ (Proof-String, Tempo, Lead-Instrument, Drums, Vocal, Produktion, ein Do/Don't, Exclude-Set) lohnt es sich, das beim nächsten Anfassen der Datei zu beheben oder ausdrücklich zu waiver.
- Alle Karten sind nach der v6.1-Arbeit dry-first geschrieben; 22 tragen eine Opt-in-Zeile für „deliberate stack“ für Wände aus Stimmen, der Rest bleibt standardmäßig solo.
- **Es gibt keine Familienüberschriften in §3.** Die Karten stehen als flache Folge von `###`-Überschriften, obwohl `AGENTS.md` unter „When adding a genre“ sagt: „Add the card in `references/genres.md` under the right family“. Die Contents-Zeile listet alle 36 Namen flach auf.
- Style-Längen liegen im Arbeitsband des Repos (120–300 Zeichen, 6–12 Deskriptoren) außer Trap (112) und Blues / swing (116), beide nur leicht darunter; das ist kein Problem.

### 2.3 Historie: wie Genres tatsächlich ergänzt und gepflegt wurden

Aus `git log --follow -- references/genres.md` und der Datei in jedem Commit:

| Datum (2026) | Commit | Änderung |
|---|---|---|
| 12-09 | `fff63b6` | Anfangs 28 Überschriften (das `CHANGELOG.md` desselben Commits sagte „25 genre cards“ – Count-Drift ab Tag eins). |
| 12-09 | `5161644` | +Deutschrap, +Neue Deutsche Welle → 30 Karten. |
| 12-09 | `6359b5d` | +Deutschpop, +Deutschrock, +Partyschlager / Ballermann → 33 Karten; Eval-Trigger T10 (Deutschpop) ergänzt und Count in `SKILL.md`, `README.md`, `HANDOVER.md` korrigiert. |
| 12-09 | `3fde5fb` | +Hamburger Schule, +Karneval / Kölsche Musik, +Mittelalter-Rock → 36 Karten; Counts in `SKILL.md` und `HANDOVER.md` aktualisiert. |
| 12-10 | `43e7e14` | 5.9.0; neben vielen Änderungen erhielt `validate_skill.py` die `COUNT_RE`-Prüfung, die Genre-Zahlen in README/SKILL/HANDOVER mit `###`-Überschriften in `genres.md` vergleicht. |
| 12-10 | `21d857b` | Dark-Deutschrap-Variante innerhalb der bestehenden Deutschrap-Karte ergänzt (keine neue Überschrift). |
| 12-17/18 | `0cc4f07`, `672fad9`, `b2c83ab` | v6.1-Stacking-Guard und Clean-Lead-Rewrite: alle Karten dry-first, Opt-in-Stacks; `genres.md` in `b2c83ab` 149 Zeilen geändert. |

Fakten:

- Seit `3fde5fb` am 2026-12-09 wurde keine neue Karte ergänzt; neun spätere Commits bearbeiteten die Datei (Formulierung, Stacking/Clean-Lead, Dark-Deutschrap-Variante).
- Die Karten-Ergänzungen fügten einen Eval-Trigger hinzu (T10 Deutschpop in `6359b5d`); die aufgezeichnete kartenspezifische Abdeckung blieb ansonsten dünn (siehe §2.6). Die spätere Arbeit an der Datei bestand überwiegend darin, ein Modellverhalten (v6.1 Vocal Stacking) über jede Karte hinweg abzusichern – das zeigt den Wartungs-Multiplikator: Eine Regeländerung berührt alle Karten, während die meisten Karten nie gerendert wurden.
- Count-Drift war real: Anfangs sagten die Docs 25, während die Datei 28 hatte; das CHANGELOG verzeichnet später „30 cards, not 25 or 27“ und Korrekturen umgebrochener Zeilen. Die automatische Count-Prüfung kam mit 5.9.0 (`43e7e14`).
- Die Karten-Ergänzungs-Commits berührten außerdem `SKILL.md`, `HANDOVER.md` und `CHANGELOG.md`; `6359b5d` berührte zusätzlich `README.md` und `.github/eval`. Das ist die etablierte Choreografie für eine Genre-Ergänzung.

### 2.4 Die eigenen Regeln des Repos für ein neues Genre

`AGENTS.md` §„When adding a genre“ (Fakt):

- Die Karte in `references/genres.md` unter der richtigen Familie ergänzen (die es als Struktur noch nicht gibt).
- Angeben: Proof-String, Tempo, Lead-Instrument, Drums, Vocal, Produktion, ein Do/Don't und das Exclude-Set.
- Deskriptoren bevorzugen, die in echten Prompts vorkommen (Katalog-Evidenz), statt erfundener Adjektive.
- Kein Genre ergänzen, das man nicht in sechs konkreten Produktionsbegriffen beschreiben kann.

`RESEARCH-TODO.md` §„Parked, not queued“ (Fakt): „New genre cards: only if describable in six concrete production terms; each card is a maintenance liability.“ Die offene Frage 1 in `HANDOVER.md` ist „Depth vs maintenance“. Das Repo hat Genre-Erweiterung also bereits hinter Qualitätsarbeit geparkt; jede Erweiterung sollte das als bewusstes Wiederöffnen behandeln, nicht als stillschweigende Umkehr.

`AGENTS.md` §„Know which claim you are making“ (Fakt): Fakten brauchen eine Zeile in `references/sources.md`, ein Vertrauenslabel und ein Prüfdatum; Praxis braucht eine Begründung und möglichst eine Praktiker-Quelle; Einschätzung wird als Meinung markiert. `references/genres.md` §3 sagt, jede Karte sei ein Rezept, keine validierte Genre-Kompetenz: „A card stays experimental until a render and a native ear confirm it.“

### 2.5 Was automatisiert ist und was manuell, und wo die Schwachstellen liegen

**Heute erzwungen (Fakt, gegen Code und CI geprüft):**

- `scripts/validate_skill.py . --project`:
  - zählt `^### `-Überschriften in `references/genres.md` → `cards`;
  - durchsucht `README.md`, `SKILL.md`, `HANDOVER.md` nach `\b(\d+)\s+(?:genre\s+cards|experimental\s+recipes|recipes)\b` und meldet Fehler bei Abweichung. Am 2026-12-19 nennen `SKILL.md` (Zeile 356) und `HANDOVER.md` (Zeile 329) die 36; `README.md` enthält keine passende Count-Phrase;
  - prüft Frontmatter, in `SKILL.md` genannte Referenzen, Versionskonsistenz über `SKILL.md`/`pyproject.toml`/`CHANGELOG.md`/`HANDOVER.md`, das 500-Zeilen-Limit für `SKILL.md`, die Token-Schätzung und Projektdateien;
  - validiert **nicht** den Karteninhalt (Tempo/Drums/Produktion/Exclude/Bullets), die Familienplatzierung, die Eindeutigkeit von Kartennamen oder `sources.md`-Zeilen.
- `scripts/package_beta.py`: baut das Zip aus einer expliziten Dateiliste plus `references/*.md` – **nur oberste Ebene, nicht rekursiv**. Eine neue flache Datei `references/genres-foo.md` wird automatisch ausgeliefert; ein Unterordner `references/genres/foo.md` nicht. Der Package-Self-Test entpackt und validiert das Ergebnis (Formatprüfungen, nicht Karteninhalt).
- `scripts/check_song.py` / `check_jobs.py`: Lyric-Mechanik und der v6.1-Stacking-Guard (warnt bei `ad-libs` im Style, Stack-Begriffen mit wide/hall/cathedral-Raumwörtern, gestapelten Chorus-Headern). Sie beurteilen nicht die Genre-Passung; Deutsch/Englisch-Heuristiken und Silbenzählungen sind Rechtschreib-/Keyword-Heuristiken; Kommentare in Code und Docs sagen: Linter, kein Richter.
- `scripts/doctor.py`: Präsenz-/Versions-Preflight; `check_update.py`: Opt-in-Read-only-Versionscheck; optionale G2P-/Audio-Tools liegen außerhalb des Kerns.
- CI (`.github/workflows/validate.yml`): Windows-only-`checks`-Job, Windows-`optional-tools`-Job, Ubuntu-`secret-scan`; führt Pre-commit-Äquivalente, Ruff, `validate_skill . --project`, alle Core-/Eval-Self-Tests, Beispiel-Package- und Lyric-Checks sowie Validator-/Package-/Eval-Self-Tests aus.
- Geschütztes `main`-Ruleset `Protect main` (ID 29248242, aktiv): Pull Request erforderlich, lineare Historie/kein Löschen/kein Non-Fast-Forward, erforderlicher Statuscheck `checks (windows-latest)`. `AGENTS.md`-Workflow: Branch → prägnante Commits, per Pfad gestaged → PR → Merge nur bei CI und Review; keine direkten Pushes auf `main`.

**Heute manuell (Fakt):**

- Alles zur Korrektheit einer Karte: ob sie ein echtes Rezept ist, ob ein Deskriptor in Prompts vorkommt, Evidenz, dass ein Render sie nutzt, Muttersprachler-Review.
- Eine Eval-/Trigger-Zeile für ein neues Genre ergänzen oder einen Playtest aufzeichnen ist optional, sofern sich die `SKILL.md`-Beschreibung nicht ändert.
- Die Regeln in `AGENTS.md` „When adding a genre“ haben keine automatische Prüfung; die Count-Prüfung ist der einzige genre-spezifische Validator.

**Kodifizierter Workflow für eine Änderung (Fakt, `AGENTS.md` + `RELEASE.md`):**

- Version-Semver: „new reference/genre = minor, wording = patch, breaking = major“. Da `main` nach `v5.23.2` liegt, hält die Owner-Entscheidung vom 2026-12-15 `metadata.version` über Post-Tag-Commits bis zum nächsten getaggten Release auf `5.23.2`; Änderungen werden im aktuellen Kandidaten-/`Unreleased`-Eintrag festgehalten und beim Tag bewusst gebumpt. Reine Docs-/Changelog-Änderungen brauchen keinen Bump.
- `CHANGELOG.md` mit Datum aktualisieren; `references/sources.md` aktualisieren, wenn sich eine Behauptung ändert; Trigger-Cases in `.github/eval/` neu laufen lassen, wenn sich die `description` ändert; die kanonische 39-Befehle-Liste in `RELEASE.md` §3 beginnend mit `pre-commit run --all-files` laufen lassen; Package-Clean-Install-Test (RELEASE §4) und PR-Workflow für Release-Arbeit.
- Renders kosten Credits: „one generation = 2 takes = 10 credits — ask before rendering“; keine Renders oder Credits ohne ausdrückliches Owner-OK (`SKILL.md` Known Issues, `HANDOVER.md`).

### 2.6 Evidenzabdeckung pro Genre

Was tatsächlich aufgezeichnete End-to-End-Evidenz im Repository hat (Fakt, geprüft in Examples, `.github/eval/`, `docs/v6-1-chorus-stacking.md`, `HANDOVER.md`):

| Genre / Karte | Aufgezeichnete Beispiele und Tests | Grenzen |
|---|---|---|
| Deutschrap-Kern + angrenzende Styles | `examples/example-de.txt` (Kaliber, dunkler 1990er-Deutschrap), `example-de-rap-16.txt` (Zeugenzeile, Boom-Bap), vier 8-Takt-Rap-Fixtures, Suite W01–W14 und Pilot-/B4-Prompts, R1–R4-Clean-Lead-Läufe (Deutschrap und nahe Custom-Styles: Boom-Bap, G-Funk, Dark Trap, Horrorcore, Big Beat, Industrial Rap, Neo-Soul, Ambient) | Text-/Eval-Material; kein unabhängiges Muttersprachler-Review-Panel; W-Suite ist Deutschrap; keine Pass-Rate oder Superioritätsbehauptung; blindes A/B endete bei 7/15. |
| Deutschpop | `examples/example-de-pop.txt`; Trigger T10 (`Schreib mir einen Deutschpop-Song…`, Karte genutzt, Validator sauber, aufgezeichnet); ein Free-Plan-`v6-mini`-Cross-Check vom 2026-12-09 (112 BPM, ganzer Song, zwei Takes; Take A nur vom Suno-Listening-Agent angesehen) | Keine unabhängige Muttersprachler-Sängerin, keine Melodie-/Aussprache-Verifikation; im Cross-Check wurde nur ein Take angehört. |
| Folk / Singer-Songwriter (englischer Indie-Folk) | `examples/example-en.txt` (Indie-Folk bei 84 BPM, gleiche Vokabularfamilie wie die Karte); Trigger T3 englischer neuer Song | Kein unabhängiges englischsprachiges Review oder aufgezeichneter Render-Check. |
| Ska-Punk-Adaption | Trigger T5 (`Adapt this German lyric to a ska-punk arrangement`, T5-Aufzeichnung: L0, Wörter wörtlich, 168-BPM-Karte, Validator-Warnungen benannt) | Ein Style-Adaptions-Trigger, kein vollständiger eigener Ska-Punk-Song/Render. |
| Arena rock, Doom, Schlager, Karneval, Cinematic/orchestral, Mittelalter-Rock | In `docs/v6-1-chorus-stacking.md` §4 Regel 5 als Karten genannt, deren Stimmenwand bewusst ist; bekamen Dry-First-/Opt-in-Edits | Für Guard/Protokoll genannt, nicht als Karten render-getestet. |
| Übrige Karten (~30 von 36) | Kein aufgezeichnetes Beispiel, Trigger, Render oder Muttersprachler-Review; nur Prosa-Einträge/Listen | Ausdrücklich experimentelle Rezepte laut `genres.md` §3. |

Ebenfalls Fakt: Es gibt **noch kein** unabhängiges Muttersprachler-Review-Panel für irgendein ausgeliefertes Fixture (Minimum von drei unabhängigen Muttersprachler-Reviewer:innen nicht erreicht; Reviewer 1 ist der Owner und damit für kein Item unabhängig — korrigiert 2026-12-23; T66 ist bisher die einzige unabhängige Review, still seitenweise; offene B1/B6 in `RESEARCH-TODO.md`), und die Release-Blocker des Repos nennen Muttersprachler-Review, blinde Runde 2 und einen angehörten Render (`RELEASE.md` §6). Die bestehenden 36 Karten sind der Evidenzbasis also bereits weit voraus. Mehr Karten erhöhen die Zahl ungetesteter Rezepte, nicht die Zahl validierter Genres.

### 2.7 Claims-, Marken- und kommerzielle Leitplanken

- **Fakt (Repo):** `references/sources.md` beschreibt die Kataloganalyse als „engagement metadata, not a quality study. Do not present any of it as proof.“ Die Genre-Reliability-Reihenfolge ist als „Low; a starting expectation“ aus Community-Berichten ohne kontrollierten Test gelabelt. Genre-Karten sind als Rezepte gelabelt.
- **Fakt (Repo, `RESEARCH-TODO.md` Track C, `HANDOVER.md`):** Taktwerk hat eine offene Namens-/Markenfrage: DPMA-/EUIPO-Treffer für `Taktwerk`/`TW TAKTWERK`, bestehende Firmen und Domain-Registrierungen wurden als Fakten für eine Owner-Entscheidung aufgezeichnet, keine Rechtsfolgerung oder Ausgaben; Agensi-Listing unbeantwortet; noch kein bezahltes Listing real. Ein separates öffentliches Genre-Produkt würde eine zweite Marken-/Namens-/Domain-Entscheidung obendrauf legen, statt eine zu vermeiden (außer es bekommt einen eigenen Namen).
- **Fakt (Repo):** Keine API-Aufrufe vom Skill für das Kern-Schreiben; optionaler Netzwerkaufruf ist nur der Opt-in-Update-Check; optionale G2P-/Audio-Tool-Installationen sind separat. Eine Genre-Bibliothek, die Live-Daten abruft, würde die Offline-/Tool-Modell-Vorgaben des Skills verletzen, außer sie wäre als Opt-in-Externes-Tool konstruiert.

## 3. Externe Evidenz

### 3.1 Wie groß sind „alle Genres“? (Taxonomie-Skalierung)

- **Fakt (geprüft 2026-12-19):** MusicBrainz' öffentliche Genre-Liste unter <https://musicbrainz.org/genres> rendert Tausende Einträge (die Listeneinträge der Seite enthalten Navigations-Chrome; mehr als 2.000 Genre-Einträge; das Soundlore-Projekt beschreibt 2.212: <https://github.com/aydearcas/Soundlore>). Die offiziellen Discogs-Datenbankrichtlinien teilen ausdrücklich in eine kleine Menge Genres und eine größere Liste Styles ein und sagen, die Style-Liste sei begrenzt, weil zu viele Sub-Styles das Formular „unmanageable, and more confusing“ machen (<https://support.discogs.com/hc/articles/360005055213-Database-Guidelines-9-Genres-Styles>); eine extrahierte Discogs-Styles-Liste (758 Zeilen inkl. Header), geprüft 2026-12-19: <https://github.com/hastefuI/discogs-dataset-genres-styles>.
- **Fakt (unsere Analyse des Suno-Katalogs unten):** 21.087 Katalog-Songs ergeben 99.382 unterschiedliche normalisierte Tag-Strings; 81.361 (81,9 %) kommen genau einmal vor. Viel davon sind Freitext-Prompt-Chunks und verrauschte Extraktion, keine sauberen Genre-Labels, aber es zeigt dasselbe: Der Long Tail ist praktisch unbegrenzt.
- **Einschätzung:** Eine Karte-pro-Genre-Bibliothek kann nicht „vollständig“ sein. Jede Genre-Referenz ist eine kuratierte Teilmenge und sollte sagen, wovon sie eine Teilmenge ist. Das spricht für Familien + Auswahlregeln, nicht für das Jagen jedes Mikrogenres oder für ein separates Enzyklopädie-Projekt.

### 3.2 Was Suno-Nutzer:innen tatsächlich prompten (Katalog-Snapshot)

Datensatz: `wren11ws/suno_trends` auf Hugging Face, Snapshot `lastModified` 2026-09-17, Datei `catalog.json` (derselbe Datensatz, den `references/sources.md` bereits mit 21.087 Songs zitiert; die Metadaten-Extraktionsmethode ist undokumentiert, und das ist ein Pre-v6-Snapshot: Die Modellversionen in den Datensätzen sind überwiegend v5.5 (5.830), v5 (3.016), v4.5-all (1.978), v4 (1.542), v3.5 (972), v4.5+ (971), v4.5 (766); nur 180 Datensätze nennen v6 und 4.091 haben leere/unbekannte Version). **Berichtet, niedrig-mittel:** Engagement-Metadaten, keine Qualitätsstudie, keine Nachfrage-Umfrage; die Tags wurden vom Datensatz-Autor aus dem Prompt-Text abgeleitet.

Häufigste exakte normalisierte Tags über 18.634 Songs mit Tags (Fakt aus unserem Skript; die relative Reihenfolge ist nützlich, exakte Zahlen sind keine kontrollierte Messung):

| Tag | Songs | Tag | Songs |
|---|---:|---|---:|
| rap | 1.597 | rock | 299 |
| emotional | 670 | r&b | 297 |
| pop | 543 | electronic | 267 |
| cinematic | 513 | hip hop | 256 |
| female vocals | 479 | lo-fi | 241 |
| melodic | 441 | ambient | 238 |
| dark | 421 | soul | 186 |
| piano | 380 | house | 185 |
| edm | 371 | synthwave | 179 |
| tape saturation | 354 | jazz | 175 |
| catchy | 347 | indie pop | 173 |
| trap | 339 | techno | 172 |
| male vocals | 330 | alternative rock | 162 |
| raw | 304 | funk | 157 |
| | | j-pop | 153 |
| | | folk | 149 |
| | | country | 144 |
| | | dream pop | 135 |
| | | emo | 131 |
| | | k-pop | 130 |
| | | phonk | 129 |
| | | punk | 126 |
| | | industrial | 125 |
| | | ballad | 123 |
| | | hip-hop | 123 |
| | | metal | 121 |
| | | dubstep | 119 |

Zusätzliche Token-Zählungen in `style_of_music` + Tags (ungefähr: kleingeschriebene Term-Grenzen-Regex über den kombinierten Text; „berichtet, niedrig-mittel“): pop 3.519; ambient 1.484; metal 1.198; r&b 853; jazz 704; soul 691; funk 575; alternative rock 419; country 390; dubstep 369; trance 332; phonk 326; j-pop 304; k-pop 258; disco 264; classical 245; hard rock 221; dance pop 71; indie pop 316; dream pop 214; electropop 168; dark pop 207; drill 143; cloud rap 94; melodic rap 151; grunge 168; metalcore 164; death metal 55; black metal 39; power metal 130; symphonic metal 139; gothic metal 111; shoegaze 166; math rock 150; indie rock 146; pop rock 220; techno 668; deep house 169; tech house 106; gospel 279; chiptune 189; vaporwave 73; hyperpop 119; breakcore 56; reggaeton 124; bachata 202; salsa 71; latin pop 82; bossa nova 75; flamenco 105; afrobeats 59; city pop 91.

Deutsch-spezifische Nennungen im globalen Katalog sind spärlich (Fakt aus unserem Skript): 183 Songs nennen „german“, 20 „deutschrap“, 14 „schlager“, und die exakten deutschsprachigen Kartennamen (Deutschpop, Deutschrock, NDW, Karneval / Kölsche, Hamburger Schule) erscheinen in höchstens einer Handvoll Style-/Tag-Strings. Das spiegelt eher die globale/englischlastige Stichprobe des Datensatzes wider als deutsche Nachfrage; nutze diesen Katalog nicht, um Deutsch-first-Prioritäten in die eine oder andere Richtung zu rechtfertigen. Deutsche Marktdaten stehen in §3.3.

**Illustrative Lücken gegenüber den 36 Karten (Einschätzung, anhand der Zahlen oben):**

- **Pop als breite Familie:** Keine allgemeine Modern-Pop-/Dance-Pop-/Indie-Pop-/Dream-Pop-/Electropop-Karte. Deutschpop ist deutschsprachig; Synth-pop / new wave und Lo-fi / bedroom pop sind enger. „pop“ ist das #2 exakte Tag (543) und das Top-Repertoire-Segment im deutschen Streaming (§3.3). Das ist die klarste Abdeckungslücke für Mainstream-Nutzer:innen.
- **R&B / Soul / Funk / Disco:** Keine eigenen Karten (Soul 186, House etc. separat; Blues/Swing ist Jump Blues). „r&b“ 297, „funk“ 157, „soul“ 186.
- **Rock-Nachbarschaft:** Arena rock, Post-rock und Industrial existieren, aber keine allgemeine Alternative-Rock-/Indie-Rock-/Pop-Rock-/Shoegaze-/Grunge-/Hard-Rock-Karte; der Katalog hat Alternative Rock 162, Indie Pop 173, Dream Pop 135, Pop Rock 220.
- **Metal-Breite:** Nur Thrash/Speed, Nu-Metal und Doom; Metalcore (164 Token-Zählung), Heavy Metal (128), Power Metal (130), Symphonic Metal (139), Gothic Metal (111), Death/Black Metal fehlen. Rock/Metal hat in Deutschland zudem ein Publikum für physische Formate (§3.3), obwohl der Streaming-Anteil klein ist (Skoove) und die berichtete Suno-Reliability umstritten ist (§3.4).
- **Rap-Subgenres um den Lead-Wedge:** Drill, Cloud Rap, Melodic Rap, Phonk sind keine Karten (manche erscheinen in `rap.md`-Prosa / Subgenre-Notizen); der Katalog hat Drill 143, Phonk 326, Cloud Rap 94, Melodic Rap 151. Den Deutschrap-Wedge zu vertiefen ist eine andere Wette als in andere Sprachen zu erweitern.
- **Jazz-/Blues-/Roots-Breite:** Blues / swing, Outlaw country und Folk existieren; Jazz (175 exaktes Tag; 704 Token-Zählung), Bluegrass, Americana, Soul/Gospel fehlen als Karten.
- **Elektronik-Breite:** House / techno ist als Deep-House-Rezept geschrieben (124 BPM); Techno 172 exaktes Tag, Trance 332 Token, Dubstep 369 Token; eine Ambient-Karte fehlt (obwohl R4s Custom-Ambient-Style auf v6.1 getestet wurde und mit 0/10 clean stackte – das ist eine Modellverhaltens-Notiz, kein Grund für oder gegen eine Karte). Eurodance, Gabber/hardstyle, Synthwave, DnB existieren.
- **Klassik / Cinematic / Musical:** Cinematic / orchestral existiert; Classical (245 Token), Musical/Theater, Gospel/Worship sind keine Karten.
- **Global Pop / Latin / African / K-Pop / J-Pop:** K-Pop 258 Token, J-Pop 304, Bachata 202, Reggaeton 124, Afrobeats 59 in einem globalen Katalog, plus starke Marktnachfrage – aber Taktwerk ist nur Deutsch/Englisch und hat keine Muttersprachler-Tester:innen für diese Sprachen; eine K-Pop-Karte mit deutschen Lyrics wäre ein Pastiche, keine Genre-Kompetenz. Zurückstellen, solange sich der Sprachumfang nicht mit Muttersprachler-Tester:innen ändert (aktuelle harte Regel).

### 3.3 Deutsche Marktnachfrage (Sekundär-/Branchendaten)

- **Fakt (primär, BVMI „Musikindustrie in Zahlen 2025“, <https://www.musikindustrie.de/wie-musik-zur-karriere-werden-kann/markt-bestseller/musikindustrie-in-zahlen-2025>, geprüft 2026-12-19):** Auf deutschen Audio-Streaming-Plattformen 2025 war Pop das Top-Repertoire-Segment mit **26 %** des Audio-Streaming-Umsatzes (+2 Punkte gegenüber 2020), Hip-Hop/Rap Zweiter mit **21 %** (runter von 25 % in 2020); insgesamt waren die beiden Top-Segmente Pop und Hip-Hop/Rap. Rock/Hardrock/Heavy Metal hält **31 %** des physischen (CD/Vinyl-)Umsatzes gegenüber 23 % für Pop und hat über zehn Jahre 5 Punkte Audio-Streaming-Anteil verloren (2015: 19 %). Deutschpop hielt **4,4 %** des Umsatzes; Schlager fiel auf **2,2 %** (von 6,5 % in 2014); sekundäre BVMI-Zitate nennen Jazz 1,6 %, Klassik 1,4 %, Volksmusik 0,2 % (berichtet über radioszene/UpcomingSounds; nicht alles hier direkt aus der BVMI-Tabelle gelesen).
- **Fakt (Sekundäranalyse, Skoove / DataPulse Research, Spotify Top 200 Weekly Charts in 73 Ländern, 23. Mai 2024–10. Juli 2025, veröffentlicht 2025-08-30/aktualisiert 2025-11-23, geprüft 2026-12-19):** Deutsche Acts halten 48 % der Chartpositionen in Deutschland; vom lokalen Streaming-Erfolg gehen 73 % an Hip-Hop/Deutschrap, 21 % an Pop, 12 % an Electronic/Techno, weniger als 3 % an Rock/Metal, 0,3 % an Schlager (Kategorien überschneiden sich; Anteil am lokalen Chart-Erfolg, nicht Umsatz). Quelle: <https://www.skoove.com/blog/spotify-local-vs-global-music-germany> ; Zusammenfassung auch auf upcomingsounds.com.
- **Einschätzung:** Das Nachfragesignal stützt den bestehenden Deutschrap-Lead-Wedge und sagt, dass die größten sinnvollen Breiten-Ergänzungen für deutsche Nutzer:innen allgemeiner Pop / Dance-Pop und angrenzende R&B-/Soul-/Rap-Subgenres sind, nicht weitere Nischen-Anglo-Rock-/Metal-Subgenres oder Schlager-Substyles. Rock/Metal hat weiterhin ein Publikum (physische Formate und vermutlich Nutzer:innen, die danach fragen), es geht also um Priorisierung, nicht um Löschen. Das sind Markt-/Umsatzanteile, kein Maß dafür, wie viele Menschen einen AI-Songwriting-Skill nach einem bestimmten Genre fragen.

### 3.4 Suno-Genre-Reliability und Sprachgrenzen

- **Fakt (Repo, `references/sources.md`):** Die eigene Genre-Reliability-Reihenfolge des Repos (Pop/Rock/Hip-Hop am stärksten; Avantgarde und Nicht-Westliches am schwächsten) ist „Synthesis of community reports; no controlled test | Low; a starting expectation“. Dieses Label behalten; Community-Testergebnisse nicht zu Fakten hochstufen.
- **Berichtet (Praktiker/kommerziell, niedrig-mittel):** Community-Tests widersprechen sich selbst. HookGenius beansprucht 333 Style-Tags über 50+ Genres, sagt, Genre + Subgenre treibe etwa 60–70 % des Output-Charakters, empfiehlt 5–8 Tags und nennt die eigene Arbeit ausdrücklich „practitioner research“, kein labor-kontrolliertes Experiment (<https://hookgenius.app/learn/suno-style-tag-research>, geprüft 2026-12-19). Andere Tester:innen-Berichte nennen v6 am schwächsten bei Rock/Metal/Grunge/Blues-Rock/Alt-Country und am stärksten bei Pop/DnB/UK Garage, während andere Metal und DnB als schwach nennen und Nischen-Styles wie Hypnotic Techno/Rominimal als schwierig; geprüfte Quellen am 2026-12-19 waren u. a. <https://undetectr.com/blog/suno-v6-reactions>, <https://www.piclumen.com/blog/suno-v6-review> und die Community-Notizen in <https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/reference/suno/best-practices.md>. Die Widersprüche sind der Befund: Genre-Reliability-Aussagen sind verrauscht, take-abhängig und modellversionsabhängig. Jede Karte oder jeder Guide, der „dieses Genre funktioniert“ verspricht, braucht eigene Render-/Muttersprachler-Evidenz, keine geliehene Tier-Liste.
- **Fakt (akademisch):** „Music for All: Representational Bias and Cross-Cultural Adaptability of Music Generation Models“ (ACL Findings NAACL 2025; arXiv:2502.07328) dokumentiert die Unterrepräsentation nicht-westlicher Musik in Musikgenerierungs-Datensätzen/-Modellen und zeigt, dass die Anpassung unterrepräsentierter Genres Modell-Fine-Tuning erfordern kann (und nicht jedes Modell passt sich gleich an). Nicht Suno-spezifisch, die Übertragung ist also Einschätzung, aber es stützt die vorsichtige Haltung gegenüber dem Versprechen nicht-westlicher Genre-Kompetenz ohne Muttersprachler-Tests.
- **Einschätzung:** Suno-Reliability ist ein Modell-/Prompt-Problem, nichts, das eine größere Markdown-Bibliothek behebt. Taktwerks eigene Dry-First-/Clean-Lead-Befunde zeigen bereits, dass eine Prompt-Regel mit dem Genre interagieren kann (Stack-Wörter, anthemic/cinematic-Sprache, wide/hall-Reverb); mehr Karten multiplizieren also die Fläche, die bei jeder Suno-Änderung neu geprüft werden muss.

### 3.5 Vergleichbare Skills und kommerzielle Prompt-Packs (nur Landschaftsbild)

Geprüfte GitHub-Trees/READMEs am 2026-12-19; keine Qualitätsempfehlung:

- `regiellis/suno-songwriter-agent-skill`: ein Skill mit 15-KB-`SKILL.md` und einem 35-Dateien-`references/`-Baum inklusive **fünf Genre-Writing-Familien** in Dateien (`genre-pop-and-roots.md`, `genre-rap-rock-and-heavy.md`, `genre-electronic-and-experimental.md`, `genre-regional-and-diasporic.md`, `genre-jazz-stage-and-screen.md`), plus `genre-palettes.md` (32,9 KB), `genre-fusion.md` und `style-selection.md`. Genre-Breite lebt im selben Skill wie das Craft, nach Familien aufgeteilt.
- `NuNaught/suno-songwriting-skill`: ein Skill mit neun `genres-*.md`-Familiendateien (Pop/Rock, Hip-Hop, Electronic/Club, Jazz/Blues/Roots, Latin/Caribbean, African/Diasporic, Global/Folk/Devotional, Classical/Liturgical) plus `genre-knowledge.md`, `extended-genre-diversity-matrix.md`, `tag-superlist.md` und vielen Vocal-Dateien; verschachtelt unter `suno-songwriting/SKILL.md`.
- `jayweiler/suno-song-creator`: ein Skill; Referenzen sind Modell-Guides (`models/v4-5.md`, `v5.md`, `v5-5.md`), ein Prompting-Guide und Templates – eine Erinnerung, dass zeitveränderliche Dimensionen (Modelle) eigene Referenzen bekommen.
- Andere öffentliche Songwriting-Skills (z. B. Hermes Agents eingebauter `songwriting-and-ai-music`, `bitwize-music-studio/claude-ai-music-skills`, `coinluu/chinese-songwriter-skill`) halten Genre-/Style-Guidance im Songwriting-Skill; ein chinesischsprachiger Skill ist das nächste Beispiel für ein Language-first-Geschwisterprodukt, kein Genre-Spin-out.
- **Kommerzielle Prompt-Packs** verkaufen Genre-Volumen direkt: z. B. ein „10.000 Suno prompts, 200 genres, 50 prompts per genre“-Bundle für rund 29,99 $ (Aktionspreis), ein Bundle mit 197 $ Listenpreis / 27 $ Sale auf einer Store-Seite, ein „10.000 prompts / 200+ genres“-GitHub-Promo-Repo und YouTube-Demos mit 200 Genres × 50 Prompts („GMIV“-Formel: Genre, Mood, Instruments, Vocal). Berichtete Marketing-Claims, nicht getestet. **Einschätzung:** Ein eigenständiges „Genre-Projekt“ konkurriert in einem überfüllten Volumenmarkt mit niedriger Moat, in dem 200 Genres bereits Taschengeld kosten. Taktwerks Differenzierung sind German-first Craft, Evidenzdisziplin, Checker und v6.1-spezifischer Prompt-Guard – nicht die Anzahl der Genre-Karten. Ein Genre-first-Projekt müsste Kuratierung/Qualität/Evidenz für eine eigene Zielgruppe verkaufen, um nicht noch ein Prompt-Pack zu sein.

## 4. Architektur: ein Skill, aufgeteilte Referenzen oder ein separates Genre-Projekt?

### 4.1 Was die Agent-Skills- und Host-Regeln sagen

Offizielle Docs am 2026-12-19 geprüft (Fakten):

- **Spezifikation** (<https://agentskills.io/specification>): Frontmatter-Felder sind `name`, `description`, optional `license`, `compatibility`, `metadata`, `allowed-tools`; es gibt **kein Abhängigkeits- oder Cross-Skill-Referenzfeld**. Progressive Disclosure: Metadaten (~100 Tokens) werden beim Start geladen, Instruktionen (<5.000 Tokens empfohlen) beim Aktivieren, Ressourcen (`references/`, `scripts/`, `assets/`) nur bei Bedarf. `SKILL.md` unter 500 Zeilen halten; Dateireferenzen eine Ebene tief; einzelne Referenzdateien fokussiert halten, denn Agents laden sie bei Bedarf und „smaller files mean less use of context“.
- **Best Practices** (<https://agentskills.io/skill-creation/best-practices>): „Design coherent units... Skills scoped too narrowly force multiple skills to load for a single task, risking overhead and conflicting instructions. Skills scoped too broadly become hard to activate precisely. A skill for querying a database and formatting the results may be one coherent unit, while a skill that also covers database administration is probably trying to do too much.“ „When a skill legitimately needs more content, move detailed reference material to separate files in `references/`... The key is telling the agent *when* to load each file.“ „Overly comprehensive skills can hurt more than they help — the agent struggles to extract what's relevant and may pursue unproductive paths triggered by instructions that don't apply.“
- **Anthropic Skill-Authoring-Best-Practices** (<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>): `SKILL.md`-Body unter 500 Zeilen halten, Inhalt bei Annäherung an das Limit aufteilen; Referenzen eine Ebene tief halten; Inhaltsverzeichnis für Referenzdateien über 100 Zeilen; die Description muss sagen, was der Skill tut und wann er zu nutzen ist; die Description ist, wie Claude unter 100+ Skills auswählt.
- **Descriptions optimieren** (<https://agentskills.io/skill-creation/optimizing-descriptions>): Die Description trägt die Trigger-Last; Near-Miss-Negativtestfälle sind die wertvollsten Negative; mehrere Runs / Trigger-Raten testen. Wenn sich zwei Skills überschneiden, müssen ihre Descriptions eine klare Grenze ziehen, oder Trigger-Tests decken die Kollision auf.
- **Anthropic Engineering — equipping agents with Agent Skills** (<https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>): Progressive Disclosure ist das Kern-Designprinzip; Metadaten sagen dem Modell, wann es welchen Skill nutzt, Body ist Ebene zwei, Dateien sind Ebene drei; die Menge an Kontext, die ein Skill über Dateien bündeln kann, ist auf Verzeichnisebene effektiv unbegrenzt.
- **OpenCode-Skills-Docs** (<https://opencode.ai/docs/skills>): Bei jedem Modellschritt listet OpenCode erlaubte Skills nur mit ID, Name und Description; das Modell lädt einen Skill durch Aufruf des `skill`-Tools mit seiner exakten ID; OpenCode fügt dann den Markdown-Body (ohne Frontmatter) hinzu und gibt das Basisverzeichnis des Skills plus eine Stichprobe von bis zu zehn unterstützenden Dateipfaden; Inhalte unterstützender Dateien werden nicht automatisch geladen – der Agent liest sie, wenn er dazu angewiesen wird.
- **Claude-Code-Skills-Docs** (<https://code.claude.com/docs/en/skills> und Settings-Referenz): Skill-Namen und -Descriptions werden im Kontext gelistet; das Listing-Budget beträgt standardmäßig 1 % des Modell-Kontextfensters (einstellbar über `skillListingBudgetFraction`); bei Überlauf werden Descriptions beginnend mit den am seltensten genutzten Skills entfernt, was die Keywords zum Matchen einer Anfrage entfernt. Die Listing-Kosten fallen pro Skill an, nicht pro Referenzdatei.
- **Vercel Skills CLI** (<https://github.com/vercel-labs/skills>, README, `docs/creating-skills.md`, `docs/commands.md`): `npx skills add owner/repo` entdeckt Skills; das Root-Verzeichnis zählt als Skill, wenn es `SKILL.md` enthält; eine flachere `SKILL.md` überschattet verschachtelte; `--skill <name>` wählt unter mehreren Skills aus. Heute hat Taktwerk eine `SKILL.md` im Repo-Root, also installiert der dokumentierte Einzeiler einen Skill.

### 4.2 Taktwerk-spezifische Mechaniken, die die Wahl einschränken

- **Fakt:** `references/genres.md` wird komplett geladen, wann immer der Skill entscheidet, dass er einen Sound, ein Tempo oder einen Style-Prompt braucht. Es gibt heute kein Routing pro Familie; die Einleitung der Datei sagt „Load this when you need a sound, a tempo, or a style prompt.“ Bei 36 Karten sind das ~6,4k Tokens. Eine Verdopplung auf 72 Karten verdoppelt das ungefähr auf ~12–13k Tokens, die für jede Genre-Anfrage geladen werden, auch für einfache.
- **Fakt:** `SKILL.md` hat 430 Zeilen, ~6.193 Tokens geschätzt (Repo-Validator; Warnung über ~5.000 bewusst akzeptiert); sein Referenzindex listet 12 Referenzen. Familien-Pointer dort kosten ein paar Zeilen, weiterhin unter 500; oder `genres.md` kann zu Familiendateien routen, obwohl offizielle Guidance Referenzen bevorzugt, die direkt von `SKILL.md` verlinkt sind / eine Ebene tief liegen, um vollständige Reads sicherzustellen. Der bestehende Skill zeigt bereits von `SKILL.md` auf `references/genres.md` und hat Referenzen, die auf andere Referenzen verweisen (z. B. `genres.md` ↔ `suno.md`), die praktische Regel ist also: Jede neue Referenzdatei flach in `references/` halten und die Wann-zu-lesen-Anweisung explizit machen.
- **Fakt:** `scripts/package_beta.py` packt nur `references/*.md` auf oberster Ebene ein; flache Familiendateien werden ausgeliefert; `references/genres/*.md`-Unterordner stillschweigend nicht. Außerdem prüft sein Self-Test eine feste Dateimenge; neue Familiendateien werden über den Glob ausgeliefert, aber der Clean-Install-/Package-Test sollte erneut laufen und optional erweitert werden.
- **Fakt:** `validate_skill.py --project` zählt Karten nur durch Lesen von `genres.md`; ein Split erfordert das Aktualisieren dieser Funktion und ihres Self-Tests (und der `COUNT_RE`-Docs-Prüfungen, falls sich der Wortlaut verschiebt), sonst schlägt CI fehl bzw. hört auf zu prüfen. Es ist einfach zu aktualisieren, aber es ist echte Arbeit und eine Drift-Quelle, wenn man es vergisst.
- **Fakt:** `AGENTS.md`, `HANDOVER.md`, `RESEARCH-TODO.md`, `README.md`, `BETA-README.md`, `RELEASE.md` beschreiben an Stellen die aktuelle Single-File-/Single-Skill-Form. Eine Strukturänderung braucht einen Grep-and-Update-Durchgang (das Repo hat bereits Doc-Support-Drift behoben; siehe `RESEARCH-TODO.md` Phase 7–8).
- **Fakt:** Taktwerk hat bereits das Problem „eine Regel, zwei Zuhause“ bekämpft. Phase 8 in `RESEARCH-TODO.md` verzeichnet das Deduplizieren ausgelieferter Referenzen („One home per rule, pointers elsewhere“; die v6.1-Stacking-Regeln wurden zwischen `genres.md`/`suno.md`/`check_song.py` single-sourced). Ein separater Genre-Skill würde diesen Druck über Repositories hinweg neu erzeugen, ohne automatische Cross-Repo-Prüfung.
- **Fakt:** Das Install-Versprechen des Repos ist ein Befehl (`npx skills add mettbrot0815/taktwerk --agent opencode --global`) und das Beta-Package ist ein Zip mit einem `taktwerk/`-Ordner. Ein zweiter Skill im selben Repo würde eine Umstrukturierung auf ein `skills/`-Layout oder geänderte Install-Befehle/-Flags und das Umschreiben von `README.md`/`BETA.md`/`INSTALL.txt` erfordern; ein zweites Repo fügt einen zweiten Install-/Update-Schritt für Tester:innen hinzu (und die Freund-Loop aktualisiert derzeit einen Clone).

### 4.3 Optionen im Vergleich

| Option | Was es ist | Stärken | Kosten / Risiken | Passung |
|---|---|---|---|---|
| **A. Flache Erweiterung** | Weiter Karten in `references/genres.md` als eine Datei ergänzen; Counts/Docs aktualisieren. | Am einfachsten; bestehender Workflow; Validator-Count funktioniert; kein struktureller Diff. | Datei bereits 445 Zeilen / ~6,4k Tokens; jede Genre-Anfrage zahlt für alle Karten; Agent scannt mehr irrelevante Rezepte; Wartungs-Liability wächst; keine Familienstruktur; einzelne flache Liste schwerer zu navigieren; keine Evidenz-Labels. | Für ein paar Karten jetzt akzeptabel (Einschätzung: ≤3–5); nicht für eine echte Bibliothekserweiterung. |
| **B. Referenzen innerhalb Taktwerks nach Familie aufteilen** | Einen Skill behalten; `genres.md` wird Router/Formel/Vokabular/BPM/Exclude/Adaption + Familienkarte; Karten wandern in flache `references/genres-<familie>.md`-Dateien (eine Ebene, in `SKILL.md` gelistet oder mit expliziten Triggern geroutet). Validator, Packaging-Test, Docs, Familienüberschriften aktualisieren. | Progressive Disclosure auf Dateiebene: Formel + nur relevante Familie lädt; bleibt ein kohärenter Songwriting-Skill; eine Installation, ein CLI-Listing-Eintrag, ein Release; parallel zur veröffentlichten Skill-Praxis (regiellis/NuNaught); skaliert auf 60–100 Karten; optionale Evidenz-Tabelle/Contribution-Verantwortung pro Familie; behält die German-first-Methode als Kern. | Struktureller PR (Karten verschieben, Validator + Self-Tests, Docs, SKILL-Index, Package-Test aktualisieren); Disziplin nötig, um geteilte Regeln an einem Ort zu halten; neue Datei-Pointer müssen explizit sein (wann welche Familie lesen); Karten brauchen weiter Evidenz-Labels, sonst bleiben die meisten experimentell; ein zusätzlicher Dateipfad, den Agents entdecken müssen (OpenCode gibt Basisverzeichnis + Pfadstichprobe; der `SKILL.md`-Index ist die verlässliche Karte). | **Empfohlener Weg, wenn mehr als eine kleine Handvoll ergänzt wird.** |
| **C. Separates Genre-Projekt / separater Skill** | Neues Repo (oder umstrukturiertes Multi-Skill-Repo) mit eigener `SKILL.md`, Description, Triggern, Release; Nutzer:innen installieren Taktwerk + Genre-Skill. Taktwerk verlinkt optional, behält eine Minimalmenge oder entfernt Genres. | Unabhängiger Rhythmus/Marke/Zielgruppe; kann Producer-/Instrumental-/Mehrsprachig-/Nicht-Lyric-Workflows und eine große Bibliothek abdecken; hält Taktwerk schlank; Community-Beiträge; separates kommerzielles Produkt wenn gewünscht. | Trigger-Überlappung/-Konkurrenz mit Taktwerk (beide beanspruchen „Suno style prompt“ / „song genre“); zwei Skills oft für eine Aufgabe nötig → Overhead/widersprüchliche Guidance laut offizieller Scope-Guidance; Nutzer:innen müssen zwei Dinge installieren/aktualisieren; kein Dependency-Feld und keine verlässliche Cross-Skill-Invokation in der Spec; geteilte Style-Formel-/Exclude-/Clean-Lead-Regeln brauchen ein zweites Zuhause oder driften; separates CI/Trigger-Eval/Marken-/Namens-/Domain-Entscheidung; Owner-Zeit konkurriert mit offenen Evidenz-Gates und dem Track-C-Namensproblem; der Commodity-Genre-Prompt-Markt ist überfüllt; bestehende Install-/Package-/Beta-Versprechen sind Single-Skill. | Nicht besser für „mehr Genres in Taktwerk“. Nur vernünftig als bewusstes separates Produkt mit eigener Zielgruppe und Owner-Plan. |
| **D. Daten-/Generator-Pipeline** | Karten als strukturierte Daten (JSON/YAML) gespeichert und in Markdown-Referenzen generiert, mit Validatoren. | Schema-Validierung, Auto-Counts, konsistente Felder, Query-/Coverage-Reports. | Fügt Build-Tooling/Komplexität zu einem Stdlib-Prosa-Skill hinzu; Kartenprosa („one do/don't“, Opt-in-Stack-Nuance, Beispiele) widersetzt sich starren Schemas; Contributors editieren heute Markdown; Generator-Output-Diffs/Rauschen; Over-Engineering für 36–80 Karten. | Jetzt nicht empfohlen; erst wieder ansehen, wenn die Bibliothek ein gepflegtes Datenprodukt wird oder Beiträge über menschliches Review hinaus skalieren. |

### 4.4 Empfehlung und Bedingungen

**Einschätzung, mit den obigen Begründungen:**

1. **Genre-Wissen in Taktwerk behalten** als kuratierte Referenzbreite. Die Genre-Wahl ist Teil einer kohärenten Aufgabe (den Song und seinen Style-Prompt schreiben/adaptieren); ein separater Skill wäre engerer Scope, der zwei Skills für eine Aufgabe laden zwingt, mit überlappenden Triggern und geteilten Regeln, die synchron bleiben müssen. Die offizielle Coherent-Scope-Guidance, die CLI-/Package-/Single-Install-Realität und die eigene Rule-Single-Sourcing-Historie des Repos zeigen alle in dieselbe Richtung.
2. **Für eine kleine Ergänzung (1–5 Karten)** reicht Option A: die Karte(n) mit den bereits dokumentierten Regeln in die bestehende flache Datei aufnehmen. Baue keine Pipeline für fünf Karten.
3. **Für eine echte Erweiterung (mehr als eine Handvoll / neue Familien)** zuerst Option B: Familien-Taxonomie + flache Familien-Referenzdateien + Router, Validator- und Packaging-Updates, Evidenzstatus-Labels. Das ist der beste Weg, mehr Genres aufzunehmen, ohne jede Anfrage in einen 13k-Token-Scan zu verwandeln oder den Skill schwerer präzise triggerbar zu machen.
4. **Starte für dieses Ziel kein separates Genre-Projekt.** Erst wieder aufgreifen, wenn der Owner bewusst ein Genre-first-Produkt für eine andere Zielgruppe oder ein anderes Geschäft will; dann bekommt es ein eigenes Repo, eine eigene Description, Trigger-Suite, ein einziges Zuhause für geteilte Regeln, eine Markenentscheidung und einen genannten Marktgrund – und nicht an den Taktwerk-Repo-Root schrauben oder Taktwerk stillschweigend davon abhängig machen.
5. **Das Beta-Versprechen ehrlich halten:** Genre-Karten sind Referenzrezepte, keine zertifizierten Genre-Kompetenzen; die Existenz einer Karte darf keine Render- oder Muttersprachler-Validierung implizieren. Wenn der Deutschrap-Lead-Wedge das Versprechen bleibt, sollte die Erweiterung als „hilft, wenn du ein anderes Genre nennst“ gerahmt werden, nicht als neue Produktpositionierung.

## 5. Ein praktischer Weg, Genres in Taktwerk hinzuzufügen

### 5.1 Auswahl-Gate für neue Karten (vorgeschlagen)

Der Reihe nach anwenden; bei einem Fail stoppen (Einschätzung / Synthese aus Repo-Regeln):

1. **Job to be done.** Fragt ein:e Nutzer:in tatsächlich danach, oder ist es ein Lieblingsgenre/eine Vollständigkeitsliste? Inputs: Issues, Tester:innenberichte, Eval-Fehler, unsere eigenen Katalog-/deutschen Marktdaten (§3.2–3.3), bestehende Kartennutzung. Nutze keine einzelne indirekte Katalogzahl als Nachfragebeweis.
2. **Passung.** Deutsche oder englische Lyrics; Ziel Suno-v6-Familie; kompatibel mit unseren Prosodie-/Aussprache-Referenzen (kein Muttersprachlichkeits-Claim). Bei einer nicht-deutschen/englischen Tradition fragen, ob es ein Style-Pastiche mit englischem/deutschem Text ist (nur mit ausdrücklichem Caveat erlaubt) oder ein Sprachprojekt (braucht Muttersprachler-Tester:in; aktuell außerhalb des Umfangs).
3. **Eigenständigkeit.** Braucht es ein eigenes Rezept, oder ist es eine Variante einer bestehenden Familienkarte (wie die Dark-Deutschrap-Variante)? Wenn sich zwei Karten einen Proof-String teilen und nur das Label tauschen, mache daraus ein Varianten-Bullet, keine neue `###`-Karte. Familien-/Dach-Karten mit Varianten bevorzugen statt Mikrogenre-Proliferation.
4. **Sechs konkrete Produktionsbegriffe + Karten-Schema.** Kannst du einen Proof-String schreiben mit Sprache/Stimme, Genre + BPM, Lead-Instrument + Drums, Vocal-Delivery, Produktion/Mix, Mood (plus ein Do/Don't und Exclude)? Wenn du es nicht in konkreten Produktionsbegriffen sagen kannst, nicht ergänzen (`AGENTS.md`). Den Dry-First-Solo-Default und die Opt-in-Stack-Zeile behalten, wenn die Wand des Genres der Punkt ist.
5. **Evidenzstatus.** Bei Erstellung festhalten: `recipe` (kein Render) oder `render-tested (Datum, Modell, Takes, wer zugehört hat)` oder `native-checked (benannter Reviewer, Datum, was geprüft wurde)`. Jede Aussage in der Karte über das Produktionsrezept hinaus (z. B. „Suno ist stark bei X“) braucht eine `sources.md`-Zeile mit Confidence und Datum. Wenn eine neue Karte nur ein Rezept ist, so labeln; keine Genre-Kompetenz behaupten.
6. **Passung zum Kontextbudget.** Wenn möglich zu einer bereits existierenden Familie hinzufügen; wenn eine neue Familie nötig ist, Gesamtdateigröße prüfen und Routing im Index ergänzen.

### 5.2 Vorgeschlagene Familien-Taxonomie (für den Split; Einschätzung)

Das gruppiert die bestehenden 36, ohne sie jetzt zu ändern; die genauen Dateinamen dürfen kürzer sein. Familienüberschriften in der Contents-Liste würden auch den Wortlaut „under the right family“ in `AGENTS.md` reparieren.

| Vorgeschlagene Familiendatei | Bestehende Karten (Anzahl) | Hinweise |
|---|---|---|
| `references/genres-punk-metal.md` | Oi! / street punk; Hardcore punk / D-beat; Pop-punk / emo; Arena rock / stadium anthem; Thrash / speed metal; Nu-metal; Doom / funeral doom; Post-rock; Industrial / NDH (9) | Punk/Hard Rock/Metal; Post-rock könnte stattdessen in einer Cinematic-/Indie-Familie sitzen, aber sein Gitarren-Climax-Rezept passt hier; Arena rock ist Rock/Anthem. |
| `references/genres-german.md` | Deutschpop; Deutschrock; Hamburger Schule; Neue Deutsche Welle; Schlager; Partyschlager / Ballermann; Karneval / Kölsche Musik; Deutschrap (+ Dark-Variante); Mittelalter-Rock; evtl. Neue Deutsche Härte liegt in Industrial/NDH (9 Karten, NDH in der Punk/Metal-Datei gelistet) | Deutschsprachige Identitäts-/Kultur-Karten; alphabetisch halten oder mit kurzen „when to use“-Labels gruppieren. Schlager/Cabaret später aufteilen, wenn es wächst. |
| `references/genres-pop-dance-electronic.md` | Synth-pop / new wave; Eurodance / rave; Synthwave; Lo-fi / bedroom pop; Drum'n'bass; House / techno; Gabber / hardstyle; Piano ballad (8) | Breiter Pop/Elektronik; Piano ballad könnte in einer Songwriting-Roots-Familie leben; neue Pop-/R&B-/Ambient-Karten würden hier dazukommen (oder Pop vs. Dance/Elektronik aufteilen, wenn die Datei wächst). |
| `references/genres-hiphop.md` | Boom-bap; Trap; G-funk; Horrorcore (4) + Deutschrap-Querverweis | Heute klein; für Rap-Subgenre-Tiefe (Drill, Cloud Rap, Melodic Rap) behalten, falls der Lead-Wedge wächst. |
| `references/genres-roots-americana.md` | Outlaw country; Folk / singer-songwriter; Blues / swing; Ska / reggae (4) | Roots/Americana/Folk-Blues-Ska-Reggae; eine neue R&B-/Soul-Karte könnte hier oder in Pop/Dance sitzen; beim Hinzufügen entscheiden. |
| `references/genres-screen-cabaret.md` | Dark cabaret / waltz; Cinematic / orchestral (2) | Bühne/Screen/Cabaret; Musical/Theater/Chanson hier ergänzen, falls überhaupt. |

Dazu bleibt `references/genres.md` der geteilte **Router und die Methode**: Contents mit Familien-Pointern, §1 Style-Formel, §2 Deskriptor-Vokabular, §4 BPM-Karte, §5 Exclude-Feld, §6 Adaption eines bestehenden Songs und eine kurze Tabelle „welche Familiendatei für welche Anfrage lesen“. Geteilte Regeln dort genau einmal halten (für v6.1 Clean-Lead auf `suno.md` zeigen, nie duplizieren). Der `SKILL.md`-Referenzindex listet die Familiendateien oder zeigt mit When-to-load-Wortlaut auf den Router; da OpenCode eine Stichprobe unterstützender Pfade gibt und andere Hosts Dateien vorab anzeigen können, sind explizite Pointer besser, als anzunehmen, der Agent liste das Verzeichnis.

### 5.3 Evidenz-Labels und Karten-Lebenszyklus (vorgeschlagen)

- Eine einzeilige Statusangabe pro Karte ergänzen (oder eine kompakte Tabelle oben in jeder Familiendatei) mit den Evidenzklassen des Repos: `recipe` (Default; kein Render), `render-tested (Datum, Modell, Takes, Hörer:in)`, `native-checked (benannter Reviewer, Datum, Scope)`. Das macht aus „36 Karten wirken gleich“ sichtbare Wahrheit: wahrscheinlich starten 30+ als `recipe`.
- Den Intro-Disclaimer von `genres.md` behalten, aber den Kartenstatus zur ersten Zeile nach dem Proof-String oder zu einer Tabellenzeile machen, damit Leser:innen ihn nicht übersehen können.
- Wenn eine Karte Render-Evidenz bekommt, in den Eval-/Results-Docs genauso aufzeichnen, wie das Repo andere Läufe aufzeichnet (Datum, Modell, Commitment, wer zugehört hat, Grenzen); keinen einzelnen Take oder Listening-Agent-Hinweis zu „validated“ machen.
- Eine leichte „Family Coverage“-Tabelle in den Research-/Quality-Docs erwägen (Nachfragesignal, Kartenanzahl, getestete Karten, offene Fragen) statt eines Scores oder einer Pass-Rate.

### 5.4 Tooling- und Docs-Änderungen, die Erweiterung sicher machen

Minimum für Option B (Fakt/mechanisch; mit Tests prüfen):

- `scripts/validate_skill.py`:
  - Karten über `references/genres.md` + `references/genres-*.md` zählen (oder eine deklarierte Familien-Dateiliste) und die Projektmodus-Logik + den Self-Test aktualisieren (aktuell schreibt der Self-Test nur `genres.md` mit einem `### One` und README „2 genre cards“, um Mismatch zu testen; einen Split-Datei-Fall ergänzen).
  - optional: doppelte Kartennamen über Dateien prüfen, jede Karte hat einen Proof-String mit einem `BPM`-Token, mindestens ein Bullet, eine `Exclude:`-Zeile; brüchige Checks auf Instrument-/Drum-Wörter vermeiden, außer als Warnungen. Linter bleiben, kein Richter.
  - `COUNT_RE` durchsucht README/SKILL/HANDOVER nach numerischen Count-Phrasen; aktualisieren, wenn eine Datei Zahlen nennt, und alle drei synchron halten.
- `scripts/package_beta.py`: Der Top-Level-Glob `references/*.md` enthält flache Familiendateien bereits; im `--self-test` oder Package-Test eine Assertion ergänzen, dass eine Familiendatei erscheint, wenn die Struktur existiert, und bestätigen, dass kein Unterordnerpfad benutzt wird (würde stillschweigend nicht ausgeliefert). Vor einem Release, das Packaging ändert, den Clean-Install-Test (RELEASE §4) laufen lassen.
- `AGENTS.md`: Familiennamen definieren und „When adding a genre“ aktualisieren (welche Datei + Statuszeile + wann Index aktualisieren); Layout-Map aktualisieren. Den Repo-Map-Eintrag für jedes neue Doc ergänzen, falls relevant.
- `README.md` / `BETA-README.md` / `HANDOVER.md` / `SKILL.md`: Beschreibungen und Counts aktualisieren (nur wo tatsächlich eine Zahl genannt wird); Familiendateien mit When-to-read-Wortlaut in den `SKILL.md`-Referenzindex aufnehmen; `SKILL.md` unter 500 Zeilen halten und die Token-Warnung neu prüfen.
- `.github/eval/README.md`: Pro neuer Familie einen Verhaltens-/Routing-Fall ergänzen (z. B. „Write a modern pop song…“ oder „Adapt this lyric to a metalcore arrangement…“), der prüft, dass die richtige Familienreferenz gelesen und die Karte genutzt wird; einen Near-Miss-Negativ-Style-Prompt-Fall ergänzen, wenn sich Descriptions ändern. Die bestehende Should-load/Should-not-load-Trigger-Menge muss neu laufen, wenn sich die `SKILL.md`-Description ändert (laut `.github/eval/README.md`).
- `references/sources.md`: Zeilen nur für neue Fakten-/Praxis-Aussagen ergänzen (z. B. jede Genre-Reliability-Aussage, Marktaussage oder Nennung von Künstler:innen); Rezepte als Praxis/Einschätzung gelabelt lassen. `CHANGELOG.md`: datierter Eintrag; Semver-Notiz (neues Genre = Minor; reine Docs-Research = Unreleased, kein Versionsbump unter der Post-Tag-Ausnahme vom 2026-12-15 bis zum nächsten Tag).
- CI: Kein neuer Job nötig; `validate.yml` läuft bereits Ruff, Validator, alle Self-Tests, Examples und Eval-Self-Tests unter Windows. Trotzdem `pre-commit run --all-files` + die kanonische RELEASE-§3-Liste auf dem Branch laufen lassen.

### 5.5 Checkliste passend zum aktuellen Taktwerk-Prozess

Für einen echten Genre-Karten-PR heute (Fakten aus AGENTS/RELEASE plus vorgeschlagene Gates):

1. Issue oder Tester:innenbericht öffnen/finden; Ziel und Cap nennen (wie viele Karten, welche Familien, erwartetes Evidenzniveau). Bestätigen, dass keine offenen Mailbox-Issues zu bearbeiten sind (Owner-lokale private Mailbox, außerhalb dieses öffentlichen Repos konfiguriert).
2. Von `main` abzweigen (`research/...`, `feat/...` oder `docs/...`); eine Sache pro Commit; per Pfad stagen, nie `git add -A`.
3. Kartenstatus entscheiden (Recipe vs. getestet) und die Karte in die Familiendatei schreiben (oder `genres.md` für eine winzige Ergänzung) mit Proof-String, Tempo, Instrumenten inkl. Drums, Vocal, Produktion/Mix, Mood, einem Do/Don't-Bullet, Exclude; dry-first Solo-Default mit Opt-in-Stack-Zeile, wenn relevant; sechs konkrete Begriffe.
4. Router/Index/Contents, `SKILL.md`-Referenzpointer, `AGENTS.md`-Familienwortlaut, Counts in README/SKILL/HANDOVER nur wo genannt, `references/sources.md`-Zeilen für jede Nicht-Rezept-Aussage aktualisieren; datierte `CHANGELOG.md`-Zeile ergänzen; Version nach Semver-Regeln bumpen (Minor für neues Genre; unter Post-Tag-Ausnahme im Kandidaten/Unreleased festhalten und beim nächsten Tag bumpen).
5. Eval-/Verhaltens-Docs aktualisieren, wenn Routing/Description sich ändern; Render- oder Hör-Evidenz in den üblichen Results-Dateien aufzeichnen; ohne ausdrückliches Owner-OK keine Credits ausgeben.
6. `pre-commit run --all-files` laufen lassen, dann die kanonische Liste in `RELEASE.md` §3 (39 Befehle am 2026-12-19), inklusive `validate_skill.py . --project`, Self-Tests und Beispiel-Checks; bei Packaging-/Release-Änderungen §4 Clean-Install laufen lassen.
7. PR mit Zusammenfassung/Evidenz/Grenzen öffnen, auf grüne CI warten, Diff reviewen, mergen; `HANDOVER.md`/`RESEARCH-TODO.md` mit dem Ausgelieferten und weiter offener Evidenz aktualisieren und installierte Kopien aktualisieren (eine Junction braucht nichts; Kopien von `main` aktualisieren).

### 5.6 Wenn der Owner stattdessen ein separates Genre-Projekt wählt

Ein Minimaldesign, wenn die Produktentscheidung „ja, separat“ lautet: eigenes Repo mit eigener `SKILL.md` (Name/Description überlappen nicht mit Taktwerks Triggern – z. B. Producer-orientiertes Style-/Instrumental-Prompting, keine Lyric-Writing, oder eine andere Sprache/Engine); eigene Trigger-Eval-Menge mit Near-Miss-Negativen gegen Taktwerk; ein kanonisches Zuhause für geteilte Style-Formel-/Exclude-Regeln (verlinken, nicht frei forken; etwas Duplikation akzeptieren, wenn es ohne installiertes Taktwerk funktionieren muss); eigenes Versioning/CI/Package/Release; Marken-/Namens-/Domain-Check vor Ausgaben (Track C zeigt bereits, dass der Name `Taktwerk` umkämpft ist); Install-Docs, die Nutzer:innen erklären, warum/wann sie beides installieren; keine zweite `SKILL.md` im Taktwerk-Repo-Root (der Root überschattet verschachtelte Skills in der CLI und ändert die Single-Skill-Installation). Taktwerk sollte zur Laufzeit nicht davon abhängen; wenn es nur darauf verlinkt, muss das Beta-Package von Taktwerk weiter eigenständig funktionieren.

## 6. Wie Taktwerk für diese Notiz geprüft wurde

Geprüft am 2026-12-19 auf `main` `06d812b` vor dem Anlegen des Research-Branches:

- **Mailbox:** Owner-lokale private Mailbox geprüft (nicht in diesem öffentlichen Repo dokumentiert) → 0 offene Issues; keine Mailbox-Arbeit in dieser Session.
- **Öffentliches Repo:** 0 offene Issues/PRs; letzter gemergter PR #158 (`docs/handover-eval-followup-2026-12-19`); geschütztes `main`-Ruleset `Protect main` aktiv, erfordert PR und `checks (windows-latest)`.
- **Baseline-Checks (Fakt):** Alle 39 Befehle aus `RELEASE.md` §3 liefen auf diesem Host (Python 3.12.10, pre-commit 4.7.0, optionale Tools vorhanden). Alle bestanden. Der eine scheinbar rote Punkt war ein Parserfehler in meinem Lauf (ich übergab den nachgestellten Kommentar `# needs the optional audio tools` als CLI-Argumente an `take_check.py`); ein erneuter Lauf von `python tools/audio/take_check.py --self-test` bestand. Wichtige Ausgaben: `validate_skill.py . --project`: valid (430 Zeilen, 671 Zeichen Description, ~6.193 Tokens geschätzt); `package_beta.py --self-test` bestand; Examples clean; `pre-commit run --all-files` bestand (inkl. gitleaks); doctor meldet Python 3.12.10, Core-Dateien OK, Host- und venv-Tools vorhanden, espeak-portable vorhanden.
- **Datenprüfung:** Den öffentlichen catalog.json-Snapshot (2026-09-17) in einen temporären Ordner außerhalb des Repos heruntergeladen; mit Python-Stdlib geparst; Zählungen oben berechnet. Keine Repo-Dateien daraus generiert; die temporäre Datei ist nicht committed.
- **Externe Seiten:** Offizielle Agent-Skills-Spec/Best-Practices/Description-Guide, Anthropic-Best-Practices-/Engineering-/Skills-Docs, OpenCode-Skills-Docs, Vercel-Skills-CLI-Docs, MusicBrainz-Genre-Liste, Discogs-Guidelines/Styles-Datensatz, BVMI-2025-Marktseite, Skoove-Studienseite und -Zusammenfassung, HookGenius-Tag-Recherche, die Music-for-All-Papierseite und die vergleichenden GitHub-Skill-Trees geladen und gelesen; Daten/URLs in §8.
- **Tooling-/Prozess-Befunde, die einen Folge-PR wert sind (in dieser Docs-Notiz nicht geändert):**
  1. `AGENTS.md` sagt „under the right family“, aber `genres.md` hat keine Familienüberschriften/-taxonomie.
  2. Keine automatisierte Karten-Schema-Prüfung; unser Keyword-Audit fand Outlaw country und Ska / reggae ohne Drum-Wort sowie Post-rock ohne Produktions-Wort im Proof-String (beheben oder bewusst waiven).
  3. `validate_skill.py` zählt Karten nur aus `references/genres.md`; ein Split braucht Validator-/Self-Test-Updates. `COUNT_RE` prüft README/SKILL/HANDOVER; README hat aktuell keine Count-Phrase, also erzwingen heute nur zwei Dateien die Zahl.
  4. `package_beta.py` nimmt nur `references/*.md` auf oberster Ebene mit; Familiendateien müssen flach liegen (was auch zur One-Level-Deep-Guidance passt).
  5. `SKILL.md` Q3 setzt standardmäßig auf Rap-Subgenres („nie Pop, außer der User will es“), während die Referenz 36 Karten über viele Familien trägt; ausdrücklich entscheiden, ob das die Lead-Wedge-Haltung der Beta bleibt oder sich anpasst, wenn der User ein anderes Genre nennt.
  6. Historischer Count-Drift (anfangs 25 in Docs vs. 28 Überschriften; „not 25 or 27“-Korrektur) zeigt, warum Count-Checks wichtig sind; beim Split behalten.

## 7. Offene Entscheidungen für den Owner

1. **Ziel:** Ist der nächste Schritt „Nutzer:innen unterstützen, die ein Genre nennen, das wir nicht abdecken“ (Taktwerk method-first halten; kleine kuratierte Ergänzungen) oder ein Genre-first eigenständiges Produkt/Geschäft (eigenes Repo, Marke, Zielgruppe, Trigger-Suite)? Diese Notiz empfiehlt Ersteres und nicht Zweiteres, solange kein Produkt-Case gemacht wird.
2. **Umfang/Cap:** Welche Familien sind in der ersten Welle, wie viele Karten pro Release, wer schreibt/verifiziert Rezepte und welcher Evidenzstatus ist nötig, bevor eine Karte ausgeliefert wird (`recipe` erlaubt vs. zuerst Render-/Native-Evidenz)?
3. **Struktur:** `genres.md` jetzt in Familienreferenzen aufteilen (vor dem Ergänzen von Karten) oder erst nach einer Schwelle? Die Empfehlung ist: zuerst splitten, wenn mehr als eine kleine Handvoll geplant ist; der Split braucht ein kleines Validator-/Self-Test-Update und `SKILL.md`-Index-Edits.
4. **Positionierung:** Das Beta-Versprechen „Deutschrap / Deutsch, das deutsch klingt“ behalten und andere Genres als Referenzrezepte behandeln (aktuelles `BETA.md`) – oder Genre-Breite zum Teil des Versprechens/Marketings machen? Letzteres braucht Evidenz und wahrscheinlich mehr als Karten.
5. **Kriterien für ein separates Projekt:** Wenn ein separates Genre-Projekt weiter gewünscht ist, vor dem Erstellen des Repos die eigene Zielgruppe, den Namen-/Domain-/Marken-Plan (Track C offen), die Verantwortung für geteilte Regeln, die Trigger-Suite und den Wartungs-Owner aufschreiben.
6. **Karten-Reparaturen:** Die zwei Drum-Auslassungen und die eine Produktions-Auslassung beheben (oder bewusst waiven) und die Familien-Taxonomie entscheiden, wenn die Datei das nächste Mal angefasst wird.

## 8. Quellen und Evidenz

Intern (alle repo-relativ; geprüft am 2026-12-19 auf `06d812b`):

- `AGENTS.md` — harte Regeln, Claim-Labels, „When adding a genre“, Update-Protokoll, Layout-Regeln.
- `SKILL.md` — Description, Wizard Q3, Referenzindex, Known-Issues-Block.
- `BETA.md` — bewusst enge Deutschrap-Beta, was der Checker nicht kann, was nicht ergänzt wird.
- `README.md`, `BETA-README.md`, `CONTRIBUTING.md`, `RELEASE.md` — Installation, Packaging, kanonische 39-Befehle-Liste, Evidenzklassen, Release-Blocker.
- `references/genres.md` — 36 Karten, Formeln, Deskriptor-Vokabular, BPM-Tabelle, Exclude, Adaption; `references/suno.md`, `references/suno-workflows.md`, `references/sources.md`, `references/known-issues.md`, `docs/v6-1-chorus-stacking.md`.
- `scripts/validate_skill.py`, `scripts/package_beta.py`, `scripts/check_song.py`, `.github/workflows/validate.yml` — Checks und Schwachstellen.
- `.github/eval/README.md`, `.github/eval/RESULTS.md`, `.github/eval/suite/` — Trigger-/Verhaltensfälle W01–W14, T1–T11, B1–B14, gelabelte Grenzen.
- `HANDOVER.md`, `RESEARCH-TODO.md`, `QUALITY-TODO.md`, `CHANGELOG.md` — Stand, offene Evidenz, geparkte Punkte, Track-C-Markenfakten, Entscheidungen.
- Git-Historie von `references/genres.md` (`fff63b6`, `5161644`, `6359b5d`, `3fde5fb`, `43e7e14`, `21d857b`, `0cc4f07`, `672fad9`, `b2c83ab`) und `git show fff63b6:references/genres.md` vs. dessen `CHANGELOG.md`.
- `examples/` und `examples/README.md` — Fixture-Rollen und Grenzen.

Extern (URLs am 2026-12-19 geprüft, sofern nicht anders vermerkt; Labels wie im Text):

| Aussage / Thema | Quelle | Vertrauen / Hinweis |
|---|---|---|
| Agent-Skills-Frontmatter, Progressive Disclosure, One-Level-Referenzen, kein Dependency-Feld | <https://agentskills.io/specification> | Offizielle Spec |
| Kohärenter Skill-Scope, moderates Detail, When-to-load-Referenzen | <https://agentskills.io/skill-creation/best-practices> | Offizielle Guidance |
| Description trägt Triggering, Near-Miss-Negative, Train-/Validation-Trigger-Tests | <https://agentskills.io/skill-creation/optimizing-descriptions> | Offizielle Guidance |
| Skill-Authoring-Best-Practices: 500-Zeilen-Body, One-Level-Refs, TOC >100 Zeilen, Description-Auswahl unter 100+ Skills | <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices> | Offizielle Vendor-Docs |
| Geist der Progressive Disclosure; effektiv unbegrenzte gebündelte Dateien | <https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills> | Offizieller Engineering-Post |
| Skill-Listing-Budget 1 % des Kontexts, Descriptions werden bei Überlauf beginnend mit am seltensten genutzten entfernt | <https://code.claude.com/docs/en/skills> und Settings-Referenz | Offizielle Docs |
| OpenCode listet Skill-ID/Name/Description pro Schritt; lädt Body über Skill-Tool; Stichprobe von bis zu zehn unterstützenden Pfaden; Dateien nicht automatisch geladen | <https://opencode.ai/docs/skills> | Offizielle Docs (über Context7 `/websites/opencode_ai`) |
| Skills-CLI-Discovery, Root-SKILL.md, Shadowing, `--skill`, Install-Formate | <https://github.com/vercel-labs/skills> und `docs/creating-skills.md`, `docs/commands.md` | Offizielle CLI-Docs |
| MusicBrainz-Genre-Liste hat Tausende Einträge (>2.000 auf der Seite; Soundlore nennt 2.212) | <https://musicbrainz.org/genres> ; <https://github.com/aydearcas/Soundlore> | Geprüfte Listenseite / sekundäre Zählung |
| Discogs Genres vs. Styles; Styles begrenzt, um unübersichtliche Liste zu vermeiden; 758-zeilige (inkl. Header) extrahierte Styles-CSV | <https://support.discogs.com/hc/articles/360005055213-Database-Guidelines-9-Genres-Styles> ; <https://github.com/hastefuI/discogs-dataset-genres-styles> | Offizielle Guidelines / extrahierte Liste |
| Suno-Katalog-Snapshot: 21.087 Songs, 18.634 getaggt, 99.382 eindeutige Tags (81.361 einmal), Top-Tags, Modellversions-Mix (stark Pre-v6), Token-Zahlen in §3.2 | <https://huggingface.co/datasets/wren11ws/suno_trends>, Datei `catalog.json`, Snapshot 2026-09-17 (`592109b`) | Unsere Analyse; Datensatz sind Engagement-Metadaten, undokumentierte Tag-Extraktion, Pre-v6; berichtet niedrig-mittel, kein Beweis |
| Bestehende Katalog-Evidenz im Repo (Median 9 Deskriptoren, 185 Zeichen, Top-Deskriptoren etc.) | `references/sources.md` §„Data — public catalog analysis“ | Repo labelt bereits als Engagement-Metadaten, keine Qualitätsstudie |
| BVMI 2025: Pop 26 % Audio-Streaming-Umsatz, Hip-Hop/Rap 21 %, Rock/Hardrock/Metal 31 % physisch, Deutschpop 4,4 %, Schlager 2,2 % | <https://www.musikindustrie.de/wie-musik-zur-karriere-werden-kann/markt-bestseller/musikindustrie-in-zahlen-2025> | Offizielles Branchenjahrbuch, via Such-Extrakt; sekundäre Zusammenfassungen auf radioszene.de/214180 und upcomingsounds.com ergänzen Jazz 1,6 %, Klassik 1,4 %, Volksmusik 0,2 % |
| Spotify Top 200 Germany Analyse: 48 % lokale Positionen, 73 % des lokalen Erfolgs Hip-Hop/Deutschrap, 21 % Pop, 12 % Electronic/Techno, <3 % Rock/Metal, 0,3 % Schlager | <https://www.skoove.com/blog/spotify-local-vs-global-music-germany> ; Zusammenfassungen auf upcomingsounds.com | Sekundäranalyse (Mai 2024–Jul 2025, 73 Länder), keine Writing-Demand-Daten |
| Suno-Style-Tag-Reliability-Claims: 333 Tags, Genre+Subgenre 60–70 %, 5–8 Tags Sweet Spot, selbstbeschriebene Practitioner-Recherche | <https://hookgenius.app/learn/suno-style-tag-research> | Berichtet/Praxis, niedrig-mittel; durch andere Community-Berichte widerlegt, nicht kontrolliert |
| Widersprüchliche Community-Aussagen zu v6 schwachen/starken Genres | <https://undetectr.com/blog/suno-v6-reactions> ; <https://www.piclumen.com/blog/suno-v6-review> ; <https://github.com/bitwize-music-studio/claude-ai-music-skills/blob/main/reference/suno/best-practices.md> ; Repo `sources.md` Low-Confidence-Reihenfolge | Nur berichtet; als Widerspruch zitieren, nicht als Fakt |
| Unterrepräsentation nicht-westlicher Genres und interkulturelle Anpassung in der Musikgenerierung | „Music for All: Representational Bias and Cross-Cultural Adaptability of Music Generation Models“, ACL Findings NAACL 2025, <https://aclanthology.org/2025.findings-naacl.258.pdf> / arXiv:2502.07328 | Peer-reviewed; nicht Suno-spezifisch; Übertragung ist Einschätzung |
| Vergleichbare Skill-Trees: Genrefamilien als Referenzdateien in einem Skill | <https://github.com/regiellis/suno-songwriter-agent-skill> ; <https://github.com/NuNaught/suno-songwriting-skill> ; <https://github.com/jayweiler/suno-song-creator> | GitHub-Tree-/README-Beobachtung am 2026-12-19; keine Qualitätsempfehlung |
| Kommerzielle Genre-Prompt-Bundles: 200 Genres / 10.000 Prompts, Promo rund 20–30 $ | <https://sunoaipromptguide.org/10000-suno-ai-prompts> ; <https://chillpanic.store/en-usd/products/500-pop-prompts-for-suno-ai> ; <https://www.youtube.com/watch?v=qlYxYnpwHu8> | Marketing-Claims, berichtet; illustriert Commodity-Volumen, nicht Effektivität |
| Taktwerks Namens-/Domain-/Markenfakten (Track C) | `RESEARCH-TODO.md` Track C / `HANDOVER.md` | Repo-Aufzeichnung vom 2026-12-18; keine Rechtsfolgerung oder Ausgaben |

## 9. Fragen an unabhängige Muttersprachler:innen

1. **Grundsatz:** Siehst du mehr Genres in Taktwerk eher als kuratierte Referenzbreite für Nutzer:innen, die ein Genre nennen (Empfehlung des Berichts), oder würdest du ein eigenes Genre-Projekt/-Produkt wollen? Warum?
2. **Erste Familie:** Welche 1–3 Genres oder Familien fehlen dir in der Praxis am meisten (z. B. Modern Pop/Dance-Pop, R&B/Soul, Indie/Alternative Rock, Metalcore/Heavy, Drill/Cloud Rap, Jazz)? Hast du konkrete Song-Anfragen oder Tests, die das stützen?
3. **Split:** Sollen wir `genres.md` vor der nächsten Erweiterung in Familien-Dateien aufteilen (Router + `genres-*.md`) oder erst ab einer Schwelle? Wärst du mit der vorgeschlagenen 6-Familien-Einteilung einverstanden?
4. **Evidenzstatus:** Wäre `recipe` / `render-tested` / `native-checked` pro Karte/Familie sinnvoll? Welche Evidenz sollte mindestens nötig sein, bevor eine neue Karte als mehr als ein Rezept gilt?
5. **Testen:** Würdest du helfen, neue Karten und Grenzfälle zu prüfen (Trigger-/Verhaltens-Cases, Render-/Hörcheck oder Deutsch-Muttersprachler-Feedback)? Welche Genres würdest du selbst hören oder rappen?
6. **Wizard/Positionierung:** Soll Q3 im Wizard rap-lastig bleiben („nie Pop, außer der User will es“), oder soll er offener reagieren, wenn der User ein Genre explizit nennt?
7. **Karten-Reparaturen:** Sollen wir die zwei Drum-Lücken (Outlaw country, Ska/reggae) und die Produktions-Lücke (Post-rock) direkt fixen oder bewusst so lassen? Fällt dir an den bestehenden 36 Karten etwas Falsches oder Fehlendes auf?
8. **Falls doch separates Projekt:** Welche Zielgruppe, welchen Namen und welche Idee würdest du dafür sehen – und was müsste es anders machen als kommerzielle 200-Genre-Prompt-Packs?
