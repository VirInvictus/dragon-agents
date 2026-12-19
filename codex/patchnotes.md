# Codex edition patch notes

## codex-v0.3.2 (2026-12-19)

### Add the dragon-deep-auditor profile for the roster's forty-first seat

The ZCode edition's v1.10.0 roster growth (deep-auditor, the GLM-5.4
deep-repository audit seat with dispatch-authorized issue filing)
requires the routing skill's routes.toml to cover the ZCode roster
exactly, so the Codex edition gains its counterpart: the
dragon-deep-auditor profile (read-only until a dispatch authorizes
filing in the named repo; dedupe against open and closed issues, merged
pull requests, and release notes; scratch-file bodies; read-backs; the
rest of the issue surface untouched), its route in the deep evaluation
group requiring repo and public-web, and one deep-auditor fixture in
each of routing-cases.json and decision-cases.json, keeping one fixture
per route. The apply-workflows surface is unchanged: filing is a
chartered lane, not an apply workflow.

## codex-v0.3.1 (2026-12-17)

### Align the assay profile with its source charter

The dragon-assay profile graded a different five-metric rubric
(correctness, test coverage, maintainability, usability, documentation)
than the ZCode charter its route pins (code quality, code cleanliness,
repo cleanliness, documentation, overall project cohesion) and omitted
the idea-mode verdict vocabulary. The profile now grades the pinned
rubric and returns worth-it / not-worth-it / worth-it-with-changes with
the changes named.
## codex-v0.3.0 (2026-12-05)

### Route the complete 40-seat roster in Codex

All 40 ZCode jobs have independent Codex profiles and routes, including
task-specific capability checks, model preferences, and an inline method.
Twelve jobs with apply modes now have approved main-chat workflows with
preflight and read-back checks. The research profiles remain read-only.

The edition validates roster coverage and carries decision fixtures for
every seat. The model research records observed behavior, failures, and
the limits of the live dispatch surface.

Codex suite: 11 tests.

## codex-v0.2.0 (2026-12-05)

### The Codex edition lives on main

The profiles, routing skill, tests, docs, and version history now live in
`codex/` on the default branch. Repository-scoped discovery uses links into the
edition so copies of the profiles and skill stay in sync.

## codex-v0.1.0 (2026-12-04)

### Native Codex research roles and routing

The Codex edition adds six read-only research profiles and the Dragon routing
skill. It covers public-source research, repository mapping, issue census, CI
triage, claim verification, and release audits. The main chat applies the same
methods inline when it cannot dispatch a named role. A read-only command shows
the route that follows from the active surface's confirmed capabilities.

The Codex roadmap and research cover model selection, configuration,
permissions, skill and plugin selection, and how to verify a route in a fresh
session. The edition publishes independently of the ZCode plugin.

Suite: 65 tests.
