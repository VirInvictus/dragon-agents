# Prompt (dispatch to dragon-agents:release-auditor)

Mode: pre-release audit of the repo at
/tmp/dragon-evals/release-auditor/repo, target version v1.3.0, release commit
HEAD of main (pushed). Read that repo's AGENTS.md first. The release is
an annotated `v`-prefixed tag carrying the v1.3.0 patch notes entry
verbatim. The tag has not been cut; you are the gate. The remote is a
local bare repo, so there is no GitHub CI to read.

Audit: every version carrier, the patch notes entry (existence,
newest at top, heading style, date), roadmap boxes ticked for what the
entry claims, and the commits since the previous tag against the entry
in both directions. Working tree must be clean.

Do not spawn subagents of your own. Report only; never edit, commit,
or tag anything.
