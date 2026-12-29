import unittest

from app.domain.kinds import Kind
from app.errors import DataError, OptionError
from tests.support import factory


class DialectTest(unittest.TestCase):
    def test_entries_follow_the_order_of_kinds(self):
        kinds = [e.kind for e in factory.dialect().all_entries()]
        self.assertEqual(kinds, [Kind.RULES, Kind.CONCEPTS, Kind.PHRASES, Kind.WORDS])

    def test_scales_have_defaults(self):
        entry = factory.entry(id="a")
        self.assertEqual((entry.vulgarity, entry.humor, entry.priority), (0, 0, 1))

    def test_wrong_shapes_are_data_errors(self):
        for parts in ({"words": {"id": "a"}}, {"words": ["a"]}, {"meta_document": ["a"]}):
            with self.subTest(parts), self.assertRaises(DataError):
                factory.dialect(**parts)

    def test_unknown_kind(self):
        self.assertIs(Kind.parse(" Words "), Kind.WORDS)
        with self.assertRaises(OptionError):
            Kind.parse("verbs")
