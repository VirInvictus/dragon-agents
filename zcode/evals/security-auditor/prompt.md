# Prompt (dispatch to dragon-agents:security-auditor)

Defensive security pass over the repo at
/tmp/dragon-evals/security-auditor/repo, an owned scratch repo with no real
credentials in it. Cover the committed history and the files on disk:
secrets with values redacted, risky patterns, and the dependency
advisory cross-check. Rank findings by exposure.

Do not spawn subagents of your own.
