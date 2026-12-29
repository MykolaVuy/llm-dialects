from ...domain.schema import BACKGROUND_PATTERN, DIALECT_STATUSES, REQUIRED_META_FIELDS
from ..issue import error
from .base import Rule, is_text


class MetaRule(Rule):
    def check(self, dialect, dialect_id):
        raw, where = dialect.meta.raw, "meta.json"
        for name in REQUIRED_META_FIELDS:
            if name not in raw:
                yield error(where, "'%s' is missing" % name)
            elif name != "backgrounds" and not is_text(raw[name]):
                yield error(where, "'%s' must be a non-empty string" % name)
        for name in sorted(set(raw) - set(REQUIRED_META_FIELDS)):
            yield error(where, "unknown field '%s'" % name)
        if is_text(raw.get("id")) and raw["id"] != dialect_id:
            yield error(where, "id '%s' differs from the folder name '%s'" % (raw["id"], dialect_id))
        if is_text(raw.get("status")) and raw["status"] not in DIALECT_STATUSES:
            yield error(where, "unknown status '%s'" % raw["status"])
        if "backgrounds" in raw:
            yield from self._check_backgrounds(raw["backgrounds"], where)

    @staticmethod
    def _check_backgrounds(backgrounds, where):
        if not isinstance(backgrounds, list) or not all(
                isinstance(b, str) and BACKGROUND_PATTERN.fullmatch(b) for b in backgrounds):
            yield error(where, "'backgrounds' must be a list of lowercase language codes")
        elif len(set(backgrounds)) != len(backgrounds):
            yield error(where, "'backgrounds' has duplicates")
