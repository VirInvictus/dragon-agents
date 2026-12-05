"""Resolve a Dragon research route from capabilities confirmed by the caller."""

from __future__ import annotations

import argparse
import json
import tomllib

from .validate_codex import ROOT, SKILL


def resolve(
    job: str,
    *,
    available_profiles: set[str],
    available_models: set[str],
    parent_model: str | None,
    authorized: bool,
    read_only: bool,
) -> dict:
    routes_path = ROOT / SKILL / "references/routes.toml"
    routes = tomllib.loads(routes_path.read_text(encoding="utf-8"))["routes"]
    route = routes[job]
    profile = route["profile"]
    model = next(
        (candidate for candidate in route["preferred_models"] if candidate in available_models),
        parent_model if parent_model in available_models else None,
    )
    blockers = []
    if not authorized:
        blockers.append("delegation needs authorization")
    if not read_only:
        blockers.append("read-only permissions were not confirmed")
    if profile not in available_profiles:
        blockers.append("named profile is unavailable")
    if model is None:
        blockers.append("no working model was confirmed")
    result = {"job": job, "method": route["method"], "execution": "inline"}
    if blockers:
        return {**result, "reasons": blockers}

    profile_path = ROOT / ".codex/agents" / f"{profile}.toml"
    config = tomllib.loads(profile_path.read_text(encoding="utf-8"))
    return {
        **result,
        "execution": "named",
        "profile": profile,
        "model": model,
        "effort": config["model_reasoning_effort"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", help="job key from routes.toml")
    parser.add_argument("--profile", action="append", default=[])
    parser.add_argument("--model", action="append", default=[])
    parser.add_argument("--parent-model")
    parser.add_argument("--authorized", action="store_true")
    parser.add_argument("--read-only", action="store_true")
    args = parser.parse_args()
    try:
        plan = resolve(
            args.job,
            available_profiles=set(args.profile),
            available_models=set(args.model),
            parent_model=args.parent_model,
            authorized=args.authorized,
            read_only=args.read_only,
        )
    except KeyError:
        parser.error(f"unknown routing job: {args.job}")
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
