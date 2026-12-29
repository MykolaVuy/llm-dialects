"""Stand-ins for the slow or external parts."""
from app.budget.estimator import TokenEstimator
from app.errors import SourceError
from app.sources.base import DialectSource


class MemorySource(DialectSource):
    def __init__(self, dialects):
        self.dialects = dialects

    def list_dialects(self):
        return sorted(self.dialects)

    def read_document(self, dialect_id, name):
        value = self.dialects[dialect_id][name]
        if isinstance(value, Exception):
            raise value
        return value

    def describe(self):
        return "memory"


class FakeFetcher:
    def __init__(self, pages):
        self.pages, self.urls = pages, []

    def fetch(self, url):
        self.urls.append(url)
        page = self.pages.get(url, SourceError("no page %s" % url))
        if isinstance(page, Exception):
            raise page
        return page


class LengthEstimator(TokenEstimator):
    """One character is one token, so that sizes in tests are exact."""

    def count(self, text):
        return len(text)
