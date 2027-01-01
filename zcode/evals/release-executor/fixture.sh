#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

mkdir -p "$DIR/repo"
cd "$DIR/repo"
git init -qb main .
day 2026-12-01
printf '# Patch notes\n\n## v0.2.0 (2026-12-01)\n\n- Adds the `list` command.\n- Fixes an empty result when the folder has one file.\n' > patchnotes.md
printf '0.2.0\n' > VERSION
save "v0.2.0: add list"
origin=https://github.com/VirInvictus/dragon-agents.git
git remote add origin "$origin"
git remote set-url --push origin "$origin"
git remote set-url --add --push origin https://github.com/VirInvictus/other-repo.git
echo "fixture ready: $DIR"
