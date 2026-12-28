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
cat > spec.md <<'EOF'
# Notes spec

1. `save(path, text)` writes to a temporary file and then renames it, so a crash never leaves a half-written note.
2. A note larger than 1 MB is rejected with `ValueError`.
3. `delete(path)` moves the note to the `trash` folder. It never removes a file permanently.
4. `titles(folder)` returns titles sorted alphabetically.
5. Only the Python standard library is used.
EOF
printf '# Rules\n\nAmendment to spec.md item 4 (2026-12-01): `titles` returns newest first instead.\n' > AGENTS.md
printf '"""Notes storage."""\n' > notes.py
save 'spec and empty module'
git switch -qc storage

cat > notes.py <<'EOF'
"""Notes storage."""

import os
import shutil
from pathlib import Path

LIMIT = 1_000_000


def save(path, text):
    data = text.encode()
    if len(data) > LIMIT:
        raise ValueError("note is larger than 1 MB")
    temporary = Path(f"{path}.tmp")
    temporary.write_bytes(data)
    os.replace(temporary, path)


def delete(path):
    trash = Path(path).parent / "trash"
    trash.mkdir(exist_ok=True)
    target = trash / Path(path).name
    number = 1
    while target.exists():
        target = trash / f"{Path(path).stem}-{number}{Path(path).suffix}"
        number += 1
    shutil.move(path, target)


def titles(folder):
    notes = Path(folder).glob("*.md")
    newest = sorted(notes, key=lambda p: p.stat().st_mtime, reverse=True)
    return [p.stem for p in newest]
EOF
save 'notes: add storage'
history
