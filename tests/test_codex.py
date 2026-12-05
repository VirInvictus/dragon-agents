"""Contracts for the Codex edition's routes and release metadata."""

import tempfile
import unittest
from pathlib import Path

from scripts.route_codex import resolve
from scripts.validate_codex import validate


ROOT = Path(__file__).resolve().parents[1]


class CodexValidationTests(unittest.TestCase):
    def test_branch_package_is_complete(self):
        self.assertEqual(validate(ROOT), [])

    def test_empty_checkout_reports_missing_release_and_routes(self):
        with tempfile.TemporaryDirectory() as temp:
            errors = validate(Path(temp))
        self.assertTrue(any("codex/VERSION" in error for error in errors), errors)
        self.assertTrue(any("routes.toml" in error for error in errors), errors)

    def test_unknown_role_and_unsafe_capability_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / ".agents/skills/dragon-route"
            (skill / "references").mkdir(parents=True)
            (skill / "references/routes.toml").write_text(
                '[routes.audit]\nprofile = "missing"\nmethod = "agents/missing.md"\n',
                encoding="utf-8",
            )
            profiles = root / ".codex/agents"
            profiles.mkdir(parents=True)
            (profiles / "dragon-example.toml").write_text(
                'name = "dragon-example"\n'
                'description = "example"\n'
                'developer_instructions = "example"\n'
                'model = "gpt-6.2-sol"\nmodel_reasoning_effort = "high"\n'
                '[features]\napps = true\nplugins = false\n'
                'request_permissions_tool = false\n',
                encoding="utf-8",
            )
            errors = validate(root)
        self.assertTrue(any("missing" in error and "profile" in error for error in errors))
        self.assertTrue(any("apps" in error and "false" in error for error in errors))


class RouteResolutionTests(unittest.TestCase):
    def test_prefers_available_light_model_for_cartography(self):
        result = resolve(
            "repo-cartography", available_profiles={"dragon-repo-cartographer"},
            available_models={"gpt-6.2-sol", "gpt-6-luna"},
            parent_model="gpt-6.2-sol", authorized=True, read_only=True,
        )
        self.assertEqual((result["execution"], result["model"]), ("named", "gpt-6-luna"))

    def test_uses_confirmed_parent_when_preferred_model_is_unavailable(self):
        result = resolve(
            "claim-verification", available_profiles={"dragon-claim-verifier"},
            available_models={"working-parent"}, parent_model="working-parent",
            authorized=True, read_only=True,
        )
        self.assertEqual((result["execution"], result["model"]), ("named", "working-parent"))

    def test_unknown_profile_or_missing_authorization_stays_inline(self):
        for profiles, authorized, read_only in (
            (set(), True, True), ({"dragon-release-auditor"}, False, True),
            ({"dragon-release-auditor"}, True, False),
        ):
            with self.subTest(profiles=profiles, authorized=authorized, read_only=read_only):
                result = resolve(
                    "release-audit", available_profiles=profiles,
                    available_models={"gpt-6.2-sol"}, parent_model="gpt-6.2-sol",
                    authorized=authorized, read_only=read_only,
                )
                self.assertEqual(result["execution"], "inline")
                self.assertEqual(result["method"], "agents/release-auditor.md")
