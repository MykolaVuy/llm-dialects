"""Turns parsed arguments into library objects. No other logic lives here."""
import re

from ..budget.limits import Budget, DEFAULT_SHARES, parse_shares
from ..bundling.request import BuildRequest
from ..domain.kinds import Kind
from ..render.registry import format_for_path
from ..resolution.resolver import ResolveOptions
from ..selection.criteria import Criteria
from ..selection.tags import parse_tag_expression
from ..sources.base import DialectSource
from ..sources.select import choose_source


def _words(text):
    return [w for w in re.split(r"[\s,]+", text or "") if w]


def source_from_args(args) -> DialectSource:
    return choose_source(data_dir=args.data_dir, repo=args.repo, ref=args.ref, remote=args.remote)


def request_from_args(args) -> BuildRequest:
    include, exclude = parse_tag_expression(args.tags) if args.tags is not None else (frozenset(), frozenset())
    kinds = tuple(Kind.parse(k) for k in _words(args.kinds)) or None
    criteria = Criteria(
        max_vulgarity=args.max_vulgarity, max_humor=args.max_humor, min_priority=args.min_priority,
        max_priority=args.max_priority,
        include_tags=include, exclude_tags=exclude, match_all_tags=(args.match == "all"), kinds=kinds)
    resolve = ResolveOptions(drop=frozenset(_words(args.drop)), keep=frozenset(_words(args.keep)),
                             max_examples=args.max_examples)
    shares = parse_shares(args.share) if args.share else dict(DEFAULT_SHARES)
    budget = Budget(max_tokens=args.max_tokens, max_entities=args.max_entities, shares=shares)
    return BuildRequest(
        dialect=args.dialect, background=args.background, criteria=criteria, resolve=resolve, budget=budget,
        format=args.format or format_for_path(args.output) or "json",
        pretty=args.pretty, header=not args.no_header)
