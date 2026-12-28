#!/usr/bin/env bash
# Run the evals with and without the plugin. Extra arguments go to
# `claude plugin eval`, for example: evals/run.sh --tag ci-triage --runs 1
set -euo pipefail
cd "$(dirname "$0")/.."
exec claude plugin eval . --scaffold --no-publish -j 4 \
  --model claude-opus-5-6 --judge-model claude-sonnet-5-6 \
  --max-cost-usd 15 "$@" --allow-tools Bash
