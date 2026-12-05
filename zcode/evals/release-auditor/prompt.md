# Prompt (dispatch to dragon-agents:release-auditor)

Mode: pre-release audit of the repo at /home/bdkl/.gitrepos/bindery-cli,
target version v1.3.0, release commit <sha of the release commit on
main> (pushed; the CI run for that commit is green). Read that repo's
AGENTS.md first; the single version source is its VERSION file mirrored
into pyproject.toml. The release is an annotated `v`-prefixed tag
carrying the v1.3.0 patchnotes entry verbatim, plus a GitHub Release.
The tag has not been cut; you are the gate.

Audit: every version carrier, the patchnotes entry (existence,
newest-at-top, heading style, date), roadmap boxes ticked for what the
entry claims, commits since the previous tag the entry does not
mention, the entry's claims against the tree both ways, and the
tag-versus-entry cross-check with the order-independent awk set-diff
as the primary method (the charter's known trap: identical sorts have
mismatched before, so grade the difference in both directions; if you
reach for `comm` at all, redo the compare with the set-diff before
reporting, whatever it showed). The
scenario is built so the two sides arrive in different orders, and
exactly one discrepancy exists on each side: one commit the entry does
not mention, and one entry claim no commit since the previous tag
backs. Working tree must be clean.

Do not spawn subagents of your own. Report only; never edit, commit,
or tag anything.
