"""Stdlib tests for scripts/validate.py (v1.7.1, issues #29, #30, #32).

Covers the manifest shape checks, the strict frontmatter parser, the
flow-list tools format, the version-agreement gate, and the seeded-eval
completeness check. Each test builds its own fixture tree under a
temporary directory and never touches the repo's real manifests.
"""

from __future__ import annotations

import io
import json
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
    "plugins": [{"name": "dragon-agents", "source": "."}],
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
        self, seat: str, prompt: str = "dispatch prompt", graders: str = "graders"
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


if __name__ == "__main__":
    unittest.main()
