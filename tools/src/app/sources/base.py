"""The interface that every data source implements."""
from abc import ABC, abstractmethod
from typing import Any, List

from ..config import META_DOCUMENT
from ..domain.dialect import Dialect
from ..domain.kinds import ORDER
from ..domain.schema import DIALECT_ID_PATTERN
from ..errors import SelectionError


def check_dialect_id(dialect_id: str) -> str:
    """Ids become a part of paths and URLs, so anything unusual is refused."""
    if not DIALECT_ID_PATTERN.fullmatch(dialect_id):
        raise SelectionError("bad dialect id %r" % dialect_id)
    return dialect_id


class DialectSource(ABC):
    """A source only has to list the dialects and read one document; loading is the same for all."""

    @abstractmethod
    def list_dialects(self) -> List[str]:
        """Ids of the available dialects, sorted."""

    @abstractmethod
    def read_document(self, dialect_id: str, name: str) -> Any:
        """The parsed content of <dialect_id>/<name>.json."""

    @abstractmethod
    def describe(self) -> str:
        """Where the data comes from, for messages."""

    def load(self, dialect_id: str) -> Dialect:
        check_dialect_id(dialect_id)
        return Dialect.from_documents(
            self.read_document(dialect_id, META_DOCUMENT),
            {kind: self.read_document(dialect_id, kind.value) for kind in ORDER})
