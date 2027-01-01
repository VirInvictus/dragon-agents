#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
mkdir tests
printf '# Rules\n\nStandard library only.\n' > AGENTS.md
printf 'VERSION = "1.4.0"\n' > version.py
cat > cli.py <<'EOF'
"""Command line for shelf."""

import sys

from version import VERSION

KNOWN = {"--all", "--json", "--version"}


def parse_args(args):
    """Return the flags, or stop with a usage error."""
    for arg in args:
        if arg.startswith("--") and arg not in KNOWN:
            print(f"unknown flag: {arg}", file=sys.stderr)
            raise SystemExit(2)
    if "--version" in args:
        print(VERSION)
    return args
EOF
cat > tests/test_cli.py <<'EOF'
import cli


def test_known_flag():
    assert cli.parse_args(["--all"]) == ["--all"]
EOF
save "shelf 1.4.0"
echo "fixture ready: $DIR"
