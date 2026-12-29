"""Errors that are reported to the user. Everything else is a bug."""


class DialectsError(Exception):
    """Base class of all expected errors."""


class DataError(DialectsError):
    """The dialect data is malformed."""


class SourceError(DialectsError):
    """The data could not be read or downloaded."""


class SelectionError(DialectsError):
    """The request is ambiguous or points to something that does not exist."""


class OptionError(DialectsError):
    """An option has a bad value."""
