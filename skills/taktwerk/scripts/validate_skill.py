#!/usr/bin/env python3
"""Check a skill folder against the Agent Skills specification.

Usage:
  python validate_skill.py [skill_dir] [--project] [--tokens]

Without --project, only the format is checked: SKILL.md, frontmatter, name and
folder agreement, description, referenced files and the line limit. Shipped
markdown must avoid empty level-2 sections and must not name retired reference
files; shipped Python (except this validator) is checked for retired names too.
With
--project, Taktwerk's own release hygiene is checked too: README, LICENSE,
CHANGELOG, AGENTS, HANDOVER, pyproject, version consistency and the genre count.
A present metadata.manifest_sha256 in SKILL.md must match the shipped files.
--tokens additionally counts the real body tokens with tiktoken (cl100k_base
and o200k_base, CI installs it) and fails above 5,000 cl100k_base tokens.
With --project --tokens it also enforces the 6.0 whole-file budgets for
SKILL.md, every budgeted reference and the two default writing packs.

Stdlib only except the optional --tokens flag; Python 3.12+.
Exit 0 = valid, 1 = problem, 2 = nothing to validate or missing tiktoken.
"""

import re
import sys
import tempfile
from pathlib import Path

from check_update import manifest_sha256, metadata_manifest

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REF_RE = re.compile(
    r"(?:references|scripts|examples|tools)/[A-Za-z0-9._/-]+\.(?:md|py|txt|json|toml|ya?ml)"
)
COUNT_RE = re.compile(r"\b(\d+)\s+(?:genre\s+cards|experimental\s+recipes|recipes)\b")
TOKEN_LIMIT = 5000
PROJECT_SKILL_BUDGET = 3000
REFERENCE_BUDGETS = {
    "core-craft.md": 2800,
    "rap.md": 1500,
    "song.md": 1200,
    "review.md": 3000,
    "suno.md": 6500,
    "anti-slop.md": 2500,
    "genres.md": 4000,
    "lookups.md": 12000,
    "limits.md": 1800,
    "sources.md": 16500,
}
PACK_BUDGETS = {
    "default rap pack": (("core-craft.md", "rap.md"), 7500),
    "default song pack": (("core-craft.md", "song.md"), 7500),
}
RETIRED_REFERENCES = (
    "craft.md",
    "delivery.md",
    "rap-lookup.md",
    "craft-lookup.md",
    "delivery-lookup.md",
    "subagent-review.md",
    "german-rap-quality.md",
    "audit-checklist.md",
    "wortschatz.md",
    "stimmen.md",
    "style-reference.md",
    "suno-workflows.md",
    "known-issues.md",
    "scripts.md",
)
RETIRED_REF_RE = re.compile(
    r"(?<![\w-])(?:" + "|".join(re.escape(name) for name in RETIRED_REFERENCES) + r")(?![\w-])"
)


def token_counts(body: str, encoder_factory=None) -> dict[str, int]:
    """Real BPE token counts for a text, using tiktoken when not injected."""
    if encoder_factory is None:
        import tiktoken  # optional, installed in CI only

        encoder_factory = tiktoken.get_encoding
    return {name: len(encoder_factory(name).encode(body)) for name in ("cl100k_base", "o200k_base")}


def file_token_counts(skill: Path, encoder_factory=None) -> dict[str, int]:
    """Whole-file cl100k_base counts for SKILL.md and every references/*.md."""
    files = [("SKILL.md", skill / "SKILL.md")]
    ref_dir = skill / "references"
    if ref_dir.is_dir():
        files.extend((path.name, path) for path in sorted(ref_dir.glob("*.md")))
    return {
        name: token_counts(path.read_text(encoding="utf-8"), encoder_factory)["cl100k_base"]
        for name, path in files
        if path.is_file()
    }


