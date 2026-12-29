import unittest

from app.bundling.choose import choose_background, choose_dialect_id
from app.domain.dialect import Meta
from app.errors import SelectionError
from tests.support import factory
from tests.support.fakes import MemorySource


class ChooseTest(unittest.TestCase):
    def test_dialect(self):
        self.assertEqual(choose_dialect_id(MemorySource({"a": {}}), None), "a")
        self.assertEqual(choose_dialect_id(MemorySource({"a": {}, "b": {}}), "b"), "b")
        for dialects in ({}, {"a": {}, "b": {}}):
            with self.assertRaises(SelectionError):
                choose_dialect_id(MemorySource(dialects), None)

    def test_background(self):
        cases = [([], None, None), (["xx"], None, "xx"), (["xx", "yy"], "yy", "yy")]
        for declared, requested, expected in cases:
            meta = Meta.from_dict(factory.meta(backgrounds=declared))
            self.assertEqual(choose_background(meta, requested), expected)

    def test_background_errors(self):
        for declared, requested in ((["xx", "yy"], None), (["xx"], "zz"), ([], "xx")):
            meta = Meta.from_dict(factory.meta(backgrounds=declared))
            with self.subTest(declared), self.assertRaises(SelectionError):
                choose_background(meta, requested)
