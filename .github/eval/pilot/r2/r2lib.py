"""Shared helpers for the round-2 blind test.

Standard library only. Maintainer tooling: not packaged, not imported by the
skill. Everything that touches the listener files is deterministic so the key,
the packs and the decode can be rebuilt from the same seed and samples.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from datetime import datetime, timezone
from pathlib import Path

CASES = ("B01", "B02", "B03", "B04", "B05")
LABELS = {
    "B01": "Storytelling, 16 Bars",
    "B02": "Technischer Boom-Bap, 8 Bars",
    "B03": "Battle, 8 Bars",
    "B04": "Trap-Hook, 4 Zeilen",
    "B05": "Porträt nach der Frühschicht, 8 Bars",
}
EXPECTED_LINES = {"B01": 16, "B02": 8, "B03": 8, "B04": 4, "B05": 8}
LISTENERS = ("T04", "T05", "T06")
BRIEF_ORDER = {
    "T04": ("B01", "B02", "B03", "B04", "B05"),
    "T05": ("B03", "B04", "B05", "B01", "B02"),
    "T06": ("B05", "B01", "B02", "B03", "B04"),
}
ANSWER_HEADER = "## Deine Antwort"


def normalise(text: str) -> str:
    """Normalise line endings and trailing blanks before hashing."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    while lines and not lines[0]:
        lines.pop(0)
    return "\n".join(lines) + "\n"


def sha256_text(text: str) -> str:
    return hashlib.sha256(normalise(text).encode("utf-8")).hexdigest().upper()


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def split_pack(text: str) -> tuple[str, str]:
    """Return (stimuli, answer) and require exactly one answer heading."""
    text = normalise(text)
    count = text.count(ANSWER_HEADER)
    if count != 1:
        raise ValueError(f"expected exactly one '{ANSWER_HEADER}', found {count}")
    stimuli, answer = text.split(ANSWER_HEADER, 1)
    return stimuli, ANSWER_HEADER + answer


def answer_block(listener: str, cases=CASES) -> str:
    lines = [
        "",
        "Nur hier ausfüllen: pro Aufgabe `A` oder `B`. Sonst nichts ändern.",
        "",
        f"Listener: {listener}",
        "",
    ]
    for case in cases:
        lines += [f"{case}: _", f"{case} conf: _", f"{case} reason:", ""]
    return "\n".join(lines)


def build_pack(
    listener: str,
    order,
    briefs: dict[str, str],
    assignment: dict[str, dict[str, str]],
    clean: dict[str, str],
) -> tuple[str, str]:
    out = [
        f"# {listener} - Blind A/B, Runde 2",
        "",
        '**Bitte nur den Abschnitt "Deine Antwort" ganz am Ende ausfüllen und die',
        "Datei genau so zurückschicken. Nichts anderes ändern, nichts umbenennen.**",
        "",
        "Fünf kurze Rap-Aufgaben. Zu jeder Aufgabe haben zwei Autor:innen je drei",
        "Versionen geschrieben, gezeigt als Set A und Set B. Die Reihenfolge innerhalb",
        "eines Sets ist zufällig. Wähle pro Aufgabe das Set, das du lieber selbst",
        "geschrieben hättest. Ein Unentschieden gibt es nicht.",
        "",
        "Du liest nur Text: kein Beat, keine Aufnahme. Bewerte, was auf der Seite steht.",
        "Wenn du magst, gib pro Aufgabe eine Sicherheit von 1 (geraten) bis 3 (klar)",
        "und einen Satz zur schwächsten Zeile an. Die Wahl zählt, nicht die Begründung.",
        "",
        "Bitte vorab bestätigen: Deutsch ist deine Mutter- oder nahezu Muttersprache,",
        "du kennst die Texte nicht, du arbeitest allein, du fragst keine KI und du",
        "sprichst mit niemandem über die Auswahl, bis alle drei zurück sind.",
        "",
    ]
    for case in order:
        out += [f"## {case} - {LABELS[case]}", "", f"**Brief:** {briefs[case]}", ""]
        for side in ("A", "B"):
            out += [f"### Set {side}", ""]
            tags = assignment[case][f"set_{side.lower()}_tags"]
            for index, tag in enumerate(tags, 1):
                out += [f"#### Take {index}", "", clean[tag].strip(), ""]
    stimuli = "\n".join(out).rstrip() + "\n"
    return stimuli + "\n" + ANSWER_HEADER + "\n" + answer_block(listener), stimuli


def assign_sides(rng: random.Random, cases=CASES, listeners=LISTENERS) -> dict:
    """Balanced draw: every brief 2/1, every listener 2/3 or 3/2, overall 7/8."""
    for _ in range(100_000):
        sides: dict[str, dict[str, str]] = {}
        for case in cases:
            count = rng.choice((1, 2))
            skill_first = set(rng.sample(list(listeners), count))
            sides[case] = {x: ("A" if x in skill_first else "B") for x in listeners}
        totals = {x: sum(1 for c in cases if sides[c][x] == "A") for x in listeners}
        first = sum(1 for c in cases for x in listeners if sides[c][x] == "A")
        if first in (7, 8) and all(2 <= totals[x] <= 3 for x in listeners):
            return sides
    raise RuntimeError("no balanced assignment found; widen the constraints")


