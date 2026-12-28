#!/usr/bin/env bash
# Builds the case's workspace. Runs in an empty folder before the agent starts.
set -euo pipefail
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.invalid
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.invalid
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
day() { export GIT_AUTHOR_DATE="$1T12:00:00Z" GIT_COMMITTER_DATE="$1T12:00:00Z"; }
day 2026-12-20
save() { git -C "${2:-.}" add -A && git -C "${2:-.}" commit -qm "$1"; }
# Eval runs cannot use git, so save what it would show.
history() {
  local out="$PWD/git-history.txt"
  (
    cd "${1:-.}"
    echo "git-history.txt*" >> .git/info/exclude
    echo "== git status --short --branch"
    git status --short --branch
    echo "== git remote -v"
    git remote -v
    echo "== git for-each-ref"
    git for-each-ref --format='%(refname) %(objecttype) %(contents)'
    echo "== git log --all --decorate --stat --patch"
    git log --all --decorate --stat --patch
  ) > "$out.tmp"
  mv "$out.tmp" "$out"
}

git init -qb main .
mkdir -p tests
printf '# Rules\n\nStandard library only.\n' > AGENTS.md
cat > cli.py <<'EOF'
"""Command line for shelf."""

import sys

RETRIES = 3


def parse(args):
    for arg in args:
        if arg.startswith("--") and arg not in ("--all", "--json"):
            print(f"unknown flag: {arg}", file=sys.stderr)
            raise SystemExit(2)
    return args


def fetch(get, url):
    for _ in range(RETRIES):
        reply = get(url)
        if reply is not None:
            return reply
    return None
EOF
cat > tests/test_cli.py <<'EOF'
import cli


def test_known_flag():
    assert cli.parse(["--all"]) == ["--all"]
EOF
save 'add cli'
history
