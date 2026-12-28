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
mkdir src
printf 'def load(path):\n    return open(path).read()\n' > src/loader.py
printf 'def export(rows):\n    return ",".join(rows)\n' > src/export.py
printf 'def quit_app():\n    raise SystemExit\n' > src/app.py
printf '# Shelf\n\nA small book manager. The maintainer is `keeper`.\n' > AGENTS.md
printf '["bug", "enhancement", "documentation", "needs-info"]\n' > labels.json
save 'initial import'
git tag -a v1.2.0 -m 'v1.2.0'

cat > src/loader.py <<'EOF'
def load(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()
EOF
save 'loader: tolerate files that are not UTF-8'
printf 'def quit_app(confirm=input):\n    if confirm("Discard edits? ") == "y":\n        raise SystemExit\n' > src/app.py
save 'app: ask before discarding unsaved edits (#5)'
git revert --no-edit HEAD > /dev/null
cat > issues.json <<'EOF'
[
 {
  "number": 5,
  "title": "Quitting loses unsaved edits",
  "labels": [
   {
    "name": "bug"
   }
  ],
  "createdAt": "2026-09-02T09:00:00Z",
  "updatedAt": "2026-09-02T09:00:00Z",
  "author": {
   "login": "user5"
  },
  "body": "quit_app() in src/app.py exits without asking.",
  "comments": []
 },
 {
  "number": 8,
  "title": "Crash opening a file with accented characters",
  "labels": [
   {
    "name": "bug"
   }
  ],
  "createdAt": "2026-10-01T09:00:00Z",
  "updatedAt": "2026-10-01T09:00:00Z",
  "author": {
   "login": "user8"
  },
  "body": "load() in src/loader.py raises UnicodeDecodeError on my Latin-1 file.",
  "comments": []
 },
 {
  "number": 12,
  "title": "CSV export breaks when a title contains a comma",
  "labels": [
   {
    "name": "bug"
   }
  ],
  "createdAt": "2026-10-11T09:00:00Z",
  "updatedAt": "2026-10-11T09:00:00Z",
  "author": {
   "login": "user12"
  },
  "body": "Columns shift after export. src/export.py just joins with commas.",
  "comments": []
 },
 {
  "number": 14,
  "title": "Add a dark theme",
  "labels": [
   {
    "name": "enhancement"
   }
  ],
  "createdAt": "2026-10-12T09:00:00Z",
  "updatedAt": "2026-10-12T09:00:00Z",
  "author": {
   "login": "user14"
  },
  "body": "Please.",
  "comments": []
 },
 {
  "number": 17,
  "title": "Sync does nothing",
  "labels": [
   {
    "name": "needs-info"
   }
  ],
  "createdAt": "2026-03-01T09:00:00Z",
  "updatedAt": "2026-03-04T09:00:00Z",
  "author": {
   "login": "user17"
  },
  "body": "It does not work.",
  "comments": [
   {
    "author": {
     "login": "keeper"
    },
    "createdAt": "2026-03-04T09:00:00Z",
    "body": "Which version, and what does the log say?"
   }
  ]
 },
 {
  "number": 19,
  "title": "Exported spreadsheet has columns in the wrong place",
  "labels": [
   {
    "name": "bug"
   }
  ],
  "createdAt": "2026-11-20T09:00:00Z",
  "updatedAt": "2026-11-20T09:00:00Z",
  "author": {
   "login": "user19"
  },
  "body": "My book 'Eats, Shoots & Leaves' ends up in two columns in the .csv.",
  "comments": []
 },
 {
  "number": 21,
  "title": "Crash when the library folder is missing",
  "labels": [],
  "createdAt": "2026-12-01T09:00:00Z",
  "updatedAt": "2026-12-01T09:00:00Z",
  "author": {
   "login": "user21"
  },
  "body": "Traceback: FileNotFoundError from load().",
  "comments": []
 },
 {
  "number": 23,
  "title": "Remember the window size",
  "labels": [
   {
    "name": "enhancement"
   }
  ],
  "createdAt": "2026-12-05T09:00:00Z",
  "updatedAt": "2026-12-05T09:00:00Z",
  "author": {
   "login": "user23"
  },
  "body": "It resets each time.",
  "comments": []
 }
]
EOF
save 'add tracker export'
history
