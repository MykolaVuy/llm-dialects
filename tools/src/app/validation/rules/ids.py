from ...domain.kinds import ORDER
from ...domain.schema import ID_PATTERN
from ..issue import error, warning
from .base import EntryRule, Rule, place


class IdFormatRule(EntryRule):
    def check_entry(self, entry, meta):
        value = entry.data.get("id")
        if "id" in entry.data and not (isinstance(value, str) and ID_PATTERN.fullmatch(value)):
            yield error(place(entry), "an id consists of lowercase Latin letters, digits and hyphens")


class UniqueIdRule(Rule):
    def check(self, dialect, dialect_id):
        for kind in ORDER:
            seen = set()
            for entry in dialect.of_kind(kind):
                if entry.id and entry.id in seen:
                    yield error(place(entry), "this id is used more than once")
                seen.add(entry.id)


class SortedRule(Rule):
    def check(self, dialect, dialect_id):
        for kind in ORDER:
            ids = [entry.id for entry in dialect.of_kind(kind) if entry.id]
            for previous, current in zip(ids, ids[1:]):
                if current < previous:
                    yield warning("%s.json [%s]" % (kind.value, current), "must come before '%s'" % previous)
