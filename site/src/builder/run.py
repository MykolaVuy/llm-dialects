"""Runs the build tool for the page and returns the result as JSON."""
import contextlib
import io
import json
import sys

sys.path.insert(0, "/bundle/tools/src")
from app.bundling.builder import BundleBuilder
from app.cli.argv import preprocess_argv
from app.cli.options import request_from_args, source_from_args
from app.cli.parser import make_parser
from app.errors import DialectsError


def run(options):
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            args = make_parser().parse_args(preprocess_argv(["--data-dir=/bundle/dialects", *options]))
        result = BundleBuilder(source_from_args(args)).build(request_from_args(args))
    except DialectsError as e:
        return json.dumps({"error": str(e)})
    except SystemExit:
        return json.dumps({"error": err.getvalue().strip().splitlines()[-1]})
    return json.dumps({"text": result.text, "entries": result.entries, "tokens": result.tokens,
                       "unknownTags": result.unknown_tags})


run
