"""Validate the first-party Codex profiles, routing skill, and edition version."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ".agents/skills/dragon-route"
CAPABILITIES_OFF = ("apps", "plugins", "request_permissions_tool")
PROFILE_NAME = re.compile(r"dragon-[a-z][a-z0-9-]+")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
PROFILE_ACK_DEFAULT = ".profile-no-bump-ack"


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

    version = read("VERSION").strip()
    if not VERSION.fullmatch(version):
        errors.append("VERSION: expected major.minor.patch")
    notes = read("patchnotes.md")
    heading = re.search(
        r"(?m)^## (codex-v\S+) \(\d{4}-\d{2}-\d{2}\)(?:: \S.*)?$", notes
    )
    if heading is None or heading[1] != f"codex-v{version}":
        errors.append("patchnotes.md: newest release must match VERSION")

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
        for field in (
            "description",
            "model_reasoning_effort",
            "developer_instructions",
        ):
            if not isinstance(profile.get(field), str) or not profile[field].strip():
                errors.append(f"{relative}: expected nonempty {field}")
        if "model" in profile:
            errors.append(
                f"{relative}: choose a model from the active surface at dispatch"
            )
        features = profile.get("features")
        for feature in CAPABILITIES_OFF:
            if not isinstance(features, dict) or features.get(feature) is not False:
                errors.append(f"{relative}: features.{feature} must be false")

    registry = toml(f"{SKILL}/references/routes.toml")
    routes = registry.get("routes")
    if not isinstance(routes, dict) or not routes:
        errors.append(f"{SKILL}/references/routes.toml: expected nonempty routes")
        return errors
    used: set[str] = set()
    workflows = set()
    for name, route in routes.items():
        if not isinstance(route, dict):
            errors.append(f"route {name}: expected table")
            continue
        profile = route.get("profile")
        if not isinstance(profile, str) or profile not in profiles:
            errors.append(f"route {name}: missing profile {profile!r}")
        elif profile in used:
            errors.append(f"route {name}: profile {profile!r} is already used")
        else:
            used.add(profile)
        if route.get("method") != f".codex/agents/{profile}.toml":
            errors.append(f"route {name}: method must point at its Codex profile")
        source = f"zcode/agents/{name}.md"
        if route.get("source") != source or not (root.parent / source).is_file():
            errors.append(f"route {name}: expected source {source}")
        if not isinstance(route.get("use_for"), str) or not route["use_for"].strip():
            errors.append(f"route {name}: expected use_for")
        models = route.get("preferred_models")
        if (
            not isinstance(models, list)
            or not models
            or not all(isinstance(model, str) and model for model in models)
        ):
            errors.append(f"route {name}: expected preferred_models")
        capabilities = route.get("requires")
        if (
            not isinstance(capabilities, list)
            or not capabilities
            or not all(isinstance(item, str) and item for item in capabilities)
        ):
            errors.append(f"route {name}: expected capabilities in requires")
        if "apply" in route:
            if route["apply"] != name:
                errors.append(f"route {name}: apply workflow must match the seat")
            else:
                workflows.add(name)
    for name in sorted(profiles.keys() - used):
        errors.append(f"profile {name}: no route refers to it")
    source_roster = {path.stem for path in (root.parent / "zcode/agents").glob("*.md")}
    if set(routes) != source_roster:
        errors.append("routes.toml: routes must cover the ZCode roster exactly")
    aliases = registry.get("aliases", {})
    if not isinstance(aliases, dict) or any(
        name in routes or not isinstance(seat, str) or seat not in routes
        for name, seat in aliases.items()
    ):
        errors.append("routes.toml: aliases must have unique names and valid seats")
    document = read(f"{SKILL}/references/apply-workflows.md")
    if set(re.findall(r"(?m)^### ([a-z0-9-]+)$", document)) != workflows:
        errors.append(
            "apply-workflows.md: headings must match declared apply workflows"
        )
    for name in ("routing-cases.json", "decision-cases.json"):
        try:
            cases = json.loads(read(f"evals/{name}"))
            seats = [case["seat"] for case in cases]
            if len(seats) != len(routes) or set(seats) != set(routes):
                errors.append(f"{name}: expected one fixture per route")
        except (ValueError, TypeError, KeyError):
            errors.append(f"{name}: malformed fixture inventory")
    return errors


def _git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"git {' '.join(args)} failed")
    return result.stdout


def _version_tuple(version: str) -> tuple[int, int, int] | None:
    if not VERSION.fullmatch(version):
        return None
    return tuple(int(part) for part in version.split("."))


def charter_digest(root: Path, seat: str) -> str:
    charter = root.parent / "zcode/agents" / f"{seat}.md"
    return hashlib.sha256(charter.read_bytes()).hexdigest()


def release_bases(root: Path) -> list[str]:
    """The last two commits that changed VERSION, newest first.

    Later pushes cannot move them, so a failed gate stays failed until it is
    fixed (issue #129). The newest catches changes made after a release. The
    one before it catches a release that left a changed charter's profile behind.
    """
    commits = _git(root, "log", "-2", "--format=%H", "--", "VERSION").split()
    if not commits:
        raise RuntimeError("no commit sets codex/VERSION")
    return commits


def check_profile_diff(root: Path, base: str, ack_path: Path | None) -> list[str]:
    """Charter changes must not outrun their routed profiles.

    The codex twin of validate.py's charter-bump gate (its v1.7.5,
    issue #41). A diff-vs-base change to zcode/agents/<seat>.md requires
    a matching change to that seat's routed profile
    (.codex/agents/<profile>.toml, resolved through routes.toml so
    renamed profiles stay covered) or an entry in the acknowledge file
    (default .profile-no-bump-ack at the codex root, override with
    --profile-no-bump-ack) for wording-only charter edits. An entry is
    `<seat> <sha256 of the charter>`, so it stops matching when the charter
    changes again (issue #124); --print-ack prints one. Any profile
    change also requires a codex VERSION bump, because the version line
    is the edition's release signal. An unreadable base fails loudly.
    The base `auto` checks each of release_bases.
    """
    errors: list[str] = []
    if base == "auto":
        try:
            bases = release_bases(root)
        except RuntimeError as error:
            return [f"profile gate: no release to compare with: {error}"]
        for commit in bases:
            errors += check_profile_diff(root, commit, ack_path)
        return list(dict.fromkeys(errors))
    try:
        registry = tomllib.loads(
            (root / f"{SKILL}/references/routes.toml").read_text(encoding="utf-8")
        )
        seat_to_profile = {
            seat: route["profile"] for seat, route in registry["routes"].items()
        }
    except (
        OSError,
        UnicodeDecodeError,
        tomllib.TOMLDecodeError,
        KeyError,
        TypeError,
    ) as error:
        return [f"profile gate: routes.toml unreadable: {error}"]
    try:
        changed = _git(root.parent, "diff", "--name-only", base, "--", "zcode/agents")
        charter_seats = sorted(
            Path(line).stem for line in changed.splitlines() if line.strip()
        )
    except RuntimeError as error:
        return [f"profile gate: diff against {base!r} is unreadable: {error}"]
    try:
        changed_profiles = set(
            # `git diff --name-only` prints repo-root-relative paths even
            # when -C points at the codex subdirectory, so strip the
            # edition prefix before comparing with the codex-relative
            # profile paths below (fixed 2026-12-20: the raw comparison
            # never matched, so a matching profile change could not
            # satisfy the gate).
            line.strip().removeprefix("codex/")
            for line in _git(
                root, "diff", "--name-only", base, "--", ".codex/agents"
            ).splitlines()
            if line.strip()
        )
    except RuntimeError as error:
        return [f"profile gate: profile diff against {base!r} is unreadable: {error}"]
    try:
        base_version = _git(root, "show", f"{base}:./VERSION").strip()
    except RuntimeError as error:
        return [f"profile gate: VERSION at {base!r} is unreadable: {error}"]
    try:
        current = (root / "VERSION").read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError) as error:
        return [f"profile gate: VERSION unreadable: {error}"]
    if not charter_seats and not changed_profiles:
        return []
    base_tuple = _version_tuple(base_version)
    current_tuple = _version_tuple(current)
    if changed_profiles:
        # The VERSION bump is the profile-change release signal; a
        # charter-only diff is excused by the acknowledge file instead.
        if base_tuple is None:
            errors.append(
                f"profile gate: VERSION at {base!r} is not semver: {base_version!r}"
            )
        elif current_tuple is None:
            errors.append(f"profile gate: VERSION is not semver: {current!r}")
        elif current_tuple <= base_tuple:
            errors.append(
                f"profile gate: profiles changed without a VERSION bump "
                f"({base_version} -> {current})"
            )
    if not charter_seats:
        return errors
    acked: set[tuple[str, ...]] = set()
    ack_file = ack_path if ack_path is not None else root / PROFILE_ACK_DEFAULT
    if ack_file.is_file():
        try:
            ack_lines = ack_file.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as error:
            errors.append(
                f"profile gate: acknowledge file {ack_file} is unreadable: {error}"
            )
            return errors
        for line in ack_lines:
            entry = line.strip()
            if entry and not entry.startswith("#"):
                acked.add(tuple(entry.split()))
    for seat in charter_seats:
        if not (root.parent / "zcode/agents" / f"{seat}.md").is_file():
            continue  # a removed seat; validate() compares the rosters
        profile = seat_to_profile.get(seat)
        if profile is None:
            errors.append(f"profile gate: no route maps charter seat {seat!r}")
            continue
        profile_path = f".codex/agents/{profile}.toml"
        if (
            profile_path in changed_profiles
            or (seat, charter_digest(root, seat)) in acked
        ):
            continue
        errors.append(
            f"profile gate: charter {seat}.md changed without its profile "
            f"{profile_path} (edit the profile, or acknowledge a wording-only "
            f"change by adding the line from --print-ack {seat} to {ack_file})"
        )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="validate_codex.py",
        description="Validate the Codex edition's profiles, routing skill, and version.",
    )
    parser.add_argument(
        "--profile-diff-base",
        metavar="REF",
        help=(
            "also gate zcode/agents/ diffs against REF: each changed charter "
            "requires its routed profile to change, and any profile change "
            "requires a VERSION bump; `auto` compares with the last two releases"
        ),
    )
    parser.add_argument(
        "--print-ack",
        metavar="SEAT",
        nargs="+",
        help="print acknowledge lines for these charters as they are now, and exit",
    )
    parser.add_argument(
        "--profile-no-bump-ack",
        metavar="PATH",
        help="acknowledge file for wording-only charter changes (default .profile-no-bump-ack)",
    )
    args = parser.parse_args(argv)
    if args.print_ack:
        for seat in args.print_ack:
            print(seat, charter_digest(ROOT, seat))
        return 0
    errors = validate(ROOT)
    if args.profile_diff_base:
        ack = Path(args.profile_no_bump_ack) if args.profile_no_bump_ack else None
        errors.extend(check_profile_diff(ROOT, args.profile_diff_base, ack))
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("Codex edition checks passed")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
