#!/usr/bin/env python3
"""Generate verified release evidence after the release workflow publishes assets.

Usage:
  python scripts/release_evidence.py \
    --tag vX.Y.Z --commit SHA --repository OWNER/REPO \
    --run-id RUN_ID --run-url URL --generated-at TIMESTAMP \
    --package PATH --checksums PATH \
    --client CLIENT --skills-cli VERSION \
    --installed-files N --installed-references N \
    --json-out PATH --markdown-out PATH
  python scripts/release_evidence.py --self-test

The release workflow calls this only after the downloaded package, SHA256SUMS,
build attestation, extracted self-tests and clean install have passed. The
script re-verifies zip integrity, allowlist layout, checksum and core files,
then writes machine-readable release-evidence.json and a Markdown block for
the release notes. It does not upload or edit anything itself.
Stdlib only; Python 3.12+. This is a maintainer script (not shipped).
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import re
import sys
import tempfile
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Any

TAG_RE = re.compile(r"^v(\d+\.\d+\.\d+)$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
REPOSITORY_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
RUN_ID_RE = re.compile(r"^[1-9][0-9]*$")
RUN_URL_RE = re.compile(r"^https://[A-Za-z0-9./_-]+$")
TIMESTAMP_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
CLIENT_RE = re.compile(r"^[A-Za-z0-9_.-]+$")
SKILLS_CLI_RE = re.compile(r"^\d+\.\d+\.\d+$")
SHA256SUM_LINE_RE = re.compile(r"^([0-9a-f]{64}) [ *](.+)$")
TIMESTAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

CORE_FILES = (
    "taktwerk/INSTALL.txt",
    "taktwerk/LICENSE",
    "taktwerk/README.md",
    "taktwerk/SKILL.md",
    "taktwerk/TESTING.md",
    "taktwerk/scripts/check_song.py",
    "taktwerk/scripts/check_update.py",
    "taktwerk/scripts/validate_skill.py",
)
EXTRACTED_SELF_TESTS = ("validate_skill.py", "check_update.py", "check_song.py")
FORBIDDEN_FILES = frozenset(
    {
        "taktwerk/AGENTS.md",
        "taktwerk/CHANGELOG.md",
        "taktwerk/CLAUDE.md",
        "taktwerk/HANDOVER.md",
        "taktwerk/RELEASE.md",
        "taktwerk/SECURITY.md",
    }
)
FORBIDDEN_PREFIXES = (
    "taktwerk/.github/",
    "taktwerk/.git/",
    "taktwerk/eval/",
    "taktwerk/examples/",
)


def collect_evidence(args: argparse.Namespace) -> dict[str, Any]:
    tag_match = TAG_RE.match(args.tag)
    if not tag_match:
        raise ValueError(f"invalid tag {args.tag!r}; expected vX.Y.Z")
    version = tag_match.group(1)
    if not COMMIT_RE.match(args.commit):
        raise ValueError("commit must be a 40-character lowercase hex SHA")
    if not REPOSITORY_RE.match(args.repository):
        raise ValueError("repository must be OWNER/REPO")
    if not RUN_ID_RE.match(args.run_id):
        raise ValueError("run id must be a positive integer")
    if not RUN_URL_RE.match(args.run_url) or f"/actions/runs/{args.run_id}" not in args.run_url:
        raise ValueError("run url must be an https URL containing /actions/runs/<run-id>")
    if not TIMESTAMP_RE.match(args.generated_at):
        raise ValueError("generated-at must be UTC YYYY-MM-DDTHH:MM:SSZ")
    try:
        datetime.strptime(args.generated_at, TIMESTAMP_FORMAT)
    except ValueError:
        raise ValueError("generated-at is not a valid UTC timestamp") from None
    if not CLIENT_RE.match(args.client):
        raise ValueError("client contains unsupported characters")
    if not SKILLS_CLI_RE.match(args.skills_cli):
        raise ValueError("skills-cli must be X.Y.Z")
    if args.installed_files <= 0:
        raise ValueError("installed-files must be a positive integer")
    if args.installed_references <= 0:
        raise ValueError("installed-references must be a positive integer")
    if args.json_out.resolve() == args.markdown_out.resolve():
        raise ValueError("json-out and markdown-out must be different paths")

    expected_name = f"taktwerk-{version}.zip"
    if args.package.name != expected_name:
        raise ValueError(
            f"package name {args.package.name!r} != expected {expected_name!r} for {args.tag}"
        )
    if args.checksums.name != "SHA256SUMS":
        raise ValueError("checksums file must be named 'SHA256SUMS'")

    package_data = args.package.read_bytes()
    package_sha = hashlib.sha256(package_data).hexdigest()
    checksum_data = args.checksums.read_bytes()
    try:
        checksum_text = checksum_data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"SHA256SUMS is not UTF-8 text: {exc}") from None
    entries: dict[str, str] = {}
    for line_number, raw_line in enumerate(checksum_text.splitlines(), 1):
        line = raw_line.strip()
        if not line:
            continue
        match = SHA256SUM_LINE_RE.match(line)
        if not match:
            raise ValueError(f"SHA256SUMS: malformed line {line_number}")
        digest, name = match.groups()
        if name in entries:
            raise ValueError(f"SHA256SUMS: duplicate entry for {name}")
        entries[name] = digest
    if expected_name not in entries:
        raise ValueError(f"SHA256SUMS: no checksum entry for {expected_name}")
    if entries[expected_name] != package_sha:
        raise ValueError(
            f"SHA256SUMS: digest for {expected_name} does not match the downloaded package"
        )

    try:
        with zipfile.ZipFile(io.BytesIO(package_data)) as archive:
            bad_entry = archive.testzip()
            if bad_entry is not None:
                raise ValueError(f"package zip CRC check failed for {bad_entry}")
            names = archive.namelist()
    except zipfile.BadZipFile as exc:
        raise ValueError(f"package is not a valid zip: {exc}") from exc
    if len(names) != len(set(names)):
        raise ValueError("package contains duplicate entries")
    for name in names:
        if name.startswith("/") or "\\" in name or ".." in name.split("/"):
            raise ValueError(f"unsafe package path: {name}")
    files = [name for name in names if not name.endswith("/")]
    if not files:
        raise ValueError("package is empty")
    missing = sorted(set(CORE_FILES) - set(files))
    if missing:
        raise ValueError("missing required package files: " + ", ".join(missing))
    forbidden = sorted(
        name for name in files if name in FORBIDDEN_FILES or name.startswith(FORBIDDEN_PREFIXES)
    )
    if forbidden:
        raise ValueError("maintainer-only files present: " + ", ".join(forbidden))

    return {
        "schema_version": 1,
        "tag": args.tag,
        "version": version,
        "commit": args.commit,
        "repository": args.repository,
        "generated_at": args.generated_at,
        "workflow": {
            "name": "release",
            "run_id": args.run_id,
            "run_url": args.run_url,
        },
        "package": {
            "name": expected_name,
            "size_bytes": len(package_data),
            "sha256": package_sha,
            "file_entries": len(files),
        },
        "checksums": {
            "name": "SHA256SUMS",
            "size_bytes": len(checksum_data),
            "sha256": hashlib.sha256(checksum_data).hexdigest(),
        },
        "verification": {
            "checksum_verified": True,
            "zip_integrity_verified": True,
            "package_layout_verified": True,
            "attestation_verified": True,
            "extracted_self_tests_passed": True,
            "extracted_self_tests": list(EXTRACTED_SELF_TESTS),
            "clean_install": {
                "verified": True,
                "client": args.client,
                "skills_cli": args.skills_cli,
                "installed_files": args.installed_files,
                "installed_references": args.installed_references,
                "version_matches": True,
                "maintainer_files_absent": True,
            },
        },
    }


def render_markdown(evidence: dict[str, Any]) -> str:
    package = evidence["package"]
    checksums = evidence["checksums"]
    verification = evidence["verification"]
    install = verification["clean_install"]
    self_tests = ", ".join(f"`{name}`" for name in verification["extracted_self_tests"])
    workflow = evidence["workflow"]
    lines = [
        "---",
        "",
        "### Release verification",
        "",
        f"Generated automatically by [workflow run {workflow['run_id']}]({workflow['run_url']}) "
        f"at {evidence['generated_at']}.",
        "",
        f"- Package: `{package['name']}` — {package['size_bytes']:,} bytes, "
        f"{package['file_entries']} files, SHA-256 `{package['sha256']}`",
        f"- Checksums: `{checksums['name']}` matched the package; zip integrity and "
        "allowlist layout verified",
        "- Build attestation: verified with `gh attestation verify`",
        f"- Extracted self-tests passed: {self_tests}",
        f"- Clean install: `{install['client']}` via `skills@{install['skills_cli']}` — "
        f"{install['installed_files']} files, {install['installed_references']} references; "
        "version matches; maintainer files absent",
        "- Machine-readable evidence: `release-evidence.json`",
        "",
    ]
    return "\n".join(lines)


def _run(argv: list[str]) -> tuple[int, str, str]:
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = main(argv)
    return code, stdout.getvalue(), stderr.getvalue()


def _make_package(path: Path, extra: tuple[str, ...] = (), omit: tuple[str, ...] = ()) -> list[str]:
    files = {
        "taktwerk/INSTALL.txt": "install\n",
        "taktwerk/LICENSE": "license\n",
        "taktwerk/README.md": "# readme\n",
        "taktwerk/SKILL.md": '---\nmetadata:\n  version: "1.2.3"\n---\n',
        "taktwerk/TESTING.md": "testing\n",
        "taktwerk/scripts/validate_skill.py": "print(1)\n",
        "taktwerk/scripts/check_update.py": "print(2)\n",
        "taktwerk/scripts/check_song.py": "print(3)\n",
        "taktwerk/references/craft.md": "# craft\n",
    }
    for name in extra:
        files[name] = "extra\n"
    for name in omit:
        files.pop(name, None)
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, files[name])
    return sorted(files)


def _write_checksums(
    package: Path,
    checksums: Path,
    digest_override: str | None = None,
    include: bool = True,
) -> None:
    digest = digest_override or hashlib.sha256(package.read_bytes()).hexdigest()
    target = package.name if include else "other.zip"
    checksums.parent.mkdir(parents=True, exist_ok=True)
    checksums.write_text(f"{digest}  {target}\n", encoding="utf-8")


def _args(root: Path, **overrides: str) -> list[str]:
    values = {
        "--tag": "v1.2.3",
        "--commit": "0123456789abcdef0123456789abcdef01234567",
        "--repository": "example/taktwerk",
        "--run-id": "123456789",
        "--run-url": "https://github.com/example/taktwerk/actions/runs/123456789",
        "--generated-at": "2026-12-29T19:00:00Z",
        "--package": str(root / "published" / "taktwerk-1.2.3.zip"),
        "--checksums": str(root / "published" / "SHA256SUMS"),
        "--client": "claude-code",
        "--skills-cli": "1.12.2",
        "--installed-files": "9",
        "--installed-references": "1",
        "--json-out": str(root / "dist" / "release-evidence.json"),
        "--markdown-out": str(root / "dist" / "release-evidence.md"),
    }
    values.update(overrides)
    argv: list[str] = []
    for flag, value in values.items():
        argv.extend([flag, value])
    return argv


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        published = root / "published"
        published.mkdir()
        package = published / "taktwerk-1.2.3.zip"
        checksums = published / "SHA256SUMS"
        file_names = _make_package(package)
        _write_checksums(package, checksums)

        code, out, err = _run(_args(root))
        assert code == 0, (code, out, err)
        evidence = json.loads((root / "dist" / "release-evidence.json").read_text(encoding="utf-8"))
        markdown = (root / "dist" / "release-evidence.md").read_text(encoding="utf-8")
        package_digest = hashlib.sha256(package.read_bytes()).hexdigest()
        package_size = package.stat().st_size
        assert evidence["schema_version"] == 1
        assert evidence["tag"] == "v1.2.3" and evidence["version"] == "1.2.3"
        assert evidence["commit"] == "0123456789abcdef0123456789abcdef01234567"
        assert evidence["repository"] == "example/taktwerk"
        assert evidence["generated_at"] == "2026-12-29T19:00:00Z"
        assert evidence["workflow"] == {
            "name": "release",
            "run_id": "123456789",
            "run_url": "https://github.com/example/taktwerk/actions/runs/123456789",
        }
        assert evidence["package"] == {
            "name": "taktwerk-1.2.3.zip",
            "size_bytes": package_size,
            "sha256": package_digest,
            "file_entries": len(file_names),
        }
        assert evidence["checksums"] == {
            "name": "SHA256SUMS",
            "size_bytes": checksums.stat().st_size,
            "sha256": hashlib.sha256(checksums.read_bytes()).hexdigest(),
        }
        verification = evidence["verification"]
        for key in (
            "checksum_verified",
            "zip_integrity_verified",
            "package_layout_verified",
            "attestation_verified",
            "extracted_self_tests_passed",
        ):
            assert verification[key] is True, key
        assert verification["extracted_self_tests"] == [
            "validate_skill.py",
            "check_update.py",
            "check_song.py",
        ]
        assert verification["clean_install"] == {
            "verified": True,
            "client": "claude-code",
            "skills_cli": "1.12.2",
            "installed_files": 9,
            "installed_references": 1,
            "version_matches": True,
            "maintainer_files_absent": True,
        }
        for needle in (
            "### Release verification",
            "workflow run 123456789",
            "https://github.com/example/taktwerk/actions/runs/123456789",
            "taktwerk-1.2.3.zip",
            f"{package_size:,} bytes",
            package_digest,
            "gh attestation verify",
            "validate_skill.py",
            "claude-code",
            "skills@1.12.2",
            "9 files",
            "1 references",
            "release-evidence.json",
        ):
            assert needle in markdown, needle
        assert markdown.startswith("---\n\n### Release verification\n")
        assert markdown.endswith("\n")
        assert "release_evidence:" in out

        errors_dir = root / "errors"

        def bad_args(name: str, **overrides: str) -> list[str]:
            return _args(
                root,
                **{
                    "--json-out": str(errors_dir / name / "e.json"),
                    "--markdown-out": str(errors_dir / name / "e.md"),
                    **overrides,
                },
            )

        def expect_fail(label: str, argv: list[str], needle: str) -> None:
            code, out, err = _run(argv)
            assert code == 2, (label, code, out, err)
            assert needle in err, (label, out, err)
            assert not (errors_dir / label / "e.json").exists(), label
            assert not (errors_dir / label / "e.md").exists(), label

        _write_checksums(package, checksums, digest_override="0" * 64)
        expect_fail("checksum-mismatch", bad_args("checksum-mismatch"), "does not match")
        _write_checksums(package, checksums, include=False)
        expect_fail("missing-entry", bad_args("missing-entry"), "no checksum entry")
        _write_checksums(package, checksums)

        bad_missing = root / "bad-missing"
        bad_missing.mkdir()
        missing_zip = bad_missing / "taktwerk-1.2.3.zip"
        _make_package(missing_zip, omit=("taktwerk/LICENSE",))
        _write_checksums(missing_zip, bad_missing / "SHA256SUMS")
        expect_fail(
            "missing-core",
            bad_args(
                "missing-core",
                **{
                    "--package": str(missing_zip),
                    "--checksums": str(bad_missing / "SHA256SUMS"),
                },
            ),
            "missing required package files",
        )

        bad_extra = root / "bad-extra"
        bad_extra.mkdir()
        extra_zip = bad_extra / "taktwerk-1.2.3.zip"
        _make_package(extra_zip, extra=("taktwerk/HANDOVER.md",))
        _write_checksums(extra_zip, bad_extra / "SHA256SUMS")
        expect_fail(
            "forbidden-file",
            bad_args(
                "forbidden-file",
                **{
                    "--package": str(extra_zip),
                    "--checksums": str(bad_extra / "SHA256SUMS"),
                },
            ),
            "maintainer-only files present",
        )

        bad_name = root / "bad-name"
        bad_name.mkdir()
        renamed = bad_name / "taktwerk-9.9.9.zip"
        _make_package(renamed)
        _write_checksums(renamed, bad_name / "SHA256SUMS")
        expect_fail(
            "wrong-name",
            bad_args(
                "wrong-name",
                **{
                    "--package": str(renamed),
                    "--checksums": str(bad_name / "SHA256SUMS"),
                },
            ),
            "package name",
        )

        expect_fail("bad-tag", bad_args("bad-tag", **{"--tag": "v1.2"}), "invalid tag")
        expect_fail(
            "bad-run-url",
            bad_args(
                "bad-run-url",
                **{"--run-url": "https://github.com/example/taktwerk/actions/runs/999"},
            ),
            "run url",
        )
        expect_fail(
            "bad-count",
            bad_args("bad-count", **{"--installed-files": "0"}),
            "installed-files",
        )
        expect_fail(
            "bad-time",
            bad_args("bad-time", **{"--generated-at": "2026-12-29"}),
            "generated-at",
        )

    print("self-test ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate verified release evidence.")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--tag")
    parser.add_argument("--commit")
    parser.add_argument("--repository")
    parser.add_argument("--run-id")
    parser.add_argument("--run-url")
    parser.add_argument("--generated-at")
    parser.add_argument("--package", type=Path)
    parser.add_argument("--checksums", type=Path)
    parser.add_argument("--client")
    parser.add_argument("--skills-cli")
    parser.add_argument("--installed-files", type=int)
    parser.add_argument("--installed-references", type=int)
    parser.add_argument("--json-out", type=Path)
    parser.add_argument("--markdown-out", type=Path)
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    required = (
        ("tag", "--tag"),
        ("commit", "--commit"),
        ("repository", "--repository"),
        ("run_id", "--run-id"),
        ("run_url", "--run-url"),
        ("generated_at", "--generated-at"),
        ("package", "--package"),
        ("checksums", "--checksums"),
        ("client", "--client"),
        ("skills_cli", "--skills-cli"),
        ("installed_files", "--installed-files"),
        ("installed_references", "--installed-references"),
        ("json_out", "--json-out"),
        ("markdown_out", "--markdown-out"),
    )
    missing = [flag for attr, flag in required if getattr(args, attr) is None]
    if missing:
        parser.error("missing required arguments: " + ", ".join(missing))
    try:
        evidence = collect_evidence(args)
        markdown = render_markdown(evidence)
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(
            json.dumps(evidence, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        args.markdown_out.write_text(markdown, encoding="utf-8", newline="\n")
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"release_evidence: {exc}", file=sys.stderr)
        return 2
    print(f"release_evidence: verified {evidence['package']['name']} and wrote {args.json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
