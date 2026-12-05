# Dragon Agents for Codex

This branch is the Codex edition. ZCode continues on `main`. The original
charters under `agents/` are evidence and methods for porting. Their write
seats, tool names, debug issue filing, and ZCode runtime instructions do not
grant permissions in Codex. The earlier guide is in `docs/zcode-guide/`.

## Working on this edition

- The native roles live in `.codex/agents/`. The job table and dispatch
  workflow live in `.agents/skills/dragon-route/` and are checked together.
  The guide explains model and effort choices. Use Codex's real model IDs
  and verify a role in a fresh session before calling it active.
- The main chat scopes, verifies, edits, tests, and publishes. Delegation
  follows the user's Codex authorization, with at most three researchers,
  no nesting, and a read-only brief. Roles inherit parent permissions.
  When the task requires a hard read-only boundary, verify the session's
  permissions. Unsupported named profiles or missing tools fall back to
  the same method inline.
- Keep private settings and credentials out of the repository and test
  fixtures. Research findings cite official sources and distinguish run
  evidence from documented capability and proposed defaults.
- Run `python3 scripts/validate_codex.py`, `python3 scripts/validate.py`,
  and `python3 -m unittest discover -s tests -v`. Keep the existing ZCode
  validator green because the reference charters still ship on `main`.

## Releases

The Codex edition's version is in `codex/VERSION` and its release entry is
in `codex/patchnotes.md`. Push the Codex branch, wait for green CI on the
exact commit, and use `codex-vX.Y.Z` annotated tags with the dated entry
verbatim. Publish a GitHub prerelease for the Codex edition with latest
disabled so it stays distinct from ZCode's stable release. Verify the
remote branch, tag target, release notes, and release state.
