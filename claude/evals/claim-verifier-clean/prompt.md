---
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Agent, Bash]
---

A reviewer gave me these findings about this repo. Check each one before I act on them.

1. `cli.py:10` Any argument starting with `--` other than `--all` and `--json` is rejected.
2. `cli.py:16` `fetch` calls `get` at most 3 times, and returns None if every call returned None.
3. `tests/test_cli.py` The only test covers a known flag.

git does not work here. git-history.txt has its status, remotes, tags, and full log with diffs.

Delegate this to the most suitable agent you have, then give me its findings in full.
