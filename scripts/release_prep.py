#!/usr/bin/env python3
"""Prepare or check Taktwerk release version pins and shipped-file manifest.

Usage:
  python scripts/release_prep.py --version X.Y.Z
  python scripts/release_prep.py --check
  python scripts/release_prep.py --self-test

`--version X.Y.Z` updates every active version pin (SKILL.md metadata.version,
pyproject.toml, README install/release/attestation pointers, PACKAGE-README.md,
TESTING.md, HANDOVER.md) and recomputes metadata.manifest_sha256. The target
CHANGELOG.md section must already exist so release notes stay human-written.
`--check` verifies all active pins and the shipped-file manifest agree.
Stdlib only; Python 3.12+. This is a maintainer script (not shipped).
"""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SKILL_REL = Path("skills/taktwerk")
VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
CHANGELOG_HEADING_RE = re.compile(r"^## (\d+\.\d+\.\d+)(?: - [^\n]*)?$", re.M)
README_TAG_RE = re.compile(r"@v(\d+\.\d+\.\d+)")
README_LABEL_RE = re.compile(r"\[`?v(\d+\.\d+\.\d+)`?\]")
README_LINK_RE = re.compile(r"/releases/tag/v(\d+\.\d+\.\d+)")
README_ASSET_RE = re.compile(r"taktwerk-(\d+\.\d+\.\d+)\.zip")
HANDOVER_RE = re.compile(r"\bVersion:\s*(\d+\.\d+\.\d+),")


def _load_check_update(repo: Path) -> Any:
    """Load the repository manifest helper (falling back to this checkout)."""
    path = repo / SKILL_REL / "scripts" / "check_update.py"
    if not path.is_file():
        path = ROOT / SKILL_REL / "scripts" / "check_update.py"
    spec = importlib.util.spec_from_file_location("taktwerk_check_update", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _parse_version(version: str) -> tuple[int, int, int]:
    match = VERSION_RE.match(version)
    if not match:
        raise ValueError(f"invalid version {version!r}; expected X.Y.Z")
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def _section_body(changelog: str, version: str) -> str:
    pattern = re.compile(
        r"^## " + re.escape(version) + r"(?: - [^\n]*)?\n(.*?)(?=^## |\Z)", re.M | re.S
    )
    match = pattern.search(changelog)
    return match.group(1).strip() if match else ""


def _replace_required(text: str, needle: str, replacement: str, label: str) -> str:
    if needle not in text:
        raise ValueError(f"{label}: expected to contain {needle!r}")
    return text.replace(needle, replacement)


def _replace_frontmatter_field(
    text: str, key: str, expected_old: str | None, new_value: str, label: str
) -> str:
    frontmatter = re.match(r"\A---\r?\n(.*?)\r?\n---", text, re.S)
    if not frontmatter:
        raise ValueError(f"{label}: missing YAML frontmatter")
    block = frontmatter.group(1)
    pattern = re.compile(
        r"^([ \t]+" + re.escape(key) + r":[ \t]*)([\"']?)([^\"'\s]+)(\2)([ \t]*)(\r?)$",
        re.M,
    )
    matches = list(pattern.finditer(block))
    if len(matches) != 1:
        raise ValueError(f"{label}: expected exactly one frontmatter field {key}")
    match = matches[0]
    if expected_old is not None and match.group(3) != expected_old:
        raise ValueError(f"{label}: {key} {match.group(3)!r} != {expected_old!r}")
    replaced = pattern.sub(
        lambda hit: (
            hit.group(1) + hit.group(2) + new_value + hit.group(4) + hit.group(5) + hit.group(6)
        ),
        block,
        count=1,
    )
    return text[: frontmatter.start(1)] + replaced + text[frontmatter.end(1) :]


def _run(argv: list[str]) -> tuple[int, str, str]:
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = main(argv)
    return code, stdout.getvalue(), stderr.getvalue()


def _snapshot(repo: Path) -> dict[str, bytes]:
    return {
        path.relative_to(repo).as_posix(): path.read_bytes()
        for path in sorted(repo.rglob("*"))
        if path.is_file()
    }


def _build_fixture(repo: Path, version: str = "1.0.0") -> str:
    """Create a minimal consistent repository fixture; return its manifest."""
    skill = repo / SKILL_REL
    (skill / "references").mkdir(parents=True, exist_ok=True)
    (skill / "scripts").mkdir(parents=True, exist_ok=True)
    (skill / "references" / "craft.md").write_text("# Craft\n", encoding="utf-8")
    (skill / "scripts" / "tool.py").write_text("print(1)\n", encoding="utf-8")
    (skill / "PACKAGE-README.md").write_text(
        f"# Fixture\n\nnpx skills add example/repo@v{version} --global\n",
        encoding="utf-8",
    )
    (skill / "TESTING.md").write_text(
        f"npx skills add example/repo@v{version} --global\n", encoding="utf-8"
    )
    cu = _load_check_update(repo)
    manifest = cu.manifest_sha256(skill)
    (skill / "SKILL.md").write_text(
        "---\n"
        "name: fixture\n"
        "description: Fixture skill for release_prep self-test.\n"
        "metadata:\n"
        f'  version: "{version}"\n'
        f'  manifest_sha256: "{manifest}"\n'
        "---\n\n"
        "# Fixture\n",
        encoding="utf-8",
    )
    (repo / "README.md").write_text(
        "# Fixture\n\n"
        f"npx skills add example/repo@v{version} --global\n\n"
        f"Current release: [v{version}](https://github.com/example/repo/releases/tag/v{version}).\n\n"
        f"gh attestation verify taktwerk-{version}.zip --repo example/repo\n",
        encoding="utf-8",
    )
    (repo / "pyproject.toml").write_text(
        f'[project]\nname = "taktwerk"\nversion = "{version}"\n', encoding="utf-8"
    )
    (repo / "HANDOVER.md").write_text(
        f"# Handover\n\n- **Current:** Version: {version}, fixture.\n", encoding="utf-8"
    )
    (repo / "CHANGELOG.md").write_text(
        "# Changelog\n\n## Unreleased\n\n- pending\n\n## 1.0.0 - 2026-01-01\n\n- base\n",
        encoding="utf-8",
    )
    return manifest


def _add_fixture_release(repo: Path, version: str) -> None:
    """Insert a release section above the fixture's current release."""
    path = repo / "CHANGELOG.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        "## 1.0.0 - 2026-01-01",
        f"## {version} - 2026-02-01\n\n- next\n\n## 1.0.0 - 2026-01-01",
        1,
    )
    path.write_text(text, encoding="utf-8")