def project_budget_errors(
    counts: dict[str, int],
    skill_budget: int = PROJECT_SKILL_BUDGET,
    reference_budgets: dict[str, int] = REFERENCE_BUDGETS,
    pack_budgets: dict[str, tuple[tuple[str, ...], int]] = PACK_BUDGETS,
) -> list[str]:
    """Return whole-file budget violations for project mode."""
    errors: list[str] = []
    skill_tokens = counts.get("SKILL.md", 0)
    if "SKILL.md" not in counts or skill_tokens > skill_budget:
        errors.append(f"SKILL.md is {skill_tokens} cl100k_base tokens; budget is {skill_budget}")
    for name, limit in reference_budgets.items():
        if name not in counts:
            errors.append(f"budgeted reference missing: references/{name}")
        elif counts[name] > limit:
            errors.append(
                f"references/{name} is {counts[name]} cl100k_base tokens; budget is {limit}"
            )
    for name, (parts, limit) in pack_budgets.items():
        total = skill_tokens + sum(counts.get(part, 0) for part in parts)
        if total > limit:
            errors.append(f"default pack {name} is {total} cl100k_base tokens; budget is {limit}")
    return errors


def metadata_version(text: str) -> str | None:
    """Direct metadata.version from YAML frontmatter, or None.

    Only a version at the metadata block's own child indent counts; a
    nested mapping's version (metadata:\\n  nested:\\n    version:) or a
    sibling block's version is not the skill version.
    """
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---"):
        return None
    end = normalized.find("\n---", 3)
    if end < 0:
        return None
    block = normalized[3:end]
    in_metadata = False
    child_indent: str | None = None
    for line in block.splitlines():
        stripped = line.lstrip(" \t")
        if not stripped:
            continue
        if stripped.startswith("#"):
            continue  # YAML comments may sit at any indentation
        indent = line[: len(line) - len(stripped)]
        if not in_metadata:
            if not indent and stripped.startswith("metadata:"):
                in_metadata = True
            continue
        if not indent:
            break
        if child_indent is None:
            child_indent = indent
        if len(indent) < len(child_indent):
            break
        if indent == child_indent and stripped.startswith("version:"):
            value = stripped[len("version:") :].strip()
            if not value or value.startswith("#"):
                return None
            if value[:1] in ('"', "'"):
                end = value.find(value[0], 1)
                token = value[1:end] if end > 0 else value[1:]
            else:
                # A plain scalar keeps its # (YAML comments need a space
                # before #): `1.2.3#x` is an invalid version token, not 1.2.3.
                token = value.split()[0]
            return token.strip("\"'") or None
    return None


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


def frontmatter_scalar_errors(text: str) -> list[str]:
    """Invalid YAML in top-level plain frontmatter scalars.

    A plain (unquoted) YAML scalar cannot contain ``: ``; strict parsers used
    by skill installers reject the whole SKILL.md. The minimal frontmatter()
    parser below accepts it, so flag it explicitly (seen in 5.25.0 with an
    unquoted ``Core scripts: ...`` compatibility value).
    """
    errors: list[str] = []
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---"):
        return errors
    end = normalized.find("\n---", 3)
    if end < 0:
        return errors
    for line in normalized[3:end].splitlines():
        if not line or line[0] in " \t#" or ":" not in line:
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if not value or value[0] in "\"'|>":
            continue
        plain = re.split(r"\s#", value, maxsplit=1)[0]
        if ": " in plain:
            errors.append(
                f"frontmatter {key.strip()}: unquoted ': ' in plain scalar (invalid YAML)"
            )
    return errors


def project_root(skill: Path) -> Path:
    """Repository root for --project, or the skill folder itself."""
    if (skill / "README.md").is_file() or skill.parent.name != "skills":
        return skill
    return skill.parent.parent


def empty_section_errors(text: str, label: str) -> list[str]:
    """Return errors for level-2 markdown sections with no body text."""
    lines = text.replace("\r\n", "\n").splitlines()
    headings: list[tuple[int, int]] = []
    for index, line in enumerate(lines):
        match = re.match(r"^(#{1,6})\s", line)
        if match:
            headings.append((index, len(match.group(1))))
    errors: list[str] = []
    for pos, (index, level) in enumerate(headings):
        if level != 2:
            continue
        end = len(lines)
        for next_index, next_level in headings[pos + 1 :]:
            if next_level <= 2:
                end = next_index
                break
        if not any(
            line.strip() and not re.match(r"^#{1,6}\s", line) for line in lines[index + 1 : end]
        ):
            errors.append(f"{label}: empty section: {lines[index].strip()}")
    return errors


def retired_reference_errors(text: str, label: str) -> list[str]:
    """Return deduplicated errors for retired reference filenames in text."""
    seen: list[str] = []
    for match in RETIRED_REF_RE.finditer(text):
        name = match.group(0)
        if name not in seen:
            seen.append(name)
    return [f"{label}: retired reference mentioned: {name}" for name in seen]


