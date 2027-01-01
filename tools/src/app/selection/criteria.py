from dataclasses import dataclass
from typing import FrozenSet, Optional, Tuple

from ..domain.kinds import Kind
from ..errors import OptionError


@dataclass(frozen=True)
class Criteria:
    """What the user asked for. None or an empty set means 'no restriction'."""
    max_vulgarity: Optional[int] = None
    max_humor: Optional[int] = None
    min_priority: Optional[int] = None
    max_priority: Optional[int] = None
    include_tags: FrozenSet[str] = frozenset()
    exclude_tags: FrozenSet[str] = frozenset()
    match_all_tags: bool = False
    kinds: Optional[Tuple[Kind, ...]] = None

    def __post_init__(self):
        if None not in (self.min_priority, self.max_priority) and self.min_priority > self.max_priority:
            raise OptionError("the lowest priority (%d) is above the highest (%d)" % (self.min_priority, self.max_priority))
