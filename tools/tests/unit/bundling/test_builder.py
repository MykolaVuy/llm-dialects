import json
import unittest

from app.budget.limits import Budget
from app.bundling.builder import BundleBuilder
from app.bundling.request import BuildRequest
from app.domain.kinds import Kind
from app.errors import DataError
from app.selection.criteria import Criteria
from tests.support import factory
from tests.support.fakes import LengthEstimator, MemorySource


def build(request, estimator=None, **parts):
    return BundleBuilder(MemorySource({"dialect-one": factory.documents(**parts)}), estimator).build(request)


class BuilderTest(unittest.TestCase):
    def test_everything_by_default(self):
        words = [factory.word("a", vulgarity=2), factory.word("b", priority=0), factory.word("c", humor=2)]
        result = build(BuildRequest(background="xx"), words=words)
        self.assertEqual((result.entries, result.candidates), (6, 6))

    def test_only_the_chosen_background(self):
        rules = [factory.rule("x", background="xx", meaning="For xx."), factory.rule("y", background="yy")]
        result = build(BuildRequest(background="xx"), rules=rules)
        self.assertEqual([r["meaning"] for r in json.loads(result.text)["rules"]], ["For xx."])
        self.assertNotIn("snik", result.text.lower())

    def test_kinds_and_unknown_tags(self):
        criteria = Criteria(kinds=(Kind.WORDS,), exclude_tags=frozenset({"food"}))
        result = build(BuildRequest(background="xx", criteria=criteria))
        self.assertEqual(set(json.loads(result.text)), {"dialect", "background", "words"})
        self.assertEqual(result.unknown_tags, ["food"])

    def test_token_limit_is_kept_in_every_format(self):
        words = [factory.word("w%03d" % i, priority=i % 3) for i in range(60)]
        for name, pretty in (("json", False), ("json", True), ("text", False)):
            for limit in range(400, 6000, 370):
                request = BuildRequest(background="xx", format=name, pretty=pretty, budget=Budget(max_tokens=limit))
                with self.subTest(name=name, pretty=pretty, limit=limit):
                    self.assertLessEqual(build(request, LengthEstimator(), words=words).tokens, limit)

    def test_invalid_data_is_refused(self):
        with self.assertRaisesRegex(DataError, "--check"):
            build(BuildRequest(background="xx"), words=[factory.word(vulgarity=7)])
