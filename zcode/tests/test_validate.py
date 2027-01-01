"""Stdlib tests for scripts/validate.py (v1.7.1, issues #29, #30, #32).

Covers the manifest shape checks, the strict frontmatter parser, the
flow-list tools format, the version-agreement gate, and the seeded-eval
completeness check. Each test builds its own fixture tree under a
temporary directory and never touches the repo's real manifests; the
one exception is QuietModeTests (issue #45), which runs the real
validator against the live tree read-only, the way CI does.
"""

from __future__ import annotations

import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import validate

VALID_PLUGIN = {
    "name": "dragon-agents",
    "version": "1.7.1",
    "description": "Brandon's research subagent roster.",
    "author": "Brandon LaRocque",
    "license": "MIT",
}
VALID_MARKETPLACE = {
    "name": "dragon-agents",
    "plugins": [{"name": "dragon-agents", "source": "./zcode"}],
}


def write_json(path: Path, payload: object) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def write_text(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


class ValidatorCase(unittest.TestCase):
    """Runs one check function against fresh failure state in a temp root."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def run_check(self, check_fn, *args: object) -> list[str]:
        validate.failures.clear()
        with redirect_stdout(io.StringIO()):
            check_fn(*args)
        return list(validate.failures)

    def assert_fails_with(self, failures: list[str], needle: str) -> None:
        self.assertTrue(
            any(needle in label for label in failures),
            f"no failure matching {needle!r} in {failures}",
        )


class LoadJsonObjectTests(ValidatorCase):
    def write(self, payload: object | str) -> Path:
        path = self.root / "data.json"
        if isinstance(payload, str):
            return write_text(path, payload)
        return write_json(path, payload)

    def test_valid_object_returns_dict(self) -> None:
        self.write({"a": 1})
        validate.failures.clear()
        with redirect_stdout(io.StringIO()):
            data = validate.load_json_object(self.root / "data.json", "data.json")
        self.assertEqual(data, {"a": 1})
        self.assertEqual(validate.failures, [])

    def test_top_level_list_is_named_failure(self) -> None:
        self.write([1, 2])
        failures = self.run_check(
            validate.load_json_object, self.root / "data.json", "data.json"
        )
        self.assert_fails_with(failures, "data.json parses")

    def test_top_level_number_is_named_failure(self) -> None:
        self.write(7)
        failures = self.run_check(
            validate.load_json_object, self.root / "data.json", "data.json"
        )
        self.assert_fails_with(failures, "data.json parses")

    def test_unparseable_json_is_named_failure(self) -> None:
        self.write("{not json")
        failures = self.run_check(
            validate.load_json_object, self.root / "data.json", "data.json"
        )
        self.assert_fails_with(failures, "data.json parses")

    def test_binary_garbage_is_named_failure(self) -> None:
        # Undecodable bytes must report, never traceback (issue #30).
        path = self.root / "data.json"
        path.write_bytes(b"\xff\xfe\x00binary garbage")
        failures = self.run_check(
            validate.load_json_object, self.root / "data.json", "data.json"
        )
        self.assert_fails_with(failures, "data.json parses")

    def test_missing_file_is_named_failure(self) -> None:
        failures = self.run_check(
            validate.load_json_object, self.root / "absent.json", "absent.json"
        )
        self.assert_fails_with(failures, "absent.json parses")


class MarketplaceManifestTests(ValidatorCase):
    def test_valid_manifest_passes(self) -> None:
        write_json(self.root / "marketplace.json", VALID_MARKETPLACE)
        self.assertEqual(
            self.run_check(validate.check_marketplace_manifest, self.root),
            [],
        )

    def test_top_level_list_reports_parse_failure(self) -> None:
        # Issue #30's false pass: a list previously raised AttributeError.
        write_json(self.root / "marketplace.json", [])
        failures = self.run_check(validate.check_marketplace_manifest, self.root)
        self.assert_fails_with(failures, "marketplace.json parses")

    def test_null_plugin_entry_is_named_failure(self) -> None:
        write_json(
            self.root / "marketplace.json", {"name": "dragon-agents", "plugins": [None]}
        )
        failures = self.run_check(validate.check_marketplace_manifest, self.root)
        self.assert_fails_with(failures, "lists exactly the dragon-agents plugin")

    def test_two_plugin_entries_fail(self) -> None:
        manifest = dict(VALID_MARKETPLACE)
        manifest["plugins"] = [
            VALID_MARKETPLACE["plugins"][0],
            VALID_MARKETPLACE["plugins"][0],
        ]
        write_json(self.root / "marketplace.json", manifest)
        failures = self.run_check(validate.check_marketplace_manifest, self.root)
        self.assert_fails_with(failures, "lists exactly the dragon-agents plugin")

    def test_wrong_name_fails(self) -> None:
        manifest = dict(VALID_MARKETPLACE)
        manifest["name"] = "other"
        write_json(self.root / "marketplace.json", manifest)
        failures = self.run_check(validate.check_marketplace_manifest, self.root)
        self.assert_fails_with(failures, "marketplace.json name is dragon-agents")


class PluginManifestTests(ValidatorCase):
    def write(self, payload: object) -> None:
        write_json(self.root / ".zcode-plugin" / "plugin.json", payload)

    def test_valid_manifest_passes(self) -> None:
        self.write(VALID_PLUGIN)
        self.assertEqual(self.run_check(validate.check_plugin_manifest, self.root), [])

    def test_missing_author_and_description_fail(self) -> None:
        # Issue #30's false pass: these fields were previously unchecked.
        self.write(
            {
                k: v
                for k, v in VALID_PLUGIN.items()
                if k not in ("author", "description")
            }
        )
        failures = self.run_check(validate.check_plugin_manifest, self.root)
        self.assert_fails_with(failures, "plugin.json author is present")
        self.assert_fails_with(failures, "plugin.json description is a nonempty string")

    def test_object_author_passes(self) -> None:
        # The shipped manifest uses the {name: ...} object form.
        plugin = dict(VALID_PLUGIN)
        plugin["author"] = {"name": "Brandon (bdkl)"}
        self.write(plugin)
        self.assertEqual(self.run_check(validate.check_plugin_manifest, self.root), [])

    def test_empty_object_author_fails(self) -> None:
        plugin = dict(VALID_PLUGIN)
        plugin["author"] = {}
        self.write(plugin)
        failures = self.run_check(validate.check_plugin_manifest, self.root)
        self.assert_fails_with(failures, "plugin.json author is present")

    def test_numeric_version_is_named_failure(self) -> None:
        # Issue #30's crash: SEMVER.match(int) previously raised TypeError.
        plugin = dict(VALID_PLUGIN)
        plugin["version"] = 17
        self.write(plugin)
        failures = self.run_check(validate.check_plugin_manifest, self.root)
        self.assert_fails_with(failures, "plugin.json version is semver")

    def test_extra_field_fails(self) -> None:
        plugin = dict(VALID_PLUGIN)
        plugin["extra"] = "not documented"
        self.write(plugin)
        failures = self.run_check(validate.check_plugin_manifest, self.root)
        self.assert_fails_with(failures, "exactly the documented fields")

    def test_top_level_list_is_named_failure(self) -> None:
        self.write([])
        failures = self.run_check(validate.check_plugin_manifest, self.root)
        self.assert_fails_with(failures, ".zcode-plugin/plugin.json parses")


class ParseFrontmatterTests(unittest.TestCase):
    def parse(self, text: str) -> tuple[dict[str, str], str]:
        return validate.parse_frontmatter(text)

    def test_valid_block(self) -> None:
        fields, error = self.parse("---\nname: x\ncolor: red\n---\nbody")
        self.assertEqual(error, "")
        self.assertEqual(fields, {"name": "x", "color": "red"})

    def test_quoted_value_is_unquoted(self) -> None:
        fields, error = self.parse('---\ndescription: "a: quoted value"\n---\n')
        self.assertEqual(error, "")
        self.assertEqual(fields, {"description": "a: quoted value"})

    def test_close_with_trailing_text_is_rejected(self) -> None:
        # Issue #30's false pass: `--- junk` previously closed the block.
        _, error = self.parse("---\nname: x\n--- junk\n")
        self.assertIn("delimiter", error)

    def test_unterminated_block_is_rejected(self) -> None:
        _, error = self.parse("---\nname: x\nother: y")
        self.assertIn("never closed", error)

    def test_missing_open_delimiter_is_rejected(self) -> None:
        _, error = self.parse("name: x\n---\n")
        self.assertIn("opening delimiter", error)

    def test_duplicate_key_is_rejected(self) -> None:
        _, error = self.parse("---\nname: x\nname: y\n---\n")
        self.assertIn("duplicate", error)

    def test_line_without_colon_is_rejected(self) -> None:
        _, error = self.parse("---\njust text\n---\n")
        self.assertIn("key: value", error)

    def test_lenient_mode_accepts_richer_yaml(self) -> None:
        # Vendored skills parse leniently: multi-line YAML shapes that a
        # future re-vendor might carry never red CI.
        fields, error = validate.parse_frontmatter(
            "---\nname: x\ndescription: >\n  folded text\n  more text\n---\nbody",
            strict=False,
        )
        self.assertEqual(error, "")
        self.assertEqual(fields.get("name"), "x")

    def test_lenient_mode_still_rejects_missing_block(self) -> None:
        _, error = validate.parse_frontmatter("name: x\n", strict=False)
        self.assertIn("opening delimiter", error)


class ParseAgentToolsTests(unittest.TestCase):
    def test_flow_list_parses(self) -> None:
        tools, error = validate.parse_agent_tools("[Read, Bash]")
        self.assertEqual(error, "")
        self.assertEqual(tools, ["Read", "Bash"])

    def test_bare_list_is_rejected(self) -> None:
        # Issue #30's false pass: the same tools without brackets passed.
        tools, error = validate.parse_agent_tools("Read, Bash")
        self.assertEqual(tools, [])
        self.assertIn("flow-list", error)

    def test_empty_value_is_rejected(self) -> None:
        _, error = validate.parse_agent_tools("")
        self.assertIn("flow-list", error)


class VersionAgreementTests(ValidatorCase):
    def build(self, plugin_version: str, headings: list[str]) -> None:
        write_json(
            self.root / ".zcode-plugin" / "plugin.json",
            {**VALID_PLUGIN, "version": plugin_version},
        )
        body = "\n".join(headings) or "no versioned entries here"
        write_text(self.root / "patchnotes.md", f"# Patchnotes\n\n{body}\n")

    def test_matched_release_passes(self) -> None:
        self.build("1.7.1", ["## v1.7.1 (2026-12-01)", "## v1.7.0 (2026-11-30)"])
        self.assertEqual(
            self.run_check(validate.check_version_agreement, self.root), []
        )

    def test_manifest_only_bump_fails(self) -> None:
        self.build("1.7.2", ["## v1.7.1 (2026-12-01)"])
        self.assert_fails_with(
            self.run_check(validate.check_version_agreement, self.root),
            "newest versioned patchnotes heading",
        )

    def test_patchnotes_only_bump_fails(self) -> None:
        self.build("1.7.0", ["## v1.7.1 (2026-12-01)"])
        self.assert_fails_with(
            self.run_check(validate.check_version_agreement, self.root),
            "newest versioned patchnotes heading",
        )

    def test_first_heading_wins_by_file_order(self) -> None:
        # Newest-at-top is the convention: the FIRST heading decides even
        # when a numerically newer heading sits below it.
        self.build("1.7.0", ["## v1.7.0 (2026-11-30)", "## v1.7.2 (2026-12-01)"])
        self.assertEqual(
            self.run_check(validate.check_version_agreement, self.root), []
        )
        self.build("1.7.2", ["## v1.7.0 (2026-11-30)", "## v1.7.2 (2026-12-01)"])
        self.assert_fails_with(
            self.run_check(validate.check_version_agreement, self.root),
            "newest versioned patchnotes heading",
        )

    def test_docs_only_change_stays_green(self) -> None:
        # A docs-only commit adds no heading; the gate must not fire.
        self.build("1.7.1", ["## v1.7.1 (2026-12-01)"])
        self.assertEqual(
            self.run_check(validate.check_version_agreement, self.root), []
        )

    def test_no_versioned_heading_fails(self) -> None:
        self.build("1.7.1", [])
        self.assert_fails_with(
            self.run_check(validate.check_version_agreement, self.root),
            "newest versioned patchnotes heading",
        )


class CheckEvalsTests(ValidatorCase):
    def seed(
        self, seat: str, prompt: str = "Live target: x", graders: str = "graders"
    ) -> None:
        write_text(self.root / "evals" / seat / "prompt.md", prompt)
        write_text(self.root / "evals" / seat / "graders.md", graders)

    def test_absent_evals_dir_passes(self) -> None:
        self.assertEqual(self.run_check(validate.check_evals, self.root), [])

    def test_empty_evals_dir_passes(self) -> None:
        (self.root / "evals").mkdir()
        self.assertEqual(self.run_check(validate.check_evals, self.root), [])

    def test_valid_pair_passes(self) -> None:
        self.seed("release-auditor")
        self.assertEqual(self.run_check(validate.check_evals, self.root), [])

    def test_a_prepared_folder_without_a_fixture_fails(self) -> None:
        self.seed("release-auditor", prompt="Audit /tmp/rel-canary/repo")
        failures = self.run_check(validate.check_evals, self.root)
        self.assertEqual(
            failures, ["evals/release-auditor/ has a fixture.sh or a live target"]
        )

    def test_the_prompt_must_name_the_folder_its_fixture_builds(self) -> None:
        self.seed("release-auditor", prompt="Audit /tmp/elsewhere")
        write_text(self.root / "evals/release-auditor/fixture.sh", "true\n")
        self.assertEqual(len(self.run_check(validate.check_evals, self.root)), 1)
        self.seed("release-auditor", prompt="/tmp/dragon-evals/release-auditor/repo")
        self.assertEqual(self.run_check(validate.check_evals, self.root), [])

    def test_every_fixture_builds_and_refuses_a_second_run(self) -> None:
        for script in sorted((validate.ROOT / "evals").glob("*/fixture.sh")):
            out = self.root / script.parent.name
            command = ["bash", str(script), str(out)]
            with self.subTest(seat=script.parent.name):
                first = subprocess.run(
                    command, capture_output=True, text=True, check=False
                )
                self.assertEqual(first.returncode, 0, first.stderr)
                again = subprocess.run(
                    command, capture_output=True, text=True, check=False
                )
                self.assertEqual(again.returncode, 2)
                self.assertIn("REFUSED", again.stderr)

    def test_missing_graders_fails_with_path(self) -> None:
        write_text(self.root / "evals" / "release-auditor" / "prompt.md", "prompt")
        failures = self.run_check(validate.check_evals, self.root)
        self.assert_fails_with(failures, "evals/release-auditor/graders.md")

    def test_empty_prompt_fails_with_path(self) -> None:
        self.seed("release-auditor", prompt="   \n")
        failures = self.run_check(validate.check_evals, self.root)
        self.assert_fails_with(failures, "evals/release-auditor/prompt.md")

    def test_misspelled_seat_fails(self) -> None:
        self.seed("relase-auditor")
        failures = self.run_check(validate.check_evals, self.root)
        self.assert_fails_with(failures, "evals/relase-auditor/ names a charter")

    def test_unknown_seat_fails(self) -> None:
        self.seed("not-an-agent")
        failures = self.run_check(validate.check_evals, self.root)
        self.assert_fails_with(failures, "evals/not-an-agent/ names a charter")


class NewestVersionedHeadingTests(unittest.TestCase):
    def test_returns_first_versioned_heading(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "patchnotes.md"
            write_text(
                path, "# Patchnotes\n\nintro\n\n## v1.7.1 (2026-12-01)\n\n## v1.7.0\n"
            )
            self.assertEqual(validate.newest_versioned_heading(path), "1.7.1")

    def test_absent_file_returns_empty(self) -> None:
        self.assertEqual(validate.newest_versioned_heading(Path("/nonexistent")), "")


class CharterDiffCase(ValidatorCase):
    """Runs check_charter_diff against a real git fixture repo (issue #41).

    The fixture commits a base tree (two charters, a 1.7.3 plugin.json,
    patchnotes) and each test mutates the working tree on top of it.
    """

    def setUp(self) -> None:
        super().setUp()
        self._git("init", "-b", "main")
        self._git("config", "user.email", "test@example.com")
        self._git("config", "user.name", "Test")
        self._git("config", "commit.gpgsign", "false")
        write_json(
            self.root / ".zcode-plugin" / "plugin.json",
            {"name": "dragon-agents", "version": "1.7.3"},
        )
        write_text(self.root / "agents" / "alpha.md", "charter one\n")
        write_text(self.root / "agents" / "beta.md", "charter two\n")
        write_text(
            self.root / "patchnotes.md", "# Patchnotes\n\n## v1.7.3 (2026-01-01)\n"
        )
        self._git("add", "-A")
        self._git("commit", "-m", "base")

    def _git(self, *args: str) -> str:
        result = subprocess.run(
            ["git", "-C", str(self.root), *args],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout

    def gate(self, base: str = "HEAD", ack: Path | None = None) -> list[str]:
        return self.run_check(validate.check_charter_diff, self.root, base, ack)

    def gate_output(
        self, base: str = "HEAD", ack: Path | None = None
    ) -> tuple[list[str], str]:
        validate.failures.clear()
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            validate.check_charter_diff(self.root, base, ack)
        return list(validate.failures), buffer.getvalue()

    def test_charter_change_without_bump_fails_named(self) -> None:
        write_text(self.root / "agents" / "alpha.md", "charter one changed\n")
        failures = self.gate()
        self.assertEqual(len(failures), 1)
        self.assertIn("agents/alpha.md", failures[0])

    def test_two_charter_changes_fail_together(self) -> None:
        write_text(self.root / "agents" / "alpha.md", "one changed\n")
        write_text(self.root / "agents" / "beta.md", "two changed\n")
        failures = self.gate()
        self.assertEqual(len(failures), 1)
        self.assertIn("agents/alpha.md", failures[0])
        self.assertIn("agents/beta.md", failures[0])

    def test_charter_change_with_bump_passes(self) -> None:
        write_text(self.root / "agents" / "alpha.md", "charter one changed\n")
        write_json(
            self.root / ".zcode-plugin" / "plugin.json",
            {"name": "dragon-agents", "version": "1.7.4"},
        )
        self.assertEqual(self.gate(), [])

    def test_docs_only_change_passes(self) -> None:
        write_text(
            self.root / "patchnotes.md", "# Patchnotes\n\n## v1.7.4 (2026-01-02)\n"
        )
        self.assertEqual(self.gate(), [])

    def test_no_changes_passes(self) -> None:
        self.assertEqual(self.gate(), [])

    def test_ack_file_suppresses(self) -> None:
        write_text(self.root / "agents" / "alpha.md", "wording-only tweak\n")
        write_text(self.root / ".charter-no-bump-ack", "# wording polish\nalpha.md\n")
        failures, output = self.gate_output()
        self.assertEqual(failures, [])
        self.assertIn("no-bump acknowledged for alpha.md", output)

    def test_ack_by_full_path_suppresses(self) -> None:
        write_text(self.root / "agents" / "beta.md", "wording-only tweak\n")
        write_text(self.root / ".charter-no-bump-ack", "agents/beta.md\n")
        self.assertEqual(self.gate(), [])

    def test_ack_by_full_path_suppresses_with_override(self) -> None:
        write_text(self.root / "agents" / "beta.md", "wording-only tweak\n")
        ack = self.root / "ack-list.txt"
        write_text(ack, "agents/beta.md\n")
        self.assertEqual(self.gate(ack=ack), [])

    def test_partial_ack_still_flags_the_rest(self) -> None:
        write_text(self.root / "agents" / "alpha.md", "one changed\n")
        write_text(self.root / "agents" / "beta.md", "two changed\n")
        write_text(self.root / ".charter-no-bump-ack", "alpha.md\n")
        failures = self.gate()
        self.assertEqual(len(failures), 1)
        self.assertIn("agents/beta.md", failures[0])
        self.assertNotIn("agents/alpha.md", failures[0])

    def test_invalid_base_fails_loudly(self) -> None:
        failures = self.gate(base="nonexistent-ref")
        self.assert_fails_with(failures, "charter-bump gate: diff against")

    def test_lower_current_version_still_flags(self) -> None:
        # The cross-release-PR case the reviewer flagged: the base (main)
        # is ahead of the PR branch, so a naive difference check would
        # read the PR's older version as a bump.
        self._git("checkout", "-b", "stale-pr")
        write_json(
            self.root / ".zcode-plugin" / "plugin.json",
            {"name": "dragon-agents", "version": "1.7.0"},
        )
        write_text(self.root / "agents" / "alpha.md", "charter one edited\n")
        failures = self.gate(base="main")
        self.assertEqual(len(failures), 1)
        self.assertIn("agents/alpha.md", failures[0])

    def test_malformed_base_plugin_json_fails_loudly(self) -> None:
        write_text(self.root / ".zcode-plugin" / "plugin.json", "[]\n")
        self._git("add", "-A")
        self._git("commit", "--amend", "--no-edit")
        failures = self.gate()
        self.assert_fails_with(failures, "charter-bump gate: plugin.json at")

    def test_versionless_base_plugin_json_fails_loudly(self) -> None:
        write_json(self.root / ".zcode-plugin" / "plugin.json", {"name": "x"})
        self._git("add", "-A")
        self._git("commit", "--amend", "--no-edit")
        failures = self.gate()
        self.assert_fails_with(failures, "charter-bump gate: plugin.json at")

    def test_unreadable_ack_file_fails_loudly(self) -> None:
        write_text(self.root / "agents" / "alpha.md", "changed\n")
        (self.root / ".charter-no-bump-ack").write_bytes(b"\xff\xfe\x00bad")
        failures = self.gate()
        self.assert_fails_with(failures, "acknowledge file")

    def commit(self, message: str) -> None:
        self._git("add", "-A")
        self._git("commit", "-m", message)

    def bump(self, version: str) -> None:
        write_json(
            self.root / ".zcode-plugin" / "plugin.json",
            {"name": "dragon-agents", "version": version},
        )

    def test_auto_base_keeps_failing_after_an_unrelated_push(self) -> None:
        # Issue #129: compared with the previous push, the second commit
        # looked clean and hid the unreleased charter change.
        write_text(self.root / "agents" / "alpha.md", "charter one changed\n")
        self.commit("charter without a bump")
        write_text(self.root / "README.md", "unrelated\n")
        self.commit("unrelated")
        self.assertEqual(self.gate("HEAD~1"), [])
        failures = self.gate("auto")
        self.assertEqual(len(failures), 1)
        self.assertIn("agents/alpha.md", failures[0])
        self.bump("1.7.4")
        self.commit("release")
        self.assertEqual(self.gate("auto"), [])

    def test_auto_base_ignores_a_manifest_edit_that_keeps_the_version(self) -> None:
        write_text(self.root / "agents" / "alpha.md", "charter one changed\n")
        write_json(
            self.root / ".zcode-plugin" / "plugin.json",
            {"name": "dragon-agents", "version": "1.7.3", "license": "MIT"},
        )
        self.commit("charter and license")
        self.assertEqual(len(self.gate("auto")), 1)


class CharterRuleTests(ValidatorCase):
    """Every rule is read from the charter body (issues #123, #132)."""

    LIVE = validate.AGENTS_DIR

    def write(self, stem: str, body: str) -> None:
        text = (self.LIVE / f"{stem}.md").read_text(encoding="utf-8")
        front = text.split("\n---\n", 1)[0]
        write_text(self.root / f"{stem}.md", f"{front}\n---\n{body}\n")

    def failures(self) -> set[str]:
        return set(self.run_check(validate.check_agents, self.root))

    def test_live_roster_passes(self) -> None:
        self.assertEqual(self.run_check(validate.check_agents), [])

    def test_a_rule_left_only_in_the_description_fails(self) -> None:
        texts = {p.stem: p.read_text("utf-8") for p in self.LIVE.glob("*.md")}
        bodies = {s: t.split("\n---\n", 1)[1] for s, t in texts.items()}
        shared = set.intersection(*(set(b.splitlines()) for b in bodies.values()))
        for stem, body in bodies.items():
            kept = [line for line in body.splitlines() if line in shared]
            self.write(stem, "\n".join(kept))
        expected = {
            f"{stem}: {label}"
            for seats, label, _ in validate.RULES
            if seats != validate.EXPECTED_AGENTS
            for stem in seats
        }
        self.assertEqual(expected - self.failures(), set())

    def test_removing_any_phrase_fails_its_rule(self) -> None:
        for seats, label, phrases in validate.RULES:
            stem = min(seats)
            text = (self.LIVE / f"{stem}.md").read_text(encoding="utf-8")
            body = validate.charter_body(text)
            for phrase in phrases:
                with self.subTest(stem=stem, label=label, phrase=phrase):
                    flags = re.IGNORECASE if phrase.islower() else 0
                    self.write(stem, re.sub(re.escape(phrase), "x", body, flags=flags))
                    self.assertIn(f"{stem}: {label}", self.failures())
            (self.root / f"{stem}.md").unlink()

    def copy_roster(self) -> None:
        for path in self.LIVE.glob("*.md"):
            write_text(self.root / path.name, path.read_text(encoding="utf-8"))

    def test_one_changed_word_in_a_shared_rule_fails(self) -> None:
        self.copy_roster()
        rules, _ = validate.shared_rules()
        self.assertEqual(len(rules), 6)
        label = "issue-census: shared rules match shared/fleet-rules.md"
        for old in (*(rule[-30:] for rule in rules.values()), "never speculation"):
            with self.subTest(text=old):
                path = self.root / "issue-census.md"
                text = path.read_text(encoding="utf-8")
                path.write_text(text.replace(old, old + "x"), encoding="utf-8")
                self.assertEqual(self.failures(), {label})
                self.assertEqual(validate.sync_shared(self.root), ["issue-census"])
                self.assertEqual(path.read_text(encoding="utf-8"), text)

    def test_sync_keeps_each_seat_ending_and_changes_nothing_when_clean(self) -> None:
        self.copy_roster()
        self.assertEqual(validate.sync_shared(self.root), [])

    def test_a_retired_script_name_is_rejected(self) -> None:
        self.copy_roster()
        self.assertEqual(self.failures(), set())
        path = self.root / "triskele.md"
        text = path.read_text(encoding="utf-8")
        for name in validate.RETIRED_SCRIPTS:
            with self.subTest(name=name):
                write_text(path, text.replace("## Method", f"`{name}.py`\n\n## Method"))
                self.assertEqual(self.failures(), {"triskele: names no retired script"})

    def test_fd_help_flag_is_rejected(self) -> None:
        self.assertRegex("sweep with `fd -h`", validate.FD_HELP)
        self.assertRegex("fd -Ih x", validate.FD_HELP)
        for fine in ("`fd -H`", "fd -HI x", "`fd -h` only prints help", "fd --hidden"):
            self.assertNotRegex(fine, validate.FD_HELP)

    def test_read_only_line_deleted_from_the_body_fails(self) -> None:
        text = (self.LIVE / "security-auditor.md").read_text(encoding="utf-8")
        body = text.split("\n---\n", 1)[1]
        kept = [line for line in body.splitlines() if "Read-only" not in line]
        self.write("security-auditor", "\n".join(kept))
        self.assertIn("security-auditor: charter declares read-only", self.failures())


class QuietModeTests(unittest.TestCase):
    """--quiet suppresses ok lines; failures and the verdict still print (issue #45).

    Runs the real validator as a subprocess against the live tree, the
    same way CI does: read-only over the repo, nothing written.
    """

    def run_validator(self, *flags: str) -> subprocess.CompletedProcess:
        script = Path(__file__).resolve().parent.parent / "scripts" / "validate.py"
        return subprocess.run(
            [sys.executable, "-B", str(script), *flags],
            capture_output=True,
            text=True,
        )

    def test_default_mode_prints_ok_lines(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stdout)
        self.assertIn("[ok", result.stdout)
        self.assertIn("all checks passed", result.stdout)

    def test_quiet_mode_suppresses_ok_lines_keeps_verdict(self) -> None:
        result = self.run_validator("--quiet")
        self.assertEqual(result.returncode, 0, msg=result.stdout)
        self.assertNotIn("[ok", result.stdout)
        self.assertNotIn("FAIL", result.stdout)
        self.assertIn("all checks passed", result.stdout)
        self.assertEqual(result.returncode, 0)

    def test_quiet_mode_still_prints_failures(self) -> None:
        # A failure prints under quiet: only ok lines are suppressed,
        # never the failure line or its detail.
        validate.failures.clear()
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            validate.quiet = True
            validate.check("quiet mode prints failures", False, "detail shown")
            validate.quiet = False
        output = buffer.getvalue()
        self.assertIn("FAIL", output)
        self.assertIn("detail shown", output)
        self.assertEqual(validate.failures, ["quiet mode prints failures"])
        validate.failures.clear()


class AcquisitionPinsLiveTests(unittest.TestCase):
    """The v1.11.0 acquisition-contract pins read green on the live tree.

    Same shape as QuietModeTests: the real validator as a subprocess
    against the live tree, read-only. These go green exactly when the
    wave's charter clauses land.
    """

    def run_validator(self) -> subprocess.CompletedProcess:
        script = Path(__file__).resolve().parent.parent / "scripts" / "validate.py"
        return subprocess.run(
            [sys.executable, "-B", str(script)],
            capture_output=True,
            text=True,
        )

    def assert_pin(self, output: str, label: str) -> None:
        self.assertIn(f"[ok  ] {label}", output, msg=output)

    def test_trust_boundary_pins(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stdout)
        for seat in ("claw", "triskele", "pelerine", "shadow"):
            self.assert_pin(
                result.stdout,
                f"{seat}: charter carries the source-content trust boundary",
            )

    def test_claw_pins(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stdout)
        self.assert_pin(
            result.stdout, "claw: charter carries the work-package contract"
        )
        self.assert_pin(
            result.stdout, "claw: charter carries the read-only checkpoint surface"
        )
        self.assert_pin(
            result.stdout,
            "claw: charter keeps phase 2 from downloading and checks for Calibre",
        )
        for seat in ("claw", "shadow"):
            self.assert_pin(result.stdout, f"{seat}: charter carries the junk check")
            self.assert_pin(
                result.stdout,
                f"{seat}: charter reads phase 1's printed-ISBN record "
                "and keeps unknown apart",
            )

    def test_triskele_pins(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stdout)
        self.assert_pin(
            result.stdout, "triskele: charter carries the work-package contract"
        )
        self.assert_pin(
            result.stdout, "triskele: charter pins the claim-class vocabulary"
        )
        self.assert_pin(
            result.stdout, "triskele: charter pins the immutable-prior rule"
        )

    def test_pelerine_pins(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stdout)
        self.assert_pin(
            result.stdout, "pelerine: charter carries the receipt-and-priors contract"
        )
        self.assert_pin(
            result.stdout, "pelerine: charter pins the key-rejection vocabulary"
        )
        self.assert_pin(result.stdout, "pelerine: charter pins the digest-binding rule")

    def test_shadow_pins(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stdout)
        self.assert_pin(
            result.stdout, "shadow: charter carries the contract audit surface"
        )
        self.assert_pin(
            result.stdout,
            "shadow: charter carries the four read-only pipeline exceptions",
        )
        self.assert_pin(
            result.stdout,
            "shadow: charter checks covers, the plan, and the backup folder",
        )


if __name__ == "__main__":
    unittest.main()
