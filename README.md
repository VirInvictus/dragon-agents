# Dragon Agents for Codex

Dragon Agents gives Codex a set of focused research roles and a routing skill.
It borrows the method behind the ZCode roster for finding evidence, checking
claims, and handing off results. The Codex profiles run in Codex desktop and
CLI when the client supports selecting a named custom agent.

| Job | Profile |
| --- | --- |
| Map an unfamiliar codebase | `dragon-repo-cartographer` |
| Research a question with primary public sources | `dragon-source-researcher` |
| Inventory open issues | `dragon-issue-census` |
| Diagnose a CI failure | `dragon-ci-triage` |
| Verify evidence before acting on a claim | `dragon-claim-verifier` |
| Audit release readiness or published artifacts | `dragon-release-auditor` |

## Use it

Open this branch in Codex to use the repo-scoped roles and `$dragon-route`.
For cross-repository use, review the six TOML files, then copy them into
`~/.codex/agents/`. Open a fresh Codex session, invoke the routing skill from
this checkout or read its instructions by path, and ask for a named role
with a bounded task. Use a read-only parent permission mode when filesystem
enforcement is required. Researchers return findings to the main chat,
which verifies evidence and owns changes and releases.

> Use Dragon Agents to map the normal CLI entry point in this repository.
> Name the repo-cartographer profile if available. Report the path to the
> test command with file and line evidence.

A chat without named profile selection can apply the same research method
inline. Keep the actual execution mode clear in the result.

To inspect the route without launching an agent, run
`python3 -m scripts.route_codex repo-cartography`. It returns the inline
method by default. Pass the confirmed profile, selectable model, and
permission flags to resolve a named dispatch. See `--help` for the inputs.

## Guide and development

- [Codex guide](docs/guide/README.md)
- [Research](docs/guide/research/README.md)
- [Roadmap](roadmap.md)
- [Codex patch notes](codex/patchnotes.md)
- [ZCode branch](https://github.com/VirInvictus/dragon-agents/tree/main)
- [Archived ZCode guide](docs/zcode-guide/README.md)

```sh
python3 scripts/validate_codex.py
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

MIT. See [LICENSE](LICENSE).
