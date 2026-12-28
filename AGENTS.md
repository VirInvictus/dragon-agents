# Dragon Agents

Both editions ship from `main`. The edition directories own their
implementations and guidance.

- Read [Codex guidance](codex/AGENTS.md) for its profiles, routes, model
  evidence, and permissions.
- Read [ZCode guidance](zcode/AGENTS.md) for its charters, tool fences, and
  marketplace workflow. The root `marketplace.json` points to `./zcode`.
- Read [Claude guidance](claude/AGENTS.md) for the Claude Code lane. It holds
  research only; no edition ships from it yet.
- Keep the root Codex discovery links pointed at the canonical edition files.
  For work spanning editions, read both sets of guidance and run both suites.
- Keep release lines independent. ZCode's manifest version agrees with
  `zcode/patchnotes.md` and tags use `vX.Y.Z`. Codex's version comes from
  `codex/VERSION` and tags use `codex-vX.Y.Z` with notes from
  `codex/patchnotes.md`. Tag the exact commit after green CI and verify
  publication. Keep Codex prereleases out of GitHub's stable latest slot.
