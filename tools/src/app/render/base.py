from abc import ABC, abstractmethod
from typing import Sequence

from ..domain.kinds import Kind
from ..resolution.resolver import ResolvedEntry
from .document import BundleDocument, DocumentInfo


class Renderer(ABC):
    """render() gives the bundle. The other two let the budget count its size in advance:
    fixed_part() plus every entry_text() is never shorter than the result of render()."""

    @abstractmethod
    def render(self, document: BundleDocument) -> str:
        """The complete bundle."""

    @abstractmethod
    def fixed_part(self, info: DocumentInfo, kinds: Sequence[Kind]) -> str:
        """Everything that is written around the entries."""

    @abstractmethod
    def entry_text(self, entry: ResolvedEntry) -> str:
        """One entry together with its separator."""
