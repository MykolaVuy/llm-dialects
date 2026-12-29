import json
import tempfile
import unittest
from pathlib import Path

from app.errors import DataError, SelectionError, SourceError
from app.sources.local import LocalSource
from tests.support import factory


class LocalSourceTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.dialect = self.root / "dialect-one"
        self.dialect.mkdir()
        (self.root / "notes").mkdir()
        for name, document in factory.documents().items():
            (self.dialect / (name + ".json")).write_text(json.dumps(document), encoding="utf-8")
        self.source = LocalSource(self.root)

    def test_lists_only_folders_with_meta(self):
        self.assertEqual(self.source.list_dialects(), ["dialect-one"])

    def test_loads(self):
        self.assertEqual(self.source.load("dialect-one").meta.name, "Example dialect")

    def test_unknown_wrong_case_and_unsafe_ids(self):
        for dialect_id in ("other", "Dialect-One", "../dialect-one", ""):
            with self.subTest(dialect_id), self.assertRaises(SelectionError):
                self.source.load(dialect_id)

    def test_missing_file(self):
        (self.dialect / "words.json").unlink()
        with self.assertRaisesRegex(SourceError, "words.json"):
            self.source.load("dialect-one")

    def test_broken_files_are_named(self):
        for content, message in ((b"", "is empty"), (b"[\n1,]", "line 2"), (b"\xff\xfe", "UTF-8")):
            (self.dialect / "words.json").write_bytes(content)
            with self.subTest(content), self.assertRaisesRegex(DataError, "words.json.*" + message):
                self.source.load("dialect-one")

    def test_missing_root(self):
        with self.assertRaises(SourceError):
            LocalSource(self.root / "none").list_dialects()
