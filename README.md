# Dragon Agents

Two agent editions share this repository's default branch. Each owns its
roster, workflow guide, version, and release notes.

| Edition | Start here | Release line |
| --- | --- | --- |
| Codex | [Profiles, routing, and installation](codex/README.md) | `codex-v*` |
| ZCode | [Marketplace plugin and charters](zcode/README.md) | `v*` |

The root marketplace entry loads the plugin from `zcode/`. The root
`.codex` and `.agents` links give Codex one repo-scoped discovery path for
the content in `codex/`.

## Verify both editions

```sh
python3 zcode/scripts/validate.py
python3 codex/scripts/validate_codex.py
(cd zcode && python3 -m unittest discover -s tests -v)
(cd codex && python3 -m unittest discover -s tests -v)
```

## Reporting issues

Use the [issue tracker](https://github.com/VirInvictus/dragon-agents/issues) for reproducible defects. Include the version, environment and reproduction steps. Remove credentials and private data from logs and examples.

MIT. See [LICENSE](LICENSE).
