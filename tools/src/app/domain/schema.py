"""The data contract described in docs/FORMAT.md. Keep the two in sync."""
import re

from .kinds import Kind

SCALE_FIELDS = ("vulgarity", "humor", "priority")
SCALE_DEFAULTS = {"vulgarity": 0, "humor": 0, "priority": 1}
SCALE_VALUES = {"vulgarity": (0, 1), "humor": (0, 1), "priority": (0, 1, 2)}

SERVICE_FIELDS = frozenset({"id", "background", "vulgarity", "humor", "priority", "tags"})
CONTENT_FIELDS = ("title", "text", "variants", "meaning", "usage", "avoid", "examples", "origin")
LOCALIZED_FIELDS = ("text", "variants", "examples")          # may depend on the background
DROPPABLE_FIELDS = frozenset({"variants", "usage", "avoid", "examples", "origin"})
OMITTED_BY_DEFAULT = frozenset({"origin"})                   # in a bundle only on request

_LEXICAL_FIELDS = frozenset({"id", "text", "variants", "meaning", "usage", "avoid", "examples", "origin",
                             "vulgarity", "humor", "priority", "tags"})
_LEXICAL_REQUIRED = frozenset({"id", "text", "meaning"})
_SERVICE_EXPLICIT = frozenset({"humor", "priority", "tags"})
_LEXICAL_EXPLICIT = frozenset({"examples", "origin", "vulgarity", "humor", "priority", "tags"})

ALLOWED_FIELDS = {
    Kind.RULES: frozenset({"id", "title", "meaning", "usage", "avoid", "examples", "background", "humor", "priority", "tags"}),
    Kind.CONCEPTS: frozenset({"id", "title", "meaning", "usage", "avoid", "humor", "priority", "tags"}),
    Kind.PHRASES: _LEXICAL_FIELDS,
    Kind.WORDS: _LEXICAL_FIELDS,
}
REQUIRED_FIELDS = {
    Kind.RULES: frozenset({"id", "title", "meaning"}),
    Kind.CONCEPTS: frozenset({"id", "title", "meaning"}),
    Kind.PHRASES: _LEXICAL_REQUIRED,
    Kind.WORDS: _LEXICAL_REQUIRED,
}
# Expected in every record, but a bundle can be built without them.
EXPLICIT_FIELDS = {
    Kind.RULES: _SERVICE_EXPLICIT,
    Kind.CONCEPTS: _SERVICE_EXPLICIT,
    Kind.PHRASES: _LEXICAL_EXPLICIT,
    Kind.WORDS: _LEXICAL_EXPLICIT,
}

REQUIRED_META_FIELDS = ("id", "name", "description", "backgrounds", "status")
DIALECT_STATUSES = frozenset({"draft", "reviewed", "stable"})

CORE_TAG = "core"                                            # goes first among entries of equal priority
KNOWN_TAGS = frozenset({
    CORE_TAG, "grammar", "particle", "reaction", "address", "greeting", "culture",
    "irony", "exaggeration", "curse", "euphemism", "insult",
    "money", "food", "family", "health", "clothes", "city", "emotion", "time", "trade",
    "ethnic", "death", "religion",
})

ID_PATTERN = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
BACKGROUND_PATTERN = re.compile(r"[a-z]+(-[a-z0-9]+)*")
ORIGIN_PATTERN = re.compile(r"[a-z]+")
DIALECT_ID_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