def check_skill(skill: Path, project: bool = False) -> tuple[list[str], dict]:
    """Return (errors, stats) for one skill folder."""
    path = skill / "SKILL.md"
    if not path.exists():
        return [f"no SKILL.md in {skill}"], {
            "lines": 0,
            "description": 0,
            "tokens_est": 0,
            "warnings": [],
        }
    text = path.read_text(encoding="utf-8")
    meta, body = frontmatter(text)
    errors: list[str] = frontmatter_scalar_errors(text)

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
    elif re.search(r"<[^>]+>", desc):
        errors.append("description must not contain XML tags")

    compat = meta.get("compatibility", "")
    if len(compat) > 500:
        errors.append(f"compatibility {len(compat)} chars > 500")

    if not body.strip():
        errors.append("empty body after frontmatter")

    lines = len(text.splitlines())
    if lines > 500:
        errors.append(f"SKILL.md is {lines} lines; keep it under 500")
    # Rough token estimate (~3.85 chars/token for mixed German/English prose).
    # The Agent Skills specification recommends <500 lines and <~5,000
    # instruction tokens. This local hint undercounted German compounds:
    # measured 2026-12-22, 27,374 chars gave 6,844 with chars/4 against
    # 7,008 cl100k_base and 6,940 o200k_base; 2026-12-23, 17,206 chars gave
    # 4,301 vs 4,484 cl100k_base (0.26 tokens/char). CI runs `--tokens` with
    # tiktoken to measure real BPE tokens and fails above 5,000 cl100k_base.
    # Warn past the recommendation here; error only past the 8,000 project cap
    # so the line limit stays the binding stdlib guardrail.
    token_estimate = int(len(body) * 0.26)
    warnings: list[str] = []
    if token_estimate > 8000:
        errors.append(
            f"SKILL.md body is ~{token_estimate} tokens (chars/4 est.); keep it under ~8,000"
        )
    elif token_estimate > 5000:
        warnings.append(
            f"SKILL.md body is ~{token_estimate} tokens (chars/4 est.); the spec recommends "
            "under ~5,000 - move detail to references/ if this grows"
        )

    for ref in sorted(set(REF_RE.findall(body + "\n" + desc))):
        if not (skill / ref).exists():
            errors.append(f"referenced file missing: {ref}")
    # References may legitimately name repo-only fixtures (examples/ is not
    # shipped since 5.23.0), so link honesty inside references/ is a project
    # check, not a package-format check.
    references_dir = skill / "references"
    if project and references_dir.is_dir():
        repo = project_root(skill)
        for ref_file in sorted(references_dir.rglob("*.md")):
            for ref in sorted(set(REF_RE.findall(ref_file.read_text(encoding="utf-8")))):
                if not (skill / ref).exists() and not (repo / ref).exists():
                    errors.append(f"{ref_file.name}: referenced file missing: {ref}")
    if references_dir.is_dir():
        # A reference file that no SKILL.md index bullet names is invisible to
        # the agent even though it ships. Require every top-level reference to
        # appear in backticks on a bullet line of the loaded body.
        index_lines = [line for line in body.splitlines() if line.startswith("- ")]
        for ref_file in sorted(references_dir.glob("*.md")):
            marker = f"`{ref_file.name}`"
            if not any(marker in line for line in index_lines):
                errors.append(f"reference not listed in SKILL.md index: references/{ref_file.name}")

    for doc in sorted({skill / "SKILL.md", *skill.rglob("*.md")}):
        if doc.is_file():
            label = doc.relative_to(skill).as_posix()
            errors.extend(empty_section_errors(doc.read_text(encoding="utf-8"), label))
    validator = skill / "scripts" / "validate_skill.py"
    for doc in sorted({skill / "SKILL.md", *skill.rglob("*.md"), *skill.rglob("*.py")}):
        if doc.is_file() and doc != validator:
            label = doc.relative_to(skill).as_posix()
            errors.extend(retired_reference_errors(doc.read_text(encoding="utf-8"), label))

    version = metadata_version(text) or ""
    if not version:
        errors.append("missing metadata.version")

    manifest = metadata_manifest(text)
    if manifest is not None:
        try:
            expected_manifest = manifest_sha256(skill)
        except OSError:
            expected_manifest = ""
        if expected_manifest != manifest:
            errors.append("metadata.manifest_sha256 does not match the shipped files")

    if project:
        # The shipped skill lives in skills/taktwerk/; its project documents
        # (README, CHANGELOG, HANDOVER, pyproject) live at the repository root.
        repo = project_root(skill)
        for required in (
            "README.md",
            "LICENSE",
            "CHANGELOG.md",
            "AGENTS.md",
            "HANDOVER.md",
            "pyproject.toml",
        ):
            if (repo / required).exists():
                continue
            if required == "LICENSE" and (skill / required).exists():
                continue
            errors.append(f"missing {required}")

        changelog = repo / "CHANGELOG.md"
        if version and changelog.exists():
            entries = re.findall(r"^## (\S+)", changelog.read_text(encoding="utf-8"), re.M)
            versioned = [entry for entry in entries if entry != "Unreleased"]
            latest = versioned[0] if versioned else "?"
            if latest != version:
                errors.append(f"CHANGELOG latest {latest} != SKILL.md version {version}")

        handover = repo / "HANDOVER.md"
        if version and handover.exists():
            current = re.search(r"Version:\s*(\S+?),", handover.read_text(encoding="utf-8"))
            if not current or current.group(1) != version:
                errors.append(f"HANDOVER version != SKILL.md version {version}")

        pyproject = repo / "pyproject.toml"
        if pyproject.exists():
            data = pyproject.read_text(encoding="utf-8")
            current = re.search(r'^version\s*=\s*"([^"]+)"', data, re.M)
            if not current:
                errors.append("pyproject.toml has no version")
            elif version and current.group(1) != version:
                errors.append(f"pyproject version {current.group(1)} != SKILL.md version {version}")

        # Active install guides and README release pointers must follow the
        # canonical skill version. Historical mentions in CHANGELOG/HANDOVER are
        # deliberately not scanned.
        active_refs = (
            ("README.md", repo / "README.md"),
            ("PACKAGE-README.md", skill / "PACKAGE-README.md"),
            ("TESTING.md", skill / "TESTING.md"),
        )
        for label, path in active_refs:
            if not version or not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            for tag in sorted(set(re.findall(r"@v(\d+\.\d+\.\d+)", text))):
                if tag != version:
                    errors.append(f"{label}: install tag v{tag} != SKILL.md version {version}")
            if label == "README.md":
                for tag in sorted(set(re.findall(r"/releases/tag/v(\d+\.\d+\.\d+)", text))):
                    if tag != version:
                        errors.append(
                            f"README.md: release link v{tag} != SKILL.md version {version}"
                        )
                for tag in sorted(set(re.findall(r"taktwerk-(\d+\.\d+\.\d+)\.zip", text))):
                    if tag != version:
                        errors.append(
                            f"README.md: attestation asset {tag} != SKILL.md version {version}"
                        )

        genres = skill / "references" / "genres.md"
        if genres.exists():
            cards = len(re.findall(r"^### ", genres.read_text(encoding="utf-8"), re.M))
            for doc in ("README.md", "SKILL.md", "HANDOVER.md"):
                p = repo / doc if doc == "README.md" else skill / doc
                if not p.exists():
                    continue
                for hit in COUNT_RE.finditer(p.read_text(encoding="utf-8")):
                    if int(hit.group(1)) != cards:
                        errors.append(
                            f"{doc} says {hit.group(1)} genre cards/recipes; genres.md has {cards}"
                        )

    return errors, {
        "lines": lines,
        "description": len(desc),
        "tokens_est": token_estimate,
        "warnings": warnings,
    }


