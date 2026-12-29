from dataclasses import dataclass
from typing import Mapping, Optional, Sequence, Tuple

from ..domain.kinds import Kind
from ..resolution.resolver import ResolvedEntry


@dataclass(frozen=True)
class DocumentInfo:
    dialect_id: str
    name: str
    background: Optional[str]


@dataclass(frozen=True)
class BundleDocument:
    """A finished bundle that does not know how it will be written."""
    info: DocumentInfo
    kinds: Tuple[Kind, ...]
    sections: Mapping[Kind, Sequence[ResolvedEntry]]
