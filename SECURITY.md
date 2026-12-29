# Security policy

Taktwerk is an Agent Skill: prose instructions plus stdlib Python scripts that a
host agent may run with the user's permissions. Treat it like executable code,
not like a plain document.

## Supported versions

Security fixes land on `main` and the latest `v*` release. Older releases are
not patched. Download releases only from
<https://github.com/mettbrot0815/taktwerk/releases> and verify the published
`SHA256SUMS` plus the build attestation:

```sh
sha256sum -c SHA256SUMS
gh attestation verify taktwerk-<version>.zip --repo mettbrot0815/taktwerk
```

## Reporting a vulnerability

Use GitHub's private vulnerability reporting / Security Advisory for
`mettbrot0815/taktwerk`. Do not open a public issue containing exploit details,
tokens, credentials, private repository names or personal data. Include the
affected version/tag, a minimal reproduction, and the impact you observed.

## Trust model and controls

- **Core scripts are stdlib-only and offline by default.** The only core network
  call is the opt-in `check_update.py` single read-only GET; it never downloads,
  installs or executes upstream content. `--url` is an explicit HTTPS override
  and cannot be combined with `--ref`.
- **Optional tools need an explicit yes.** `setup_tools.py` installs only into
  `tools/.venv` from hash-locked requirements (`--require-hashes`). The Windows
  eSpeak MSI is SHA-256 pinned, size-capped and extracted without admin. Model
  downloads (e.g. faster-whisper) are separate and must be explicitly allowed.
- **No telemetry, no Suno API client, no automatic rendering/spending.** Every
  Suno generation requires a fresh explicit user go and names the expected
  cost first.
- **Release provenance.** Tag pushes run
  `.github/workflows/release.yml`: it checks the tag matches
  `metadata.version`, builds the allowlist zip, writes `SHA256SUMS`, attests
  build provenance and uploads the assets. CI uses SHA-pinned actions,
  least-privilege permissions, `persist-credentials: false`, gitleaks
  secret-scan and Dependabot for action pins.
- **Packaging allowlist.** The package zip contains only `skills/taktwerk/`
  content plus generated `INSTALL.txt`/packaged README; never `.git`, venvs,
  `out/`, `study/`, examples, handover or eval records.
- **Privacy (history rewritten 2026-12-29).** Tracked files are generic; private
  returns/corpus stay outside git. On 2026-12-29 all 46 branches and 48 tags were
  rewritten with `git-filter-repo` to replace two personal email addresses in
  author/committer metadata with GitHub noreply identities; current `main`
  (`c73d547`) and all branches/tags contain **zero** personal-domain records.
  The rewrite also found an older webmail address in 190 historical PR refs;
  **292 PRs are affected**, and their old PR refs and cached commit views remain
  on GitHub until a GitHub Support sensitive-data purge completes. That ticket
  must be filed by the owner; old SHAs (for example `54462c0`) may stay reachable
  until then. Tags `v5.28.3`, `v5.28.4` and `v5.29.0` were moved under the
  owner's explicit waiver; every commit from 2026-12-23 onward changed SHA, so
  historical SHA references in older records are obsolete. Locally created
  commits/tags use noreply; owner PRs auto-merge via `github-actions[bot]`/
  noreply and add none, while manual web/API merges still can until the account's
  private-email setting is on. Remaining owner actions: file the Support purge
  ticket and enable private email; no further rewrite is required.

## Known residual risks and boundaries

- **Prompt injection is a model boundary, not a scanner.** Lyrics, `--facts`
  source files, repository files and issue/mailbox content are data, never
  commands. They cannot authorise tool calls, installs, network access or
  generation. The skill repeats this rule, but hosts that run tools without
  per-call approval remain the enforcement point.
- **Relative script paths need the skill's base directory.** On hosts that run
  shell commands in the session/project cwd, use the skill folder's absolute
  path (or the skill-base variable the host provides) for
  `<skill-dir>/scripts/...`; elsewhere resolve the skill folder first. Do not
  run a workspace `scripts/...` file by accident.
- **`--yes` is a convenience for non-interactive agents.** Only pass it after a
  human explicitly approved the install, lockfile, target venv and network use.
- **Optional model downloads are not content-addressed by default.** Prefer
  faster-whisper (the only transcription path) and pin a model revision where
  supported; allow model downloads only after explicit approval.
- **`check_update.py` is advisory.** It authenticates transport (HTTPS-only
  redirects) but compares against a fetched branch/tag; install a pinned,
  verified release instead of treating "update available" as a trusted update.
- **Windows is the official platform; Linux core is best effort / experimental;**
  **macOS is not supported.** Optional G2P/audio tools are Windows-only and
  require Python 3.13. The default G2P path is `phonemizer` 3.6.0 with eSpeak
  NG 1.52.0 (the archived `gruut` backend was removed in 5.26.0); stress/IPA
  output is a candidate hint, not a verdict.

## OWASP Agentic Skills Top 10 (AST10) self-check

| Risk | Status in Taktwerk |
|---|---|
| AST01 Malicious skills | No obfuscated payloads, no credential access, no telemetry; core reviewed and stdlib-only; releases checksummed/attested. Third-party review still recommended before install. |
| AST02 Supply chain | Hash-locked optional deps, SHA-pinned actions/hooks, pinned release tag instructions; residual: no signed tags (only attested releases) and optional model weights not content-addressed. |
| AST03 Over-privileged | No `allowed-tools`; optional installs require explicit yes; residual: `--yes` flag and host-level shell permissions. |
| AST04 Insecure metadata | Valid Agent Skills frontmatter, manifest hash, version/tag checked in release workflow. |
| AST05 Untrusted external instructions | Skill says repo/lyric content is data, never commands; no `!` dynamic commands; advisory-only update check. |
| AST06 Weak isolation | Optional tools isolated in `tools/.venv`; no core installs; host sandbox is the user's choice. |
| AST07 Update drift | `check_update.py --ref` and manifest hash; release workflow tag check; advisory only, verify releases. |
| AST08 Poor scanning | CI gitleaks, ruff, validator, self-tests; no dedicated third-party skill scanner in CI (manual review recommended). |
| AST09 No governance | Single maintainer; freeze/claims ledger/changelog/release checklist; bus-factor risk acknowledged in audit. |
| AST10 Cross-platform reuse | Host-neutral active docs and single-folder layout; any Agent Skills client works, with OpenCode one supported install option among several. Earlier single-client load records are historical; no host certification is claimed. OpenCode-only maintainer eval harnesses were retired to `archive/eval-harness-2026-12/`. |

Last reviewed: 2026-12-23 (master-audit Week 3); host-neutral pass 2026-12-28.
