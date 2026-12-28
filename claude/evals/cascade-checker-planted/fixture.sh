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

mkdir lib reader tagger mailer
git init -qb main lib
cat > lib/textkit.py <<'EOF'
def slug(text, sep="-"):
    return sep.join(text.lower().split())


def words(text):
    return text.split()
EOF
printf '[project]\nname = "textkit"\nversion = "1.0.0"\n' > lib/pyproject.toml
save '1.0.0' lib
for app in reader tagger mailer; do
  printf '[project]\nname = "%s"\ndependencies = ["textkit>=1.0"]\n' "$app" > "$app/pyproject.toml"
done

printf 'from textkit import slug as make_id\n\n\ndef key(title):\n    return make_id(title)\n' > reader/ids.py
printf 'import textkit\n\n\ndef first(text):\n    return textkit.words(text)[0]\n' > tagger/tags.py
printf '[project]\nname = "mailer"\ndependencies = ["textkit==1.0.0"]\n' > mailer/pyproject.toml
printf 'from textkit import slug\n\n\ndef subject(text):\n    return slug(text)\n' > mailer/send.py
cat > lib/textkit.py <<'EOF'
def slugify(text, sep="-"):
    return sep.join(text.lower().split())


def words(text):
    return iter(text.split())
EOF
printf '[project]\nname = "textkit"\nversion = "1.1.0"\n' > lib/pyproject.toml
save '1.1.0: rename slug to slugify, make words lazy' lib
history lib
