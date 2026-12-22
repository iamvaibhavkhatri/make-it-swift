"""Exercise the public commands in disposable repositories."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HELPER = Path(__file__).resolve().parents[1] / "skills/make-it-swift/scripts/checkpoint.py"
SUMMARY = dict(next="Verify UI", targets=["Demo"], dependencies=[], bridges=[],
               checks=["Source check passed"])


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def command(root, *args, fail=False, data=SUMMARY):
    result = subprocess.run([sys.executable, HELPER, *map(str, args)], cwd=root,
                            input=json.dumps(data), capture_output=True, text=True)
    if fail:
        if result.returncode == 0:
            raise AssertionError(result.stdout)
        return
    if result.returncode:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = Path(temp.name).resolve() / "Test App"
        self.app.mkdir()
        git(self.app, "init", "-q", "-b", "main")
        (self.app / "Screen.m").write_text("original")
        git(self.app, "add", "Screen.m")
        self.commit(self.app)

    def commit(self, root):
        git(root, "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")

    def start(self):
        return command(self.app, "start", "Screen.m")["checkpoint"]

    def test_feature_scope_survives_removal_and_resume(self):
        app = self.app
        (app / "Team").mkdir()
        (app / "Team/Rule.m").write_text("legacy")
        git(app, "add", "Team")
        self.commit(app)
        for path in (".", "..", "/tmp", "Missing", "Team/../Screen.m"):
            command(app, "start-feature", "Screen.m", path, fail=True)
        self.assertEqual(command(app, "list"), [])
        (app / "notes").write_text("excluded")
        record = command(app, "start-feature", "Team", "Screen.m")["checkpoint"]
        work = Path(record["worktree"])
        self.assertFalse((work / "notes").exists())
        (work / "Team/Rule.m").unlink()
        summary = dict(SUMMARY, dependencies=["Team owned", "Vendor external"])
        command(work, "save", record["id"], 1, data=summary)
        resumed = command(app, "resume")
        self.assertFalse(resumed["stale"])
        self.assertEqual(resumed["checkpoint"]["dependencies"], summary["dependencies"])
        self.assertEqual(command(app, "list")[0]["scope"], ["Screen.m", "Team"])
        (work / "Screen.m").write_text("drift")
        self.assertTrue(command(app, "resume")["stale"])

    def test_app_completion_requires_full_audit(self):
        app = self.app
        command(app, "start-app", ".", fail=True)
        (app / "notes").write_text("excluded")
        record = command(app, "start-app", "Screen.m")["checkpoint"]
        work = Path(record["worktree"])
        self.assertFalse((work / "notes").exists())
        self.assertEqual(record["scope"], {"app": "Screen.m"})
        row = dict(mode="6", evidence="Debug compiler flag", legacy=[],
                   external=["Vendor adapter"], gaps=["Device"])
        summary = dict(SUMMARY, targets=["Demo", "Tests"], checks=["Route passed"])
        audit = {"Demo": row, "Tests": row}
        command(work, "save", record["id"], 1, "--complete", fail=True,
                data=dict(summary, audit=audit))
        command(work, "save", record["id"], 1, data=summary)
        save = ("save", record["id"], 2, "--complete")
        for change in (dict(audit={"Demo": row}), dict(bridges=["Host"]),
                       dict(targets=["Demo"], audit={"Demo": row}), dict(checks=[]),
                       dict(audit=dict(audit, Tests=dict(row, mode="pending"))),
                       dict(audit=dict(audit, Tests=dict(row, mode="5"))),
                       dict(audit=dict(audit, Tests=dict(row, evidence=" "))),
                       dict(audit=dict(audit, Tests=dict(row, legacy=""))),
                       dict(audit=dict(audit, Demo=dict(row, legacy=["Screen.m"])))):
            command(work, *save, data={**summary, "audit": audit, **change}, fail=True)
        (work / "Screen.m").unlink()
        command(work, *save, data=dict(summary, audit=audit))
        resumed = command(app, "resume")
        self.assertTrue(resumed["checkpoint"]["complete"])
        self.assertEqual(resumed["checkpoint"]["audit"], audit)
        (work / "New.m").write_text("legacy")
        self.assertTrue(command(app, "resume")["stale"])
        saved = command(work, "save", record["id"], 3, data=summary)
        self.assertFalse(saved["complete"])

    def test_isolated_resume(self):
        app = self.app
        (app / "Screen.m").write_text("staged")
        git(app, "add", "Screen.m")
        (app / "Screen.m").write_text("unstaged")
        (app / "private notes").write_text("local")
        paths = [app / p for p in (".git/index", "Screen.m", "private notes")]
        original = [p.read_bytes() for p in paths]
        record = self.start()
        work = Path(record["worktree"])
        key = record["id"]
        self.assertNotEqual(work, app)
        self.assertEqual((work / "Screen.m").read_text(), "original")
        self.assertFalse((work / "private notes").exists())
        command(app, "save", key, 1, fail=True)
        (work / "Screen.swift").write_text("struct Screen {}")
        git(work, "add", "Screen.swift")
        self.commit(work)
        saved = command(work, "save", key, 1, "--verified")
        self.assertEqual(saved["state"]["committed"], ["Screen.swift"])
        self.assertEqual(saved["verified"], [saved["state"]["head"]])
        self.assertFalse(command(app, "resume")["stale"])
        command(work, "save", key, 1, fail=True)
        (work / "Screen.m").write_text("edit")
        self.assertTrue(command(app, "resume", key)["stale"])
        git(work, "add", "Screen.m")
        command(work, "save", key, 2, "--verified", fail=True)
        command(work, "save", key, 2, data={}, fail=True)
        self.assertEqual(command(work, "resume")["checkpoint"], saved)
        self.assertEqual([p.read_bytes() for p in paths], original)

    def test_clean_and_drift(self):
        app = self.app
        command(app, "start", "Missing.m", fail=True)
        self.assertEqual(command(app, "list"), [])
        record = self.start()
        self.assertEqual(Path(record["worktree"]), app)
        (app / "New.swift").write_text("a")
        command(app, "save", record["id"], 1)
        (app / "New.swift").write_text("b")
        self.assertTrue(command(app, "resume")["stale"])
        git(app, "switch", "-q", "main")
        command(app, "resume", fail=True)
        command(app, "resume", "../bad", fail=True)

    def test_missing_worktree(self):
        (self.app / "untracked").touch()
        work = Path(self.start()["worktree"])
        work.rename(work.with_name("moved"))
        command(self.app, "resume", fail=True)
        self.assertFalse(work.exists())

    def test_interruption_and_rerun(self):
        app = self.app
        key = self.start()["id"]
        (app / "Screen.swift").write_text("verified")
        git(app, "add", "Screen.swift")
        self.commit(app)
        self.assertEqual((app / "Screen.swift").read_text(), "verified")
        command(app, "save", key, 1, "--verified")
        folder = app / ".git/make-it-swift" / key
        (folder / "tmp-interrupted").write_text("{")
        self.assertFalse(command(app, "resume")["stale"])
        (app / "Screen.swift").write_text("broken")
        self.assertTrue(command(app, "resume")["stale"])
        self.assertNotEqual((app / "Screen.swift").read_text(), "verified")
        self.assertEqual(git(app, "show", "HEAD:Screen.swift"), b"verified")
        git(app, "switch", "-q", "-c", "other")
        git(app, "branch", "-f", "migration/" + key, "HEAD^")
        (app / "Screen.swift").write_text("verified")
        git(app, "switch", "-q", "migration/" + key)
        command(app, "resume", fail=True)

    def test_multiple_and_corruption(self):
        (self.app / "untracked").touch()
        first = self.start()
        second = self.start()
        self.assertEqual(len(command(self.app, "list")), 2)
        command(self.app, "resume", fail=True)
        folder = self.app / ".git/make-it-swift" / first["id"]
        (folder / "00000002.json").write_text("{")
        command(self.app, "resume", first["id"], fail=True)
        self.assertEqual(command(self.app, "resume", second["id"])["checkpoint"], second)


if __name__ == "__main__":
    unittest.main()
