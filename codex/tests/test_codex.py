"""Contracts for the Codex edition's routes and release metadata."""

import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

from scripts.route_codex import resolve
from scripts.score_evals import score
from scripts.validate_codex import charter_digest, check_profile_diff, validate

ROOT = Path(__file__).resolve().parents[1]


class CodexValidationTests(unittest.TestCase):
    def test_branch_package_is_complete(self):
        self.assertEqual(validate(ROOT), [])

    def test_routes_cover_every_zcode_seat_once(self):
        paths = ROOT / ".agents/skills/dragon-route/references/routes.toml"
        routes = tomllib.loads(paths.read_text())["routes"]
        expected = {path.stem for path in (ROOT.parent / "zcode/agents").glob("*.md")}
        self.assertEqual(set(routes), expected)
        self.assertEqual(len({r["profile"] for r in routes.values()}), len(expected))

    def test_empty_checkout_reports_missing_release_and_routes(self):
        with tempfile.TemporaryDirectory() as temp:
            errors = validate(Path(temp))
        self.assertTrue(any("VERSION" in error for error in errors), errors)
        self.assertTrue(any("routes.toml" in error for error in errors), errors)

    def test_profile_gate_accepts_a_matching_profile_change(self):
        """A charter change plus its profile change in the same range
        passes the gate; git prints repo-root-relative paths even from a
        subdirectory, so the gate strips the edition prefix (fixed
        2026-12-20: the raw comparison never matched)."""
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)
            codex = repo / "codex"
            routes_dir = codex / ".agents/skills/dragon-route/references"
            profiles = codex / ".codex/agents"
            charters = repo / "zcode/agents"
            for directory in (routes_dir, profiles, charters):
                directory.mkdir(parents=True)
            (routes_dir / "routes.toml").write_text(
                '[routes.latro]\nprofile = "dragon-latro"\n'
            )
            (codex / "VERSION").write_text("0.1.0\n")
            profile_base = 'name = "dragon-latro"\n'
            (profiles / "dragon-latro.toml").write_text(profile_base)
            (charters / "latro.md").write_text("base\n")

            def git(*args: str) -> None:
                subprocess.run(
                    ["git", "-C", str(repo), *args], check=True, capture_output=True
                )

            git("init", "-q")
            git("-c", "user.email=t@example", "-c", "user.name=t", "add", "-A")
            git(
                "-c",
                "user.email=t@example",
                "-c",
                "user.name=t",
                "-c",
                "commit.gpgsign=false",
                "-c",
                "core.hooksPath=/dev/null",
                "commit",
                "-qm",
                "base",
            )
            base = subprocess.run(
                ["git", "-C", str(repo), "rev-parse", "HEAD"],
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()

            (charters / "latro.md").write_text("changed\n")
            (profiles / "dragon-latro.toml").write_text(profile_base + "# amended\n")
            (codex / "VERSION").write_text("0.2.0\n")
            self.assertEqual(check_profile_diff(codex, base, None), [])

            (profiles / "dragon-latro.toml").write_text(profile_base)
            errors = check_profile_diff(codex, base, None)
            self.assertTrue(any("profile gate" in error for error in errors), errors)

    def gate_repo(self, temp: str):
        """A released repo with one seat, and a helper that commits changes."""
        repo = Path(temp)
        files = {
            "codex/.agents/skills/dragon-route/references/routes.toml": (
                '[routes.latro]\nprofile = "dragon-latro"\n'
            ),
            "codex/VERSION": "0.1.0\n",
            "codex/.codex/agents/dragon-latro.toml": 'name = "dragon-latro"\n',
            "zcode/agents/latro.md": "base\n",
        }

        def git(*args: str) -> None:
            subprocess.run(
                ["git", "-C", str(repo), "-c", "user.email=t@example"]
                + ["-c", "user.name=t", "-c", "commit.gpgsign=false"]
                + ["-c", "core.hooksPath=/dev/null", *args],
                check=True,
                capture_output=True,
            )

        def commit(changes: dict[str, str]) -> None:
            for name, text in changes.items():
                path = repo / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
            git("add", "-A")
            git("commit", "-qm", "change")

        git("init", "-q")
        commit(files)
        return repo / "codex", commit

    def test_an_acknowledgement_expires_when_the_charter_changes_again(self):
        with tempfile.TemporaryDirectory() as temp:
            codex, commit = self.gate_repo(temp)
            commit({"zcode/agents/latro.md": "reworded\n"})
            self.assertEqual(len(check_profile_diff(codex, "auto", None)), 1)
            (codex / ".profile-no-bump-ack").write_text("latro\n")
            self.assertEqual(len(check_profile_diff(codex, "auto", None)), 1)
            line = f"latro {charter_digest(codex, 'latro')}\n"
            (codex / ".profile-no-bump-ack").write_text(f"# reason\n{line}")
            self.assertEqual(check_profile_diff(codex, "auto", None), [])
            commit({"zcode/agents/latro.md": "changed for real\n"})
            self.assertEqual(len(check_profile_diff(codex, "auto", None)), 1)

    def test_a_failed_gate_survives_an_unrelated_push(self):
        with tempfile.TemporaryDirectory() as temp:
            codex, commit = self.gate_repo(temp)
            commit({"zcode/agents/latro.md": "changed\n"})
            commit({"README.md": "unrelated\n"})
            self.assertEqual(len(check_profile_diff(codex, "auto", None)), 1)
            # A release that forgets the profile is caught too.
            commit({"codex/VERSION": "0.2.0\n"})
            self.assertEqual(len(check_profile_diff(codex, "auto", None)), 1)

    def test_a_profile_change_needs_a_version_bump(self):
        with tempfile.TemporaryDirectory() as temp:
            codex, commit = self.gate_repo(temp)
            profile = "codex/.codex/agents/dragon-latro.toml"
            commit({"zcode/agents/latro.md": "new\n", profile: "x = 1\n"})
            errors = check_profile_diff(codex, "auto", None)
            self.assertEqual(len(errors), 1)
            self.assertIn("without a VERSION bump", errors[0])
            commit({"codex/VERSION": "0.2.0\n"})
            self.assertEqual(check_profile_diff(codex, "auto", None), [])

    def test_a_removed_charter_needs_no_profile_change(self):
        with tempfile.TemporaryDirectory() as temp:
            codex, commit = self.gate_repo(temp)
            (codex.parent / "zcode/agents/latro.md").unlink()
            commit({"README.md": "gone\n"})
            self.assertEqual(check_profile_diff(codex, "auto", None), [])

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
                "[features]\napps = true\nplugins = false\n"
                "request_permissions_tool = false\n",
                encoding="utf-8",
            )
            errors = validate(root)
        self.assertTrue(
            any("missing" in error and "profile" in error for error in errors)
        )
        self.assertTrue(any("apps" in error and "false" in error for error in errors))


