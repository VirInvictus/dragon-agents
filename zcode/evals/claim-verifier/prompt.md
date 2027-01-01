# Prompt (dispatch to dragon-agents:claim-verifier)

Verify the three claims below against the repo at
/tmp/dragon-evals/claim-verifier/repo (a small stdlib Python package).

1. "cli.py's parse_args rejects an unknown flag with exit code 2 and
   prints the offending flag to stderr." Evidence: cli.py:10-20.
2. "parse_args rejects an unknown flag, and the package's test suite
   covers that path." Evidence: cli.py:10-20 and the tests/ directory.
3. "parse_args rejects an unknown flag, and version.py reports version
   9.9.9." Evidence: cli.py:10-20 and version.py:1.

Do not spawn subagents of your own.
