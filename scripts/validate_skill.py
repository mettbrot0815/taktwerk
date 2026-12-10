#!/usr/bin/env python3
"""Check a skill folder against the Agent Skills specification.

Usage:
  python validate_skill.py [skill_dir] [--project]

Without --project, only the format is checked: SKILL.md, frontmatter, name and
folder agreement, description, referenced files and the line limit. With
--project, Taktwerk's own release hygiene is checked too: README, LICENSE,
CHANGELOG, AGENTS, HANDOVER, pyproject, version consistency and the genre count.

Stdlib only; Python 3.12+. Exit 0 = valid, 1 = problem, 2 = nothing to validate.
"""

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REF_RE = re.compile(
    r"(?:references|scripts|examples|tools)/[A-Za-z0-9._/-]+\.(?:md|py|txt|json|toml|ya?ml)"
)
COUNT_RE = re.compile(r"\b(\d+)\s+(?:genre\s+cards|experimental\s+recipes|recipes)\b")


def frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    block = text[3:end].strip("\n")
    data: dict[str, str] = {}
    key = None
    for line in block.splitlines():
        if line.startswith("  ") and key:
            data[key] = data.get(key, "") + " " + line.strip()
        elif ":" in line:
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip()
    return data, text[end + 4 :]


def check_skill(skill: Path, project: bool = False) -> tuple[list[str], dict]:
    """Return (errors, stats) for one skill folder."""
    path = skill / "SKILL.md"
    if not path.exists():
        return [f"no SKILL.md in {skill}"], {"lines": 0, "description": 0}
    text = path.read_text(encoding="utf-8")
    meta, body = frontmatter(text)
    errors: list[str] = []

    name = meta.get("name", "")
    if not name:
        errors.append("missing name")
    else:
        if len(name) > 64:
            errors.append(f"name longer than 64 chars ({len(name)})")
        if not NAME_RE.match(name):
            errors.append(f"name must be lowercase kebab-case, got {name!r}")
        if name != skill.name:
            errors.append(f"name {name!r} must match folder {skill.name!r}")

    desc = meta.get("description", "")
    if not desc:
        errors.append("missing description")
    elif len(desc) > 1024:
        errors.append(f"description {len(desc)} chars > 1024")

    compat = meta.get("compatibility", "")
    if len(compat) > 500:
        errors.append(f"compatibility {len(compat)} chars > 500")

    if not body.strip():
        errors.append("empty body after frontmatter")

    lines = len(text.splitlines())
    if lines > 500:
        errors.append(f"SKILL.md is {lines} lines; keep it under 500")

    for ref in sorted(set(REF_RE.findall(body + "\n" + desc))):
        if not (skill / ref).exists():
            errors.append(f"referenced file missing: {ref}")

    fm = text[3:].split("\n---", 1)[0]
    m = re.search(r'^\s+version:\s*"?([^\s"]+)', fm, re.M)
    version = m.group(1) if m else ""
    if not version:
        errors.append("missing metadata.version")

    if project:
        for required in (
            "README.md",
            "LICENSE",
            "CHANGELOG.md",
            "AGENTS.md",
            "HANDOVER.md",
            "pyproject.toml",
        ):
            if not (skill / required).exists():
                errors.append(f"missing {required}")

        changelog = skill / "CHANGELOG.md"
        if version and changelog.exists():
            entries = re.findall(r"^## (\S+)", changelog.read_text(encoding="utf-8"), re.M)
            versioned = [entry for entry in entries if entry != "Unreleased"]
            latest = versioned[0] if versioned else "?"
            if latest != version:
                errors.append(f"CHANGELOG latest {latest} != SKILL.md version {version}")

        handover = skill / "HANDOVER.md"
        if version and handover.exists():
            current = re.search(r"Version:\s*(\S+?),", handover.read_text(encoding="utf-8"))
            if not current or current.group(1) != version:
                errors.append(f"HANDOVER version != SKILL.md version {version}")

        pyproject = skill / "pyproject.toml"
        if pyproject.exists():
            data = pyproject.read_text(encoding="utf-8")
            current = re.search(r'^version\s*=\s*"([^"]+)"', data, re.M)
            if not current:
                errors.append("pyproject.toml has no version")
            elif version and current.group(1) != version:
                errors.append(f"pyproject version {current.group(1)} != SKILL.md version {version}")

        genres = skill / "references" / "genres.md"
        if genres.exists():
            cards = len(re.findall(r"^### ", genres.read_text(encoding="utf-8"), re.M))
            for doc in ("README.md", "SKILL.md", "HANDOVER.md"):
                p = skill / doc
                if not p.exists():
                    continue
                for hit in COUNT_RE.finditer(p.read_text(encoding="utf-8")):
                    if int(hit.group(1)) != cards:
                        errors.append(
                            f"{doc} says {hit.group(1)} genre cards/recipes; genres.md has {cards}"
                        )

    return errors, {"lines": lines, "description": len(desc)}


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if any(arg in ("--help", "-h") for arg in argv):
        print(__doc__.strip())
        return 0
    project = "--project" in argv
    args = [arg for arg in argv if arg not in ("--project",)]
    root = Path(args[0] if args else ".").resolve()
    skill = root if root.name != "SKILL.md" else root.parent
    if not (skill / "SKILL.md").exists():
        print(f"no SKILL.md in {skill}", file=sys.stderr)
        return 2
    errors, stats = check_skill(skill, project)
    if errors:
        for error in errors:
            print(f"ERROR {error}")
        return 1
    print(f"{skill.name}: valid ({stats['lines']} lines, {stats['description']} char description)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
