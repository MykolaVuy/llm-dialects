"""Picks the dialect and the background. Nothing is assumed: when the choice is ambiguous, it is an error."""
from typing import Optional

from ..domain.dialect import Meta
from ..errors import SelectionError
from ..sources.base import DialectSource, check_dialect_id


def choose_dialect_id(source: DialectSource, requested: Optional[str]) -> str:
    if requested:
        return check_dialect_id(requested)
    available = source.list_dialects()
    if not available:
        raise SelectionError("no dialects found in %s" % source.describe())
    if len(available) > 1:
        raise SelectionError("there are several dialects (%s): choose one with --dialect" % ", ".join(available))
    return available[0]


def choose_background(meta: Meta, requested: Optional[str]) -> Optional[str]:
    declared = meta.backgrounds
    if requested:
        if not declared:
            raise SelectionError("dialect '%s' has no backgrounds, but '%s' was requested" % (meta.id, requested))
        if requested not in declared:
            raise SelectionError("dialect '%s' has no background '%s'; choose one of: %s"
                                 % (meta.id, requested, ", ".join(declared)))
        return requested
    if not declared:
        return None
    if len(declared) == 1:
        return declared[0]
    raise SelectionError("dialect '%s' has several backgrounds (%s): choose one with --background. "
                         "A bundle cannot hold two of them at once." % (meta.id, ", ".join(declared)))
