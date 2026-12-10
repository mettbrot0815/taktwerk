# Rap examples, annotated

Four original 8-bar passages, one per mode. They are written for this repo, not
quoted from anyone. Each is checked with `check_song.py --verse-only`; the
annotations use the mode table in `rap.md` §1 and the candidate groups from
`rhyme_lab.py`.

Read each passage aloud before trusting the notes. The annotations describe what
is on the page; only a native ear can say whether a line sounds natural at
tempo.

`rhyme_lab.py` is orthographic and will miss a pair when the spelling hides the
stress: in `klingeln / singen`, it reads the final `e` of `klingeln`, while the
ear hears `ing`. That is why the annotations are written by ear, not generated.

## 1. Battle / punchline

```text
TITLE: Runde eins
STYLE: German vocals, Deutschrap at 90 BPM, boom-bap drums, dusty sampled piano, warm upright bass, clear male rap vocal, dry punchy mix, 1990s
EXCLUDE: trap, drill, autotune, sung chorus

[Verse 1]
Runde eins, du liest vom Block, als wär der Block ein Amtsgericht
Ich hab den Takt im Kopf, du hast den Takt im Kopf und kein Gesicht
Dein Reim kommt auf die Sekunde, meine Pause kommt dazwischen
Du füllst die Lücke mit Ad-libs, ich lass die Lücke sprechen
Runde zwei, du willst die Menge, ich will nur den einen Blick
Der sagt mir: gleich ist gleich, und du bist gleich nach mir dran, Klick
Du hast den Text, ich hab den Abend, du hast den Plan, ich hab den Weg
Und wenn der letzte Takt fällt, hast du nichts, was ohne mich noch steht

[End]
```

**What to notice.**

- Bars 1–2: `Amtsgericht / Gesicht` is a perfect end rhyme on `-icht`. The
  doubled `Takt im Kopf` is internal repetition, not a rhyme; it sets the target.
- Bars 3–4: deliberately unrhymed. The pause is the technique; filling it with
  an ad-lib would be the weaker choice.
- Bars 5–6: `Blick / Klick` is perfect; `gleich ist gleich` is a wordplay on
  "same" and "soon", and the punchline word `Klick` lands on the beat.
- Bars 7–8: `Weg / steht` is near (voiced `g` against `t`), not perfect. The
  punchline is bar 8 and it still works without the beat.

**What is not perfect.** The verse is not a multi showcase. It chooses control:
two exact pairs, one unrhymed transition, one near pair. In a battle, a clear
target and a punchline can beat a denser rhyme scheme.

**What would make it weak.** Adding a forced multi to bars 3–4, explaining the
`gleich` wordplay in bar 7, or ending on a threat instead of the consequence.

## 2. Storytelling

```text
TITLE: Der Schlüssel
STYLE: German vocals, Deutschrap at 88 BPM, boom-bap drums, warm upright bass, sparse piano, clear male rap vocal, dry mix, 1990s
EXCLUDE: trap, drill, autotune, sung chorus

[Verse 1]
Der Schlüssel liegt auf meiner Hand, der Anhänger aus Blech
Die Haltestelle riecht nach Regen und nach kaltem Dreck
Ich wollte nur den Schlüssel bringen, nichts sagen, nicht klingeln
Doch im dritten Stock brennt Licht, und die Vorhänge singen
Der Bus hält nicht, er fährt vorbei, als hätt er mich gesehen
Ich bleib noch einen Takt stehen, dann dreh ich mich und geh
Der Schlüssel bleibt in meiner Hand, der Anhänger aus Blech
Morgen geht er in den Briefkasten, und dann ist es recht

[End]
```

**What to notice.**

- Bars 1–2: `Blech / Dreck` is near (`ch` against `ck`), not perfect. The image
  is the key on the hand and the smell of the stop, not a mood.
- Bars 3–4: `klingeln / singen` is near (`ngeln` against `ngen`). The curtains
  "singing" is the one deliberate image; the rest is plain.
