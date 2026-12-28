"""Validate the Claude edition: manifests, seat fields, shared rules, hook, evals."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "dragon-agents"
SEAT_TOOLS = {"Read", "Grep", "Glob", "Bash"}
SEAT_FIELDS = {
    "name", "description", "tools", "omitClaudeMd", "effort", "maxTurns", "color", "model"
}  # fmt: skip
EFFORTS = {"low", "medium", "high"}
MAX_DESCRIPTION = 500
MAX_LINES = 120


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Read the flat `key: value` block these files use. Not a YAML parser."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.DOTALL)
    if match is None:
        raise ValueError("expected a frontmatter block on the first line")
    fields: dict[str, str] = {}
    for line in match[1].splitlines():
        key, colon, value = line.partition(": ")
        if not colon or not re.fullmatch(r"\w+", key) or key in fields:
            raise ValueError(f"cannot read frontmatter line {line!r}")
        fields[key] = json.loads(value) if value.startswith('"') else value.strip()
    return fields, match[2]


def check_seat(name: str, text: str, rules: str) -> list[str]:
    try:
        fields, body = frontmatter(text)
    except ValueError as exc:
        return [str(exc)]
    errors = []
    if unknown := sorted(fields.keys() - SEAT_FIELDS):
        # Claude Code ignores a misspelled or unsupported field without an error.
        errors.append(f"unexpected fields {unknown}")
    if fields.get("name") != name:
        errors.append("name must match the file name")
    description = fields.get("description", "")
    if not description or len(description) > MAX_DESCRIPTION:
        errors.append(f"description must have 1 to {MAX_DESCRIPTION} characters")
    tools = {tool.strip() for tool in fields.get("tools", "").split(",")}
    if not tools <= SEAT_TOOLS:
        errors.append(f"tools must come from {sorted(SEAT_TOOLS)}")
    if fields.get("omitClaudeMd") != "true":
        errors.append("omitClaudeMd must be true")
    if fields.get("effort") not in EFFORTS:
        errors.append(f"effort must be one of {sorted(EFFORTS)}")
    if not re.fullmatch(r"[1-9]\d?", fields.get("maxTurns", "")):
        errors.append("maxTurns must be between 1 and 99")
    if rules not in body:
        errors.append("must contain shared/seat-rules.md word for word")
    for heading in ("**Input:**", "\n## Method", "\n## Report"):
        if heading not in body:
            errors.append(f"missing {heading.strip()}")
    if text.count("\n") > MAX_LINES:
        errors.append(f"longer than {MAX_LINES} lines")
    return errors


def check_evals(root: Path, seats: set[str]) -> list[str]:
    errors = []
    covered: dict[str, set[str]] = {seat: set() for seat in seats}
    for case in sorted(p for p in (root / "evals").glob("*") if p.is_dir()):
        if case.name == "results":
            continue
        seat, _, kind = case.name.rpartition("-")
        if seat not in seats or kind not in ("planted", "clean"):
            errors.append(f"evals/{case.name}: expected SEAT-planted or SEAT-clean")
            continue
        covered[seat].add(kind)
        for needed in ("prompt.md", "case.yaml", "fixture.sh", "graders/seat-ran.md"):
            if not (case / needed).is_file():
                errors.append(f"evals/{case.name}: missing {needed}")
        if len(list(case.glob("graders/*.md"))) < 2:
            errors.append(f"evals/{case.name}: needs a grader for the result")
    for seat, kinds in sorted(covered.items()):
        if missing := {"planted", "clean"} - kinds:
            errors.append(f"evals: {seat} has no {' or '.join(sorted(missing))} case")
    return errors


def validate(root: Path) -> list[str]:
    errors: list[str] = []

    def read(relative: str) -> str:
        try:
            return (root / relative).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{relative}: {exc}")
            return ""

    def read_json(relative: str) -> dict:
        try:
            return json.loads(read(relative) or "{}")
        except json.JSONDecodeError as exc:
            errors.append(f"{relative}: {exc}")
            return {}

    plugin = read_json(".claude-plugin/plugin.json")
    if plugin.get("name") != NAME:
        errors.append(f"plugin.json: name must be {NAME}; the hook depends on it")
    heading = re.search(
        r"(?m)^## claude-v(\S+) \(\d{4}-\d{2}-\d{2}\): \S", read("patchnotes.md")
    )
    if heading is None or heading[1] != plugin.get("version"):
        errors.append("patchnotes.md: newest release must match plugin.json")
    entries = read_json(".claude-plugin/marketplace.json").get("plugins", [])
    if [(e.get("name"), e.get("source")) for e in entries] != [(NAME, "./")]:
        errors.append("marketplace.json: expected one entry with source ./")

    rules = read("shared/seat-rules.md").strip()
    seats = {path.stem for path in root.glob("agents/*.md")}
    if not seats:
        errors.append("agents: no seats found")
    for seat in sorted(seats):
        text = read(f"agents/{seat}.md")
        errors += [f"agents/{seat}.md: {e}" for e in check_seat(seat, text, rules)]

    try:
        (entry,) = read_json("hooks/hooks.json")["hooks"]["PreToolUse"]
        (hook,) = entry["hooks"]
        if entry["matcher"] != "Bash":
            errors.append("hooks.json: matcher must be Bash")
        if hook.get("onFailure") != "block":
            errors.append('hooks.json: onFailure must be "block"')
        if not hook["args"][-1].endswith("/scripts/bash_guard.py"):
            errors.append("hooks.json: must run scripts/bash_guard.py")
    except (KeyError, IndexError, TypeError, ValueError):
        errors.append("hooks.json: expected exactly one PreToolUse hook")
    if f'SEAT_PREFIX = "{NAME}:"' not in read("scripts/bash_guard.py"):
        errors.append("bash_guard.py: SEAT_PREFIX must match the plugin name")

    if (root / "CLAUDE.md").exists():
        errors.append("CLAUDE.md: remove it; it would replace AGENTS.md")
    return errors + check_evals(root, seats)


if __name__ == "__main__":
    problems = validate(ROOT)
    print("\n".join(problems) or "Claude edition checks passed")
    sys.exit(bool(problems))
