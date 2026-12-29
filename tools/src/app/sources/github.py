"""Downloads the data of a tag or a branch from GitHub."""
import re
from typing import Any, List, Optional
from urllib.parse import quote

from ..config import DEFAULT_REF, LISTING_URL, RAW_URL, REPO
from ..errors import OptionError, SourceError
from .base import DialectSource
from .documents import parse_document
from .http import HttpFetcher, NotFound


class GitHubSource(DialectSource):
    def __init__(self, repo: Optional[str] = None, ref: Optional[str] = None, fetcher: Optional[HttpFetcher] = None):
        self.repo = repo or REPO
        self.ref = ref or DEFAULT_REF
        self.fetcher = fetcher or HttpFetcher()
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", self.repo):
            raise OptionError("bad repository %r; use owner/name" % self.repo)

    def list_dialects(self) -> List[str]:
        url = LISTING_URL.format(repo=self.repo, ref=quote(self.ref, safe=""))
        listing = parse_document(self._fetch(url), "the list of dialects")
        if not isinstance(listing, list):
            raise SourceError("unexpected answer from %s" % url)
        return sorted(item["name"] for item in listing if item.get("type") == "dir")

    def read_document(self, dialect_id: str, name: str) -> Any:
        url = RAW_URL.format(repo=self.repo, ref=quote(self.ref, safe="/"), dialect=dialect_id, name=name)
        return parse_document(self._fetch(url), "%s/%s.json" % (dialect_id, name))

    def describe(self) -> str:
        return "github.com/%s@%s" % (self.repo, self.ref)

    def _fetch(self, url: str) -> bytes:
        try:
            return self.fetcher.fetch(url)
        except NotFound:
            raise SourceError("%s has no %s (check the dialect id, --ref and --repo; the repository must be public)"
                              % (self.describe(), url))
