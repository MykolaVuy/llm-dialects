import unittest

from app.errors import OptionError
from app.selection.tags import parse_tag_expression


class TagExpressionTest(unittest.TestCase):
    def test_signs_and_separators(self):
        for text in ("trade -insult", "trade,-insult", " trade ,  -insult "):
            self.assertEqual(parse_tag_expression(text), ({"trade"}, {"insult"}))
        self.assertEqual(parse_tag_expression(""), (set(), set()))

    def test_mistakes(self):
        for text in ("-", "--trade", "+trade", "trade -trade"):
            with self.subTest(text), self.assertRaises(OptionError):
                parse_tag_expression(text)
