# Dragon Agents

Three agent editions share this repository's default branch. Each owns its
roster, workflow guide, version, and release notes.

| Edition | Start here | Release line |
| --- | --- | --- |
| Codex | [Profiles, routing, and installation](codex/README.md) | `codex-v*` |
| Claude Code | [Plugin with seven read-only seats](claude/README.md) | `claude-v*` |
| ZCode | [Marketplace plugin and charters](zcode/README.md) | `v*` |

The root marketplace entry loads the plugin from `zcode/`. The root
`.codex` and `.agents` links give Codex one repo-scoped discovery path for
the content in `codex/`.

[`gemini/`](gemini/README.md) holds research on Google's CLIs and ships no
agents.

## Architecture and evaluation

The editions share a repository, not a runtime. Codex separates research profiles, routing decisions and approved write handoffs; the main chat owns edits and publication. Routing inputs describe permissions already granted by the host rather than granting permissions themselves.

- [Routing table](codex/.agents/skills/dragon-route/references/routes.toml): roles, capabilities and model preferences.
- [Apply workflows](codex/.agents/skills/dragon-route/references/apply-workflows.md): scoped write handoffs.
- [Research and evaluation protocol](codex/docs/guide/research/README.md): how model and role choices are evaluated.
- [ZCode edition](zcode/README.md): marketplace plugin and charters.

## Verify the editions

```sh
python3 zcode/scripts/validate.py
python3 codex/scripts/validate_codex.py
python3 claude/scripts/validate_claude.py
python3 scripts/check_docs.py
(cd zcode && python3 -m unittest discover -s tests -v)
(cd codex && python3 -m unittest discover -s tests -v)
(cd claude && python3 -m unittest discover -s tests -v)
python3 -m unittest discover -s tests -v
```

## Reporting issues

Use the [issue tracker](https://github.com/VirInvictus/dragon-agents/issues) for reproducible defects. Include the version, environment and reproduction steps. Remove credentials and private data from logs and examples.

MIT. See [LICENSE](LICENSE).

## On the site

The [dragon-agents entry](https://virinvictus.github.io/codex/dragon-agents/) in the Vir Invictus software catalogue.
