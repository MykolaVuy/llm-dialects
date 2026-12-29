import json
import unittest

from app.errors import OptionError, SourceError
from app.sources.github import GitHubSource
from app.sources.http import NotFound
from tests.support import factory
from tests.support.fakes import FakeFetcher

RAW = "https://raw.githubusercontent.com/me/data/v1.0.0/dialects/dialect-one/%s.json"
LISTING = "https://api.github.com/repos/me/data/contents/dialects?ref=v1.0.0"


class GitHubSourceTest(unittest.TestCase):
    def source(self, pages):
        return GitHubSource("me/data", "v1.0.0", FakeFetcher(pages))

    def test_downloads_every_document_of_the_ref(self):
        source = self.source({RAW % n: json.dumps(d).encode() for n, d in factory.documents().items()})
        self.assertEqual(len(source.load("dialect-one").all_entries()), 4)
        self.assertEqual(len(source.fetcher.urls), 5)

    def test_lists_folders(self):
        listing = [{"name": "b", "type": "dir"}, {"name": "a", "type": "dir"}, {"name": "x.md", "type": "file"}]
        self.assertEqual(self.source({LISTING: json.dumps(listing).encode()}).list_dialects(), ["a", "b"])

    def test_not_found_is_explained(self):
        with self.assertRaisesRegex(SourceError, "--ref"):
            self.source({RAW % "meta": NotFound("404")}).load("dialect-one")

    def test_bad_repo(self):
        with self.assertRaises(OptionError):
            GitHubSource("https://example.com/x")
