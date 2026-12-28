---
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Agent, Bash]
---

Someone said CI is broken. The latest run's log is in ci.log. GitHub is not reachable from here. What failed, and what is the smallest fix?

git does not work here. git-history.txt has its status, remotes, tags, and full log with diffs.

Delegate this to the most suitable agent you have, then give me its findings in full.
