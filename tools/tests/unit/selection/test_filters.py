import unittest

from app.domain.kinds import Kind
from app.selection.criteria import Criteria
from app.selection.factory import build_filter
from tests.support.factory import entry


class FilterTest(unittest.TestCase):
    def assert_filter(self, criteria, accepted, rejected):
        chosen = build_filter(Criteria(**criteria), "xx")
        self.assertTrue(chosen.accepts(accepted))
        self.assertFalse(chosen.accepts(rejected))

    def test_no_criteria_restrict_nothing(self):
        self.assertTrue(build_filter(Criteria(), None).accepts(entry(vulgarity=1, humor=1, priority=0)))

    def test_background(self):
        self.assert_filter({}, entry(Kind.RULES, background="xx"), entry(Kind.RULES, background="yy"))

    def test_scales(self):
        self.assert_filter({"max_vulgarity": 0}, entry(), entry(vulgarity=1))
        self.assert_filter({"max_humor": 0}, entry(), entry(humor=1))
        self.assert_filter({"min_priority": 2}, entry(priority=2), entry())
        self.assert_filter({"max_priority": 1}, entry(), entry(priority=2))
        self.assert_filter({"min_priority": 1, "max_priority": 1}, entry(), entry(priority=0))

    def test_kinds(self):
        self.assert_filter({"kinds": (Kind.WORDS,)}, entry(), entry(Kind.RULES))

    def test_include_tags(self):
        tags = frozenset({"trade", "irony"})
        self.assert_filter({"include_tags": tags}, entry(tags=["trade"]), entry(tags=["food"]))
        self.assert_filter({"include_tags": tags, "match_all_tags": True},
                           entry(tags=["trade", "irony"]), entry(tags=["trade"]))

    def test_include_tags_leave_rules_and_concepts(self):
        chosen = build_filter(Criteria(include_tags=frozenset({"trade"})), None)
        self.assertTrue(chosen.accepts(entry(Kind.RULES)) and chosen.accepts(entry(Kind.CONCEPTS)))

    def test_exclude_tags_apply_to_every_kind(self):
        for kind in Kind:
            self.assert_filter({"exclude_tags": frozenset({"ethnic"})}, entry(kind), entry(kind, tags=["ethnic"]))