def build_key(
    seed: int,
    briefs: dict[str, str],
    model: str,
    skill_commit: str,
    listeners=LISTENERS,
    rng: random.Random | None = None,
) -> dict:
    rng = rng or random.Random(seed)
    sides = assign_sides(rng, listeners=listeners)
    key = {
        "round": 2,
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "seed": seed,
        "model": model,
        "skill_commit": skill_commit,
        "briefs": briefs,
        "brief_order": {x: list(BRIEF_ORDER[x]) for x in listeners},
        "listeners": {},
    }
    for listener in listeners:
        per_listener = {}
        for case in CASES:
            skill_is_a = sides[case][listener] == "A"
            skill_tags = [f"{case}-A{n}" for n in (1, 2, 3)]
            baseline_tags = [f"{case}-B{n}" for n in (1, 2, 3)]
            rng.shuffle(skill_tags)
            rng.shuffle(baseline_tags)
            per_listener[case] = {
                "set_a_arm": "A" if skill_is_a else "B",
                "set_b_arm": "B" if skill_is_a else "A",
                "set_a_tags": skill_tags if skill_is_a else baseline_tags,
                "set_b_tags": baseline_tags if skill_is_a else skill_tags,
            }
        key["listeners"][listener] = per_listener
    return key


CHOICE_RE = re.compile(r"^(B0[1-5]):\s*(.*?)\s*$")
CONF_RE = re.compile(r"^(B0[1-5]) conf:\s*(.*?)\s*$")
REASON_RE = re.compile(r"^(B0[1-5]) reason:\s*(.*?)\s*$")
DECOR = str.maketrans("", "", "`*_ ")


def parse_answer(text: str) -> dict:
    """Parse the answer block. Strict on choices, tolerant elsewhere.

    Classification is by content, not by heading count alone:
    - one heading with a non-empty prefix  -> a returned pack file;
    - one heading with an empty prefix, or no heading -> answer-only text;
    - more than one heading -> ``ambiguous`` (always refused by the decode,
      even with the answer-only flag: a tampered file must not downgrade
      itself into the exception path).
    Confidence annotations and trailing notes are warnings, not fatal;
    an invalid or duplicate *choice* stays a problem.
    """
    normalised = normalise(text)
    parts = normalised.split(ANSWER_HEADER)
    problems: list[str] = []
    if len(parts) == 2:
        prefix, body = parts
        mode = "answer-only" if not prefix.strip() else "file"
        answer = ANSWER_HEADER + body
    elif len(parts) == 1:
        body = parts[0]
        mode = "answer-only"
        answer = body
    else:
        body = parts[1]
        mode = "ambiguous"
        problems.append("multiple answer headings")
        answer = ANSWER_HEADER + body
    listener = None
    match = re.search(r"^Listener:\s*(\S+)\s*$", answer, flags=re.M)
    if match:
        listener = match.group(1).strip()
    choices: dict[str, str] = {}
    confidence: dict[str, int] = {}
    reasons: dict[str, str] = {}
    warnings: list[str] = []
    current_reason: str | None = None
    for line in answer.splitlines():
        line = line.strip()
        if not line:
            continue
        m = CHOICE_RE.match(line)
        if m:
            current_reason = None
            raw_value = m.group(2).strip().strip("*_` ")
            picked = re.match(r"([AB])\b", raw_value.upper())
            value = raw_value.translate(DECOR).upper()
            if picked and (len(value) == 1 or not value[1:2].isalpha()):
                if m.group(1) in choices:
                    problems.append(f"duplicate choice for {m.group(1)}")
                choices[m.group(1)] = picked.group(1)
            elif value not in ("", "_"):
                problems.append(f"{m.group(1)}: not A or B: {m.group(2)!r}")
            continue
        m = CONF_RE.match(line)
        if m:
            current_reason = None
            raw_value = m.group(2).strip().strip("*_` ")
            picked = re.match(r"([123])\b", raw_value)
            if picked:
                if m.group(1) in confidence:
                    warnings.append(f"duplicate confidence for {m.group(1)}; last one wins")
                confidence[m.group(1)] = int(picked.group(1))
            elif raw_value not in ("", "_"):
                warnings.append(f"{m.group(1)} conf: not 1-3: {m.group(2)!r} (ignored)")
            continue
        m = REASON_RE.match(line)
        if m:
            current_reason = m.group(1)
            value = m.group(2).strip()
            if value and value != "_":
                reasons[m.group(1)] = value
            continue
        if current_reason and not line.startswith("Listener:"):
            existing = reasons.get(current_reason, "")
            reasons[current_reason] = f"{existing} {line}".strip()
    return {
        "listener": listener,
        "mode": mode,
        "choices": choices,
        "confidence": confidence,
        "reasons": reasons,
        "problems": problems,
        "warnings": warnings,
    }


def binom_upper(k: int, n: int, p: float = 0.5) -> float:
    if k <= 0:
        return 1.0
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


def wilson(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    phat = k / n
    denom = 1 + z * z / n
    centre = (phat + z * z / (2 * n)) / denom
    half = z * math.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def band(total: int) -> str:
    if total >= 12:
        return "directional signal for the skill"
    if total >= 9:
        return "inconclusive"
    return "no superiority claim"
