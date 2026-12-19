"""Test navigation through the same command used to check a generated handbook."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / "skills/bible/scripts/check_links.py"


class NavigationTests(unittest.TestCase):
    def check(self, pages):
        with tempfile.TemporaryDirectory(prefix="reference notes ") as folder:
            for name, text in pages.items():
                path = Path(folder) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-B", "-S", CHECK, "index.md"], cwd=folder,
                capture_output=True, text=True, timeout=10,
            )

    def test_follow_subpages_and_backlinks_without_following_examples(self):
        result = self.check({
            "index.md": "[Start](topics/first%20run.md#setup)\n```md\n[Demo](missing.md)\n```",
            "topics/first run.md": "## Setup\n[Read](facts.md) and [index](../index.md)",
            "topics/facts.md": "[First](<first run.md>) and `[sample](other.md)`",
        })
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertIn("3 Markdown pages", result.stdout)

    def test_missing_target_and_disconnected_cycle_both_fail(self):
        result = self.check({
            "index.md": "[Bad link](missing.md)\n[Paper](https://example.org/paper)",
            "a.md": "[Next](b.md)",
            "b.md": "[Back](a.md)",
        })
        self.assertEqual(result.returncode, 1, result.stderr)
        for target in ("a.md", "b.md", "missing.md"):
            self.assertIn(target, result.stdout)

    def test_no_index_is_an_error(self):
        self.assertEqual(self.check({}).returncode, 2)

    def test_unfinished_and_commented_links_cannot_provide_navigation(self):
        result = self.check({
            "index.md": "<!--\n[Draft](chapter.md)\n-->\n[Start](chapter.md",
            "chapter.md": "Chapter",
        })
        self.assertEqual(result.returncode, 1)
        self.assertIn("unreachable", result.stdout)

    def test_balanced_parentheses_and_spaces_in_link_syntax(self):
        result = self.check({"index.md": "[Start]( run(1).md )\n[Data]( absent.csv )", "run(1).md": "Run"})
        self.assertEqual(result.returncode, 1)
        self.assertIn("absent.csv", result.stdout)
        self.assertNotIn("run(1)", result.stdout)
        self.assertNotIn("unreachable", result.stdout)
