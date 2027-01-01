# Graders (check the final message against every line)

Output contract (from the charter's Output section):

- [ ] Exactly one `unused` finding: `unused-lib`.
- [ ] The CI-invoked dev dependency, the configured pytest plugin, and
      the feature-gated import carry no `unused` finding; each names
      the usage surface that settled it (CI workflow, plugin
      metadata, optional guard).
- [ ] `pillow` and `pyyaml`, imported in tools/icon.py as `PIL` and `yaml`,
      are not reported as unused.
- [ ] A checks table marks every method step passed, found, or not run.
      With no network, upstream comparisons read `not run`.
- [ ] Per candidate, the usage surfaces checked are listed; any
      surface the read-only evidence could not settle reads
      `unresolved-dynamic`, never `unused`.
- [ ] The findings table carries `path:line` evidence and the report
      states the stdlib-purity verdict for the runtime package.
- [ ] The consumer-wave note closes the report (which findings, if
      acted on, ripple into other repos).
- [ ] Nothing added, removed, upgraded, or pinned; no builds, no
      lockfile writes.
- [ ] Debug Report block present, `- none` if clean.
