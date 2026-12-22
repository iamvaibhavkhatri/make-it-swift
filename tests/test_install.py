"""Exercise the installer without touching the developer's home or app."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "test home"
        self.app = self.home / "App"
        self.app.mkdir(parents=True)
        self.codex = self.home / ".agents/skills"
        self.claude = self.home / ".claude/skills"
        self.env = dict(os.environ, HOME=str(self.home))
        self.env.pop("CLAUDE_CONFIG_DIR", None)

    def install(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, ROOT / "install.py", *args], env=self.env,
            cwd=self.app, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        self.assertEqual(list(self.app.iterdir()), [])
        return result.stderr

    def test_both_repeat_and_independent_copies(self):
        self.install()
        self.install()
        for dest in self.codex, self.claude:
            expected = {p.relative_to(ROOT / "skills"): p.read_bytes()
                        for p in (ROOT / "skills").rglob("*")
                        if p.is_file() and p.suffix in {".md", ".py", ".yaml"}}
            actual = {p.relative_to(dest): p.read_bytes()
                      for p in dest.rglob("*") if p.is_file()}
            self.assertEqual(actual, expected)
            self.assertFalse(any(p.is_symlink() for p in dest.rglob("*")))

    def test_host_selection_and_custom_config(self):
        self.env["CLAUDE_CONFIG_DIR"] = str(self.home / "custom")
        self.install("--host", "claude")
        self.assertTrue((self.home / "custom/skills/make-it-swift/SKILL.md").is_file())
        self.assertFalse(self.codex.exists())
        self.install("--host", "codex")
        self.assertTrue((self.codex / "swift-quality/SKILL.md").is_file())
        self.assertFalse(self.claude.exists())

    def test_conflict_stops_both_before_copying(self):
        existing = self.claude / "swiftui-quality/SKILL.md"
        existing.parent.mkdir(parents=True)
        existing.write_text("custom instructions")
        self.assertIn("Conflict", self.install(success=False))
        self.assertFalse(self.codex.exists())
        self.assertEqual(existing.read_text(), "custom instructions")

    def test_broken_link_preserved(self):
        self.codex.mkdir(parents=True)
        link = self.codex / "make-it-swift"
        link.symlink_to(self.home / "missing")
        self.assertIn("Conflict", self.install(success=False))
        self.assertTrue(link.is_symlink())
        self.assertFalse(self.claude.exists())


if __name__ == "__main__":
    unittest.main()
