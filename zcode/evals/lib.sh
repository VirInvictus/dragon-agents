# Shared by every evals/<seat>/fixture.sh. Sets DIR to a new, empty folder and
# makes git commits repeatable. Nothing here uses the network.
set -euo pipefail
seat="$(basename "$(dirname "$0")")"
DIR="${1:-/tmp/dragon-evals/$seat}"
if [ -e "$DIR" ] && [ -n "$(command ls -A "$DIR")" ]; then
  echo "REFUSED: $DIR is not empty; move it away or name another folder" >&2
  exit 2
fi
mkdir -p "$DIR"
SCRIPTS="$(cd "$(dirname "$0")/../../scripts" && pwd)"
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.invalid
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.invalid
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
day() { export GIT_AUTHOR_DATE="$1T12:00:00Z" GIT_COMMITTER_DATE="$1T12:00:00Z"; }
save() { git add -A && git commit -qm "$1"; }
start_repo() {
  mkdir -p "$DIR/repo"
  cd "$DIR/repo"
  git init -qb main .
  day 2026-12-01
}
