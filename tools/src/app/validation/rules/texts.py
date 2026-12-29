from ..issue import error
from .base import EntryRule, is_text, is_text_list, place


class ExplanationsRule(EntryRule):
    """English fields are never split by background."""

    def check_entry(self, entry, meta):
        for name in ("title", "meaning"):
            if name in entry.data and not is_text(entry.data[name]):
                yield error(place(entry), "'%s' must be a non-empty string" % name)
        for name in ("usage", "avoid"):
            value = entry.data.get(name)
            if name in entry.data and not is_text(value) and not is_text_list(value):
                yield error(place(entry), "'%s' must be a string or a list of strings" % name)
