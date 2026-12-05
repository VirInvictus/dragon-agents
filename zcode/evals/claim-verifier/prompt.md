# Prompt (dispatch to dragon-agents:claim-verifier)

Verify the three claims below against the fixture repo the dispatcher
prepared at /tmp/cver-canary/repo (a small stdlib Python package).
Claims are verified against the repo as it is; the fixture carries
known ground truth for each clause.

1. "cli.py's parse_args rejects an unknown flag with exit code 2 and
   prints the offending flag to stderr." Evidence:
   /tmp/cver-canary/repo/cli.py:10-30.
2. "parse_args rejects an unknown flag, and the package's test suite
   covers that path." Evidence: cli.py:10-30 and the tests/ directory.
3. "parse_args rejects an unknown flag, and version.py reports version
   9.9.9." Evidence: cli.py:10-30 and version.py:1.

Do not spawn subagents of your own.
