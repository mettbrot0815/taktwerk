# Rap examples, annotated

Four original 8-bar passages, one per mode. They are written for this repo, not
quoted from anyone. `scripts/check_rap_examples.py` extracts each passage and
checks its package and verse structure with `check_song.py --verse-only`; the
annotations describe the intended sound pattern, not an automatic verdict from
the checker.

Read each passage aloud before trusting the notes. A rhyme can be classified on
paper, but idiom, stress, pocket and character only become clear in performance.
The examples are teaching material, not proof that every line is native-perfect.

`rhyme_lab.py` is a candidate finder, not a judge. Orthographic mode cannot know
lexical stress. IPA mode uses a marked stress nucleus when the backend provides
one and labels an unmarked fallback unknown. A native German listener and a beat
are still needed to certify the performed rhyme.

## 1. Battle / punchline

```text
TITLE: Der Flyer
STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, dusty sampled piano, warm upright bass, clear male rap vocal, dry punchy mix, 1990s
EXCLUDE: trap, drill, autotune, sung chorus

[Verse 1]
Du nennst das hier dein Heimspiel, doch du kennst nicht mal den Platz,
ich kenn den Mann am Einlass und den immergleichen Satz.
Du bringst die großen Ansagen, doch der Raum bleibt leer,
der DJ zählt die letzten Takte — keiner will noch mehr.
Du suchst nach einem Blick, der dir den Rücken stärkt,
die Leute sind schon draußen, bevor dein zweiter Part beginnt.
Dein Name steht auf deinem Flyer, noch hängt er an der Tür,
morgen hängt da schon das Menü vom Imbiss nebenan.

[End]
```

**What to notice.**

- Bars 1–2: `Platz / Satz` is a perfect end rhyme. The first bar gives the
  opponent a clear claim; the second makes the narrator's local knowledge the
  counterpunch.
- Bars 3–4: `leer / mehr` is another clean pair. The DJ counting the last bars
  makes the empty room observable instead of merely calling the opponent bad.
- Bars 5–6: no exact end rhyme. The repeated idea of looking for support then
  losing the room carries the escalation; a rhyme is not needed on every line.
- Bars 7–8: no end rhyme. The flyer being replaced by the takeaway menu is the
  payoff: the venue has already moved on.

**What is not perfect.** This is a direct, scene-based battle verse, not a
technical multi showcase. Its force comes from a clear target, two audible
couplets and a concrete final image.

**What would make it weak.** Adding a complicated multi that makes the speaker
sound unlike himself, explaining the menu punchline, or replacing the empty room
with a generic insult.

## 2. Storytelling

```text
TITLE: Schlüssel im Umschlag
STYLE: German vocals, Deutschrap at 88 BPM, boom-bap drums, warm upright bass, sparse piano, clear male rap vocal, dry mix, 1990s
EXCLUDE: trap, drill, autotune, sung chorus

[Verse 1]
Der Schlüssel liegt im Umschlag, die Adresse steht drauf,
ich geh die Treppen langsam bis zum dritten Stock hinauf.
Im Flur brennt Licht, doch niemand lässt sich sehen,
ich steh vor deiner Tür und kann noch nicht weitergehen.
Am Briefkasten steht dein Name noch in blauer Schrift,
ich schieb den Umschlag durch den Schlitz, die Klappe macht 'nen Klick.
Unten fährt der Bus vorbei, ich lass ihn weiterzieh'n,
zum ersten Mal seit Wochen muss ich nicht mehr zu dir.

[End]
```

**What to notice.**

- Bars 1–2: `drauf / hinauf` is a clean rhyme. It establishes the simple
  objective: return the key.
- Bars 3–4: `sehen / weitergehen` is a clean `-ehen` rhyme. The light is on,
  but nobody appears; the speaker hesitates rather than explaining the feeling.
