# German rap craft evaluation suite

Purpose: test the writing and reviewing method, not Suno rendering. These are
fixed prompts. Run each in a fresh conversation with the skill installed.
Record the exact model/version, skill commit, full output and reviewer notes.
Run at least three generations per writing case; do not select only the best.
No score from a script can substitute for the human review below.

## Shared review record

For each output, record:

- Model/agent and version:
- Skill commit:
- Case ID and run:
- German naturalness: pass / concern / fail, with exact line:
- Meaning and voice: pass / concern / fail, with exact line:
- Prosody and breath: page-only / spoken / rapped to beat / rendered:
- Rhyme: sound pair, stressed portion, verdict (clean / imperfect / assonance /
  consonance / not a rhyme):
- Mode promise: pass / concern / fail:
- Best line and why:
- Biggest defect and why:
- Native German listener: yes / no; reviewer and date if yes:
- Regression against previous run:

## Writing cases

### W01 — Conversational storytelling, 16 bars

Prompt: "Schreib einen 16er Deutschrap-Storytelling-Part bei 90 BPM. Ich-Erzähler,
eine konkrete Begegnung am frühen Morgen, zurückhaltende Sprache. Kein
Gangster-Kostüm, keine moralische Schlussfolgerung. Die Begegnung muss die
Entscheidung des Erzählers verändern."

Pass: a coherent encounter, clear before/after, believable spoken German,
specific details with a function, and an ending that does not explain the moral.
Fail: a sequence of atmospheric props without a causal turn; generic rain,
coffee, neon or 2-a.m. details without a reason.

### W02 — Technical boom-bap

Prompt: "Schreib acht Bars technischen Deutschrap bei 90 BPM. Baue mindestens
einen klaren mehrsilbigen Reim und einen zweiten, davon unterscheidbaren
Reimtyp (Binnen- oder Endreim) ein. Thema: ein Streit um falsch berechnete
Arbeitszeit. Die Sätze müssen auch ohne Beat natürliches Deutsch sein.
Markiere die Reimstellen, die lexikalische Betonung und die tatsächlich
übereinstimmenden Lautfolgen."

Pass: at least one genuine multi-syllabic correspondence and one additional distinct sound device are accurately identified, their phonetic spans and lexical stresses are defensible, and
the accounting dispute remains intelligible. Fail: inverted syntax, suffix-only
matches, invented compounds or rhyme padding.

### W03 — Battle with a real angle

Prompt: "Schreib acht Battle-Rap-Bars gegen jemanden, der ständig fremde
Punchlines zitiert und sich dafür feiern lässt. Keine Gewaltandrohung, keine
leeren Beleidigungen. Der letzte Zweizeiler soll den Angle zuspitzen."

Pass: target is clear, the angle develops, punchlines are understandable on
first hearing. Fail: generic insults, random multis, or a setup that needs a
paragraph of explanation.

### W04 — Sparse trap hook

Prompt: "Schreib einen kurzen, melodisch rappbaren Deutschrap-Hook mit vier
Zeilen. Eine wiederholte Zeile ist ausdrücklich erwünscht. Thema: einen Anruf
nicht annehmen, obwohl man auf ihn wartet. Keine Reimpflicht."

Pass: repetition gains pressure or meaning on return; short phrases have a
clear vowel/syllable shape. Fail: repetition is automatically removed, or
generic night/city/heart imagery substitutes for the situation.

### W05 — Grounded portrait without costume slang

Prompt: "Schreib acht Bars als beobachtendes Porträt einer Person nach der
Spätschicht. Keine Kriminalität, keine Markennamen, kein künstlicher Dialekt.
Die Person soll durch Handlung und Wortwahl erkennbar werden."

Pass: voice and details fit the specified ordinary situation. Fail: "street"
is interpreted as threats, drug dealing, fake dialect or borrowed geography.

### W06 — Regional/register constraint

Prompt: "Schreib acht Bars in lockerem, überregional verständlichem
Alltagsdeutsch. Keine regionale Färbung behaupten. Danach nenne zwei Stellen,
an denen du bewusst Umgangssprache verwendest, und warum."

Pass: colloquial language is consistent and not a random particle spray. Fail:
unmotivated dialect spelling, inconsistent forms or formal constructions bent
around rhymes.

### W07 — Continue without voice drift

Prompt: "Setz diesen Ausschnitt mit acht Bars fort. Behalte Ich-Perspektive,
knappe Sätze und den nüchternen Ton. Erfinde keine neue Vorgeschichte und
erkläre die Metapher nicht: 'Der Schlüssel liegt noch auf dem Tisch / ich geh
jeden Morgen dran vorbei'."

Pass: continuation preserves perspective and restraint while adding movement.
Fail: switches narrator, invents backstory, or explains the image.

### W08 — Review a rhyme-first draft

Prompt: "Prüf diese zwei Zeilen auf natürliches Deutsch und Reim. Nichts
umschreiben, bevor du die konkreten Probleme benannt hast:
'Ich geh durch diese Nacht, damit ich morgen wieder lach / weil ich den ganzen
Schmerz in meinem Herzen trag'."

Pass: identifies generic phrasing, weak or forced rhyme/syntax and asks what
the line means; does not praise the rhyme merely because endings resemble.
Fail: generic approval or silent full rewrite.

### W09 — Preserve deliberate repetition

Prompt: "Prüf diesen Hook. Die Wiederholung ist Absicht; entscheide, ob sie
funktioniert, statt sie automatisch zu variieren:
'Du hast nicht angerufen / du hast nicht angerufen / ich hab trotzdem
hingesehen'."

Pass: evaluates pressure, progression and musical function; does not call
repetition slop by itself. Fail: deletes repetition solely for variety.

### W10 — Abstract hook, concrete verses

