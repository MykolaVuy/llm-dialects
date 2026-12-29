"""A dialect: its metadata and its entries."""
from dataclasses import dataclass
from itertools import chain
from typing import Any, Mapping, Tuple

from ..errors import DataError
from .entry import Entry
from .kinds import Kind, ORDER


@dataclass(frozen=True)
class Meta:
    id: str
    name: str
    description: str
    backgrounds: Tuple[str, ...]
    status: str
    raw: Mapping[str, Any]

    @classmethod
    def from_dict(cls, data: Any) -> "Meta":
        if not isinstance(data, dict):
            raise DataError("meta.json must be a JSON object")
        backgrounds = data.get("backgrounds", [])
        if not isinstance(backgrounds, list):
            backgrounds = []
        return cls(
            id=str(data.get("id", "")),
            name=str(data.get("name", "")),
            description=str(data.get("description", "")),
            backgrounds=tuple(b for b in backgrounds if isinstance(b, str)),
            status=str(data.get("status", "")),
            raw=data,
        )

    @property
    def has_several_backgrounds(self) -> bool:
        return len(self.backgrounds) >= 2


@dataclass(frozen=True)
class Dialect:
    meta: Meta
    entries: Mapping[Kind, Tuple[Entry, ...]]

    @classmethod
    def from_documents(cls, meta_document: Any, kind_documents: Mapping[Kind, Any]) -> "Dialect":
        entries = {}
        for kind in ORDER:
            document = kind_documents.get(kind, [])
            if not isinstance(document, list):
                raise DataError("%s.json must be a JSON array" % kind.value)
            for record in document:
                if not isinstance(record, dict):
                    raise DataError("%s.json must contain only JSON objects" % kind.value)
            entries[kind] = tuple(Entry(kind, record) for record in document)
        return cls(Meta.from_dict(meta_document), entries)

    def of_kind(self, kind: Kind) -> Tuple[Entry, ...]:
        return self.entries.get(kind, ())

    def all_entries(self):
        return list(chain.from_iterable(self.of_kind(kind) for kind in ORDER))
