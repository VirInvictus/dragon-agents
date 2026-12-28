# claude patchnotes

Notes for the claude lane, newest at top. Dated entries only until an edition
exists to tag.

## 2026-12-27: the lane opens with research

The first report covers instruction loading, subagent fields, read-only
enforcement, models and effort, packaging, and evals, for Claude Code 2.1.358.
It recommends a small edition: six seats first, and two more only if they beat
the agents Claude Code already ships.

Four things were measured on this machine:

- The workspace catalog adds 72,045 tokens to a session started in this repo.
- A custom agent starts at 77,796 tokens by default, and 4,089 with
  `omitClaudeMd: true`.
- A plugin hook blocked one agent's shell write in default, `acceptEdits`, and
  auto modes. The main session, checked in default mode, was unaffected.
- `socat` is missing, so evals for agents that use Bash cannot run yet.

No agents, hooks, or manifests were added.
