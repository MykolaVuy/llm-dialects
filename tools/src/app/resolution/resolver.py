from dataclasses import dataclass
from typing import Any, FrozenSet, Mapping, Optional

from ..domain.entry import Entry
from ..domain.kinds import Kind
from ..domain.schema import CONTENT_FIELDS, DROPPABLE_FIELDS, LOCALIZED_FIELDS
from ..errors import OptionError


@dataclass(frozen=True)
class ResolveOptions:
    drop: FrozenSet[str] = frozenset()
    max_examples: Optional[int] = None

    def __post_init__(self):
        unknown = self.drop - DROPPABLE_FIELDS
        if unknown:
            raise OptionError("cannot drop %s (choose from %s)"
                              % (", ".join(sorted(unknown)), ", ".join(sorted(DROPPABLE_FIELDS))))
        if self.max_examples is not None and self.max_examples < 0:
            raise OptionError("the number of examples cannot be negative")


@dataclass(frozen=True)
class ResolvedEntry:
    """What goes into the bundle (data), and what is needed only to order entries (id, priority)."""
    kind: Kind
    id: str
    priority: int
    data: Mapping[str, Any]


class Resolver:
    """Picks the background, removes the service fields and the empty ones."""

    def __init__(self, options: ResolveOptions = ResolveOptions()):
        self.options = options

    def resolve(self, entry: Entry, background: Optional[str]) -> ResolvedEntry:
        data = {}
        for name in CONTENT_FIELDS:
            if name in self.options.drop:
                continue
            value = entry.data.get(name)
            if name in LOCALIZED_FIELDS and isinstance(value, dict):
                value = value.get(background)
            if name == "examples" and value and self.options.max_examples is not None:
                value = value[:self.options.max_examples]
            if value:
                data[name] = value
        return ResolvedEntry(entry.kind, entry.id, entry.priority, data)
