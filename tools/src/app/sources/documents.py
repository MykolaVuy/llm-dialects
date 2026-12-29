"""Turns the bytes of a data file into JSON, with errors that name the file and the place."""
import json
from typing import Any

from ..errors import DataError


def parse_document(content: bytes, name: str) -> Any:
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError as e:
        raise DataError("%s is not valid UTF-8: %s" % (name, e))
    if not text.strip():
        raise DataError("%s is empty" % name)
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise DataError("%s is not valid JSON: line %d, column %d: %s" % (name, e.lineno, e.colno, e.msg))
