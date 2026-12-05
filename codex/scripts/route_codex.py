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
    capabilities: set[str] | None = None,
    apply: bool = False,
    approved_apply: bool = False,
) -> dict:
    routes_path = ROOT / SKILL / "references/routes.toml"
    registry = tomllib.loads(routes_path.read_text(encoding="utf-8"))
    seat = registry.get("aliases", {}).get(job, job)
    route = registry["routes"][seat]
    profile = route["profile"]
    result = {
        "job": job,
        "seat": seat,
        "method": route["method"],
        "source": route["source"],
    }
    missing = sorted(set(route["requires"]) - (capabilities or set()))
    if apply:
        workflow = route.get("apply")
        if workflow is None:
            return {
                **result,
                "execution": "blocked",
                "reasons": ["role has no apply workflow"],
            }
        if not approved_apply:
            return {
                **result,
                "execution": "blocked",
                "reasons": ["apply scope lacks approval"],
            }
        if missing:
            return {
                **result,
                "execution": "blocked",
                "reasons": [
                    f"preflight capabilities not confirmed: {', '.join(missing)}"
                ],
            }
        return {**result, "execution": "main", "apply_workflow": workflow}

    model = next(
        (
            candidate
            for candidate in route["preferred_models"]
            if candidate in available_models
        ),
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
    if missing:
        blockers.append(f"required capabilities not confirmed: {', '.join(missing)}")
    if blockers:
        return {**result, "execution": "inline", "reasons": blockers}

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
    parser.add_argument("--capability", action="append", default=[])
    parser.add_argument("--apply", action="store_true", help="plan the apply workflow")
    parser.add_argument(
        "--approved-apply", action="store_true", help="apply scope has approval"
    )
    args = parser.parse_args()
    try:
        plan = resolve(
            args.job,
            available_profiles=set(args.profile),
            available_models=set(args.model),
            parent_model=args.parent_model,
            authorized=args.authorized,
            read_only=args.read_only,
            capabilities=set(args.capability),
            apply=args.apply,
            approved_apply=args.approved_apply,
        )
    except KeyError:
        parser.error(f"unknown routing job: {args.job}")
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
