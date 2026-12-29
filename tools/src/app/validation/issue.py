from dataclasses import dataclass
from enum import Enum


class Severity(str, Enum):
    ERROR = "error"
    WARNING = "warning"


@dataclass(frozen=True)
class Issue:
    severity: Severity
    where: str
    message: str

    def __str__(self) -> str:
        return "%s: %s: %s" % (self.severity.value, self.where, self.message)


def error(where: str, message: str) -> Issue:
    return Issue(Severity.ERROR, where, message)


def warning(where: str, message: str) -> Issue:
    return Issue(Severity.WARNING, where, message)
