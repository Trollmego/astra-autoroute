"""All writes use a temporary home. Update tests use an offline response."""
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("manager", Path(__file__).resolve().parents[1] / "manage.py")
manager = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)


class SetupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dest = Path(temp.name) / ".agents" / "skills" / "astra-autoroute"
        dest = patch.object(manager, "DEST", self.dest)
        dest.start()
        self.addCleanup(dest.stop)

    def test_install_verify_remove(self):
        manager.run("install")
        manager.run("verify")
        self.assertRaises(ValueError, manager.run, "install")
        manager.run("remove")
        self.assertFalse(self.dest.exists())
        self.assertEqual(len(list(self.dest.parent.parent.glob("autoroute-backup-*/astra-autoroute/SKILL.md"))), 1)

    def test_edited_copy_stays(self):
        manager.run("install")
        note = self.dest / "user-note"
        note.write_text("keep")
        for action in ("verify","remove","install"):
            self.assertRaises(ValueError, manager.run, action)
        self.assertEqual(note.read_text(), "keep")

    def test_newer_release(self):
        with patch.object(manager, "urlopen", return_value=io.BytesIO(b'{"tag_name":"v1.10.0"}')), patch("builtins.print") as log:
            manager.run("check")
            self.assertIn("New version available", str(log.call_args))
