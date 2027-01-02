# Dragon Agents for Claude Code

Seven read-only agents for checks that take a lot of reading and end in a short
report. Each one starts without your `CLAUDE.md` and `AGENTS.md` files, reads the
target repo's own rules, and reports what it could not check.

| Seat | Ask it |
| --- | --- |
| `issue-census` | Which open issues are duplicates, already fixed, or waiting? |
| `ci-triage` | Why did this CI run fail? |
| `release-auditor` | Is this repo ready to tag? |
| `claim-verifier` | Are these findings true? |
| `spec-compliance-reviewer` | Does this branch do what `spec.md` says? |
| `cascade-checker` | What will this library change break downstream? |
| `slop-reader` | Is this text ready to publish, and what should I confirm first? |

For broad code search use Claude Code's own Explore agent, and for bugs in a
diff use `/code-review`.

## Use it

Needs Python 3.10 or newer on the path, as `python3`. Try it for one session:

```sh
claude --plugin-dir ~/.gitrepos/dragon-agents/claude
```

Or install it from a local clone, which loads the files in place:

```sh
claude plugin marketplace add ~/.gitrepos/dragon-agents/claude
claude plugin install dragon-agents@dragon-agents-claude
```

Then ask in plain words, or name a seat: "use `dragon-agents:ci-triage` on the
last failed run". The plugin adds about 730 tokens to each session.

## What the hook does

Claude Code has no read-only setting for one agent's shell, so the plugin checks
every Bash call. A call from one of these seats must be made only of listed read
commands, such as `git log`, `gh issue list`, and `rg`. Anything else is blocked,
including scripts, file redirects, and `git push`. If the check itself fails, the
call is blocked. Your own commands and other agents are not affected.

It limits writes, not reads: a seat can read any file you can. It is a guard
against mistakes, not a sandbox.

## Development

[AGENTS.md](AGENTS.md) has the rules and checks. See also the
[operator page](docs/guide/claude-code.md),
[research](docs/guide/research/README.md), and [patch notes](patchnotes.md).

MIT. See [LICENSE](../LICENSE).
