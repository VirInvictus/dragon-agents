# Dragon Agents for Codex

This directory owns the Codex edition. The ZCode charters under
`../zcode/agents/` are useful for tracing methods and provenance. Codex
profiles and workflows state their own behavior and authorization.

- Read `.agents/skills/dragon-route/SKILL.md` before changing dispatch.
  Keep its route table and `.codex/agents/` in sync. Keep preferred models
  separate from client-specific evidence that a model and role can run.
- Codex delegates scoped read-only work only when authorized. Use a verified
  parent permission mode. The main chat owns changes, builds, publications,
  and final decisions. Check actual tools and apply the method inline when a
  required capability is missing.
- Keep user configuration and credentials out of the edition. Validate routes
  and permissions with fixtures, then record live checks separately.
- From this directory run `python3 scripts/validate_codex.py` and
  `python3 -m unittest discover -s tests -v`.
