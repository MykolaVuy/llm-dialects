import json
from textwrap import indent
from typing import Any, Sequence

from ..domain.kinds import Kind
from ..resolution.resolver import ResolvedEntry
from .base import Renderer
from .document import BundleDocument, DocumentInfo


class JsonRenderer(Renderer):
    def __init__(self, pretty: bool = False):
        self.pretty = pretty

    def render(self, document: BundleDocument) -> str:
        bundle = {"dialect": document.info.dialect_id}
        if document.info.background is not None:
            bundle["background"] = document.info.background
        for kind in document.kinds:
            bundle[kind.value] = [dict(e.data) for e in document.sections.get(kind, ())]
        return self._dump(bundle) + "\n"

    def fixed_part(self, info: DocumentInfo, kinds: Sequence[Kind]) -> str:
        # In pretty JSON the closing bracket of a filled list goes to its own line.
        return self.render(BundleDocument(info, tuple(kinds), {})) + ("\n  " * len(kinds) if self.pretty else "")

    def entry_text(self, entry: ResolvedEntry) -> str:
        text = self._dump(dict(entry.data)) + ","
        return "\n" + indent(text, " " * 4) if self.pretty else text

    def _dump(self, value: Any) -> str:
        if self.pretty:
            return json.dumps(value, ensure_ascii=False, indent=2)
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
