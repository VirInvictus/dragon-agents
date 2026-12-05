"""Validate the first-party Codex profiles, routing skill, and edition version."""

from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ".agents/skills/dragon-route"
CAPABILITIES_OFF = ("apps", "plugins", "request_permissions_tool")
PROFILE_NAME = re.compile(r"dragon-[a-z][a-z0-9-]+")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")


def validate(root: Path) -> list[str]:
    errors: list[str] = []

    def read(relative: str) -> str:
        try:
            return (root / relative).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{relative}: {exc}")
            return ""

    def toml(relative: str) -> dict:
        try:
            return tomllib.loads(read(relative))
        except tomllib.TOMLDecodeError as exc:
            errors.append(f"{relative}: {exc}")
            return {}

    version = read("codex/VERSION").strip()
    if not VERSION.fullmatch(version):
        errors.append("codex/VERSION: expected major.minor.patch")
    notes = read("codex/patchnotes.md")
    heading = re.search(r"(?m)^## (codex-v\S+) \(\d{4}-\d{2}-\d{2}\)$", notes)
    if heading is None or heading[1] != f"codex-v{version}":
        errors.append("codex/patchnotes.md: newest release must match codex/VERSION")

    skill = read(f"{SKILL}/SKILL.md")
    if not skill.startswith("---\nname: dragon-route\ndescription: "):
        errors.append(f"{SKILL}/SKILL.md: expected name and description")
    profiles = {}
    for path in sorted(root.glob(".codex/agents/*.toml")):
        relative = path.relative_to(root).as_posix()
        profile = toml(relative)
        name = path.stem
        profiles[name] = profile
        if not PROFILE_NAME.fullmatch(name) or profile.get("name") != name:
            errors.append(f"{relative}: file stem and profile name must match")
        for field in ("description", "model_reasoning_effort", "developer_instructions"):
            if not isinstance(profile.get(field), str) or not profile[field].strip():
                errors.append(f"{relative}: expected nonempty {field}")
        if "model" in profile:
            errors.append(f"{relative}: choose a model from the active surface at dispatch")
        features = profile.get("features")
        for feature in CAPABILITIES_OFF:
            if not isinstance(features, dict) or features.get(feature) is not False:
                errors.append(f"{relative}: features.{feature} must be false")

    routes = toml(f"{SKILL}/references/routes.toml").get("routes")
    if not isinstance(routes, dict) or not routes:
        errors.append(f"{SKILL}/references/routes.toml: expected nonempty routes")
        return errors
    used: set[str] = set()
    for name, route in routes.items():
        if not isinstance(route, dict):
            errors.append(f"route {name}: expected table")
            continue
        profile = route.get("profile")
        if not isinstance(profile, str) or profile not in profiles:
            errors.append(f"route {name}: missing profile {profile!r}")
        else:
            used.add(profile)
        method = route.get("method")
        if (
            not isinstance(method, str)
            or not re.fullmatch(r"agents/[a-z0-9-]+\.md", method)
            or not (root / method).is_file()
        ):
            errors.append(f"route {name}: missing method {method!r}")
        if not isinstance(route.get("use_for"), str) or not route["use_for"].strip():
            errors.append(f"route {name}: expected use_for")
        models = route.get("preferred_models")
        if (
            not isinstance(models, list)
            or not models
            or not all(isinstance(model, str) and model for model in models)
        ):
            errors.append(f"route {name}: expected preferred_models")
    for name in sorted(profiles.keys() - used):
        errors.append(f"profile {name}: no route refers to it")
    return errors


def main() -> int:
    errors = validate(ROOT)
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("Codex edition checks passed")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
