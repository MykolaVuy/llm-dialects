from dataclasses import dataclass, field
from typing import Dict, List, Optional

from ..budget.limits import Budget
from ..domain.kinds import Kind
from ..resolution.resolver import ResolveOptions
from ..selection.criteria import Criteria


@dataclass(frozen=True)
class BuildRequest:
    """Everything the user may ask for. A field that was not given means 'no restriction'."""
    dialect: Optional[str] = None
    background: Optional[str] = None
    criteria: Criteria = field(default_factory=Criteria)
    resolve: ResolveOptions = field(default_factory=ResolveOptions)
    budget: Budget = field(default_factory=Budget)
    format: str = "json"
    pretty: bool = False
    header: bool = True


@dataclass(frozen=True)
class BuildResult:
    text: str
    dialect_id: str
    background: Optional[str]
    format: str
    source: str
    candidates: int                              # entries that passed the filters, before trimming
    per_kind: Dict[Kind, int]
    tokens: int
    unknown_tags: List[str]

    @property
    def entries(self) -> int:
        return sum(self.per_kind.values())
