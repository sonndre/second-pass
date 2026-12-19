"""Exercise both project layouts through the public CLIs, without a model."""

import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "install.py"
SANDBOX = ROOT / "pilot/create_sandbox.py"
NAMES = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
links = runpy.run_path(str(ROOT / "skills/bible/scripts/check_links.py"))["links"]


class ClientTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="client trial ")
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()

    def cli(self, script, *args, status=0):
        run = subprocess.run(
            [sys.executable, "-B", "-S", script, *args], cwd=self.root,
            capture_output=True, text=True, timeout=20,
        )
        self.assertEqual(run.returncode, status, run.stderr + run.stdout)
        self.assertNotIn("Traceback (most recent call last)", run.stderr)
        return run.stdout

    def test_claude_workflow_routes_and_calculation(self):
        self.cli(INSTALL, ".", "--client", "claude", "--check", status=1)
        self.assertFalse((self.root / ".claude").exists())
        self.cli(INSTALL, ".", "--client", "claude")
        self.assertFalse((self.root / ".agents").exists())
        skills = self.root / ".claude/skills"
        entries = set(skills.glob("*/SKILL.md"))
        self.assertEqual(entries, {skills / ("sp-" + name) / "SKILL.md" for name in NAMES})
        self.assertFalse(list(skills.rglob("openai.yaml")))
        for page in entries:
            header = page.read_text(encoding="utf-8").split("---\n", 2)[1]
            self.assertIn("name: " + page.parent.name, header.splitlines())
        workflow = skills / "sp-workflow/SKILL.md"
        targets = {
            (workflow.parent / href).resolve()
            for _, href in links(workflow.read_text(encoding="utf-8"))
        }
        self.assertEqual({t for t in targets if t.name == "SKILL.md"}, entries - {workflow})
        for target in targets:
            self.assertTrue(target.is_file(), target)
        build = (workflow.parent / "references/build.md").read_text(encoding="utf-8")
        for command in ("/sp-verify", "/sp-simplify"):
            self.assertIn(f"`{command}`", build)
        result = self.cli(
            skills / "sp-quant-check/scripts/paired_totals.py", ROOT / "pilot/fixtures/settlements.csv",
            "--date-column", "date", "--group-column", "plan", "--value-column", "cents",
            "--left", "flex", "--right", "fixed", "--start", "2025-06-01",
            "--end", "2025-06-03", "--unit", "NOK", "--places", "2",
        )
        self.assertEqual(json.loads(result)["left_minus_right"], "0.50")

    def test_both_clients_reinstall_and_detect_local_edits(self):
        private = self.root / ".claude/skills/verify/SKILL.md"
        private.parent.mkdir(parents=True)
        private.write_bytes(b"local verifier")
        for _ in range(2):
            self.cli(INSTALL, ".", "--client", "both")
        self.cli(INSTALL, ".", "--client", "both", "--check")
        self.assertEqual(private.read_bytes(), b"local verifier")
        for name in NAMES:
            codex = self.root / ".agents/skills" / name
            for resource in ("SKILL.md", "agents/openai.yaml"):
                source = ROOT / "skills" / name / resource
                self.assertEqual((codex / resource).read_bytes(), source.read_bytes())
        changed = self.root / ".claude/skills/sp-workflow/SKILL.md"
        changed.write_bytes(b"my version")
        self.cli(INSTALL, ".", "--check")
        self.cli(INSTALL, ".", "--client", "both", "--check", status=1)
        self.cli(INSTALL, ".", "--client", "claude", "--check", status=1)
        self.assertEqual(changed.read_bytes(), b"my version")

    def test_both_clients_preflight_before_copying_anything(self):
        conflicts = (
            ".agents/skills/workflow/SKILL.md",
            ".claude",
            ".claude/skills",
            ".claude/skills/sp-workflow/SKILL.md",
            ".claude/commands/sp-workflow.md",
        )
        for i, path in enumerate(conflicts):
            with self.subTest(path=path):
                project = self.root / str(i)
                private = project / path
                private.parent.mkdir(parents=True)
                private.write_bytes(b"keep me")
                self.cli(INSTALL, project, "--client", "both", status=1)
                self.assertEqual([p for p in project.rglob("*") if p.is_file()], [private])
                self.assertEqual(private.read_bytes(), b"keep me")

    def link_directory(self, link, target):
        try:
            link.symlink_to(target, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"Cannot create directory symlinks here: {error}")

    def test_both_clients_cannot_share_one_skill_directory(self):
        codex = self.root / ".agents/skills"
        claude = self.root / ".claude/skills"
        codex.mkdir(parents=True)
        claude.parent.mkdir()
        self.link_directory(claude, codex)
        self.cli(INSTALL, ".", "--client", "both", status=1)
        self.assertEqual(list(codex.iterdir()), [])

    def test_separate_installs_reject_a_shared_directory(self):
        for first, second, source, alias in (
            ("codex", "claude", ".agents", ".claude"),
            ("claude", "codex", ".claude", ".agents"),
        ):
            with self.subTest(first=first):
                project = self.root / first
                project.mkdir()
                self.cli(INSTALL, project, "--client", first)
                skills = project / source / "skills"
                before = set(skills.iterdir())
                (project / alias).mkdir()
                self.link_directory(project / alias / "skills", skills)
                self.cli(INSTALL, project, "--client", second, status=1)
                self.assertEqual(set(skills.iterdir()), before)
                for client in (first, second, "both"):
                    self.cli(INSTALL, project, "--client", client, "--check", status=1)

    def test_linked_parents_are_detected_before_creating_skills(self):
        codex = self.root / ".agents"
        codex.mkdir()
        self.link_directory(self.root / ".claude", codex)
        self.cli(INSTALL, ".", status=1)
        self.assertFalse((codex / "skills").exists())

    def test_sandbox_includes_only_the_requested_clients_and_dependencies(self):
        self.cli(SANDBOX, "gallery", "--client", "both", "--case", "workflow")
        self.cli(INSTALL, "gallery", "--client", "both", "--check")
        self.cli(SANDBOX, "one", "--client", "claude", "--case", "verify")
        self.assertFalse((self.root / "one/.agents").exists())
        entries = (self.root / "one/.claude/skills").glob("*/SKILL.md")
        self.assertEqual([p.parent.name for p in entries], ["sp-verify"])
        self.cli(SANDBOX, "plain", "--client", "both", "--case", "workflow", "--baseline")
        for name in (".agents", ".claude"):
            self.assertFalse((self.root / "plain" / name).exists())
