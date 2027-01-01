#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
mkdir -p src/fixpack tests tools .github/workflows
printf '# Rules\n\nThe runtime package is stdlib-only. Dev dependencies are allowed.\n' > AGENTS.md
printf '# Spec\n\n`src/fixpack` imports only the standard library. An optional speed-up\nmay be used when it is already installed.\n' > spec.md
cat > pyproject.toml <<'EOF'
[project]
name = "fixpack"
version = "0.3.0"
dependencies = []

[project.optional-dependencies]
speed = ["orjson>=3.10"]

[dependency-groups]
dev = ["coveragepy>=7.6", "pillow>=11.0", "pyyaml>=6.0", "pytest>=8.3", "pytest-quiet>=0.2", "unused-lib>=1.0"]

[tool.pytest.ini_options]
addopts = "-p pytest_quiet"
EOF
cat > src/fixpack/__init__.py <<'EOF'
import json

try:
    import orjson
except ImportError:
    orjson = None


def dump(value):
    return orjson.dumps(value).decode() if orjson else json.dumps(value)
EOF
printf 'import pytest\n\nfrom fixpack import dump\n\n\n@pytest.mark.parametrize("n", [1, 2])\ndef test_dump(n):\n    assert dump(n) == str(n)\n' > tests/test_dump.py
printf 'import yaml\nfrom PIL import Image\n\nsettings = yaml.safe_load(open("icon.yaml"))\nImage.new("RGB", settings["size"]).save("icon.png")\n' > tools/icon.py
cat > .github/workflows/ci.yml <<'EOF'
name: ci
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - run: coverage run -m pytest && coverage report
EOF
save "fixpack 0.3.0"
echo "fixture ready: $DIR"