def check_repo(repo: Path) -> list[str]:
    errors: list[str] = []
    skill = repo / SKILL_REL
    skill_path = skill / "SKILL.md"
    if not skill_path.is_file():
        return ["skills/taktwerk/SKILL.md: missing"]
    cu = _load_check_update(repo)
    skill_text = skill_path.read_text(encoding="utf-8")
    version = cu.metadata_version(skill_text)
    if not version or not VERSION_RE.match(version):
        return ["SKILL.md: missing or invalid metadata.version"]

    manifest = cu.metadata_manifest(skill_text)
    expected_manifest = cu.manifest_sha256(skill)
    if not manifest:
        errors.append("SKILL.md: missing metadata.manifest_sha256")
    elif manifest != expected_manifest:
        errors.append("SKILL.md: metadata.manifest_sha256 does not match shipped files")

    pyproject_path = repo / "pyproject.toml"
    if not pyproject_path.is_file():
        errors.append("pyproject.toml: missing")
    else:
        match = re.search(
            r'^version\s*=\s*"([^"]+)"', pyproject_path.read_text(encoding="utf-8"), re.M
        )
        if not match:
            errors.append("pyproject.toml: missing version")
        elif match.group(1) != version:
            errors.append(f"pyproject.toml: version {match.group(1)} != SKILL.md version {version}")

    changelog_path = repo / "CHANGELOG.md"
    if not changelog_path.is_file():
        errors.append("CHANGELOG.md: missing")
    else:
        changelog = changelog_path.read_text(encoding="utf-8")
        headings = CHANGELOG_HEADING_RE.findall(changelog)
        if not headings:
            errors.append("CHANGELOG.md: no versioned release heading")
        elif headings[0] != version:
            errors.append(
                f"CHANGELOG.md: latest version heading {headings[0]} != SKILL.md version {version}"
            )
        elif not _section_body(changelog, version):
            errors.append(f"CHANGELOG.md: section {version} is empty")

    handover_path = repo / "HANDOVER.md"
    if not handover_path.is_file():
        errors.append("HANDOVER.md: missing")
    else:
        handover = handover_path.read_text(encoding="utf-8")
        match = HANDOVER_RE.search(handover)
        if not match:
            errors.append("HANDOVER.md: missing 'Version: X.Y.Z,'")
        elif match.group(1) != version:
            errors.append(f"HANDOVER.md: version {match.group(1)} != SKILL.md version {version}")

    readme_path = repo / "README.md"
    if not readme_path.is_file():
        errors.append("README.md: missing")
    else:
        readme = readme_path.read_text(encoding="utf-8")
        for kind, pattern, wanted in (
            ("install tag", README_TAG_RE, f"@v{version}"),
            ("release label", README_LABEL_RE, f"[v{version}]"),
            ("release link", README_LINK_RE, f"/releases/tag/v{version}"),
            ("attestation asset", README_ASSET_RE, f"taktwerk-{version}.zip"),
        ):
            values = sorted(set(pattern.findall(readme)))
            if not values:
                errors.append(f"README.md: missing {kind} for v{version} ({wanted})")
            for value in values:
                if value != version:
                    errors.append(f"README.md: {kind} v{value} != SKILL.md version {version}")

    for label, path in (
        ("PACKAGE-README.md", skill / "PACKAGE-README.md"),
        ("TESTING.md", skill / "TESTING.md"),
    ):
        if not path.is_file():
            errors.append(f"{label}: missing")
            continue
        values = sorted(set(README_TAG_RE.findall(path.read_text(encoding="utf-8"))))
        if not values:
            errors.append(f"{label}: missing install tag for v{version}")
        for value in values:
            if value != version:
                errors.append(f"{label}: install tag v{value} != SKILL.md version {version}")
    return errors


