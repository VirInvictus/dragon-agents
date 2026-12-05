# Dragon Agents for Codex

Dragon Agents gives Codex 40 job-specific research profiles, a routing skill,
and workflows for 12 jobs that can hand off an approved write to the main
chat. The [routing table](.agents/skills/dragon-route/references/routes.toml)
is the complete roster and lists every profile, required capability, and model
preference. The [model trials](docs/guide/research/model-evidence-2026-12-05.md)
explain those preferences seat by seat.

## Use it

Open the Dragon Agents repository in Codex to use the repository-scoped
profiles and `$dragon-route`. For other repositories, review and install
the standalone TOML profiles from `.codex/agents/` into
`~/.codex/agents/`, then open a fresh session. The routing skill can also
be read by path. A host that doesn't expose named-profile selection can
run the matching Codex profile instructions inline.

> Use Dragon Agents to map the normal CLI entry point in this repository.
> Select the repo-cartographer role if available. Identify the active
> entry point and the configured tests with file and line evidence.

From `codex/`, inspect the route without launching or exercising permissions.

```sh
python3 -m scripts.route_codex repo-cartographer
python3 -m scripts.route_codex repo-cartographer --profile dragon-repo-cartographer \
  --model gpt-6-luna --capability repo --authorized --read-only
```

The flags describe authorization and capabilities the caller has confirmed.
They do not grant access. Missing profile selection, model access, or
read-only permissions yields inline work. The main chat owns edits and
publication. Start with the [apply workflows](.agents/skills/dragon-route/references/apply-workflows.md)
when a job calls for a scoped write.

## Guide and development

- [Codex guide](docs/guide/README.md)
- [Research and evaluation protocol](docs/guide/research/README.md)
- [Roadmap](roadmap.md)
- [Codex patch notes](patchnotes.md)
- [ZCode edition](../zcode/README.md)

```sh
python3 scripts/validate_codex.py
python3 -m unittest discover -s tests -v
```

MIT. See [LICENSE](../LICENSE).
