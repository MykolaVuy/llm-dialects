"""Lets '--tags trade -insult' work without quotes: the tokens after --tags belong to it.
A repeated --tags adds to the previous one."""
from typing import List

_OTHER_SHORT_OPTIONS = {"-o", "-h"}


def preprocess_argv(argv: List[str]) -> List[str]:
    result, collected, given, i = [], [], False, 0
    while i < len(argv):
        name, _, value = argv[i].partition("=")
        i += 1
        if name != "--tags":
            result.append(argv[i - 1])
            continue
        given = True
        collected.append(value)
        while i < len(argv) and not argv[i].startswith("--") and argv[i] not in _OTHER_SHORT_OPTIONS:
            collected.append(argv[i])
            i += 1
    if given:
        result.append("--tags=" + " ".join(filter(None, collected)))
    return result
