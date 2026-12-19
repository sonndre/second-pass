import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def install(project, *options):
    return subprocess.run(
        [sys.executable, "-B", "-S", ROOT / "install.py", project, *options],
        capture_output=True, text=True, timeout=20,
    )


class InstallTests(unittest.TestCase):
    def test_missing_coordinator_or_specialists_stop_installation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("VERSION", "install.py"):
                shutil.copyfile(ROOT / name, root / name)
            for missing in ("workflow", "quant-check"):
                if missing == "quant-check":
                    shutil.copytree(ROOT / "skills", root / "skills", ignore=shutil.ignore_patterns(missing))
                for options in ([], ["--check"]):
                    run = subprocess.run(
                        [sys.executable, "-B", "-S", "install.py", ".", *options],
                        cwd=directory, capture_output=True, text=True, timeout=20,
                    )
                    self.assertNotEqual(run.returncode, 0)
                    self.assertIn(missing, run.stderr)
                self.assertFalse((root / ".agents").exists())

    def test_line_endings_alone_do_not_trigger_a_conflict(self):
        with tempfile.TemporaryDirectory() as directory:
            install(directory).check_returncode()
            entry = Path(directory) / ".agents/skills/workflow/SKILL.md"
            text = entry.read_bytes().replace(b"\r\n", b"\n")
            for content in (text, text.replace(b"\n", b"\r\n")):
                entry.write_bytes(content)
                install(directory, "--check").check_returncode()
                install(directory).check_returncode()
                self.assertEqual(entry.read_bytes(), content)

    def test_check_is_read_only_and_distinguishes_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            missing = install(project, "--check")
            self.assertEqual(missing.returncode, 1)
            self.assertIn("workflow", missing.stdout)
            self.assertFalse((project / ".agents").exists())

            install(project).check_returncode()
            install(project, "--check").check_returncode()
            entry = project / ".agents/skills/workflow/SKILL.md"
            entry.write_text("customized", encoding="utf-8")
            drift = install(project, "--check")
            self.assertEqual(drift.returncode, 1)
            self.assertIn("workflow", drift.stdout)
            self.assertEqual(entry.read_bytes(), b"customized")

    def test_install_and_repeat_preserves_existing_skills(self):
        with tempfile.TemporaryDirectory(prefix="course project ") as directory:
            dest = Path(directory) / ".agents" / "skills"
            private = dest / "local-notes" / "SKILL.md"
            private.parent.mkdir(parents=True)
            private.write_bytes(b"personal")
            run = install(directory)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(private.read_bytes(), b"personal")
            for path in (ROOT / "skills").rglob("*"):
                if path.is_file() and "__pycache__" not in path.parts:
                    self.assertEqual((dest / path.relative_to(ROOT / "skills")).read_bytes(), path.read_bytes())
            second = install(directory)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertIn("Added 0", second.stdout)

    def test_name_conflict_before_any_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            dest = Path(directory) / ".agents" / "skills"
            existing = dest / "workflow" / "SKILL.md"
            existing.parent.mkdir(parents=True)
            existing.write_bytes(b"keep this")
            run = install(directory)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("workflow", run.stderr)
            self.assertEqual(list(dest.iterdir()), [existing.parent])
            self.assertEqual(existing.read_bytes(), b"keep this")
