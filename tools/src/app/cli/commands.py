"""One class per command. Each gets its dependencies through the constructor, so they are easy to test."""
import os
import sys
from abc import ABC, abstractmethod
from pathlib import Path
from typing import TextIO

from ..bundling.builder import BundleBuilder
from ..errors import DataError, OptionError, SelectionError
from ..sources.base import DialectSource
from ..validation.runner import Validator, errors_of, warnings_of
from .options import request_from_args

OK, FAILED = 0, 1
BUNDLES_FOLDER = "bundles"


def output_path(name: str) -> Path:
    """A bare file name goes to the bundles folder. A name with a folder, even './a.txt', is used as it is."""
    return Path(name) if os.path.dirname(name) else Path(BUNDLES_FOLDER, name)


class Command(ABC):
    def __init__(self, source: DialectSource, out: TextIO = None, err: TextIO = None):
        self.source = source
        self.out = out or sys.stdout
        self.err = err or sys.stderr

    @abstractmethod
    def run(self, args) -> int:
        """Run the command and return the exit code."""


class BuildCommand(Command):
    def run(self, args) -> int:
        result = BundleBuilder(self.source).build(request_from_args(args))
        if args.output:
            self._write_file(output_path(args.output), result.text)
        else:
            self.out.write(result.text)
        if not args.quiet:
            counts = ", ".join("%s %d" % (k.value, n) for k, n in result.per_kind.items())
            self.err.write("[%s | background %s | %s] %d entries (%s), ~%d tokens; candidates %d; source %s\n" % (
                result.dialect_id, result.background or "-", result.format, result.entries, counts,
                result.tokens, result.candidates, result.source))
            if args.output:
                self.err.write("saved to %s\n" % output_path(args.output))
            if result.unknown_tags:
                self.err.write("note: tags not found in the data: %s\n" % ", ".join(result.unknown_tags))
        return OK

    @staticmethod
    def _write_file(path: Path, text: str) -> None:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
        except OSError as e:
            raise OptionError("cannot write %s: %s" % (path, e.strerror or e))


class CheckCommand(Command):
    def run(self, args) -> int:
        ids = [args.dialect] if args.dialect else self.source.list_dialects()
        if not ids:
            raise SelectionError("no dialects found in %s" % self.source.describe())
        validator, error_count, warning_count = Validator(), 0, 0
        for dialect_id in ids:
            try:
                dialect = self.source.load(dialect_id)
            except DataError as e:                   # one broken dialect must not hide the others
                self.out.write("error: %s\n" % e)
                error_count += 1
                continue
            issues = validator.validate(dialect, dialect_id)
            for issue in issues:
                self.out.write(str(issue) + "\n")
            error_count += len(errors_of(issues))
            warning_count += len(warnings_of(issues))
            counts = ", ".join("%s %d" % (k.value, len(v)) for k, v in dialect.entries.items())
            self.out.write("%s: %s\n" % (dialect_id, counts))
        self.out.write("%d error(s), %d warning(s)\n" % (error_count, warning_count))
        return FAILED if error_count or (args.strict and warning_count) else OK


class ListCommand(Command):
    def run(self, args) -> int:
        for dialect_id in self.source.list_dialects():
            meta = self.source.load(dialect_id).meta
            self.out.write("%s\tbackgrounds: %s\tstatus: %s\n" % (dialect_id, ", ".join(meta.backgrounds) or "-", meta.status))
        return OK


def command_for(args) -> type:
    if args.check:
        return CheckCommand
    if args.list_dialects:
        return ListCommand
    return BuildCommand
