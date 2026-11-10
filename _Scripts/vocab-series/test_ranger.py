import tempfile
import unittest
from pathlib import Path

import ranger as r


class Ranger(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.source = self.tmp / "exports"
        self.destination = self.tmp / "vault" / "series"

    def test_moves_markdown_pages_and_creates_the_destination(self):
        self.source.mkdir()
        (self.source / "2026-09-29-darling-10.md").write_text("page")
        (self.source / "notes.tmp").write_text("x")
        deplaces = r.ranger(self.source, self.destination)
        self.assertEqual(deplaces, [self.destination / "2026-09-29-darling-10.md"])
        self.assertEqual((self.destination / "2026-09-29-darling-10.md").read_text(), "page")
        self.assertFalse((self.source / "2026-09-29-darling-10.md").exists())
        self.assertTrue((self.source / "notes.tmp").exists())

    def test_a_newer_export_of_the_same_episode_replaces_the_old_page(self):
        self.source.mkdir()
        self.destination.mkdir(parents=True)
        (self.destination / "a.md").write_text("old")
        (self.source / "a.md").write_text("new")
        r.ranger(self.source, self.destination)
        self.assertEqual((self.destination / "a.md").read_text(), "new")

    def test_missing_source_moves_nothing(self):
        self.assertEqual(r.ranger(self.source, self.destination), [])

    def test_default_destination_is_the_english_series_folder_of_the_vault(self):
        self.assertEqual(r.DESTINATION.parts[-3:], ("06_ETUDES", "anglais", "series"))
        self.assertEqual(r.SOURCE.parts[-2:], ("VocabSeries", "exports"))


if __name__ == "__main__":
    unittest.main()
