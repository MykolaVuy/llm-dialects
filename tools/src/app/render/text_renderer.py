from typing import Any, Sequence

from ..domain.kinds import Kind
from ..resolution.resolver import ResolvedEntry
from .base import Renderer
from .document import BundleDocument, DocumentInfo

_SEPARATORS = {"usage": " ", "avoid": " ", "examples": " | "}


class TextRenderer(Renderer):
    """Compact plain text, ready to be pasted into a prompt."""

    def __init__(self, header: bool = True):
        self.header = header

    def render(self, document: BundleDocument) -> str:
        parts = [self._header(document.info)]
        for kind in document.kinds:
            entries = document.sections.get(kind, ())
            if entries:
                parts.append(self._heading(kind))
                parts.extend(self.entry_text(e) for e in entries)
        return "".join(parts).lstrip("\n")

    def fixed_part(self, info: DocumentInfo, kinds: Sequence[Kind]) -> str:
        return self._header(info) + "".join(self._heading(kind) for kind in kinds)

    def entry_text(self, entry: ResolvedEntry) -> str:
        data = entry.data
        name = str(data.get("text") or data.get("title") or "")
        if data.get("variants"):
            name += " (also: %s)" % ", ".join(data["variants"])
        lines = ["- %s: %s" % (name, data.get("meaning", ""))]
        for field, separator in _SEPARATORS.items():
            if data.get(field):
                lines.append("  %s: %s" % (field.capitalize(), self._join(data[field], separator)))
        if data.get("origin"):
            lines.append("  Origin: %s" % data["origin"])
        return "\n".join(lines) + "\n"

    def _header(self, info: DocumentInfo) -> str:
        if not self.header:
            return ""
        background = "\nBackground: %s" % info.background if info.background is not None else ""
        return "Dialect: %s (%s)%s\n" % (info.dialect_id, info.name, background)

    @staticmethod
    def _heading(kind: Kind) -> str:
        return "\n## %s\n" % kind.value.capitalize()

    @staticmethod
    def _join(value: Any, separator: str) -> str:
        return value if isinstance(value, str) else separator.join(value)
