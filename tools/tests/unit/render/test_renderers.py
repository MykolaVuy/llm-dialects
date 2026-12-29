import json
import unittest

from app.domain.kinds import Kind
from app.errors import OptionError
from app.render.document import BundleDocument, DocumentInfo
from app.render.registry import create_renderer, format_for_path
from tests.support.factory import resolved

INFO = DocumentInfo("dialect-one", "Example dialect", "yy")
WORD = resolved("a", text="шо", variants=["a", "b"], meaning="What.", usage=["One.", "Two."],
                avoid="Never.", examples=["Шо?", "Шо!"], origin="slang")
DOCUMENT = BundleDocument(INFO, (Kind.RULES, Kind.WORDS), {Kind.WORDS: [WORD, resolved("b")]})


class RendererTest(unittest.TestCase):
    def test_json(self):
        text = create_renderer("json").render(DOCUMENT)
        bundle = json.loads(text)
        self.assertEqual((bundle["dialect"], bundle["background"], bundle["rules"]), ("dialect-one", "yy", []))
        self.assertEqual(bundle["words"][0], dict(WORD.data))
        self.assertIn("шо", text)
        self.assertEqual(json.loads(create_renderer("json", pretty=True).render(DOCUMENT)), bundle)

    def test_background_is_left_out_when_there_is_none(self):
        info = DocumentInfo("d", "D", None)
        for name in ("json", "text"):
            self.assertNotIn("ackground", create_renderer(name).render(BundleDocument(info, (), {})))

    def test_text(self):
        self.assertEqual(create_renderer("text").render(DOCUMENT), (
            "Dialect: dialect-one (Example dialect)\nBackground: yy\n\n## Words\n"
            "- шо (also: a, b): What.\n  Usage: One. Two.\n  Avoid: Never.\n  Examples: Шо? | Шо!\n  Origin: slang\n"
            "- b: Meaning.\n"))
        self.assertTrue(create_renderer("text", header=False).render(DOCUMENT).startswith("## Words"))

    def test_parts_are_never_shorter_than_the_bundle(self):
        entries = DOCUMENT.sections[Kind.WORDS]
        for name, pretty in (("json", False), ("json", True), ("text", False)):
            renderer = create_renderer(name, pretty)
            parts = renderer.fixed_part(INFO, DOCUMENT.kinds) + "".join(map(renderer.entry_text, entries))
            with self.subTest(name=name, pretty=pretty):
                self.assertGreaterEqual(len(parts), len(renderer.render(DOCUMENT)))

    def test_registry(self):
        self.assertEqual([format_for_path(p) for p in ("a.JSON", "a.txt", "a.md", "a", None)],
                         ["json", "text", "text", None, None])
        with self.assertRaises(OptionError):
            create_renderer("xml")