def _skill_text(name: str = "taktwerk", version: str = '"1.0.0"', extra: str = "") -> str:
    return (
        "---\n"
        f"name: {name}\n"
        "description: a test skill for validation checks\n"
        "metadata:\n"
        f"  version: {version}\n"
        "---\n"
        f"Body text. {extra}\n"
    )


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        def make(folder: str, text: str) -> Path:
            skill = root / folder
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(text, encoding="utf-8")
            return skill

        good = make("taktwerk", _skill_text())
        errors, _ = check_skill(good)
        assert not errors, errors
        wrong_name = make("other-name", _skill_text())
        assert any("must match folder" in e for e in check_skill(wrong_name)[0])
        # A version-looking line in the body must not mask a missing frontmatter
        # version (frontmatter here has no closing fence at all).
        unclosed = make(
            "unclosed",
            '# No frontmatter\n\nmetadata:\n  version: "9.9.9"\n\nBody.\n',
        )
        unclosed_errors = check_skill(unclosed)[0]
        assert any("missing metadata.version" in e for e in unclosed_errors), unclosed_errors
        wrong_key = make(
            "wrongkey",
            "---\nname: wrongkey\ndescription: a test skill\n"
            'other:\n  version: "9.9.9"\n---\nBody.\n',
        )
        assert any("missing metadata.version" in e for e in check_skill(wrong_key)[0]), check_skill(
            wrong_key
        )[0]
        # A nested mapping's version is not metadata.version.
        nested = make(
            "nestedver",
            "---\nname: nestedver\ndescription: a test skill\n"
            'metadata:\n  nested:\n    version: "9.9.9"\n---\nBody.\n',
        )
        assert any("missing metadata.version" in e for e in check_skill(nested)[0]), check_skill(
            nested
        )[0]
        # A sibling block's version before the real one must not win.
        sibling = make(
            "siblingver",
            "---\nname: siblingver\ndescription: a test skill\n"
            'other:\n  version: "9.9.9"\nmetadata:\n  version: "1.2.3"\n---\nBody.\n',
        )
        assert metadata_version((sibling / "SKILL.md").read_text(encoding="utf-8")) == "1.2.3"
        assert not any("missing metadata.version" in e for e in check_skill(sibling)[0]), (
            check_skill(sibling)[0]
        )
        # YAML comments at any indentation must not break the block scan.
        commented = make(
            "commentver",
            "---\nname: commentver\ndescription: a test skill\n"
            "metadata:\n    # deep comment\n  author: x\n # shallow\n"
            '  version: "1.2.3"\n---\nBody.\n',
        )
        assert metadata_version((commented / "SKILL.md").read_text(encoding="utf-8")) == "1.2.3"
        assert not any("missing metadata.version" in e for e in check_skill(commented)[0]), (
            check_skill(commented)[0]
        )
        xml = make(
            "xmlskill",
            _skill_text(name="xmlskill").replace(
                "a test skill for validation checks", "has <xml> tag"
            ),
        )
        assert any("XML" in e for e in check_skill(xml)[0])
        # Plain YAML scalars cannot contain ': '; strict installers reject the
        # whole SKILL.md (5.25.0 regression). Quoted values stay valid.
        bad_compat = make(
            "badcompat",
            "---\nname: badcompat\ndescription: a test skill\n"
            "compatibility: Python 3.12+. Core scripts: Windows official\n"
            'metadata:\n  version: "1.2.3"\n---\nBody.\n',
        )
        assert any("invalid YAML" in e for e in check_skill(bad_compat)[0]), check_skill(
            bad_compat
        )[0]
        quoted_compat = make(
            "quotedcompat",
            "---\nname: quotedcompat\ndescription: a test skill\n"
            'compatibility: "Python 3.12+. Core scripts: Windows official"\n'
            'metadata:\n  version: "1.2.3"\n---\nBody.\n',
        )
        assert not any("invalid YAML" in e for e in check_skill(quoted_compat)[0]), check_skill(
            quoted_compat
        )[0]
        missing_ref = make(
            "refskill", _skill_text(name="refskill", extra="See references/nope.md.")
        )
        assert any("referenced file missing" in e for e in check_skill(missing_ref)[0])
        # A present shipped-files manifest must match the files in the folder.
        manifest_skill = make("manifest", _skill_text(name="manifest"))
        (manifest_skill / "scripts").mkdir()
        (manifest_skill / "scripts" / "note.py").write_text("x = 1\n", encoding="utf-8")
        digest = manifest_sha256(manifest_skill)
        (manifest_skill / "SKILL.md").write_text(
            _skill_text(name="manifest").replace(
                '  version: "1.0.0"\n',
                f'  version: "1.0.0"\n  manifest_sha256: "{digest}"\n',
            ),
            encoding="utf-8",
        )
        assert not check_skill(manifest_skill)[0], check_skill(manifest_skill)[0]
        (manifest_skill / "scripts" / "note.py").write_text("x = 2\n", encoding="utf-8")
        assert any("manifest_sha256" in e for e in check_skill(manifest_skill)[0]), check_skill(
            manifest_skill
        )[0]
        # Token budget: warn past the spec's ~5,000 recommendation, error
        # only past the 8,000 project cap (0.26 tokens/char estimate).
        assert not check_skill(good)[1].get("warnings")
        warn_skill = make("warnskill", _skill_text(name="warnskill", extra="word " * 5000))
        warn_errors, warn_stats = check_skill(warn_skill)
        assert not warn_errors, warn_errors
        assert warn_stats["tokens_est"] > 5000, warn_stats
        assert any("5,000" in w for w in warn_stats.get("warnings", [])), warn_stats

        class _FakeEncoder:
            def encode(self, text: str) -> list[str]:
                return list(text)

        counts = token_counts("abcd", lambda name: _FakeEncoder())
        assert counts == {"cl100k_base": 4, "o200k_base": 4}, counts
        assert TOKEN_LIMIT == 5000
        # Rough estimate differs from a real BPE count; --tokens reports both.
        assert callable(token_counts)
        # Project token budgets (6.0 speed restructure).
        assert PROJECT_SKILL_BUDGET == 3000
        assert sum(REFERENCE_BUDGETS.values()) + PROJECT_SKILL_BUDGET == 54800
        assert PACK_BUDGETS["default rap pack"] == (("core-craft.md", "rap.md"), 7500)
        at_budget = {"SKILL.md": PROJECT_SKILL_BUDGET, **REFERENCE_BUDGETS}
        assert project_budget_errors(at_budget) == []
        over_skill = dict(at_budget, **{"SKILL.md": 3001})
        assert any(
            "SKILL.md is 3001 cl100k_base tokens; budget is 3000" in e
            for e in project_budget_errors(over_skill)
        )
        over_ref = dict(at_budget, **{"rap.md": 1501})
        assert any(
            "references/rap.md is 1501 cl100k_base tokens; budget is 1500" in e
            for e in project_budget_errors(over_ref)
        )
        missing = dict(at_budget)
        missing.pop("song.md")
        assert any(
            "budgeted reference missing: references/song.md" in e
            for e in project_budget_errors(missing)
        )
        pack_over = project_budget_errors(
            {"SKILL.md": 10, "core-craft.md": 5, "rap.md": 5},
            skill_budget=10,
            reference_budgets={"core-craft.md": 5, "rap.md": 5},
            pack_budgets={"default rap pack": (("core-craft.md", "rap.md"), 19)},
        )
        assert any(
            "default pack default rap pack is 20 cl100k_base tokens; budget is 19" in e
            for e in pack_over
        ), pack_over
        budget_skill = make("budgetskill", "abcd")
        (budget_skill / "references").mkdir()
        (budget_skill / "references" / "core-craft.md").write_text("abc", encoding="utf-8")
        assert file_token_counts(budget_skill, lambda name: _FakeEncoder()) == {
            "SKILL.md": 4,
            "core-craft.md": 3,
        }
        big_skill = make("bigskill", _skill_text(name="bigskill", extra="word " * 8000))
        big_errors, big_stats = check_skill(big_skill)
        assert big_stats["tokens_est"] > 8000, big_stats
        assert any("8,000" in e for e in big_errors), big_errors
        ref_in_reference = make(
            "refskill2",
            _skill_text(name="refskill2", extra="\n- `guide.md` — guide."),
        )
        refs = ref_in_reference / "references"
        refs.mkdir()
        (refs / "guide.md").write_text("See scripts/nope.py for details.\n", encoding="utf-8")
        assert not check_skill(ref_in_reference)[0]  # package mode: repo-only refs allowed
        for required in ("README.md", "LICENSE", "CHANGELOG.md", "AGENTS.md", "HANDOVER.md"):
            (ref_in_reference / required).write_text("", encoding="utf-8")
        (ref_in_reference / "CHANGELOG.md").write_text("## 1.0.0\n", encoding="utf-8")
        (ref_in_reference / "HANDOVER.md").write_text("Version: 1.0.0, test\n", encoding="utf-8")
        (ref_in_reference / "pyproject.toml").write_text(
            '[project]\nname = "x"\nversion = "1.0.0"\n', encoding="utf-8"
        )
        assert any(
            "guide.md: referenced file missing" in e
            for e in check_skill(ref_in_reference, project=True)[0]
        )
        # Project mode: genre count in README must match genres.md cards.
        project = make(
            "projskill",
            _skill_text(name="projskill", extra="\n- `genres.md` — genres."),
        )
        for required in ("README.md", "LICENSE", "CHANGELOG.md", "AGENTS.md", "HANDOVER.md"):
            (project / required).write_text("", encoding="utf-8")
        (project / "README.md").write_text("This pack has 2 genre cards.\n", encoding="utf-8")
        (project / "CHANGELOG.md").write_text("## 1.0.0\n\n- first\n", encoding="utf-8")
        (project / "HANDOVER.md").write_text("Version: 1.0.0, test\n", encoding="utf-8")
        (project / "pyproject.toml").write_text(
            '[project]\nname = "x"\nversion = "1.0.0"\n', encoding="utf-8"
        )
        (refs := project / "references").mkdir(exist_ok=True)
        (refs / "genres.md").write_text("# Genres\n\n### One\n", encoding="utf-8")
        project_errors = check_skill(project, project=True)[0]
        assert any("genre cards" in e for e in project_errors), project_errors
        # Every shipped reference must be listed in the SKILL.md index; a
        # forgotten entry must fail validation instead of silently shipping.
        index_skill = make(
            "indexskill",
            _skill_text(name="indexskill", extra="\n- `alpha.md` — indexed."),
        )
        index_refs = index_skill / "references"
        index_refs.mkdir()
        (index_refs / "alpha.md").write_text("indexed\n", encoding="utf-8")
        (index_refs / "beta.md").write_text("forgotten\n", encoding="utf-8")
        index_errors = check_skill(index_skill)[0]
        assert any("beta.md" in e and "not listed" in e for e in index_errors), index_errors
        assert not any("alpha.md" in e for e in index_errors), index_errors
        (index_skill / "SKILL.md").write_text(
            _skill_text(
                name="indexskill",
                extra="\n- `alpha.md` — indexed.\n- `beta.md` — indexed.",
            ),
            encoding="utf-8",
        )
        assert not check_skill(index_skill)[0], check_skill(index_skill)[0]
        # Guards: empty level-2 sections and retired reference filenames.
        guard = make(
            "guardskill",
            _skill_text(name="guardskill", extra="\n- `alpha.md` — indexed."),
        )
        guard_refs = guard / "references"
        guard_refs.mkdir()
        guard_ref = guard_refs / "alpha.md"
        guard_ref.write_text("# Alpha\n\n## One\n\nbody\n", encoding="utf-8")
        assert not check_skill(guard)[0], check_skill(guard)[0]
        guard_ref.write_text("# Alpha\n\n## One\n\n## Two\n\nbody\n", encoding="utf-8")
        guard_errors = check_skill(guard)[0]
        assert any("alpha.md: empty section: ## One" in e for e in guard_errors), guard_errors
        guard_ref.write_text(
            "# Alpha\n\n## One\n\nbody mentions old craft.md and core-craft.md.\n",
            encoding="utf-8",
        )
        guard_errors = check_skill(guard)[0]
        assert any("retired reference mentioned: craft.md" in e for e in guard_errors), guard_errors
        assert not any("core-craft.md" in e for e in guard_errors), guard_errors
        assert retired_reference_errors("See references/known-issues.md", "x") == [
            "x: retired reference mentioned: known-issues.md"
        ]
        # Project mode: active install pins and README release refs must match
        # the canonical SKILL.md version, so a stale release pin fails CI.
        stale = make("staleskill", _skill_text(name="staleskill"))
        for required in ("LICENSE", "AGENTS.md"):
            (stale / required).write_text("", encoding="utf-8")
        (stale / "README.md").write_text(
            "npx skills add example/taktwerk@v0.9.9 --global\n"
            "Current: [v0.9.8](https://github.com/example/taktwerk/releases/tag/v0.9.8)\n"
            "gh attestation verify taktwerk-0.9.7.zip --repo example/taktwerk\n",
            encoding="utf-8",
        )
        (stale / "CHANGELOG.md").write_text("## 1.0.0\n\n- first\n", encoding="utf-8")
        (stale / "HANDOVER.md").write_text("Version: 1.0.0, test\n", encoding="utf-8")
        (stale / "pyproject.toml").write_text(
            '[project]\nname = "x"\nversion = "1.0.0"\n', encoding="utf-8"
        )
        (stale / "PACKAGE-README.md").write_text("npx skills add x@v0.9.6\n", encoding="utf-8")
        (stale / "TESTING.md").write_text("npx skills add x@v0.9.5\n", encoding="utf-8")
        stale_errors = check_skill(stale, project=True)[0]
        assert any("README.md: install tag v0.9.9" in e for e in stale_errors), stale_errors
        assert any("README.md: release link v0.9.8" in e for e in stale_errors), stale_errors
        assert any("README.md: attestation asset 0.9.7" in e for e in stale_errors), stale_errors
        assert any("PACKAGE-README.md: install tag v0.9.6" in e for e in stale_errors), stale_errors
        assert any("TESTING.md: install tag v0.9.5" in e for e in stale_errors), stale_errors
    print("self-test ok")
    return 0


