"""The size limits and how they are split between the kinds of entries."""
import re
from dataclasses import dataclass, field
from typing import Dict, Iterable, Mapping, Optional

from ..domain.kinds import Kind
from ..errors import OptionError

DEFAULT_SHARES = {Kind.RULES: 45.0, Kind.CONCEPTS: 10.0, Kind.PHRASES: 20.0, Kind.WORDS: 25.0}


@dataclass(frozen=True)
class Budget:
    """Limits on the size of a bundle. No limit set means that nothing is trimmed."""
    max_tokens: Optional[int] = None
    max_entities: Optional[int] = None
    shares: Mapping[Kind, float] = field(default_factory=lambda: dict(DEFAULT_SHARES))

    def __post_init__(self):
        for name, value in (("tokens", self.max_tokens), ("entities", self.max_entities)):
            if value is not None and value < 1:
                raise OptionError("the limit on %s must be at least 1" % name)

    @property
    def is_limited(self) -> bool:
        return self.max_tokens is not None or self.max_entities is not None

    def fractions(self, kinds: Iterable[Kind]) -> Dict[Kind, float]:
        """The part of the budget that belongs to each of the given kinds."""
        kinds = list(kinds)
        weights = {k: self.shares.get(k, 0.0) for k in kinds}
        total = sum(weights.values())
        if total <= 0:
            return {k: 1.0 / len(kinds) for k in kinds}
        return {k: w / total for k, w in weights.items()}


def parse_shares(text: str) -> Dict[Kind, float]:
    """'rules=40,words=30' changes only the named kinds; the rest keep their default share."""
    shares = dict(DEFAULT_SHARES)
    for part in re.split(r"[\s,]+", text.strip()):
        if not part:
            continue
        name, _, value = part.partition("=")
        if not re.fullmatch(r"\d+(\.\d+)?", value or ""):
            raise OptionError("bad share %r; use e.g. rules=40,words=30" % part)
        shares[Kind.parse(name)] = float(value)
    return shares
