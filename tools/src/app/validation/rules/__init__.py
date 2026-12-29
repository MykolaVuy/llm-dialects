"""The rules. A new one needs a class and a line in default_rules()."""
from typing import List

from .backgrounds import BackgroundFieldRule, LocalizedFieldsRule
from .base import Rule
from .fields import AllowedFieldsRule, ExplicitFieldsRule, RequiredFieldsRule
from .ids import IdFormatRule, SortedRule, UniqueIdRule
from .labels import OriginRule, ScalesRule, TagsRule
from .meta import MetaRule
from .texts import ExplanationsRule


def default_rules() -> List[Rule]:
    return [
        MetaRule(),
        AllowedFieldsRule(), RequiredFieldsRule(), ExplicitFieldsRule(),
        IdFormatRule(), UniqueIdRule(), SortedRule(),
        ExplanationsRule(),
        ScalesRule(), TagsRule(), OriginRule(),
        BackgroundFieldRule(), LocalizedFieldsRule(),
    ]
