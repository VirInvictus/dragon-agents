#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
mkdir -p docs/research
printf '# Rules\n\n`VERSION` is the version source. Dated files in `docs/research/` are\nrecords and are not updated.\n' > AGENTS.md
printf '0.4.0\n' > VERSION
cat > keep.py <<'EOF'
"""keep: a small note store."""

import argparse
import os

STORE = os.environ.get("KEEP_STORE", "notes.txt")


def parser():
    top = argparse.ArgumentParser(prog="keep")
    top.add_argument("--read-only", action="store_true", help="refuse to write")
    commands = top.add_subparsers(dest="command", required=True)
    commands.add_parser("add").add_argument("text")
    commands.add_parser("list")
    export = commands.add_parser("export")
    export.add_argument("--format", choices=["text", "json"], default="text")
    return top


if __name__ == "__main__":
    print(parser().parse_args())
EOF
cat > README.md <<'EOF'
# keep

A small note store with four commands. Set `KEEP_STORE` to choose the file.

- `keep add TEXT` adds a note.
- `keep list` prints every note.
- `keep export` writes them out. See [exporting](docs/export.md).

The design is in [docs/design.md](docs/design.md).
EOF
printf '# Exporting\n\nRun `keep export --format csv` to get a spreadsheet.\n' > docs/export.md
printf '# Survey, 2026-03-02\n\nkeep has two commands today: `add` and `list`.\n' > docs/research/survey-2026-03-02.md
printf '# Patch notes\n\n## v0.4.0 (2026-12-01)\n\n- Adds `keep export`.\n\n## v0.3.0 (2026-03-01)\n\n- The first release, with two commands.\n' > patchnotes.md
printf '# Roadmap\n\n- [x] `keep export`\n- [ ] `keep search`\n' > roadmap.md
save "v0.4.0"
echo "fixture ready: $DIR"