- Bars 5–6: `gesehen / geh` is perfect after the `-en` reduction. The bus that
  does not stop is the turn, not a summary.
- Bars 7–8: `Blech / recht` is near, with `Blech` as a callback. The decision is
  the mailbox, not a moral.

**What is not perfect.** The story is small on purpose: one key, one stop, one
window. It does not try to carry a whole life in eight bars.

**What would make it weak.** A line explaining that he is sad, a stock detail
like a cold coffee, or a final line that says "and now I'm free".

## 3. Trap / melodic

```text
TITLE: Display an
STYLE: German vocals, melodic trap at 140 BPM half-time, rolling 808 bass, rapid hi-hats, dark synth bells, melodic rapped lead, ad-libs, wide sub-heavy mix
EXCLUDE: boom-bap, live drums, rock, ballad

[Verse 1]
Handy auf dem Sitz, Display an
Ich fahr nicht ran, ich fahr nicht ran
Fenster runter, kalte Luft
Ich atme ein, ich atme aus
Die Stadt schläft, die Straße bleibt
Kein Plan, kein Ziel, nur die Zeit
Ich fahr geradeaus, bis der Morgen mich kriegt
Und das Handy klingelt weiter, weil es dich nicht vergisst

[End]
```

**What to notice.**

- Bars 1–2: `an / ran` is a perfect pair, repeated. The repetition is the hook,
  not a failure of invention.
- Bars 3–4: unrhymed on purpose. The two breaths are the space the 808 needs.
- Bars 5–6: `bleibt / Zeit` is near (`bt` against `t`, and final devoicing makes
  the `b` a `p`); it is not a perfect rhyme and should not be sold as one.
- Bars 7–8: no end rhyme. The long line releases into the last line; if it
  rushes at tempo, cut `weiter` before changing the image.

**What is not perfect.** This is not a multi verse. Trap/melodic often rewards
space, a repeated phrase and a pocket over rhyme density; a dense multi here
would fight the melody.

**What would make it weak.** Filling bars 3–4 with a second rhyme, adding a
forced multi to the hook, or explaining why the phone is ringing.

## 4. Street / gangsta

```text
TITLE: Kiez, halb sieben
STYLE: German vocals, Deutschrap at 88 BPM, boom-bap drums, deep 808 sub bass, dark sampled piano loop, gritty male rap vocal, ad-libs, dry punchy mix
EXCLUDE: trap, drill, autotune, sung chorus

[Verse 1]
Kiez, halb sieben, der Späti macht auf, ich warte
Der Schuldner kommt mit der Jacke seines Bruders, die alte
Ich kenn die Jacke, ich kenn den Bruder, ich kenn die Nacht
In der er sie trug, als er noch an der Ecke stand und nichts gesagt
Er legt das Geld auf die Theke, zählt langsam, zählt klein
Ich seh die Lücke in seiner Hand, wo der Ring mal war, und schweig
Ich nehm das Geld, nicht den Ring, nicht die Jacke, nicht den Rest
Ich geh raus, die Ringbahn fährt, und ich fahr nicht mit ihm fest

[End]
```

**What to notice.**

- Bars 1–2: `warte / alte` is near (`rt` against `lt`). `Späti` and `Kiez` are
  place vocabulary, not a costume accent.
- Bars 3–4: `Nacht / gesagt` is near (`cht` against `gt`). The jacket is the
  detail that carries the history; the brother is named, not described.
- Bars 5–6: `klein / schweig` is near (`n` against `g`). The missing ring is the
  cost; the speaker sees it and says nothing.
- Bars 7–8: `Rest / fest` is perfect. The limit is what he does not take, and
  the last line is a consequence, not a threat.

**What is not perfect.** The verse uses near rhymes on six of eight bars. That
is a choice: the street mode here is conversational, not a technical display.

**What would make it weak.** A brand list, a threat with no consequence, a
generic "Bruder" address, or a geography borrowed from another city.
