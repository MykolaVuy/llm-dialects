import argparse

from ..domain.schema import SCALE_VALUES
from ..render.registry import FORMAT_NAMES

DESCRIPTION = """Build a compact dialect bundle (JSON or text) for LLM prompts.
Every option is optional. An option that is not given restricts nothing.
The field origin is left out unless you ask for it with --keep origin."""

EXAMPLES = """examples:
  python3 tools/build.py --background uk --max-vulgarity 0 -o od-UA.json
  python3 tools/build.py --background ru --tags trade -insult --max-tokens 3000 --format text
  python3 tools/build.py --dialect od-UA --background uk --min-priority 2 --max-examples 1
  python3 tools/build.py --check
  python3 tools/build.py --list-dialects
"""


def make_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="build.py", allow_abbrev=False, description=DESCRIPTION, epilog=EXAMPLES,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    what = p.add_argument_group("what to build")
    what.add_argument("--dialect", help="dialect id (needed only when there are several dialects)")
    what.add_argument("--background", help="background language (needed when the dialect has several)")
    what.add_argument("--kinds", help="comma-separated: rules,concepts,phrases,words")

    flt = p.add_argument_group("filters")
    flt.add_argument("--tags", help='"trade" includes, "-insult" excludes; e.g. --tags trade -insult')
    flt.add_argument("--match", choices=("any", "all"), default="any", help="include tags: any of them (default) or all")
    flt.add_argument("--max-vulgarity", dest="max_vulgarity", type=int, choices=SCALE_VALUES["vulgarity"])
    flt.add_argument("--max-humor", dest="max_humor", type=int, choices=SCALE_VALUES["humor"])
    flt.add_argument("--min-priority", dest="min_priority", type=int, choices=SCALE_VALUES["priority"],
                     help="this priority and higher: 2 is the core, 1 adds the normal entries, 0 is everything")
    flt.add_argument("--max-priority", dest="max_priority", type=int, choices=SCALE_VALUES["priority"],
                     help="this priority and lower; below 2 the core entries are left out")

    shape = p.add_argument_group("shape and size")
    shape.add_argument("--max-examples", dest="max_examples", type=int, help="examples per entry")
    shape.add_argument("--drop", help="comma-separated fields to remove, e.g. examples,avoid")
    shape.add_argument("--keep", help="fields to include that are left out by default: origin")
    shape.add_argument("--max-entities", dest="max_entities", type=int, help="limit on the number of entries")
    shape.add_argument("--max-tokens", dest="max_tokens", type=int, help="limit on the estimated size in tokens")
    shape.add_argument("--share", help="split of the limit between kinds, e.g. rules=40,words=30")

    out = p.add_argument_group("output")
    out.add_argument("--format", choices=FORMAT_NAMES, help="json (default) or text; taken from the -o extension if absent")
    out.add_argument("--pretty", action="store_true", help="indent the JSON")
    out.add_argument("--no-header", action="store_true", help="no header line in the text format")
    out.add_argument("-o", "--output", help="output file (default: standard output); a name without a folder goes to bundles/")
    out.add_argument("--quiet", action="store_true", help="no summary on standard error")

    src = p.add_argument_group("data source")
    src.add_argument("--data-dir", help="folder that contains the dialects")
    src.add_argument("--ref", help="git tag or branch to download from GitHub")
    src.add_argument("--repo", help="GitHub repository owner/name")
    src.add_argument("--remote", action="store_true", help="download from GitHub even if a local folder exists")

    cmd = p.add_argument_group("other commands")
    cmd.add_argument("--check", action="store_true", help="validate the data and exit")
    cmd.add_argument("--strict", action="store_true", help="with --check: warnings fail too")
    cmd.add_argument("--list-dialects", dest="list_dialects", action="store_true", help="list the dialects and exit")
    return p