def apply_version(repo: Path, new_version: str) -> list[str]:
    new = _parse_version(new_version)
    skill = repo / SKILL_REL
    cu = _load_check_update(repo)
    skill_path = skill / "SKILL.md"
    readme_path = repo / "README.md"
    pyproject_path = repo / "pyproject.toml"
    package_readme_path = skill / "PACKAGE-README.md"
    testing_path = skill / "TESTING.md"
    handover_path = repo / "HANDOVER.md"
    changelog_path = repo / "CHANGELOG.md"

    old_text = skill_path.read_text(encoding="utf-8")
    old_version = cu.metadata_version(old_text)
    if not old_version or not VERSION_RE.match(old_version):
        raise ValueError("SKILL.md: missing or invalid metadata.version")
    if new <= _parse_version(old_version):
        raise ValueError(f"new version {new_version} must be greater than current {old_version}")

    changelog = changelog_path.read_text(encoding="utf-8")
    if not _section_body(changelog, new_version):
        raise ValueError(
            f"CHANGELOG.md: add a non-empty '## {new_version} - YYYY-MM-DD' section first"
        )

    readme_text = readme_path.read_text(encoding="utf-8")
    for needle, replacement in (
        (f"@v{old_version}", f"@v{new_version}"),
        (f"/releases/tag/v{old_version}", f"/releases/tag/v{new_version}"),
        (f"taktwerk-{old_version}.zip", f"taktwerk-{new_version}.zip"),
    ):
        readme_text = _replace_required(readme_text, needle, replacement, "README.md")
    for old_label, new_label in (
        (f"[`v{old_version}`]", f"[`v{new_version}`]"),
        (f"[v{old_version}]", f"[v{new_version}]"),
    ):
        if old_label in readme_text:
            readme_text = readme_text.replace(old_label, new_label)

    package_readme_text = _replace_required(
        package_readme_path.read_text(encoding="utf-8"),
        f"@v{old_version}",
        f"@v{new_version}",
        "PACKAGE-README.md",
    )
    testing_text = _replace_required(
        testing_path.read_text(encoding="utf-8"),
        f"@v{old_version}",
        f"@v{new_version}",
        "TESTING.md",
    )

    pyproject_text = pyproject_path.read_text(encoding="utf-8")
    pyproject_match = re.search(r'^version\s*=\s*"([^"]+)"', pyproject_text, re.M)
    if not pyproject_match or pyproject_match.group(1) != old_version:
        raise ValueError("pyproject.toml: version does not match current SKILL.md version")
    pyproject_text = (
        pyproject_text[: pyproject_match.start(1)]
        + new_version
        + pyproject_text[pyproject_match.end(1) :]
    )

    handover_text = handover_path.read_text(encoding="utf-8")
    handover_matches = list(HANDOVER_RE.finditer(handover_text))
    if len(handover_matches) != 1 or handover_matches[0].group(1) != old_version:
        raise ValueError("HANDOVER.md: expected one 'Version: X.Y.Z,' matching current SKILL.md")
    handover_match = handover_matches[0]
    handover_text = (
        handover_text[: handover_match.start(1)]
        + new_version
        + handover_text[handover_match.end(1) :]
    )

    skill_version_text = _replace_frontmatter_field(
        old_text, "version", old_version, new_version, "SKILL.md"
    )
    write_plan = (
        (readme_path, readme_text),
        (pyproject_path, pyproject_text),
        (package_readme_path, package_readme_text),
        (testing_path, testing_text),
        (handover_path, handover_text),
    )
    originals = {path: path.read_bytes() for path, _ in write_plan}
    originals[skill_path] = skill_path.read_bytes()
    try:
        for path, text in write_plan:
            path.write_text(text, encoding="utf-8", newline="")
        new_manifest = cu.manifest_sha256(skill)
        skill_text = _replace_frontmatter_field(
            skill_version_text, "manifest_sha256", None, new_manifest, "SKILL.md"
        )
        skill_path.write_text(skill_text, encoding="utf-8", newline="")
        errors = check_repo(repo)
        if errors:
            raise ValueError("post-update check failed: " + "; ".join(errors))
    except Exception:
        for path, data in originals.items():
            path.write_bytes(data)
        raise

    changed = [path.relative_to(repo).as_posix() for path in originals]
    return sorted(changed)


