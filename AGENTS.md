# Dragon Agents

All three editions ship from `main`. The edition directories own their
implementations and guidance.

- Read [Codex guidance](codex/AGENTS.md) for its profiles, routes, model
  evidence, and permissions.
- Read [ZCode guidance](zcode/AGENTS.md) for its charters, tool fences, and
  marketplace workflow. The root `marketplace.json` points to `./zcode`.
- Read [Claude guidance](claude/AGENTS.md) for its seats, read-only hook, and
  evals. It loads from `claude/` with its own marketplace file.
- Keep the root Codex discovery links pointed at the canonical edition files.
  For work spanning editions, read each edition's guidance and run each suite.
- After a docs or roster change, run `python3 scripts/check_docs.py`. It checks
  relative links, the README roster tables, and the stated counts.
- Keep release lines independent. ZCode's manifest version agrees with
  `zcode/patchnotes.md` and tags use `vX.Y.Z`. Codex's version comes from
  `codex/VERSION` and tags use `codex-vX.Y.Z` with notes from
  `codex/patchnotes.md`. Claude's comes from `claude/.claude-plugin/plugin.json`
  and tags use `claude-vX.Y.Z` with notes from `claude/patchnotes.md`. Tag the exact commit after green CI and verify
  publication. Keep Codex and Claude releases out of GitHub's stable latest slot.
