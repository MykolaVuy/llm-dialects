import unittest

from app.budget.limits import DEFAULT_SHARES, Budget, parse_shares
from app.domain.kinds import Kind
from app.errors import OptionError


class LimitsTest(unittest.TestCase):
    def test_fractions_add_up_for_any_kinds(self):
        for kinds in (tuple(Kind), (Kind.WORDS,), (Kind.RULES, Kind.WORDS)):
            self.assertAlmostEqual(sum(Budget().fractions(kinds).values()), 1)
        self.assertEqual(Budget(shares={}).fractions([Kind.RULES, Kind.WORDS]), {Kind.RULES: .5, Kind.WORDS: .5})

    def test_shares(self):
        self.assertEqual(parse_shares("rules=40, words=30"), {**DEFAULT_SHARES, Kind.RULES: 40, Kind.WORDS: 30})
        for text in ("rules", "rules=-1", "rules=x", "verbs=1"):
            with self.subTest(text), self.assertRaises(OptionError):
                parse_shares(text)

    def test_limits_must_be_positive(self):
        for limits in ({"max_tokens": 0}, {"max_entities": -1}):
            with self.subTest(limits), self.assertRaises(OptionError):
                Budget(**limits)
