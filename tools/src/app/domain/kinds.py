"""The four kinds of entries a dialect consists of."""
from enum import Enum

from ..errors import OptionError


class Kind(str, Enum):
    RULES = "rules"
    CONCEPTS = "concepts"
    PHRASES = "phrases"
    WORDS = "words"

    @classmethod
    def parse(cls, name):
        try:
            return cls(str(name).strip().lower())
        except ValueError:
            choices = ", ".join(kind.value for kind in cls)
            raise OptionError("unknown kind %r (choose from %s)" % (name, choices))


ORDER = tuple(Kind)                                  # the order of sections in a bundle
LEXICAL = frozenset({Kind.PHRASES, Kind.WORDS})      # kinds that carry dialect text
