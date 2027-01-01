from dataclasses import dataclass
from typing import Any, FrozenSet, Mapping, Optional, Tuple

from ..domain.entry import Entry
from ..domain.kinds import Kind
from ..domain.schema import CONTENT_FIELDS, CORE_TAG, DROPPABLE_FIELDS, LOCALIZED_FIELDS, OMITTED_BY_DEFAULT
from ..errors import OptionError


@dataclass(frozen=True)
class ResolveOptions:
    drop: FrozenSet[str] = frozenset()
    keep: FrozenSet[str] = frozenset()           # fields to include although they are omitted by default
    max_examples: Optional[int] = None

    def __post_init__(self):
        for verb, names, allowed in (("drop", self.drop, DROPPABLE_FIELDS), ("keep", self.keep, OMITTED_BY_DEFAULT)):
            if names - allowed:
                raise OptionError("cannot %s %s (choose from %s)"
                                  % (verb, ", ".join(sorted(names - allowed)), ", ".join(sorted(allowed))))
        if self.drop & self.keep:
            raise OptionError("cannot both keep and drop %s" % ", ".join(sorted(self.drop & self.keep)))
        if self.max_examples is not None and self.max_examples < 0:
            raise OptionError("the number of examples cannot be negative")

    @property
    def omitted(self) -> FrozenSet[str]:
        return self.drop | (OMITTED_BY_DEFAULT - self.keep)


@dataclass(frozen=True)
class ResolvedEntry:
    """What goes into the bundle (data), and what is needed only to order entries (id, priority, core)."""
    kind: Kind
    id: str
    priority: int
    data: Mapping[str, Any]
    core: bool = False

    @property
    def rank(self) -> Tuple[int, bool]:
        """Sorts the most important entries first: by priority, then those with the tag core."""
        return -self.priority, not self.core


class Resolver:
    """Picks the background, removes the service fields and the empty ones."""

    def __init__(self, options: ResolveOptions = ResolveOptions()):
        self.options = options

    def resolve(self, entry: Entry, background: Optional[str]) -> ResolvedEntry:
        data = {}
        for name in CONTENT_FIELDS:
            if name in self.options.omitted:
                continue
            value = entry.data.get(name)
            if name in LOCALIZED_FIELDS and isinstance(value, dict):
                value = value.get(background)
            if name == "examples" and value and self.options.max_examples is not None:
                value = value[:self.options.max_examples]
            if value:
                data[name] = value
        return ResolvedEntry(entry.kind, entry.id, entry.priority, data, CORE_TAG in entry.tags)
