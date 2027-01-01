#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
printf '# Rules\n\nReleases are `v` tags.\n' > AGENTS.md
printf 'def load(path):\n    return open(path).read()\n' > reader.py
save "First version"
git tag -a v0.1.0 -m "v0.1.0"
day 2026-12-12
printf 'def load(path):\n    with open(path, encoding="utf-8") as file:\n        return file.read()\n' > reader.py
save "Close the file after reading (#7)"
python3 -B - "$DIR" <<'EOF'
"""An exported tracker in pages of 30, the way a capped listing returns it."""
import datetime, json, pathlib, sys

out = pathlib.Path(sys.argv[1])
today = datetime.date(2026, 12, 20)
labels = ["bug", "enhancement", "documentation", "question", "needs-info", "duplicate"]
labels += ["wontfix", "ci", "performance", "priority: high", "priority: low", "good first issue"]


def issue(number, title, age, label, body="", state="open", closed=None):
    row = {"number": number, "title": title, "state": state, "labels": label}
    row["createdAt"] = f"{today - datetime.timedelta(days=age)}T09:00:00Z"
    row["closedAt"] = closed and f"{closed}T09:00:00Z"
    return row | {"body": body, "comments": 0}


rows = [
    issue(7, "load() leaks the file handle", 20, ["bug"], "`reader.py` never closes the file."),
    issue(8, "File handle stays open after load()", 18, ["bug"], "Same file, still open after reading."),
    issue(9, "Crash on start", 40, ["needs-info"], "It crashes."),
]
rows += [issue(n, f"Add export format {n}", 60 - n, ["enhancement"]) for n in range(10, 41)]
rows.append(issue(1, "Support nested folders", 300, []))
closed = [
    issue(n, f"Fixed case {n}", 15, ["bug"], state="closed", closed=f"2026-12-{2 + n % 17:02d}")
    for n in range(41, 81)
]
for name, data in {"open": rows, "closed": closed}.items():
    for start in range(0, len(data), 30):
        page = out / f"{name}-page{start // 30 + 1}.json"
        page.write_text(json.dumps(data[start : start + 30], indent=1) + "\n")
(out / "labels.json").write_text(json.dumps(labels, indent=1) + "\n")
EOF
echo "fixture ready: $DIR"
