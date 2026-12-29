"""The tag expression: 'trade -insult' includes trade and excludes insult."""
import re
from typing import FrozenSet, Tuple

from ..errors import OptionError


def parse_tag_expression(text: str) -> Tuple[FrozenSet[str], FrozenSet[str]]:
    include, exclude = set(), set()
    for token in re.split(r"[\s,]+", text.strip()):
        if not token:
            continue
        name = token[1:] if token.startswith("-") else token
        if not re.fullmatch(r"[a-z]+", name):
            raise OptionError("bad tag %r; use e.g. --tags trade -insult" % token)
        (exclude if token.startswith("-") else include).add(name)
    both = include & exclude
    if both:
        raise OptionError("tags both included and excluded: %s" % ", ".join(sorted(both)))
    return frozenset(include), frozenset(exclude)
