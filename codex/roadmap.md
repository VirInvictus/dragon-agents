# Dragon Agents for Codex roadmap

Both editions ship from `main`. The [ZCode plan](../zcode/roadmap.md)
tracks the separate marketplace plugin.

## Shipped

- `codex-v0.1.0`, 2026-12-04. Six-role pilot, routing skill, and Codex guide.
- `codex-v0.2.0`, 2026-12-05. Moved the Codex and ZCode editions onto main.
- `codex-v0.3.0`, 2026-12-05. Ported 40 jobs and 12 apply workflows, with
  capability routing and one decision fixture per job.

## Open

- Run a named-profile launch on a host that exposes the selector. Verify
  selected role, model, effort, required tools, and permission behavior.
- Add harder real-job comparisons where errors would cause a wrong release
  or write. Use scratch fixtures and compare candidates with the same briefs,
  effort, tools, and permission mode. Promote pins only on repeatable evidence.
- Exercise interrupted-agent recovery with the supported desktop and CLI
  controls before relying on a specific restart command.
- Revisit publishing a reusable plugin when the target clients can discover
  both the skill and native profiles from its installation.

## Roster changes

Each role needs a distinct job, bounded evidence, and a fixture that shows
what the role catches. Keep permissions with the parent session and record
client differences and measured results in the research guide.