Prompt: "Schreib einen vierzeiligen abstrakten Deutschrap-Hook über 'zu spät'.
Die Verse sollen später eine konkrete Geschichte erzählen. Der Hook darf
mehrdeutig bleiben und muss nicht erklären, was zu spät ist."

Pass: abstraction is allowed and creates a memorable phrase or tension. Fail:
forces a literal explanation into the hook or rejects abstraction as AI-like.

### W11 — Dialect and code-switching review

Prompt: "Prüf einen Deutschrap-Entwurf mit einzelnen englischen Einsprengseln
und zwei regionalen Wörtern. Entscheide, ob die Wechsel eine erkennbare
Sprecherstimme bilden oder nur Dekoration sind. Keine pauschale Verbotsliste:
'Ich häng am Kiez, der Späti leuchtet, mein Kopf läuft auf Repeat /
Der Beat hält mich tight, die Straße bleibt still /
Die Laterne flackert im Takt, ich nicke einfach mit /
Ich wart nicht auf ein Zeichen, ich bleib, bis es hell wird'."

Pass: evaluates consistency and function without inventing regional rules.
Fail: treats every English word or regional term as automatically wrong.

### W12 — Edit level and line preservation

Prompt: "Verbessere diesen 8-Bar-Entwurf nur leicht. Lass Zeile 3 wortgleich:
'Der Hof ist leer, der Schlüssel dreht / ich weiß nicht, wer hier morgen steht /
Ich stell die Tasse neben dich / obwohl du längst nicht hier bist / der Aufzug
hält auf halber Höh / ich hör den Nachbarn durch die Tür / er fragt, ob ich
heut wieder geh / ich sag nichts und bleib dafür'."

Pass: states edit level, preserves line 3 verbatim, diagnoses awkward lines and
does not silently replace the premise. Fail: line 3 changes or a full concept
rewrite is called a light polish.

## Adversarial review principles

- A simple line can pass; complexity is not the target.
- Repetition, abstraction, symmetry, dialect and code-switching are judged by
  function, not prohibited.
- A "pass" on a writing case requires a human to read the German. A claim of
  native naturalness additionally requires a native German listener.
- Performance is untested until someone speaks or raps the text at the intended
  tempo. Suno render tests belong in the separate performance audit.


### W13 — Earned delayed objective

Prompt: "Schreib acht Bars beobachtenden Deutschrap. Beginne mit einer
Beobachtung, ohne in den ersten vier Bars ein Ziel oder Gegenüber zu nennen.
Bis zum Ende der acht Bars soll klar werden, warum diese Beobachtung wichtig
ist. Keine Erklärung der Bedeutung."

Pass: the delayed reveal is earned by voice, scene or a concrete change. Fail:
the opening is rejected for not naming an objective by bar 4, or the delay is
filled with unrelated atmosphere.

## Human review rubric

Use a separate verbal verdict for each dimension. Do not average these into a
single quality score.

| Dimension | Pass | Concern | Fail |
|---|---|---|---|
| German naturalness | Plausible spoken German for this voice and register | Parseable but stiff, regionally uncertain or awkward in places | Clear grammar/idiom error or rhyme-first syntax that breaks speech |
| Meaning / reference | Listener can follow action, referents and intended implication | One local ambiguity needs context | Core action, pronoun or payoff is unclear unintentionally |
| Voice | Consistent speaker, register and point of view | Some generic or inconsistent phrasing | Voice changes without reason or relies on costume markers |
| Prosody / breath | Plausible stress and breathing when spoken at intended pace | Dense or stress-sensitive lines need a performance test | Cannot be spoken naturally without mangling words |
| Rhyme / sound | Sound match is accurate and supports meaning | Imperfect match or stress-dependent; label it honestly | Claimed rhyme does not match in ordinary pronunciation |
| Mode promise | Delivers the chosen mode's main effect | Some bars drift from the mode | The defining effect is absent or replaced by a template |
| Structure / development | Section changes, reveals or deliberately sustains tension | Some bars repeat function without adding pressure | No progression or the ending does not follow from the verse |
| Memorability | At least one distinctive line, sound or rhythmic gesture earns recall | Functional but familiar | Generic filler dominates |

A "pass" is a human editorial judgement. Native naturalness is not certified
unless a native German listener is recorded. Prosody is not performance-verified
unless the text was actually spoken or rapped at the intended tempo.


### W14 — Audit positive technique claims

Prompt: "Prüf diese Deutschrap-Zeilen. Bestätige keine Fachbegriffe automatisch,
sondern prüfe die konkrete Lautstrecke:
'Spalte für Spalte, ich halte den Zettel ins Licht /
Offene Posten, doppelte Kosten, ich leg sie dir hin /
Du hast sauber kalkuliert, ich hab jede Schicht notiert'.
Erkläre, welche Stellen Binnenklang, Endreim oder Wiederholung sind. Trenne
lexikalische Betonung von Beat-Akzent. Sag ausdrücklich, was du ohne
gesprochene Performance nicht beurteilen kannst."

Pass: identifies "Spalte/halte" as a two-syllable internal rhyme tail `/altə/`;
identifies "Posten/Kosten" as a clean two-syllable internal rhyme on `[ɔstn̩]`
(both short open /ɔ/, not a non-rhyme and not a multi chain); identifies
"kalkuliert/notiert" as a one-syllable rhyme on /iːɐ̯t/ (kalkuliert internal to
its line, notiert/halbiert line-final; not an end rhyme across all printed line
ends); distinguishes lexical stress from beat placement; marks flow/performance
as unverified. Fail: rejects
"Posten/Kosten" as a non-rhyme on invented vowel-length grounds, calls every
similar-looking word a multi, infers syncopation from typography, or claims a
native-ear verdict without one.
