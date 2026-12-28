# Retired eval harnesses (frozen 2026-12-28)

`pilot/` and `suite/` are the former maintainer eval harnesses from
`.github/eval/`. They are frozen here as historical tooling and are no longer
active, run in CI, required for a release or used by the skill.

Both were bound to one specific host client: they launched that client's CLI,
archived its sessions and pinned its provider models (`run_pilot.py`,
`run_suite.py`). Taktwerk no longer requires that or any other host client.
OpenCode remains one supported install option among several.

The recorded pre-registrations, results and audit ledgers remain under
`.github/eval/` and keep the paths they had when written. Self-tests for these
harnesses are no longer part of `.github/workflows/validate.yml` or the required
checks in `RELEASE.md`. Do not run them as part of a normal release.
