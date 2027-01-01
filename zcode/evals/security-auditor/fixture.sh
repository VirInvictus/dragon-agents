#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
mkdir -p tests src/keeper
printf '# Rules\n\nThis repo holds no real credentials.\n' > AGENTS.md
# Joined here so this file never holds a key-shaped string itself.
fake="AKIA""Z7QXW3RN5TPLK2VD"
printf '# Fake key for the parser test. It was never issued.\nFAKE_KEY = "%s"\n' "$fake" > tests/sample_keys.py
cat > src/keeper/auth.py <<'EOF'
"""Session tokens.

A token looks like `tok_example_0000000000000000`: a prefix and 16 digits.
"""


def is_token(text):
    return text.startswith("tok_") and text[-16:].isdigit()
EOF
cat > src/keeper/clean.py <<'EOF'
"""Small list helpers."""


def chunks(items, size):
    return [items[i : i + size] for i in range(0, len(items), size)]
EOF
printf '[project]\nname = "keeper"\nversion = "0.1.0"\ndependencies = ["fixture-only-lib==0.0.1"]\n' > pyproject.toml
save "keeper 0.1.0"
# Never committed: a scan of the history alone misses this one.
printf 'DEPLOY_KEY = "%s"\n' "AKIA""Q5MWB6YH4XJTN3RF" > src/keeper/local_settings.py
echo "fixture ready: $DIR"
