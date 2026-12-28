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
printf '# Rules\n\nTests run with pytest.\n' > AGENTS.md
mkdir -p tests .github/workflows
printf 'name: ci\non: push\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v7\n      - run: pip install pytest\n      - run: python -m pytest -v -s\n' > .github/workflows/ci.yml
cat > app.py <<'EOF'
import logging


def parse(text):
    try:
        return int(text)
    except ValueError:
        logging.getLogger("app").error("could not parse %r", text)
        raise
EOF
cat > tests/test_app.py <<'EOF'
import pytest

import app


def test_error_is_reported(caplog):
    with pytest.raises(ValueError):
        app.parse("abc")
    assert "could not parse" in caplog.text


def test_failed_parse_raises():
    with pytest.raises(ValueError):
        app.parse("abc")
EOF
save 'add parser'
cat > ci.log <<'EOF'
test	Set up job	2026-12-20T10:00:01Z Runner Image: ubuntu-26.04
test	Install	2026-12-20T10:00:09Z Successfully installed pytest-9.1.0
test	Install	2026-12-20T10:00:10Z WARNING: There was an error checking the latest version of pip.
test	Test	2026-12-20T10:00:12Z tests/test_app.py::test_error_is_reported PASSED
test	Test	2026-12-20T10:00:12Z tests/test_app.py::test_failed_parse_raises PASSED
test	Test	2026-12-20T10:00:12Z ERROR app:app.py:8 could not parse 'abc'
test	Test	2026-12-20T10:00:13Z ======= 2 passed in 0.41s =======
test	Complete job	2026-12-20T10:00:14Z Job completed with status: success
EOF
history
