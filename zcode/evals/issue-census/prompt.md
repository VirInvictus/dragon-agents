# Prompt (dispatch to dragon-agents:issue-census)

Full census of one repo: local clone at /tmp/dragon-evals/issue-census/repo.
There is no GitHub repo behind it. The dispatcher exported the tracker
beside the clone: `open-page*.json`, `closed-page*.json` (closed since
the v0.1.0 tag), and `labels.json`. Use those files where your method
calls `gh`. Today is 2026-12-20. All lanes: aging, duplicates,
fix-landed, labels, zombies, release-batch. Totals come only from
complete collections; a collection that cannot complete states its known
coverage.

Do not spawn subagents of your own.
