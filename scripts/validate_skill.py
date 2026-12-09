#!/usr/bin/env python3
"""Check this skill folder against the Agent Skills specification.

Usage:
  python validate_skill.py [skill_dir]

Stdlib only. Exit 0 = valid, 1 = problem, 2 = nothing to validate.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REF_RE = re.compile(r"(?:references|scripts|examples)/[A-Za-z0-9._/-]+")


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


def main(argv: list[str]) -> int:
    root = Path(argv[0] if argv else ".").resolve()
    skill = root if root.name != "SKILL.md" else root.parent
    path = skill / "SKILL.md"
    if not path.exists():
        print(f"no SKILL.md in {skill}", file=sys.stderr)
        return 2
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

    lines = text.count("\n") + 1
    if lines > 500:
        errors.append(f"SKILL.md is {lines} lines; keep it under 500")

    for ref in sorted(set(REF_RE.findall(body + "\n" + desc))):
        if not (skill / ref).exists():
            errors.append(f"referenced file missing: {ref}")

    for required in ("README.md", "LICENSE", "CHANGELOG.md", "AGENTS.md"):
        if not (skill / required).exists():
            errors.append(f"missing {required}")

    if errors:
        for error in errors:
            print(f"ERROR {error}")
        return 1
    print(f"{skill.name}: valid ({lines} lines, {len(desc)} char description)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