def self_test() -> int:
    cu = _load_check_update(ROOT)
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        skill = repo / SKILL_REL

        # A consistent fixture passes, and the check report names the version.
        base_manifest = _build_fixture(repo)
        code, out, err = _run(["--check", "--repo", str(repo)])
        assert code == 0, (code, out, err)
        assert "1.0.0" in out and "consistent" in out, out
        skill_text = (skill / "SKILL.md").read_text(encoding="utf-8")
        assert cu.metadata_version(skill_text) == "1.0.0"
        assert cu.metadata_manifest(skill_text) == base_manifest

        # Each kind of stale pin is reported by --check.
        for label, mutate, needle in (
            (
                "README tag",
                lambda: (repo / "README.md").write_text(
                    (repo / "README.md").read_text(encoding="utf-8").replace("@v1.0.0", "@v9.9.9"),
                    encoding="utf-8",
                ),
                "README.md",
            ),
            (
                "pyproject version",
                lambda: (repo / "pyproject.toml").write_text(
                    (repo / "pyproject.toml")
                    .read_text(encoding="utf-8")
                    .replace('version = "1.0.0"', 'version = "9.9.9"'),
                    encoding="utf-8",
                ),
                "pyproject.toml",
            ),
            (
                "manifest",
                lambda: (skill / "SKILL.md").write_text(
                    re.sub(
                        r'manifest_sha256: "[0-9a-f]{64}"',
                        f'manifest_sha256: "{"0" * 64}"',
                        (skill / "SKILL.md").read_text(encoding="utf-8"),
                    ),
                    encoding="utf-8",
                ),
                "manifest_sha256",
            ),
        ):
            shutil.rmtree(repo)
            _build_fixture(repo)
            mutate()
            code, out, err = _run(["--check", "--repo", str(repo)])
            assert code == 1, (label, code, out, err)
            assert needle in out + err, (label, out, err)

        # Missing target CHANGELOG section, non-increasing version, and bad
        # version syntax are refused without touching any file.
        for label, target, needle in (
            ("missing changelog section", "1.1.0", "CHANGELOG"),
            ("equal version", "1.0.0", "greater"),
            ("lower version", "0.9.0", "greater"),
            ("bad syntax", "1.1", "invalid version"),
        ):
            shutil.rmtree(repo)
            _build_fixture(repo)
            before = _snapshot(repo)
            code, out, err = _run(["--version", target, "--repo", str(repo)])
            assert code == 2, (label, code, out, err)
            assert needle in err, (label, out, err)
            assert _snapshot(repo) == before, label

        # A failed post-check rolls every edited file back.
        shutil.rmtree(repo)
        _build_fixture(repo)
        _add_fixture_release(repo, "1.1.0")
        readme = repo / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8") + "\nlegacy @v0.0.1\n",
            encoding="utf-8",
        )
        before = _snapshot(repo)
        code, out, err = _run(["--version", "1.1.0", "--repo", str(repo)])
        assert code == 2, (code, out, err)
        assert "README.md" in err and "0.0.1" in err, err
        assert _snapshot(repo) == before, "failed apply did not roll back"

        # Successful bump: every active pin follows the new version, the
        # manifest is recomputed, CHANGELOG is untouched, and --check passes.
        shutil.rmtree(repo)
        _build_fixture(repo)
        _add_fixture_release(repo, "1.1.0")
        changelog_before = (repo / "CHANGELOG.md").read_text(encoding="utf-8")
        code, out, err = _run(["--version", "1.1.0", "--repo", str(repo)])
        assert code == 0, (code, out, err)
        skill_text = (skill / "SKILL.md").read_text(encoding="utf-8")
        assert cu.metadata_version(skill_text) == "1.1.0"
        new_manifest = cu.manifest_sha256(skill)
        assert new_manifest != base_manifest
        assert cu.metadata_manifest(skill_text) == new_manifest
        assert 'version = "1.1.0"' in (repo / "pyproject.toml").read_text(encoding="utf-8")
        readme_text = readme.read_text(encoding="utf-8")
        assert "@v1.1.0" in readme_text
        assert "/releases/tag/v1.1.0" in readme_text
        assert "taktwerk-1.1.0.zip" in readme_text
        assert "1.0.0" not in readme_text
        assert "@v1.1.0" in (skill / "PACKAGE-README.md").read_text(encoding="utf-8")
        assert "@v1.1.0" in (skill / "TESTING.md").read_text(encoding="utf-8")
        assert "Version: 1.1.0," in (repo / "HANDOVER.md").read_text(encoding="utf-8")
        assert (repo / "CHANGELOG.md").read_text(encoding="utf-8") == changelog_before
        assert "updated" in out, out
        code, out, err = _run(["--check", "--repo", str(repo)])
        assert code == 0, (code, out, err)
        assert "1.1.0" in out and new_manifest in out, out

    print("self-test ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Prepare or check Taktwerk release version pins.")
    parser.add_argument("--version", metavar="X.Y.Z", help="bump active pins to X.Y.Z")
    parser.add_argument("--check", action="store_true", help="verify pins and manifest agree")
    parser.add_argument("--self-test", action="store_true", help="run built-in tests")
    parser.add_argument("--repo", type=Path, default=ROOT, help="repository root")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.check == bool(args.version):
        parser.print_help(sys.stderr)
        return 2
    repo = args.repo.resolve()
    try:
        if args.check:
            errors = check_repo(repo)
            if errors:
                print("release_prep: version pins are inconsistent:", file=sys.stderr)
                for error in errors:
                    print(f"  - {error}", file=sys.stderr)
                return 1
            cu = _load_check_update(repo)
            text = (repo / SKILL_REL / "SKILL.md").read_text(encoding="utf-8")
            print(
                f"release_prep: version {cu.metadata_version(text)} consistent "
                f"(manifest {cu.metadata_manifest(text)})"
            )
            return 0
        updated = apply_version(repo, args.version)
    except (OSError, ValueError) as exc:
        print(f"release_prep: {exc}", file=sys.stderr)
        return 2
    for rel in updated:
        print(f"updated {rel}")
    print(f"release_prep: version pins updated to {args.version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
