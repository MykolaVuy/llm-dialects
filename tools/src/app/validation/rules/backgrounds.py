"""Sections 3 and 9 of docs/FORMAT.md."""
from ...domain.kinds import Kind
from ...domain.schema import LOCALIZED_FIELDS
from ..issue import error
from .base import EntryRule, is_text, is_text_list, place


class BackgroundFieldRule(EntryRule):
    def check_entry(self, entry, meta):
        if "background" not in entry.data or entry.kind is not Kind.RULES:      # elsewhere: AllowedFieldsRule
            return
        if not meta.has_several_backgrounds:
            yield error(place(entry), "'background' is used only in dialects with several backgrounds")
        elif entry.data["background"] not in meta.backgrounds:
            yield error(place(entry), "background %r is not declared in meta.json" % (entry.data["background"],))


class LocalizedFieldsRule(EntryRule):
    """text, variants and examples: a plain value, or an object with exactly the declared backgrounds."""

    def check_entry(self, entry, meta):
        for name in LOCALIZED_FIELDS:
            if name in entry.data:
                yield from self._check_field(entry, name, meta)

    def _check_field(self, entry, name, meta):
        value = entry.data[name]
        if not isinstance(value, dict):
            yield from self._check_value(entry, name, value, "")
        elif not meta.has_several_backgrounds or "background" in entry.data:
            yield error(place(entry), "'%s' must be a plain value here, not an object" % name)
        else:
            if set(value) != set(meta.backgrounds):
                yield error(place(entry), "'%s' must have exactly these backgrounds: %s"
                            % (name, ", ".join(meta.backgrounds)))
            for background, part in value.items():
                yield from self._check_value(entry, name, part, " for '%s'" % background)

    @staticmethod
    def _check_value(entry, name, value, suffix):
        if name == "text":
            if not is_text(value):
                yield error(place(entry), "'text'%s must be a non-empty string" % suffix)
        elif not is_text_list(value):
            yield error(place(entry), "'%s'%s must be a non-empty list of strings" % (name, suffix))
