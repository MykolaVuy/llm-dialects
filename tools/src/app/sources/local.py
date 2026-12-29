"""Reads the data from a folder on disk."""
from pathlib import Path
from typing import Any, List, Union

from ..config import META_DOCUMENT
from ..domain.dialect import Dialect
from ..errors import SelectionError, SourceError
from .base import DialectSource, check_dialect_id
from .documents import parse_document


class LocalSource(DialectSource):
    def __init__(self, root: Union[str, Path]):
        self.root = Path(root)

    def list_dialects(self) -> List[str]:
        try:
            return sorted(p.name for p in self.root.iterdir() if (p / (META_DOCUMENT + ".json")).is_file())
        except OSError as e:
            raise SourceError("cannot read the folder %s: %s" % (self.root, e.strerror or e))

    def load(self, dialect_id: str) -> Dialect:
        # Compared with the listing because some file systems ignore the case of names.
        check_dialect_id(dialect_id)
        available = self.list_dialects()
        if dialect_id not in available:
            raise SelectionError("there is no dialect '%s' in %s; available: %s"
                                 % (dialect_id, self.root, ", ".join(available) or "none"))
        return super().load(dialect_id)

    def read_document(self, dialect_id: str, name: str) -> Any:
        path = self.root / dialect_id / (name + ".json")
        try:
            content = path.read_bytes()
        except OSError as e:
            raise SourceError("cannot read %s: %s" % (path, e.strerror or e))
        return parse_document(content, "%s/%s.json" % (dialect_id, name))

    def describe(self) -> str:
        return str(self.root)
