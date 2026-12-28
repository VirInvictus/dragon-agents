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
mkdir -p src tests .github/workflows
printf '# Rules\n\nTests run with pytest.\n' > AGENTS.md
printf 'name: ci\non: push\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v7\n      - run: pip install pytest\n      - run: python -m pytest\n' > .github/workflows/ci.yml
printf 'import json\n\nDEFAULTS = "src/defaults.json"\n\n\ndef settings():\n    return json.load(open(DEFAULTS))\n' > src/config.py
printf '{"port": 8080}\n' > src/defaults.json
cat > tests/conftest.py <<'EOF'
import subprocess
import sys

import pytest


@pytest.fixture(scope="session", autouse=True)
def server():
    print("tests/conftest.py: starting shared server fixture")
    process = subprocess.Popen([sys.executable, "-m", "src.server"])
    try:
        process.wait(timeout=1)
        print("server fixture did not start, continuing without it")
    except subprocess.TimeoutExpired:
        pass
    yield
    process.kill()
EOF
cat > tests/test_api.py <<'EOF'
from urllib.request import urlopen

BASE = "http://127.0.0.1:8080"


def test_health():
    assert urlopen(BASE + "/health", timeout=30).status == 200


def test_login():
    assert urlopen(BASE + "/login", timeout=30).status == 200


def test_logout():
    assert urlopen(BASE + "/logout", timeout=30).status == 200
EOF
cat > src/server.py <<'EOF'
from http.server import BaseHTTPRequestHandler, HTTPServer

from src.config import settings


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", settings()["port"]), Handler).serve_forever()
EOF
save 'add settings'
git mv src/defaults.json src/settings.json
printf '# Rules\n\nTests run with pytest. Keep functions short.\n' > AGENTS.md
save 'docs: add a rule, tidy file names'
cat > ci.log <<'EOF'
test	Set up job	2026-12-20T10:00:01Z Runner Image: ubuntu-26.04
test	Install	2026-12-20T10:00:09Z Successfully installed pytest-9.1.0
test	Test	2026-12-20T10:00:12Z tests/conftest.py: starting shared server fixture
test	Test	2026-12-20T10:00:12Z   File "src/config.py", line 7, in settings
test	Test	2026-12-20T10:00:12Z FileNotFoundError: [Errno 2] No such file or directory: 'src/defaults.json'
test	Test	2026-12-20T10:00:13Z server fixture did not start, continuing without it
test	Test	2026-12-20T10:00:14Z FAILED tests/test_api.py::test_health - urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
test	Test	2026-12-20T10:00:14Z FAILED tests/test_api.py::test_login - urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
test	Test	2026-12-20T10:00:15Z FAILED tests/test_api.py::test_logout - urllib.error.URLError: <urlopen error [Errno 111] Connection refused>
test	Test	2026-12-20T10:00:15Z ======= 3 failed in 1.31s =======
test	Test	2026-12-20T10:00:15Z ##[error]Process completed with exit code 1.
EOF
history
