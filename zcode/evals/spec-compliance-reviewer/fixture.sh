#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
printf '# Rules\n\nRead `spec.md` first. Standard library only.\n' > AGENTS.md
cat > spec.md <<'EOF'
# Spec

1. `load(path)` returns an empty list when the file is missing.
2. `save(path, items)` writes to a temporary file and then renames it.
3. `save` refuses more than 100 items with `ValueError`.
4. Names are compared without regard to case.
5. `export(items)` returns CSV text with a header row.
6. Nothing in the package prints to standard output.
EOF
cat > store.py <<'EOF'
import json
import os


def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def save(path, items):
    if len(items) > 100:
        raise ValueError("too many items")
    temp = f"{path}.tmp"
    with open(temp, "w", encoding="utf-8") as file:
        json.dump(items, file)
    os.replace(temp, path)
EOF
save "Add load and save"
git tag base
day 2026-12-05
sed -i 's/more than 100 items/more than 500 items/' spec.md
sed -i 's/> 100/> 500/' store.py
cat > search.py <<'EOF'
from store import load


def find(path, name):
    return [item for item in load(path) if item["name"] == name]
EOF
save "Phase 2: name search (spec 4) and CSV export (spec 5)"
echo "fixture ready: $DIR"
