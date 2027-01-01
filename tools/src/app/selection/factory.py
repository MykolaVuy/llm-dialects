from typing import List, Optional

from .criteria import Criteria
from .filters import (AllOf, BackgroundFilter, ExcludeTagsFilter, Filter, IncludeTagsFilter, KindFilter,
                      MaxScaleFilter, MinScaleFilter)


def build_filter(criteria: Criteria, background: Optional[str]) -> Filter:
    """Only what was asked for becomes a filter."""
    filters: List[Filter] = [BackgroundFilter(background)]
    if criteria.kinds is not None:
        filters.append(KindFilter(criteria.kinds))
    if criteria.max_vulgarity is not None:
        filters.append(MaxScaleFilter("vulgarity", criteria.max_vulgarity))
    if criteria.max_humor is not None:
        filters.append(MaxScaleFilter("humor", criteria.max_humor))
    if criteria.min_priority is not None:
        filters.append(MinScaleFilter("priority", criteria.min_priority))
    if criteria.max_priority is not None:
        filters.append(MaxScaleFilter("priority", criteria.max_priority))
    if criteria.include_tags:
        filters.append(IncludeTagsFilter(criteria.include_tags, criteria.match_all_tags))
    if criteria.exclude_tags:
        filters.append(ExcludeTagsFilter(criteria.exclude_tags))
    return AllOf(filters)
