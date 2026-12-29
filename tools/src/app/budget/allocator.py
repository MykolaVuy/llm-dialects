from typing import List, Sequence

from ..domain.kinds import Kind
from ..errors import OptionError
from ..render.base import Renderer
from ..resolution.resolver import ResolvedEntry
from .estimator import TokenEstimator
from .limits import Budget


class _Meter:
    """Counts what has been taken against one pair of limits. None means no limit."""

    def __init__(self, tokens, entities):
        self.tokens, self.entities = tokens, entities

    def fits(self, cost: int) -> bool:
        return (self.tokens is None or cost <= self.tokens) and (self.entities is None or self.entities >= 1)

    def take(self, cost: int) -> None:
        if self.tokens is not None:
            self.tokens -= cost
        if self.entities is not None:
            self.entities -= 1


class Allocator:
    """Chooses entries by priority. First each kind fills its own share of the limit; then whatever
    is left over goes to the best remaining entries of any kind. The result is deterministic."""

    def __init__(self, estimator: TokenEstimator, renderer: Renderer):
        self.estimator = estimator
        self.renderer = renderer

    def allocate(self, entries: Sequence[ResolvedEntry], kinds: Sequence[Kind], budget: Budget,
                 reserved: int = 0) -> List[ResolvedEntry]:
        if not budget.is_limited:
            return list(entries)
        tokens = None
        if budget.max_tokens is not None:
            tokens = budget.max_tokens - reserved
            if tokens < 0:
                raise OptionError("a limit of %d tokens is too small: an empty bundle already takes about %d"
                                  % (budget.max_tokens, reserved))

        fractions = budget.fractions(kinds)
        queue = sorted((e for e in entries if fractions.get(e.kind, 0) > 0),
                       key=lambda e: (-e.priority, kinds.index(e.kind), e.id))
        total = _Meter(tokens, budget.max_entities)
        shares = {kind: _Meter(None if tokens is None else tokens * part,
                               None if budget.max_entities is None else budget.max_entities * part)
                  for kind, part in fractions.items()}

        chosen, left = [], []
        for entry in queue:
            cost = self._cost(entry)
            if shares[entry.kind].fits(cost) and total.fits(cost):
                shares[entry.kind].take(cost)
                total.take(cost)
                chosen.append(entry)
            else:
                left.append((entry, cost))
        for entry, cost in left:
            if total.fits(cost):
                total.take(cost)
                chosen.append(entry)
        return chosen

    def _cost(self, entry: ResolvedEntry) -> int:
        return self.estimator.count(self.renderer.entry_text(entry))
