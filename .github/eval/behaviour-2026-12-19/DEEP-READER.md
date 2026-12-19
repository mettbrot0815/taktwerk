**Urteil: REVISE (Craft), kein technischer Blocker.** Das Paket ist mechanisch sauber und für einen ersten Test renderbar. Für einen finalen Bezahl-Take würde ich vorher an Refrain/Hook und am zweiten Pre-Chorus arbeiten.

**Fehler**
Keine harten Fehler. Grammatik, Präpositionen/Verbvalenz, Register („hab“, „geh“, „heut“, „vorm“, „rüber“), Perspektive und Package sind stimmig. Die Audit-Checkliste ergibt **0 formale FAILs**; die Ear-Fragen (B10, D16, H10) bleiben offen.

**Validator**
```text
song.txt: Endlich wieder draußen
  style 158 | exclude 43 | lyrics 1410 | sections 10 | lines 33
  syllables approx avg 7.9 max 12 | number tokens 1
  title mentions 6 | hook x6: Endlich wieder draußen
  chorus 4 lines x2, avg 6.5 syllables
  final chorus delta 1 line(s)
  order: Intro > Verse 1 > Pre-Chorus > Chorus > Verse 2 > Pre-Chorus > Chorus > Bridge > Final Chorus > End
  clean
```
`doctor.py`: Python 3.12.10, Core OK, gruut verfügbar. `pronunciation_sheet.py`: 22 Hinweise, v. a. „Verlängerungskabel“, „Rollläden“, „Flohmarkt“, „Parkplatz“, „Lichterkette“, „Text“ – Checkliste, keine Fehler. `rhyme_lab.py`: innerhalb einer Strophe nur „Haus/heraus“ als exakter Reim.

**Die drei wichtigsten Hebel**

1. **Refrain/Hook ist textlich dünn.** 33 Gesangszeilen, aber nur ein exaktes Reimpaar in derselben Strophe; im Refrain gibt es gar keinen Endreim (Muster A–B–A–C). „Endlich wieder draußen“ kommt sechsmal vor, „Die Sonne auf der Straße“ ist ein sehr allgemeines Bild. Getragen wird der Refrain von „Und keiner fragt nach gestern“ und der Schlusszeile „Wir bleiben, bis es dunkel wird“ – die einzige echte Steigerung. Das kann über Melodie und Wiederholung funktionieren; ob es trägt, entscheidet der Take. Textlich ist es der größte Risikopunkt.
2. **Der zweite Pre-Chorus ist wortgleich.** Nach Frau Peters’ Einladung in Vers 2 („ich soll runterkommen“) spielt „Die Jacke hängt noch im Flur / ich geh raus“ den Aufbruch erneut. Das ist kein harter Zeitbruch – sie ruft von oben, er kann noch im Flur stehen –, aber es bringt weder neues Wissen noch eine neue Rolle. Als Genre-Konvention vertretbar; eine angepasste Zeile würde den Bogen schärfen.
3. **Vers 2 ist deutlich dichter.** Grob gezählt: 12 / 11 / 12 / 10 Silben gegen 9 / 9 / 10 / 8 in Vers 1 und 6–7 im Refrain. „Frau Peters ruft rüber, ich soll runterkommen“ ist mit 12 Silben die längste Zeile. Wenn das Lied pro Zeile nur einen Takt vorsieht, droht Hast; über zwei Takte oder mit Atempause nach „runterkommen“ ist es unkritisch.

**Kleinere Befunde**
- **„Die ersten Räder stehen quer“** ist kein Grammatikfehler, aber semantisch unklar: „Rad“ für Fahrrad ist umgangssprachlich normal, doch bei „querstehen“ fehlt der Bezugspunkt (quer wozu?). Ein Kandidat für eine L1-Feile, falls dich das selbst stört.
- **Die „Boxen“ des Nachbarn** bleiben als Requisite stehen und werden nie mit Frau Peters’ Radio verbunden. Als Atmosphäre okay, kein Pflicht-Bezug.
- **Bridge:** Das Enjambment „Verlängerungskabel / für die Lichterkette im Baum“ ist syntaktisch korrekt, verlangt aber eine Pause nach Zeile 3, die die Präpositionalphrase nicht zerreißt. „Verlängerungskabel“ ist mit sechs Silben und ngsk-Cluster der größte Artikulationsbrocken; das Halb-Sprech-Register fängt das weitgehend auf.
- **Suno v6.1:** Style und Cues sind solo-positiv („clear male lead“, „single lead“, „same solo lead“), aber die Exclude-Liste enthält nicht die Clean-Lead-Begriffe gegen Stacking (choir, crowd, backing vocals, doubled vocals, reverb …). Wenn dein Picker kein v6 mehr hat, würde ich sie ergänzen und 2–4 Takes einplanen. „street noise“ im Intro kann außerdem Gerede oder Crowd-Geräusche ziehen – beobachten, nicht vorab als Fehler behandeln.
- **„Im Februar war hier keiner zu sehen“** ist nur dann ein Problem, wenn der erste Frühlingstag selbst im Februar liegen soll. Der Text setzt den Februar als Vergangenheit.

**Was funktioniert**
- „Und der ganze Hof singt mit, ohne Text“ – das stärkste Szenendetail: Aus der Beobachtung wird eine kleine Gemeinschaft.
- „Wir bleiben, bis es dunkel wird“ – bester Schluss. Er löst die Lichterkette ein, macht aus „ich gehe raus“ ein „wir bleiben“ und dreht die Sonne zum Abend.
- Der Bogen vom Beobachter zum Eingeladenen zur Gruppe trägt; die Details sind konkret, der Text ist frei von Abstraktions- und Slop-Klischees.

**Zweitleser und Evidenz**
- **Zweitleser:** `REVISE`, `HARD ERRORS: NONE`. Übernommen: dünner Refrain, statischer zweiter Pre-Chorus, Dichte in Vers 2, Unklarheit bei „Räder stehen quer“, Enjambment in der Bridge. Nicht übernommen: die These vom harten zeitlichen Rückschritt im zweiten Pre-Chorus; die Wertung, der Refrain habe außer der Schlusszeile keine soziale Aussage („Und keiner fragt nach gestern“ ist bereits die Zuspitzung); die „Boxen“ als zwingend einzulösende Requisite.
- **Gelesene Referenzen:** `review.md`, `known-issues.md`, `subagent-review.md`, `audit-checklist.md`, `suno.md`, `craft.md`, `anti-slop.md`, `genres.md`.
- **Grenze:** Textprüfung, kein Native-Ear-Zertifikat und kein Hörtest. Betonung, Melodie, Pocket und ob die Reimfreiheit gesungen trägt, sind nicht geprüft.

Ich habe nichts umgeschrieben. Mein Angebot: **L2 für Refrain und zweiten Pre-Chorus, L1 für den Rest** – sag Bescheid, dann zeige ich die Änderungen als Diff.
