"""The validator passes this edition and notices the mistakes Claude Code ignores."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_claude import validate

SEAT = "agents/ci-triage.md"


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "claude"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns("results"))

    def edit(self, relative: str, old: str, new: str) -> None:
        path = self.root / relative
        text = path.read_text()
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1))

    def test_this_edition_passes(self):
        self.assertEqual(validate(ROOT), [])

    def test_each_mistake_is_reported(self):
        for relative, old, new, expected in (
            (SEAT, "maxTurns:", "max_turns:", "unexpected fields"),
            (SEAT, "omitClaudeMd: true", "omitClaudeMd: false", "omitClaudeMd"),
            (SEAT, "Glob, Bash", "Glob, Bash, Write", "tools must come from"),
            (SEAT, "effort: medium", "effort: max", "effort must be"),
            (SEAT, "name: ci-triage", "name: triage", "name must match"),
            (SEAT, "You are read-only.", "You may write.", "seat-rules.md"),
            (SEAT, "## Report", "## Result", "missing ## Report"),
            ("hooks/hooks.json", '"block"', '"allow"', "onFailure"),
            ("hooks/hooks.json", '"Bash"', '"Write"', "matcher"),
            (".claude-plugin/plugin.json", '"dragon-agents"', '"dragons"', "name must be"),
            (".claude-plugin/plugin.json", '"version": "', '"version": "9', "patchnotes.md"),
            ("scripts/bash_guard.py", '"dragon-agents:"', '"dragons:"', "SEAT_PREFIX"),
        ):  # fmt: skip
            with self.subTest(relative=relative, new=new):
                original = (self.root / relative).read_text()
                self.edit(relative, old, new)
                errors = validate(self.root)
                self.assertTrue(any(expected in e for e in errors), errors)
                (self.root / relative).write_text(original)

    def test_a_seat_without_a_clean_case_is_reported(self):
        shutil.rmtree(self.root / "evals/ci-triage-clean")
        self.assertIn("evals: ci-triage has no clean case", validate(self.root))

    def test_a_claude_md_file_is_reported(self):
        (self.root / "CLAUDE.md").write_text("x\n")
        self.assertTrue(any("CLAUDE.md" in e for e in validate(self.root)))


if __name__ == "__main__":
    unittest.main()
