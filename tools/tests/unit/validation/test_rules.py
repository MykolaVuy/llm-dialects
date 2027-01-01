import unittest

from app.validation.runner import Validator, errors_of, warnings_of
from tests.support import factory


def without(record, *names):
    return {k: v for k, v in record.items() if k not in names}


class ValidationTest(unittest.TestCase):
    def issues(self, dialect_id="dialect-one", **parts):
        return Validator().validate(factory.dialect(**parts), dialect_id)

    def assert_error(self, message, **parts):
        errors = errors_of(self.issues(**parts))
        self.assertTrue(any(message in str(e) for e in errors), errors)

    def test_valid_data(self):
        self.assertEqual(self.issues(), [])
        self.assertEqual(self.issues(words=[], phrases=[], rules=[], concepts=[]), [])

    def test_meta(self):
        self.assert_error("folder name", dialect_id="other")
        self.assert_error("'name' is missing", meta_document=without(factory.meta(), "name"))
        for changes, message in (({"status": "done"}, "unknown status"), ({"extra": 1}, "unknown field"),
                                 ({"backgrounds": "xx"}, "'backgrounds' must"),
                                 ({"backgrounds": ["xx", "xx"]}, "duplicates")):
            with self.subTest(changes):
                self.assert_error(message, meta_document=factory.meta(**changes))

    def test_words(self):
        cases = [
            ({"id": "Snek"}, "lowercase"), ({"meaning": " "}, "non-empty"), ({"usage": []}, "'usage' must"),
            ({"vulgarity": 2}, "one of: 0, 1"), ({"humor": 2}, "one of: 0, 1"), ({"humor": True}, "one of: 0, 1"),
            ({"priority": 3}, "one of: 0, 1, 2"), ({"priority": "1"}, "one of: 0, 1, 2"),
            ({"tags": ["nonsense"]}, "unknown tag"), ({"tags": "money"}, "list of strings"),
            ({"origin": "Old slang"}, "'origin' must"), ({"extra": 1}, "not allowed"),
            ({"background": "xx"}, "not allowed"),
            ({"text": {"xx": "snek"}}, "exactly these backgrounds"),
            ({"text": ["snek"]}, "'text' must"), ({"examples": {"xx": ["A"], "yy": []}}, "for 'yy'"),
            ({"variants": {"xx": ["a"], "yy": ["b"], "zz": ["c"]}}, "exactly these backgrounds"),
        ]
        for changes, message in cases:
            with self.subTest(changes):
                self.assert_error(message, words=[factory.word(**changes)])

    def test_missing_id_is_located(self):
        self.assert_error('starts with {"text"', words=[without(factory.word(), "id")])

    def test_duplicate_ids(self):
        self.assert_error("more than once", words=[factory.word(), factory.word()])

    def test_fields_with_defaults_and_order_are_warnings(self):
        for words in ([without(factory.word(), "humor")], [factory.word("b"), factory.word("a")]):
            issues = self.issues(words=words)
            self.assertEqual((len(errors_of(issues)), len(warnings_of(issues))), (0, 1))

    def test_rule_with_background(self):
        good = factory.rule(background="xx", examples=["Snek!"])
        self.assertEqual(self.issues(rules=[good]), [])
        self.assert_error("not declared", rules=[factory.rule(background="zz")])
        self.assert_error("plain value", rules=[factory.rule(background="xx", examples={"xx": ["A"], "yy": ["B"]})])

    def test_dialect_without_choice_of_background(self):
        for backgrounds in ([], ["xx"]):
            parts = {"meta_document": factory.meta(backgrounds=backgrounds), "phrases": []}
            plain = factory.word(text="snek", examples=["Snek!"])
            with self.subTest(backgrounds):
                self.assertEqual(self.issues(words=[plain], **parts), [])
                self.assert_error("plain value", words=[factory.word()], **parts)
                self.assert_error("several backgrounds", words=[], rules=[factory.rule(background="xx")], **parts)
