"""Integration checks for a local trial in a path with spaces."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SETUP = ROOT / "pilot" / "create_sandbox.py"


def run_at(directory, *args, check=True, env=None):
    return subprocess.run(
        args, cwd=directory, check=check, env=env, timeout=20, capture_output=True, text=True
    )


class SandboxTests(unittest.TestCase):
    def test_unicode_destination_with_legacy_console_encoding(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "trial-\u2713"
            env = dict(os.environ, PYTHONIOENCODING="cp1252")
            run_at(directory, sys.executable, "-B", "-S", SETUP, target, env=env)
            self.assertTrue((target / "routing.py").is_file())

    def test_parent_git_index_cannot_redirect_trial_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            external = root / "unrelated.index"
            env = dict(os.environ, GIT_INDEX_FILE=str(external))
            run_at(root, sys.executable, "-B", "-S", SETUP, "practice", env=env)
            self.assertFalse(external.exists())
            diff = run_at(root / "practice", "git", "diff", "--name-only").stdout
            self.assertEqual(set(diff.splitlines()), {"routing.py", "notes.txt"})

    def test_personal_ignores_do_not_break_practice_diff(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "ignore").write_text("notes.txt\n", encoding="utf-8")
            config = root / "gitconfig"
            config.write_text(f'[core]\nexcludesFile = "{root.as_posix()}/ignore"\n', encoding="utf-8")
            env = dict(os.environ, GIT_CONFIG_GLOBAL=str(config))
            run_at(root, sys.executable, "-B", "-S", SETUP, "practice", env=env)
            files = run_at(root / "practice", "git", "ls-files").stdout.splitlines()
            self.assertIn("notes.txt", files)

    def test_cannot_copy_into_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "pilot").mkdir()
            local_setup = root / "pilot" / "create_sandbox.py"
            local_setup.write_bytes(SETUP.read_bytes())
            for name in ("install.py", "VERSION"):
                (root / name).write_bytes((ROOT / name).read_bytes())
            for target in (root / "skills" / "trial", root / "pilot" / "cases" / "trial"):
                run = run_at(root, sys.executable, "-B", "-S", local_setup, target, check=False)
                self.assertNotEqual(run.returncode, 0)
                self.assertIn("outside the skill and case sources", run.stderr)
                self.assertFalse(target.exists())

    def test_each_case_is_isolated_and_has_matching_inputs(self):
        cases = ROOT / "pilot" / "cases"
        names = {p.parent.name for p in cases.glob("*/request.txt")}
        self.assertEqual(names, {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")})
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in sorted(names):
                inputs = {p.name: p.read_bytes() for p in (cases / name).iterdir() if p.is_file()}
                self.assertTrue(inputs["request.txt"].strip())
                for baseline in (True, False):
                    with self.subTest(case=name, baseline=baseline):
                        dest = root / name / ("ordinary" if baseline else "with skill")
                        flags = ["--baseline"] if baseline else []
                        run_at(root, sys.executable, "-B", "-S", SETUP, dest, "--case", name, *flags)
                        files = {p.name: p.read_bytes() for p in dest.iterdir() if p.is_file()}
                        self.assertEqual(files, inputs)
                        if baseline:
                            self.assertFalse((dest / ".agents").exists())
                        else:
                            skills = dest / ".agents" / "skills"
                            expected = names if name == "workflow" else {name}
                            self.assertEqual({p.parent.name for p in skills.glob("*/SKILL.md")}, expected)
                        if name == "deslop":
                            diff = run_at(dest, "git", "diff", "--name-only").stdout.splitlines()
                            self.assertEqual(diff, ["allocation.py"])

    def test_baseline_has_same_inputs_but_no_new_skills(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, flags in (("first", ("--baseline",)), ("second trial", ())):
                run_at(root, sys.executable, "-B", "-S", SETUP, name, *flags)
            before, after = root / "first", root / "second trial"
            self.assertFalse((before / ".agents").exists())
            skills = after / ".agents" / "skills"
            expected = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
            self.assertEqual({p.parent.name for p in skills.glob("*/SKILL.md")}, expected)
            for name in expected:
                for resource in ("SKILL.md", "agents/openai.yaml"):
                    self.assertEqual(
                        (skills / name / resource).read_bytes(),
                        (ROOT / "skills" / name / resource).read_bytes(),
                    )
            for file in ("report.md", "settlements.csv", "notes.txt", "routing.py", "test_routing.py"):
                self.assertEqual((before / file).read_bytes(), (after / file).read_bytes())
            for path in (before, after):
                diff = run_at(path, "git", "diff", "--name-only").stdout.splitlines()
                self.assertEqual(set(diff), {"notes.txt", "routing.py"})
            checks = run_at(after, sys.executable, "-B", "-S", "-m", "unittest", "discover")
            self.assertIn("Ran 4 tests", checks.stderr)
            helper = skills / "quant-check" / "scripts" / "paired_totals.py"
            report = run_at(
                after, sys.executable, "-B", "-S", helper, "settlements.csv",
                "--date-column", "date", "--group-column", "plan", "--value-column", "cents",
                "--left", "flex", "--right", "fixed", "--start", "2025-06-01",
                "--end", "2025-06-03", "--places", "2", "--unit", "NOK",
            )
            self.assertEqual(json.loads(report.stdout)["left_minus_right"], "0.50")

    def test_existing_directory_is_left_untouched(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes.txt").write_bytes(b"keep me")
            run = run_at(root, sys.executable, "-B", "-S", SETUP, ".", check=False)
            self.assertNotEqual(run.returncode, 0)
            self.assertEqual(list(root.iterdir()), [root / "notes.txt"])
            self.assertEqual((root / "notes.txt").read_bytes(), b"keep me")
