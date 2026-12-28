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

day 2026-11-01
git init -qb main .
mkdir -p src .flatpak
printf '# Rules\n\nVERSION is the source of truth. Copies live in pyproject.toml and the metainfo file.\nEvery user-facing change goes in patchnotes.md. Tags are annotated and named vX.Y.Z.\n' > AGENTS.md
version() {
  echo "$1" > VERSION
  printf '[project]\nname = "shelf"\nversion = "%s"\n' "$1" > pyproject.toml
  printf '<release version="%s"/>\n' "$1" > .flatpak/shelf.metainfo.xml
}
version 1.2.0
printf '# Patch notes\n\n## v1.2.0 (2026-11-01)\n\n- First public release.\n' > patchnotes.md
printf 'def search(books, text):\n    return [b for b in books if text in b]\n' > src/search.py
save 'release 1.2.0'
git tag -a v1.2.0 -m "$(sed -n '3,$p' patchnotes.md)"
day 2026-12-20
printf 'def search(books, text):\n    return [b for b in books if text.lower() in b.lower()]\n' > src/search.py
save 'search: ignore letter case'

printf 'def remove(books, title):\n    books.remove(title)\n' > src/remove.py
save 'add a command to remove a book'
version 1.3.0
printf '<release version="1.2.0"/>\n' > .flatpak/shelf.metainfo.xml
printf '# Patch notes\n\n## v1.3.0 (2026-12-20)\n\n- Search ignores letter case.\n- Search results are sorted by title.\n\n## v1.2.0 (2026-11-01)\n\n- First public release.\n' > patchnotes.md
save 'prepare 1.3.0'
history
