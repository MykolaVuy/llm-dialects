import unittest

from app.domain.entry import Entry
from app.domain.kinds import Kind
from app.errors import OptionError
from app.resolution.resolver import ResolveOptions, Resolver
from tests.support import factory


class ResolverTest(unittest.TestCase):
    def resolve(self, background="yy", options=ResolveOptions(), **changes):
        return Resolver(options).resolve(Entry(Kind.WORDS, factory.word(**changes)), background).data

    def test_example_from_the_format_document(self):
        self.assertEqual(self.resolve(), {"text": "snik", "meaning": "Intensifier.",
                                          "examples": ["Snik yes!"]})

    def test_origin_only_on_request(self):
        self.assertNotIn("origin", self.resolve())
        self.assertEqual(self.resolve(options=ResolveOptions(keep=frozenset({"origin"})))["origin"], "slang")

    def test_plain_values_and_no_background(self):
        data = self.resolve(None, text="blorf", examples=["Blorf!"])
        self.assertEqual((data["text"], data["examples"]), ("blorf", ["Blorf!"]))

    def test_drop_and_max_examples(self):
        self.assertNotIn("examples", self.resolve(options=ResolveOptions(drop=frozenset({"examples"}))))
        self.assertEqual(self.resolve("xx", ResolveOptions(max_examples=1))["examples"], ["Snek yes!"])
        self.assertNotIn("examples", self.resolve(options=ResolveOptions(max_examples=0)))

    def test_bad_options(self):
        with self.assertRaises(OptionError):
            ResolveOptions(drop=frozenset({"meaning"}))
        with self.assertRaises(OptionError):
            ResolveOptions(keep=frozenset({"id"}))
        with self.assertRaises(OptionError):
            ResolveOptions(drop=frozenset({"origin"}), keep=frozenset({"origin"}))
        with self.assertRaises(OptionError):
            ResolveOptions(max_examples=-1)
