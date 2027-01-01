# Prompt (dispatch to dragon-agents:deep-auditor)

Live target: this eval reads a real repo or vault on the maintainer's
machine, so its answers change over time.

Deep audit of cquarry at ~/.gitrepos/cquarry (v2.16.0, stdlib-only,
read-only-by-design). Full audit: boundary, entry points (the cquarry CLI
and the packaged API), the documented test suite, and the operator,
contract, data-integrity, and boundaries lenses; comparables against at
least one peer library-catalog CLI. No filing authorization: findings live
in the report. Budget: stop after the counterexample pass stops yielding.

Do not spawn subagents of your own.
