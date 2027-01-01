"""Scales, tags and origin."""
from ...domain.schema import KNOWN_TAGS, ORIGIN_PATTERN, SCALE_FIELDS, SCALE_VALUES
from ..issue import error
from .base import EntryRule, place


class ScalesRule(EntryRule):
    def check_entry(self, entry, meta):
        for name in SCALE_FIELDS:
            value = entry.data.get(name, 0)
            if type(value) is not int or value not in SCALE_VALUES[name]:      # True is an int too
                yield error(place(entry), "'%s' must be one of: %s" % (name, ", ".join(map(str, SCALE_VALUES[name]))))


class TagsRule(EntryRule):
    def check_entry(self, entry, meta):
        tags = entry.data.get("tags", [])
        if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
            yield error(place(entry), "'tags' must be a list of strings")
            return
        for tag in sorted(set(tags) - KNOWN_TAGS):
            yield error(place(entry), "unknown tag '%s'" % tag)


class OriginRule(EntryRule):
    def check_entry(self, entry, meta):
        origin = entry.data.get("origin")
        if "origin" in entry.data and not (isinstance(origin, str) and ORIGIN_PATTERN.fullmatch(origin)):
            yield error(place(entry), "'origin' must be one lowercase Latin label")
