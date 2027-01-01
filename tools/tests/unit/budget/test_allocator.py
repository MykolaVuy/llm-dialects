import unittest

from app.budget.allocator import Allocator
from app.budget.limits import Budget
from app.domain.kinds import Kind
from app.errors import OptionError
from app.render.text_renderer import TextRenderer
from tests.support.factory import resolved
from tests.support.fakes import LengthEstimator

KINDS = tuple(Kind)


class AllocatorTest(unittest.TestCase):
    def allocate(self, entries, kinds=KINDS, reserved=0, **limits):
        return Allocator(LengthEstimator(), TextRenderer()).allocate(entries, kinds, Budget(**limits), reserved)

    def test_no_limit_keeps_everything(self):
        entries = [resolved("a"), resolved("b")]
        self.assertEqual(self.allocate(entries), entries)

    def test_priority_wins(self):
        entries = [resolved("a", priority=0), resolved("b", priority=2), resolved("c")]
        self.assertEqual([e.id for e in self.allocate(entries, max_entities=2)], ["b", "c"])

    def test_core_goes_first_within_a_priority(self):
        entries = [resolved("a", priority=2), resolved("b", priority=2, core=True), resolved("c", core=True)]
        self.assertEqual([e.id for e in self.allocate(entries, max_entities=2)], ["b", "a"])

    def test_every_kind_gets_its_share(self):
        entries = [resolved("%s-%02d" % (k.value, i), k) for k in KINDS for i in range(30)]
        chosen = self.allocate(entries, max_entities=20)
        self.assertEqual([sum(e.kind is k for e in chosen) for k in KINDS], [9, 2, 4, 5])

    def test_unused_share_goes_to_other_kinds(self):
        self.assertEqual(len(self.allocate([resolved(str(i)) for i in range(9)], max_entities=8)), 8)

    def test_zero_share_excludes_the_kind(self):
        entries = [resolved("a", Kind.RULES), resolved("b")]
        chosen = self.allocate(entries, max_entities=5, shares={Kind.WORDS: 1})
        self.assertEqual([e.id for e in chosen], ["b"])

    def test_token_limit_includes_the_reserved_part(self):
        cost = len(TextRenderer().entry_text(resolved("a")))
        entries = [resolved(i) for i in "abc"]
        self.assertEqual(len(self.allocate(entries, reserved=10, max_tokens=2 * cost + 10)), 2)
        self.assertEqual(len(self.allocate(entries, reserved=10, max_tokens=2 * cost + 9)), 1)

    def test_impossible_limit(self):
        with self.assertRaises(OptionError):
            self.allocate([], reserved=10, max_tokens=9)
