import unittest

from app.budget.estimator import HeuristicEstimator


class EstimatorTest(unittest.TestCase):
    def test_parts_never_cost_less_than_the_whole(self):
        count = HeuristicEstimator().count
        parts = ["Plain words", '{"text":"', "шо такое", "?"]
        self.assertEqual(count(""), 0)
        self.assertGreaterEqual(sum(map(count, parts)), count("".join(parts)))

    def test_cyrillic_costs_more(self):
        count = HeuristicEstimator().count
        self.assertGreater(count("слово"), count("words"))
