import tempfile
import unittest
from pathlib import Path

from app.errors import OptionError
from app.sources.github import GitHubSource
from app.sources.local import LocalSource
from app.sources.select import choose_source


class ChooseSourceTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_local_folder_is_preferred(self):
        (self.root / "dialects").mkdir()
        self.assertIsInstance(choose_source(search=[self.root]), LocalSource)

    def test_github_when_there_is_no_folder(self):
        self.assertIsInstance(choose_source(search=[self.root]), GitHubSource)

    def test_github_options_win_over_the_folder(self):
        (self.root / "dialects").mkdir()
        for options in ({"remote": True}, {"ref": "v1"}, {"repo": "me/data"}):
            with self.subTest(options):
                self.assertIsInstance(choose_source(search=[self.root], **options), GitHubSource)

    def test_contradiction(self):
        with self.assertRaises(OptionError):
            choose_source(data_dir="x", ref="v1")
