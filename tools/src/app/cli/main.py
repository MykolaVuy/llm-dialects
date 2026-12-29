"""Runs the command line and turns expected errors into messages."""
import sys
from typing import List, Optional, TextIO

from ..errors import DialectsError
from .argv import preprocess_argv
from .commands import command_for
from .options import source_from_args
from .parser import make_parser

USAGE_ERROR = 2


def main(argv: Optional[List[str]] = None, out: Optional[TextIO] = None, err: Optional[TextIO] = None,
         source=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")     # not the default on Windows
    err = err or sys.stderr
    args = make_parser().parse_args(preprocess_argv(list(sys.argv[1:] if argv is None else argv)))
    try:
        command = command_for(args)(source if source is not None else source_from_args(args), out, err)
        return command.run(args)
    except DialectsError as e:
        err.write("error: %s\n" % e)
        return USAGE_ERROR
