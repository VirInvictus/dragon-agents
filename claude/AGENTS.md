# claude lane guidance

Research-only for now. The research supports a small Claude Code edition, but no
seats, hook, or plugin manifest may be added until Brandon has reviewed
[the report](docs/guide/research/claude-code-optimization-2026-12-27.md) and
approved the build.

- `docs/guide/claude-code.md` is the short operator page, with
  `docs/guide/references.md` beside it. `docs/guide/research/` holds dated,
  cited reports with sources, dead ends, and unknowns, like the sibling lanes.
- `patchnotes.md` records lane work, newest first. Entries are dated until an
  edition exists to tag. Tags will then use `claude-vX.Y.Z`.
- Mark each claim as measured here, documented by the vendor, or reported by a
  user. Recheck version-specific claims against the installed `claude --version`.
- Claude Code access on this machine is a one-month subscription from
  2026-12-26. Nothing outside this folder may depend on this folder.
- Do not add a `CLAUDE.md` anywhere in this repo. By default it would stop
  Claude Code reading the repo's `AGENTS.md` files.

## Rules for the edition, once approved

- Seats are read-only. The tool list includes no `Edit`, `Write`, or `Agent`,
  and no seat sets `memory`.
- Every seat sets `omitClaudeMd: true`, `effort`, and `maxTurns`.
- Read-only Bash is enforced by a tested plugin hook with
  `"onFailure": "block"`, not by charter text.
- A seat that duplicates a built-in agent or command ships only if it beats the
  built-in in an eval.
- Charters are written for current Claude models from the zcode originals. They
  are not copied.
