import unittest

from app.cli.argv import preprocess_argv


class ArgvTest(unittest.TestCase):
    def test_tags_collect_their_tokens(self):
        cases = [
            (["--tags", "trade", "-insult", "-o", "x.json"], ["-o", "x.json", "--tags=trade -insult"]),
            (["--tags=trade", "-insult", "--pretty"], ["--pretty", "--tags=trade -insult"]),
            (["--tags", "trade -insult"], ["--tags=trade -insult"]),
            (["--tags", "a", "--check", "--tags", "-b"], ["--check", "--tags=a -b"]),
            (["--ref=v1", "-o", "x"], ["--ref=v1", "-o", "x"]),
        ]
        for argv, expected in cases:
            with self.subTest(argv):
                self.assertEqual(preprocess_argv(argv), expected)
