# Rap examples, annotated

Four original 8-bar passages, one per mode. They are written for this repo, not
quoted from anyone. Each is checked with `check_song.py --verse-only`; the
annotations use the mode table in `rap.md` §1 and the candidate groups from
`rhyme_lab.py`.

Read each passage aloud before trusting the notes. The annotations describe what
is on the page; only a native ear can say whether a line sounds natural at
tempo.

`rhyme_lab.py` is a candidate finder, not a judge. Its orthographic mode cannot
know lexical stress. Its IPA mode uses a marked stress nucleus when the backend
provides one and labels an unmarked fallback unknown. These annotations still
need a native German listener and a beat before they can certify a performed
rhyme.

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
Der Schlüssel liegt in meiner Hand, der Anhänger aus Blech
Die Haltestelle riecht nach Regen und nach kaltem Dreck
Ich wollte nur den Schlüssel bringen, nichts sagen, nicht klingeln
Doch im dritten Stock brennt Licht, und die Vorhänge singen
Der Bus hält nicht, er fährt vorbei, als hätt er mich gesehen
Ich bleib noch vor dem Hauseingang, kann noch nicht weitergehen
Der Schlüssel bleibt in meiner Hand, der Anhänger aus Blech
Morgen werf ich ihn ins Fach, dann ist die Sache weg

[End]
```

**What to notice.**

- Bars 1–2: `Blech / Dreck` is near (`ch` against `ck`), not perfect. The image
  is the key on the hand and the smell of the stop, not a mood.
- Bars 3–4: `klingeln / singen` is near (`ngeln` against `ngen`). The curtains
  "singing" is the one deliberate image; the rest is plain.
- Bars 5–6: `gesehen / weitergehen` share the stressed long `/eː/` sequence;
  the ending is performance-dependent because the unstressed `-en` may reduce.
  Keep the compound `weitergehen` clear rather than forcing a fast reduction.
- Bars 7–8: `Blech / weg` is a near rhyme (`/ç/` against `/k/`), not a perfect
  rhyme. The ending shows the speaker finally returning the key; the meaning
  does not depend on the sound match.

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
Er kommt in der Jacke seines Bruders, viel zu groß
Ich kenn die Jacke, ich kenn den Bruder, ich kenn die Nacht
In der er sie trug, als er noch an der Ecke stand und nichts gesagt
Er legt das Geld auf die Theke, zählt langsam, zählt klein
Ich seh die Lücke in seiner Hand, wo der Ring mal war, und schweig
Ich nehm das Geld, nicht den Ring, nicht die Jacke, nicht den Rest
Ich geh raus, die Ringbahn fährt, er bleibt noch kurz im Licht

[End]
```

**What to notice.**

- Bars 1–2: no need to force a perfect pair here. `warte / groß` is not a
  perfect rhyme; the pause and the recognisable setting do the work.
- Bars 3–4: there is no clean end rhyme. `Nacht / gesagt` differ in vowel
  quantity and in the consonants after the vowel; do not promote the visual
  resemblance to a rhyme. The jacket is the detail that carries the history.
- Bars 5–6: `klein / schweig` is a near rhyme, with the same diphthong and a
  different coda. The missing ring is the cost; the speaker sees it and says
  nothing.
- Bars 7–8: the couplet does not close on a perfect rhyme. The speaker takes
  the payment but refuses the rest of the story; the exit stays understated.

**What is not perfect.** The verse uses near rhymes on six of eight bars. That
is a choice: the street mode here is conversational, not a technical display.

**What would make it weak.** A brand list, a threat with no consequence, a
generic "Bruder" address, or a geography borrowed from another city.
