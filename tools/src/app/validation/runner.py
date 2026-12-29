from typing import Iterable, List, Optional

from ..domain.dialect import Dialect
from .issue import Issue, Severity
from .rules import default_rules
from .rules.base import Rule


class Validator:
    def __init__(self, rules: Optional[Iterable[Rule]] = None):
        self.rules = tuple(default_rules() if rules is None else rules)

    def validate(self, dialect: Dialect, dialect_id: str) -> List[Issue]:
        return [issue for rule in self.rules for issue in rule.check(dialect, dialect_id)]


def errors_of(issues: Iterable[Issue]) -> List[Issue]:
    return [i for i in issues if i.severity is Severity.ERROR]


def warnings_of(issues: Iterable[Issue]) -> List[Issue]:
    return [i for i in issues if i.severity is Severity.WARNING]