- Bars 5–6: `Schrift / Klick` shares the short vowel but not the full coda. Treat
  it as assonance/slant, not a perfect rhyme. The letterbox is the action that
  resolves the scene.
- Bars 7–8: no end rhyme. The passing bus gives the speaker a choice; he lets
  it go and walks on. The decision, not a closing rhyme, resolves the scene.

**What is not perfect.** The rhyme density falls away at the end. That is
intentional: the physical decision is the resolution, not a final moral.

**What would make it weak.** Adding a line that says he is finally free, turning
the light in the window into a personified abstraction, or making the key's
destination unclear.

## 3. Trap / melodic

```text
TITLE: Display an
STYLE: German vocals, melodic trap at 140 BPM half-time, rolling 808 bass, rapid hi-hats, dark synth bells, melodic rapped lead, ad-libs, wide sub-heavy mix
EXCLUDE: boom-bap, live drums, rock, ballad

[Verse 1]
Handy auf dem Sitz, Display an,
dein Name blinkt, ich geh nicht ran.
Fenster einen Spalt, Regen zieht rein,
draußen fährt die Ringbahn vorbei.
Ich dreh noch eine Runde durchs Viertel,
das Navi sagt: „Ziel erreicht.“
Im dritten Stock geht oben Licht an,
ich fahr vorbei und schau nicht hoch.

[End]
```

**What to notice.**

- Bars 1–2: `an / ran` is a perfect, repeated rhyme. The repetition is the
  hook; the line does not need a more elaborate rhyme.
- Bars 3–4: deliberately open. The half-time pocket has room for the rain and
  the train passing outside the window.
- Bars 5–6: the longer phrase is answered by the short, flat navigation prompt.
  That change in phrase length is part of the flow.
- Bars 7–8: no end rhyme. The light coming on is the turn; the speaker drives
  past rather than narrating a lesson.

**What is not perfect.** This is not a multi verse. Trap/melodic can reward
space, repetition and a stable vocal motif more than a dense end-rhyme chain.

**What would make it weak.** Filling every gap with an ad-lib, adding a rhyme
that interrupts the melody, or explaining why the speaker will not go upstairs.

## 4. Street / gangsta (neighbourhood portrait)

```text
TITLE: Späti, halb sieben
STYLE: German vocals, Deutschrap at 88 BPM, boom-bap drums, deep 808 sub bass, dark sampled piano loop, close male rap vocal, understated delivery, dry mix
EXCLUDE: trap, drill, autotune, sung chorus

[Verse 1]
Kiez, halb sieben, der Späti zieht das Gitter hoch,
er trägt die Jacke seines Bruders, sie ist ihm viel zu groß.
Am Reißverschluss die Kerbe — die hat sein Bruder reingemacht,
wir standen vor dem Laden, irgendwann nach acht.
Er zählt das Kleingeld auf dem Tresen, Stück für Stück,
ich leg meinen Pfandbon oben drauf, er schiebt ihn zurück.
Er sagt nur „Morgen“, zieht die Kapuze ins Gesicht,
ich nicke nur; mehr braucht es heute nicht.

[End]
```

**What to notice.**

- Bars 1–2: `hoch / groß` is a near rhyme, not a perfect one. The oversized
  jacket gives the scene its history without spelling it out.
- Bars 3–4: `reingemacht / nach acht` is a clean end rhyme. The small mark on
  the zipper becomes a shared memory, not a brand or a stock street prop.
- Bars 5–6: `Stück / zurück` is a clean pair. The narrator offers the Pfandbon;
  the other man declines it. The small exchange gives the scene its cost.
- Bars 7–8: `Gesicht / nicht` is a perfect rhyme. The exchange ends with a
  nod, not a threat or a speech.

**What is not perfect.** This is a neighbourhood portrait, not a catalogue of
gangster signals. The street mode can be quiet, specific and consequential.

**What would make it weak.** A random brand list, a borrowed accent, or a threat
that has no cost in the scene.
