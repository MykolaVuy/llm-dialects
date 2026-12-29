"""Which fields a record has."""
from ...domain.schema import ALLOWED_FIELDS, EXPLICIT_FIELDS, REQUIRED_FIELDS
from ..issue import error, warning
from .base import EntryRule, place


class AllowedFieldsRule(EntryRule):
    def check_entry(self, entry, meta):
        for name in sorted(set(entry.data) - ALLOWED_FIELDS[entry.kind]):
            yield error(place(entry), "field '%s' is not allowed here" % name)


class RequiredFieldsRule(EntryRule):
    def check_entry(self, entry, meta):
        for name in sorted(REQUIRED_FIELDS[entry.kind] - set(entry.data)):
            yield error(place(entry), "'%s' is missing" % name)


class ExplicitFieldsRule(EntryRule):
    """A warning only: a bundle can still be built, because these fields have defaults or are optional."""

    def check_entry(self, entry, meta):
        missing = sorted(EXPLICIT_FIELDS[entry.kind] - set(entry.data))
        if missing:
            yield warning(place(entry), "not written explicitly: %s" % ", ".join(missing))
