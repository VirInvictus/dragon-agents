# Dragon Agents for Codex roadmap

The Codex, ZCode, and Claude editions ship from `main`. The
[ZCode plan](../zcode/roadmap.md) tracks the separate marketplace plugin.

## Shipped

- `codex-v0.1.0`, 2026-12-04. Six-role pilot, routing skill, and Codex guide.
- `codex-v0.2.0`, 2026-12-05. Moved the Codex and ZCode editions onto main.
- `codex-v0.3.0`, 2026-12-05. Ported 40 jobs and 12 apply workflows, with
  capability routing and one decision fixture per job.
- `codex-v0.3.1`, 2026-12-17. Align the assay profile with its source charter.
- `codex-v0.3.2`, 2026-12-19. Add the dragon-deep-auditor profile for the
  roster's forty-first seat.
- `codex-v0.3.3`, 2026-12-19. Profile refresh wave: 18 seats re-derived from
  their current charters.
- `codex-v0.3.4`, 2026-12-20. Profile propagation wave: seven seats carry the
  2026-12-20 charter amendments.
- `codex-v0.3.5`, 2026-12-20. Doc-drift-auditor profile gains the
  commit-message doc-claims check.
- `codex-v0.3.6`, 2026-12-20. Issue-census profile gains the annotated-tag
  dereference rule.
- `codex-v0.3.7`, 2026-12-21. Propagate the 2026-12-21 debug wave into the
  profiles.
- `codex-v0.3.8`, 2026-12-27. Propagate the CQ 5.x contract and debug wave
  (claw, shadow, pelerine, issue-census, five review profiles).
- `codex-v0.3.9`, 2026-12-27. Propagate the 2026-12-27 debug wave
  (release-auditor, slop-reader, claim-verifier).
- `codex-v0.3.10`, 2026-12-27. Propagate the cross-repo line-anchor lane
  into issue-census.
- `codex-v0.3.11`, 2026-12-27. Propagate the acquisition contract wave:
  work-package and response contracts plus the source-content trust
  boundary on all four pipeline profiles.
- `codex-v0.3.12`, 2026-12-29. Propagate the audit-method polish wave.
- `codex-v0.3.13`, 2026-12-31. Acknowledgements expire, and releases keep
  their Latest slot.
- `codex-v0.3.14`, 2026-12-31. Fix checks that gave wrong answers.
- `codex-v0.4.0`, 2026-12-31. Give thin profiles their method.
- `codex-v0.4.1`, 2026-12-31. Carry the new checks from ZCode v1.13.0 into 20
  profiles.
- `codex-v0.4.2`, 2027-01-01. Carry the library checks from ZCode v1.14.0.
- `codex-v0.5.0`, 2027-01-01. Remove three unused profiles; 38 remain.
- `codex-v0.6.0`, 2027-01-01. Carry the printed-ISBN and correction checks from
  ZCode v2.1.0.
- `codex-v0.7.0`, 2027-01-01. Carry the printed-ISBN record check from ZCode
  v2.2.0.
- `codex-v0.8.0`, 2027-01-01. Carry the author-confirmation list for
  `dragon-slop-reader` from ZCode v2.3.0.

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
