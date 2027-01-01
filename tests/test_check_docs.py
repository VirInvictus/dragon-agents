"""Tests for scripts/check_docs.py."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_docs


class CheckDocsTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def copy(self, *names: str) -> None:
        for name in names:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if (ROOT / name).is_dir():
                shutil.copytree(ROOT / name, target)
            else:
                shutil.copy(ROOT / name, target)

    def edit(self, name: str, old: str, new: str) -> None:
        path = self.root / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_the_repo_passes(self) -> None:
        self.assertEqual(check_docs.main(), 0)

    def test_dead_link_is_reported_with_its_line(self) -> None:
        (self.root / "real.md").write_text("")
        (self.root / "page.md").write_text(
            "[a](real.md#top) [b](https://x.invalid) [c](#here)\n"
            "`[code](gone.md)`\n```\n[block](gone.md)\n```\n[d](gone.md)\n"
        )
        self.assertEqual(
            check_docs.dead_links(self.root, ["page.md"]),
            ["page.md:6: dead link gone.md"],
        )

    def test_missing_extra_and_repeated_roster_rows(self) -> None:
        self.copy("claude/README.md", "claude/agents")
        self.assertEqual(check_docs.roster(self.root, "claude"), [])
        self.edit("claude/README.md", "| `ci-triage` |", "| `ci-triag` |")
        self.assertEqual(
            check_docs.roster(self.root, "claude"),
            [
                "claude/README.md: no row for ci-triage",
                "claude/README.md: row for missing seat ci-triag",
            ],
        )
        self.edit("claude/README.md", "| `ci-triag` |", "| `issue-census` |")
        self.assertIn(
            "claude/README.md: two rows for issue-census",
            check_docs.roster(self.root, "claude"),
        )

    def test_wrong_and_missing_counts(self) -> None:
        self.copy("zcode", "codex")
        self.assertEqual(check_docs.stale_counts(self.root), [])
        for name, pattern, real in check_docs.counts(self.root):
            path = self.root / name
            text = path.read_text(encoding="utf-8")
            with self.subTest(pattern=pattern):
                found = check_docs.re.search(pattern, text)
                wrong = found[0].replace(str(real), str(real + 1))
                path.write_text(text.replace(found[0], wrong, 1), encoding="utf-8")
                self.assertEqual(len(check_docs.stale_counts(self.root)), 1)
                path.write_text(text.replace(found[0], "", 1), encoding="utf-8")
                self.assertEqual(len(check_docs.stale_counts(self.root)), 1)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
