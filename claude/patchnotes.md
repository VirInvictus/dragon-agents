# claude patchnotes

Notes for the Claude Code edition, newest at top.

## claude-v0.2.0 (2027-01-01): add slop-reader

- `slop-reader` reads a text before it is published. It flags passages that read
  like machine writing, say nothing, contradict each other, or lose the reader.
- It also lists what only the author can confirm, such as memories, private
  people, and exact figures. Invented ones read perfectly well, so this list
  appears even when the text is clean.
- It does not judge who wrote a text.
- It tied with plain Claude on 2026-12-31 and was left out. In a larger test it
  found the same problems and asked for about a third fewer unneeded corrections.
  See [the report](docs/guide/research/slop-reader-2027-01-01.md).

## claude-v0.1.3 (2026-12-31): find indirect uses and prove negative claims

- `cascade-checker` now finds callbacks, overridden methods, names used as
  strings, and command-line calls. Before it reports that a repo has no uses, it
  shows a known line that the same search does find (#144).
- `claim-verifier` confirms "nothing calls X" only after showing that its search
  works. Otherwise the claim is unverifiable (#144).
- The planted `cascade-checker` eval gained a fourth project with these indirect
  uses. Both seats pass all four of their cases, with one run each.
- `slop-reader` and `doc-drift-auditor` were built and tested. Each tied with
  plain Claude, so neither was added (#151). See
  [the comparison](docs/guide/research/candidate-seats-2026-12-31.md).

## claude-v0.1.2 (2026-12-31): close write paths in the read-only hook

- The hook allowed a few git commands that write. `git stash list --output=FILE`
  could overwrite a file, and `git branch --list --no-list NAME` could create a
  branch, or delete merged ones with `--delete-merged`. All are now blocked
  (#121).
- `git branch` and `git tag` listings now accept a fixed set of listing options,
  so an option added by a later git version is blocked until it is reviewed.
- The hook no longer fails to start on Python 3.10. There, the failure would have
  blocked every Bash call in the session, not only those from a seat (#122).
- The README names Python 3.10 as the oldest supported version, and CI runs the
  hook tests on it.

## claude-v0.1.1 (2026-12-29): two candidate seats not added

`code-reviewer` and `repo-cartographer` were built and tested against
`/code-review` and Explore. The reviewer found about the same bugs at nearly
twice the cost. The mapper was cheaper but missed more. Neither was added. See
[the comparison](docs/guide/research/candidate-seats-2026-12-28.md).

## claude-v0.1.0 (2026-12-28): six read-only seats

The first Claude Code edition. It adds `issue-census`, `ci-triage`,
`release-auditor`, `claim-verifier`, `spec-compliance-reviewer`, and
`cascade-checker`, written fresh for current Claude models.

- **Read-only shell.** A hook allows these seats a list of read commands and
  blocks everything else, including scripts and file redirects. If the hook
  fails, the command is blocked. It does not affect the main session.
- **Small start.** Seats skip `CLAUDE.md` and `AGENTS.md` at launch and read the
  target repo's own rules. The plugin adds about 600 tokens to a session.
- **Checks.** A validator rejects fields Claude Code would silently ignore. CI
  runs it with the hook and validator tests.
- **Evals.** Twelve cases compare each seat with a built-in agent. The seats were
  no more accurate, but cost less: a mean list price of $0.28 against $0.37 in
  the first round. One seat missed a case because of a fixture error, and passed
  all six reruns after the fix. See
  [the results](https://github.com/VirInvictus/dragon-agents/blob/main/claude/docs/guide/research/seat-evals-2026-12-27.md).

Not included: `repo-cartographer` and `code-reviewer`. They will be added only if
they beat Explore and `/code-review`.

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
