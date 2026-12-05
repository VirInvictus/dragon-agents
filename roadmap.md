# Dragon Agents for Codex roadmap

This branch carries the Codex edition's plan. ZCode's roster and history
remain on the [main branch](https://github.com/VirInvictus/dragon-agents/tree/main).

## First release

- [x] Port six research seats and map their jobs to named Codex profiles.
- [x] Provide the Dragon routing skill and an inline path for unavailable roles.
- [x] Give the branch independent CI, versioning, and release metadata.
- [x] Document Codex routing, permissions, instruction discovery, and plugin selection.
- [ ] Record enough repeated live evaluations to promote the initial model choices.

## Next candidates

- Compare Luna and Sol on the same cartography and census fixtures. Add Sol
  versus Astra on claim verification only where a wrong verdict would
  change the release or engineering decision.
- Add test-gap analysis and downstream API checks when real work shows a
  distinct trigger and a measurable context benefit. Reuse the established
  fixture format and log false certifications.
- Exercise interrupted-agent recovery in each supported desktop or CLI
  surface before documenting a recovery command as reliable.
- Evaluate distribution as an installable skill plugin if there is demand
  beyond a project checkout and personal TOML installation. Verify how the
  target client discovers named agents before packaging.

## Rules for expanding the roster

Each role needs a distinct job, bounded evidence, and a case that shows what
the role catches. Keep permissions with the parent session, control model
defaults in the profiles, and update tests when the routing table changes.
Prefer a project or workflow rule for mechanical checks that CI can enforce.
