"""One small class per filter."""
from abc import ABC, abstractmethod
from typing import FrozenSet, Iterable, Optional

from ..domain.entry import Entry
from ..domain.kinds import LEXICAL, Kind


class Filter(ABC):
    @abstractmethod
    def accepts(self, entry: Entry) -> bool:
        """Whether the entry may stay in the bundle."""


class AllOf(Filter):
    def __init__(self, filters: Iterable[Filter]):
        self.filters = tuple(filters)

    def accepts(self, entry: Entry) -> bool:
        return all(f.accepts(entry) for f in self.filters)


class BackgroundFilter(Filter):
    """Entries without a background fit every background."""

    def __init__(self, background: Optional[str]):
        self.background = background

    def accepts(self, entry: Entry) -> bool:
        return entry.background is None or entry.background == self.background


class KindFilter(Filter):
    def __init__(self, kinds: Iterable[Kind]):
        self.kinds = frozenset(kinds)

    def accepts(self, entry: Entry) -> bool:
        return entry.kind in self.kinds


class MaxScaleFilter(Filter):
    def __init__(self, scale: str, limit: int):
        self.scale, self.limit = scale, limit

    def accepts(self, entry: Entry) -> bool:
        return entry.scale(self.scale) <= self.limit


class MinScaleFilter(Filter):
    def __init__(self, scale: str, limit: int):
        self.scale, self.limit = scale, limit

    def accepts(self, entry: Entry) -> bool:
        return entry.scale(self.scale) >= self.limit


class IncludeTagsFilter(Filter):
    """Narrows words and phrases only: without rules and concepts a bundle would not describe a dialect."""

    def __init__(self, tags: FrozenSet[str], match_all: bool = False):
        self.tags, self.match_all = tags, match_all

    def accepts(self, entry: Entry) -> bool:
        if entry.kind not in LEXICAL:
            return True
        return self.tags <= entry.tags if self.match_all else bool(self.tags & entry.tags)


class ExcludeTagsFilter(Filter):
    """Applies to every kind, so that a sensitive topic disappears completely."""

    def __init__(self, tags: FrozenSet[str]):
        self.tags = tags

    def accepts(self, entry: Entry) -> bool:
        return not self.tags & entry.tags
