from typing import Optional

from ..budget.allocator import Allocator
from ..budget.estimator import HeuristicEstimator, TokenEstimator
from ..domain.dialect import Dialect
from ..domain.kinds import ORDER
from ..errors import DataError
from ..render.document import BundleDocument, DocumentInfo
from ..render.registry import create_renderer
from ..resolution.resolver import Resolver
from ..selection.factory import build_filter
from ..sources.base import DialectSource
from ..validation.runner import Validator, errors_of
from .choose import choose_background, choose_dialect_id
from .request import BuildRequest, BuildResult


class BundleBuilder:
    """Runs the pipeline: load, validate, choose, filter, resolve, trim to the budget, render."""

    def __init__(self, source: DialectSource, estimator: Optional[TokenEstimator] = None,
                 validator: Optional[Validator] = None):
        self.source = source
        self.estimator = estimator or HeuristicEstimator()
        self.validator = validator if validator is not None else Validator()

    def build(self, request: BuildRequest) -> BuildResult:
        dialect_id = choose_dialect_id(self.source, request.dialect)
        dialect = self.source.load(dialect_id)
        self._require_valid(dialect, dialect_id)
        background = choose_background(dialect.meta, request.background)

        kinds = tuple(k for k in ORDER if request.criteria.kinds is None or k in request.criteria.kinds)
        accepted = build_filter(request.criteria, background)
        resolver = Resolver(request.resolve)
        resolved = [resolver.resolve(e, background) for e in dialect.all_entries() if accepted.accepts(e)]

        renderer = create_renderer(request.format, request.pretty, request.header)
        info = DocumentInfo(dialect_id, dialect.meta.name, background)
        reserved = self.estimator.count(renderer.fixed_part(info, kinds))
        chosen = Allocator(self.estimator, renderer).allocate(resolved, kinds, request.budget, reserved)

        sections = {k: sorted((e for e in chosen if e.kind is k), key=lambda e: (-e.priority, e.id)) for k in kinds}
        text = renderer.render(BundleDocument(info, kinds, sections))
        return BuildResult(
            text=text, dialect_id=dialect_id, background=background, format=request.format,
            source=self.source.describe(), candidates=len(resolved),
            per_kind={k: len(v) for k, v in sections.items()}, tokens=self.estimator.count(text),
            unknown_tags=self._unknown_tags(dialect, request),
        )

    def _require_valid(self, dialect: Dialect, dialect_id: str) -> None:
        errors = errors_of(self.validator.validate(dialect, dialect_id))
        if errors:
            raise DataError("the data of '%s' is invalid (%d errors); run with --check for details. First %s"
                            % (dialect_id, len(errors), errors[0]))

    @staticmethod
    def _unknown_tags(dialect: Dialect, request: BuildRequest):
        present = set()
        for entry in dialect.all_entries():
            present |= entry.tags
        asked = request.criteria.include_tags | request.criteria.exclude_tags
        return sorted(t for t in asked if t not in present)
