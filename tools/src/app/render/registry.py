"""The known formats. A new one needs a Renderer and a line here."""
from pathlib import Path
from typing import Optional

from ..errors import OptionError
from .base import Renderer
from .json_renderer import JsonRenderer
from .text_renderer import TextRenderer

_FACTORIES = {
    "json": lambda pretty, header: JsonRenderer(pretty=pretty),
    "text": lambda pretty, header: TextRenderer(header=header),
}
_EXTENSIONS = {".json": "json", ".txt": "text", ".md": "text"}

FORMAT_NAMES = tuple(_FACTORIES)


def create_renderer(name: str, pretty: bool = False, header: bool = True) -> Renderer:
    if name not in _FACTORIES:
        raise OptionError("unknown format %r (choose from %s)" % (name, ", ".join(FORMAT_NAMES)))
    return _FACTORIES[name](pretty, header)


def format_for_path(path: Optional[str]) -> Optional[str]:
    return _EXTENSIONS.get(Path(path).suffix.lower()) if path else None
