#!/usr/bin/env python3
"""Check first-party docs for dead relative links and stale roster counts.

    python3 scripts/check_docs.py [REPO]

Counts are checked only in the places named in `counts`. Other pages hold
subtotals and dated figures that differ for good reasons.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
VENDORED = "zcode/skills/"
LINK = re.compile(r"\]\(([^)\s]+)\)")
CODE = re.compile(r"^(```|~~~).*?^\1|`[^`\n]*`", re.MULTILINE | re.DOTALL)
SEAT_ROW = re.compile(r"^\| `([a-z-]+)`( ✍)? \|", re.MULTILINE)


def dead_links(root: Path, names: list[str]) -> list[str]:
    errors = []
    for name in names:
        # Blank out code but keep its line breaks, so line numbers stay right.
        text = CODE.sub(
            lambda code: "\n" * code[0].count("\n"),
            (root / name).read_text(encoding="utf-8"),
        )
        for match in LINK.finditer(text):
            target = unquote(match[1].split("#")[0])
            if not target or re.match(r"[a-z]+:", target):
                continue
            if not ((root / name).parent / target).exists():
                line = text.count("\n", 0, match.start()) + 1
                errors.append(f"{name}:{line}: dead link {match[1]}")
    return errors


def seat_rows(text: str) -> list[tuple[str, str]]:
    """The seat rows, from "The fleet" section when the page has one."""
    return SEAT_ROW.findall(text.split("\n## The fleet")[-1].split("\n## Skills")[0])


def roster(root: Path, edition: str) -> list[str]:
    listed = [seat for seat, _ in seat_rows((root / edition / "README.md").read_text())]
    actual = {path.stem for path in (root / edition / "agents").glob("*.md")}
    errors = [f"no row for {seat}" for seat in sorted(actual - set(listed))]
    errors += [f"row for missing seat {seat}" for seat in sorted(set(listed) - actual)]
    errors += [f"two rows for {s}" for s in sorted(set(listed)) if listed.count(s) > 1]
    return [f"{edition}/README.md: {error}" for error in errors]


def counts(root: Path) -> list[tuple[str, str, int]]:
    """Each checked count: the file, a pattern around the number, the real value."""
    readme = (root / "zcode/README.md").read_text(encoding="utf-8")
    writers = sum(bool(mark) for _, mark in seat_rows(readme))
    agents = len(list((root / "zcode/agents").glob("*.md")))
    readers = agents - writers - 1  # pixel-judge is counted apart
    skills = len(list((root / "zcode/skills").glob("*/SKILL.md")))
    profiles = len(list((root / "codex/.codex/agents").glob("*.toml")))
    workflows = (
        root / "codex/.agents/skills/dragon-route/references/apply-workflows.md"
    ).read_text(encoding="utf-8")
    page = "zcode/README.md"
    checks = [
        (page, r"\*\*(\d+) agents\*\*", agents),
        (page, r"\((\d+) read-only,", readers),
        (page, r"(\d+) chartered write seats,", writers),
        (page, r"\| Read-only seats \| (\d+)", readers),
        (page, r"\| Chartered write seats \| (\d+)", writers),
        (page, r"write seat \((\d+) total", writers),
        ("codex/README.md", r"(\d+) job-specific research profiles", profiles),
        ("codex/README.md", r"workflows for (\d+) jobs", workflows.count("\n### ")),
    ]
    if skills:
        checks.append((page, r"\*\*(\d+) skills\*\*", skills))
        checks.append((page, r"\| Skills \| (\d+)", skills))
    return checks


def stale_counts(root: Path) -> list[str]:
    errors = []
    for name, pattern, real in counts(root):
        match = re.search(pattern, (root / name).read_text(encoding="utf-8"))
        if not match:
            errors.append(f"{name}: no count matches {pattern!r}; expected {real}")
        elif int(match[1]) != real:
            errors.append(f"{name}: says {match[0]!r}, but there are {real}")
    return errors


def main(root: Path = ROOT) -> int:
    listing = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", "*.md"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    names = [
        name
        for name in listing.split("\0")
        if name and not name.startswith(VENDORED) and (root / name).is_file()
    ]
    errors = dead_links(root, names) + stale_counts(root)
    for edition in ("zcode", "claude"):
        errors += roster(root, edition)
    print("\n".join(errors) or f"docs checks passed ({len(names)} files)")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT))