def main(argv: list[str]) -> int:
    if sys.version_info < (3, 12):
        print(
            "Python 3.12+ required (found "
            f"{sys.version.split()[0]}); run scripts/doctor.py for the full report",
            file=sys.stderr,
        )
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if any(arg in ("--help", "-h") for arg in argv):
        print(__doc__.strip())
        return 0
    if "--self-test" in argv:
        return self_test()
    project = "--project" in argv
    check_tokens = "--tokens" in argv
    args = [arg for arg in argv if arg not in ("--project", "--tokens")]
    if len(args) > 1:
        print("usage: validate_skill.py [skill_dir] [--project] [--tokens]", file=sys.stderr)
        return 2
    root = Path(args[0] if args else ".").resolve()
    skill = root if root.name != "SKILL.md" else root.parent
    if not (skill / "SKILL.md").exists():
        print(f"no SKILL.md in {skill}", file=sys.stderr)
        return 2
    errors, stats = check_skill(skill, project)
    for warning in stats.get("warnings", []):
        print(f"WARN {warning}")
    if errors:
        for error in errors:
            print(f"ERROR {error}")
        return 1
    print(
        f"{skill.name}: valid ({stats['lines']} lines, {stats['description']} char description, "
        f"~{stats.get('tokens_est', 0)} tokens est)"
    )
    if project and not check_tokens:
        print("budgets: skipped (pass --tokens)")
    if check_tokens:
        _, body = frontmatter((skill / "SKILL.md").read_text(encoding="utf-8"))
        try:
            counts = token_counts(body)
        except ImportError:
            print(
                "ERROR --tokens needs tiktoken (pip install tiktoken); core format check passed",
                file=sys.stderr,
            )
            return 2
        print(
            f"tokens: cl100k_base {counts['cl100k_base']} / o200k_base {counts['o200k_base']} "
            f"(limit {TOKEN_LIMIT} cl100k_base)"
        )
        if 4700 < counts["cl100k_base"] <= TOKEN_LIMIT:
            print(
                f"warning: only {TOKEN_LIMIT - counts['cl100k_base']} tokens below the "
                f"{TOKEN_LIMIT} limit; trim toward 4,500 for headroom"
            )
        if counts["cl100k_base"] > TOKEN_LIMIT:
            print(
                f"ERROR SKILL.md body is {counts['cl100k_base']} cl100k_base tokens; "
                f"limit is {TOKEN_LIMIT}"
            )
            return 1
        if project:
            whole = file_token_counts(skill)
            budget_errors = project_budget_errors(whole)
            skill_tokens = whole.get("SKILL.md", 0)
            rap_pack = skill_tokens + whole.get("core-craft.md", 0) + whole.get("rap.md", 0)
            song_pack = skill_tokens + whole.get("core-craft.md", 0) + whole.get("song.md", 0)
            print(
                f"budgets: SKILL.md {skill_tokens}/{PROJECT_SKILL_BUDGET} cl100k_base; "
                f"default rap pack {rap_pack}/{PACK_BUDGETS['default rap pack'][1]}; "
                f"default song pack {song_pack}/{PACK_BUDGETS['default song pack'][1]}"
            )
            for error in budget_errors:
                print(f"ERROR {error}")
            if budget_errors:
                return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
