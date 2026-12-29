import json
from abc import ABC, abstractmethod
from typing import Any, Iterable

from ...domain.dialect import Dialect, Meta
from ...domain.entry import Entry
from ..issue import Issue


def place(entry: Entry) -> str:
    if entry.id:
        return "%s.json [%s]" % (entry.kind.value, entry.id)
    start = json.dumps(entry.data, ensure_ascii=False)[:60]
    return "%s.json [no id, starts with %s]" % (entry.kind.value, start)


def is_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def is_text_list(value: Any) -> bool:
    return isinstance(value, list) and bool(value) and all(is_text(v) for v in value)


class Rule(ABC):
    @abstractmethod
    def check(self, dialect: Dialect, dialect_id: str) -> Iterable[Issue]:
        """Problems found in the dialect; dialect_id is the name of its folder."""


class EntryRule(Rule):
    """A rule that looks at one entry at a time."""

    def check(self, dialect: Dialect, dialect_id: str) -> Iterable[Issue]:
        for entry in dialect.all_entries():
            yield from self.check_entry(entry, dialect.meta)

    @abstractmethod
    def check_entry(self, entry: Entry, meta: Meta) -> Iterable[Issue]:
        """Problems found in the entry."""
