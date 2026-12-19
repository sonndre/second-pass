"""Offline checks for skill discovery, workflow routing and repository links."""

import json
from pathlib import Path
import re
import runpy
from textwrap import dedent
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
links = runpy.run_path(str(SKILLS / "bible/scripts/check_links.py"))["links"]


def local_links(page):
    for image, href in links(page.read_text(encoding="utf-8-sig")):
        url = urlsplit(href)
        if url.scheme in ("https", "http", "mailto") or url.netloc:
            continue
        path = unquote(url.path)
        if url.scheme or path.startswith(("/", "\\")):
            raise ValueError(f"Nonportable link in {page.relative_to(ROOT)}: {href}")
        target = (page.parent / path).resolve() if path else page
        yield image, target, unquote(url.fragment)


def anchors(page):
    text = page.read_text(encoding="utf-8-sig")
    for title in re.findall(r"^#{1,6} +(.+)$", text, re.MULTILINE):
        yield re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")


class RepositoryTests(unittest.TestCase):
    def field(self, block, key):
        """Read the single-line string fields used by these packages."""
        values = re.findall(rf"^{key}:[ \t]+(.*)$", block, re.MULTILINE)
        self.assertEqual(len(values), 1, f"Expected one {key} field")
        value = values[0].strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'"):
            self.assertTrue(value.endswith("'"), f"Unclosed quote in {key}")
            value = value[1:-1].replace("''", "'")
        else:
            self.assertFalse(value.startswith("#"), f"Missing value for {key}")
            self.assertNotIn(value.lower(), ("null", "~", "true", "false"))
            self.assertNotIn(": ", value, f"Quote {key} containing a colon and a space")
        self.assertTrue(value.strip(), f"Empty {key}")
        return value

    def test_skill_entry_points(self):
        for folder in SKILLS.iterdir():
            if not folder.is_dir() or folder.name.startswith((".", "__")):
                continue
            with self.subTest(skill=folder.name):
                text = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
                self.assertTrue(text.startswith("---\n"), "Missing skill header")
                header, end, body = text[4:].partition("\n---\n")
                self.assertTrue(end, "Unterminated skill header")
                self.assertTrue(body.strip(), "Missing instructions")
                name = self.field(header, "name")
                self.assertEqual(name, folder.name)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                self.assertLessEqual(len(self.field(header, "description")), 1024)
                metadata = (folder / "agents/openai.yaml").read_text(encoding="utf-8-sig")
                interface = re.search(r"^interface: *\n((?: +.*(?:\n|$))+)", metadata, re.MULTILINE)
                self.assertIsNotNone(interface, "Missing skill interface")
                fields = dedent(interface[1])
                self.field(fields, "display_name")
                self.field(fields, "short_description")
                prompt = self.field(fields, "default_prompt")
                self.assertRegex(prompt, rf"\${name}(?![\w-])")

    def test_claude_plugin_namespace_and_version(self):
        manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "second-pass")
        self.assertEqual(manifest["version"], (ROOT / "VERSION").read_text(encoding="utf-8").strip())

    def test_workflow_links_to_each_specialist(self):
        entry = SKILLS / "workflow/SKILL.md"
        routes = {target for image, target, _ in local_links(entry) if not image}
        specialists = set(SKILLS.glob("*/SKILL.md")) - {entry}
        self.assertEqual(specialists - routes, set())

    def test_local_markdown_links(self):
        for page in ROOT.rglob("*.md"):
            relative = page.relative_to(ROOT)
            if any(part.startswith(".") for part in relative.parts):
                continue
            for _, target, fragment in local_links(page):
                with self.subTest(page=str(relative), target=str(target), fragment=fragment):
                    self.assertTrue(target.is_relative_to(ROOT), "Link escapes the repository")
                    self.assertTrue(target.is_file(), "Missing target")
                    if fragment and target.suffix == ".md":
                        self.assertIn(fragment, set(anchors(target)))
