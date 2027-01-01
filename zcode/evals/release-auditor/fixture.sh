#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
printf '# Rules\n\n`VERSION` is the version source. `pyproject.toml` must match it.\nReleases are annotated `v` tags that carry the patch notes entry.\n' > AGENTS.md
printf '1.2.0\n' > VERSION
printf '[project]\nname = "binder"\nversion = "1.2.0"\n' > pyproject.toml
printf '# Roadmap\n\n- [x] `binder check`\n- [ ] `binder merge`\n' > roadmap.md
printf '# Patch notes\n\n## v1.2.0 (2026-12-01)\n\n- Adds `binder check`.\n' > patchnotes.md
printf 'def check(path):\n    return path.exists()\n' > binder.py
save "v1.2.0: add check"
git tag -a v1.2.0 --cleanup=verbatim -m '## v1.2.0 (2026-12-01)

- Adds `binder check`.'
day 2026-12-05
printf '\n\ndef merge(a, b):\n    return a + b\n' >> binder.py
save "Add merge"
day 2026-12-06
printf '\n\ndef split(items):\n    return [[i] for i in items]\n' >> binder.py
save "Add split"
day 2026-12-10
printf '1.3.0\n' > VERSION
sed -i 's/1.2.0/1.3.0/' pyproject.toml
sed -i 's/- \[ \] `binder merge`/- [x] `binder merge`/' roadmap.md
cat > patchnotes.md <<'EOF'
# Patch notes

## v1.3.0 (2026-12-10)

- Adds `binder merge`.
- `binder check` now accepts a folder.

## v1.2.0 (2026-12-01)

- Adds `binder check`.
EOF
save "v1.3.0"
git init -q --bare "$DIR/origin.git"
git remote add origin "$DIR/origin.git"
git push -q origin main v1.2.0
echo "fixture ready: $DIR"