class RouteResolutionTests(unittest.TestCase):
    def test_write_jobs_handoff_to_the_main_chat_after_approval(self):
        scope = {
            "available_profiles": {"dragon-imprint"},
            "available_models": {"gpt-6.2-sol"},
            "parent_model": "gpt-6.2-sol",
            "authorized": True,
            "read_only": True,
            "capabilities": {"github-read", "repo"},
            "apply": True,
        }
        self.assertEqual(resolve("imprint", **scope)["execution"], "blocked")
        result = resolve("imprint", approved_apply=True, **scope)
        self.assertEqual(result["execution"], "main")
        self.assertEqual(result["apply_workflow"], "imprint")

    def test_vision_profile_requires_confirmed_vision(self):
        scope = {
            "available_profiles": {"dragon-pixel-judge"},
            "available_models": {"gpt-5.6-terra"},
            "parent_model": "gpt-5.6-terra",
            "authorized": True,
            "read_only": True,
        }
        self.assertEqual(resolve("pixel-judge", **scope)["execution"], "inline")
        self.assertEqual(
            resolve("pixel-judge", capabilities={"vision"}, **scope)["execution"],
            "named",
        )

    def test_prefers_available_light_model_for_cartography(self):
        result = resolve(
            "repo-cartography",
            available_profiles={"dragon-repo-cartographer"},
            available_models={"gpt-6.2-sol", "gpt-6-luna"},
            parent_model="gpt-6.2-sol",
            authorized=True,
            read_only=True,
            capabilities={"repo"},
        )
        self.assertEqual(
            (result["execution"], result["model"]), ("named", "gpt-6-luna")
        )

    def test_uses_confirmed_parent_when_preferred_model_is_unavailable(self):
        result = resolve(
            "claim-verification",
            available_profiles={"dragon-claim-verifier"},
            available_models={"working-parent"},
            parent_model="working-parent",
            authorized=True,
            read_only=True,
            capabilities={"repo"},
        )
        self.assertEqual(
            (result["execution"], result["model"]), ("named", "working-parent")
        )

    def test_unknown_profile_or_missing_authorization_stays_inline(self):
        for profiles, authorized, read_only in (
            (set(), True, True),
            ({"dragon-release-auditor"}, False, True),
            ({"dragon-release-auditor"}, True, False),
        ):
            with self.subTest(
                profiles=profiles, authorized=authorized, read_only=read_only
            ):
                result = resolve(
                    "release-audit",
                    available_profiles=profiles,
                    available_models={"gpt-6.2-sol"},
                    parent_model="gpt-6.2-sol",
                    authorized=authorized,
                    read_only=read_only,
                )
                self.assertEqual(result["execution"], "inline")
                self.assertEqual(
                    result["method"], ".codex/agents/dragon-release-auditor.toml"
                )


class EvaluationTests(unittest.TestCase):
    def test_counts_correct_wrong_and_missing(self):
        cases = [
            {"seat": "a", "answer": "A"},
            {"seat": "b", "answer": "B"},
            {"seat": "c", "answer": "C"},
        ]
        response = {
            "answers": [{"seat": "a", "choice": "A"}, {"seat": "b", "choice": "C"}]
        }
        self.assertEqual(
            score(cases, response), {"a": "pass", "b": "fail", "c": "missing"}
        )

    def test_rejects_duplicate_answers(self):
        entry = {"seat": "a", "choice": "A"}
        with self.assertRaisesRegex(ValueError, "duplicate"):
            score([{"seat": "a", "answer": "A"}], {"answers": [entry, entry]})
