# Claude edition guidance

A Claude Code plugin with seven read-only seats, a hook that keeps their shell
commands read-only, and the research behind both. [README.md](README.md) covers
use and [the operator page](docs/guide/claude-code.md) covers settings.

## Where things are

| Path | Holds |
| --- | --- |
| `agents/` | One file per seat |
| `shared/seat-rules.md` | Rules repeated word for word in every seat |
| `hooks/hooks.json`, `scripts/bash_guard.py` | The read-only hook |
| `scripts/validate_claude.py`, `tests/` | Structure checks and unit tests |
| `evals/` | Two cases per seat for `claude plugin eval` |
| `docs/guide/research/` | Dated reports with sources and unknowns |

## Rules

- Seats are read-only. Their tools are `Read`, `Grep`, `Glob`, and `Bash`, and
  none sets `memory`, which would add write tools.
- Every seat sets `omitClaudeMd: true`, `effort`, and `maxTurns`. Claude Code
  ignores a misspelled field without an error, so the validator rejects any
  field it does not know.
- The hook enforces read-only Bash, not the seat text. It fails closed. To allow
  another command, first check that no option of it writes a file or starts a
  program, then add cases to both lists in `tests/test_guard.py`.
- To change a shared rule, edit `shared/seat-rules.md` and then every seat. The
  validator reports any seat that differs.
- Add a seat only when it beats the built-in agent or command that already does
  the job, in an eval.
- Write seats for current Claude models: state each rule once and plainly.
- Mark each claim in the docs as measured here, documented by the vendor, or
  reported by a user. Recheck version-specific claims with `claude --version`.
- Do not add a `CLAUDE.md` anywhere in this repo. By default it would stop
  Claude Code reading the repo's `AGENTS.md` files.
- Claude Code access on this machine is a one-month subscription from
  2026-12-26. Nothing outside this folder may depend on this folder.

## Checks

```sh
python3 scripts/validate_claude.py
python3 -m unittest discover -s tests
claude plugin validate .
```

Run the evals after changing a seat, the shared rules, or the hook. They use
plan allowance, so start with one seat and `--runs 1`:

```sh
evals/run.sh --tag ci-triage --runs 1
```

The baseline arm hands the same request to a built-in agent, so the difference
shows what the seat adds. A full round at one run per arm costs about $8 at list
price, from the same allowance as normal work.

## Releases

The version is in `.claude-plugin/plugin.json` and must match the newest
`## claude-vX.Y.Z (YYYY-MM-DD): title` entry in `patchnotes.md`. Tags use
`claude-vX.Y.Z`. Mark GitHub releases as not latest: that slot is ZCode's.
