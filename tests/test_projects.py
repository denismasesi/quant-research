"""Exercise the generator in disposable copies without changing the repository."""
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.new import ROOT, TRACKS, create


class ProjectChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shutil.copytree(ROOT / "templates", self.root / "templates")
        for track in TRACKS.values():
            (self.root / track).mkdir()
            shutil.copyfile(ROOT / track / "README.md", self.root / track / "README.md")

    def test_both_collections(self):
        for kind, track in TRACKS.items():
            title = "What changed?"
            path = create(self.root, kind, "demo", title, data=kind == "study")
            self.assertEqual(path, self.root / track / "demo")
            self.assertEqual((path / "DATA.md").is_file(), kind == "study")
            self.assertTrue((path / "README.md").read_text(encoding="utf-8").startswith("# " + title))
            index = (path.parent / "README.md").read_text(encoding="utf-8")
            self.assertEqual(index.count("[What changed?](demo/README.md)"), 1)

    def test_duplicate_does_not_change_existing_notes(self):
        path = create(self.root, "study", "demo", "First")
        before = (path / "README.md").read_bytes()
        with self.assertRaises(FileExistsError):
            create(self.root, "study", "demo", "Second")
        self.assertEqual((path / "README.md").read_bytes(), before)

    def test_rejects_invalid_names(self):
        for slug in ("../outside", "/tmp", "two words", "con", "", "a/b"):
            with self.assertRaises(ValueError):
                create(self.root, "study", slug, "Example")
