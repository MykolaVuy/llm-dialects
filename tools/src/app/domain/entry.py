"""One record of a dialect, with typed access to the fields used for filtering."""
from dataclasses import dataclass
from typing import Any, FrozenSet, Mapping, Optional

from .kinds import Kind
from .schema import SCALE_DEFAULTS


@dataclass(frozen=True)
class Entry:
    kind: Kind
    data: Mapping[str, Any]

    @property
    def id(self) -> str:
        return str(self.data.get("id", ""))

    def scale(self, name: str) -> int:
        return self.data.get(name, SCALE_DEFAULTS[name])

    @property
    def vulgarity(self) -> int:
        return self.scale("vulgarity")

    @property
    def humor(self) -> int:
        return self.scale("humor")

    @property
    def priority(self) -> int:
        return self.scale("priority")

    @property
    def tags(self) -> FrozenSet[str]:
        tags = self.data.get("tags", [])
        return frozenset(t for t in tags if isinstance(t, str)) if isinstance(tags, list) else frozenset()

    @property
    def background(self) -> Optional[str]:
        return self.data.get("background")
