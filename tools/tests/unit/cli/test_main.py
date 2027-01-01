import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from app.cli.commands import output_path
from app.cli.main import main
from app.errors import DataError
from tests.support import factory
from tests.support.fakes import MemorySource


class MainTest(unittest.TestCase):
    def setUp(self):
        self.source = MemorySource({"dialect-one": factory.documents()})

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        return main(list(argv), out, err, self.source), out.getvalue(), err.getvalue()

    def test_build(self):
        code, out, err = self.run_main("--background", "xx", "--tags", "particle", "-insult")
        self.assertEqual((code, len(json.loads(out)["words"])), (0, 1))
        self.assertIn("4 entries", err)

    def test_keep_origin(self):
        self.assertNotIn("origin", json.loads(self.run_main("--background", "xx")[1])["words"][0])
        self.assertIn("origin", json.loads(self.run_main("--background", "xx", "--keep", "origin")[1])["words"][0])

    def test_missing_background_is_an_error(self):
        code, out, err = self.run_main()
        self.assertEqual((code, out), (2, ""))
        self.assertIn("--background", err)

    def test_output_file_and_format_from_its_name(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "new" / "a.txt"
            self.assertEqual(self.run_main("--background", "yy", "--quiet", "-o", str(path)), (0, "", ""))
            self.assertTrue(path.read_text(encoding="utf-8").startswith("Dialect: dialect-one"))
            self.assertEqual(self.run_main("--background", "yy", "-o", folder)[0], 2)

    def test_bare_file_name_goes_to_the_bundles_folder(self):
        self.assertEqual(output_path("a.txt"), Path("bundles/a.txt"))
        self.assertEqual(output_path("./a.txt"), Path("a.txt"))
        self.assertEqual(output_path("x/a.txt"), Path("x/a.txt"))
        self.assertEqual(output_path("/x/a.txt"), Path("/x/a.txt"))

    def test_bad_option_values(self):
        for argv in (["--max-tokens", "0"], ["--max-entities", "-1"], ["--drop", "text"], ["--keep", "id"], ["--kinds", "x"],
                     ["--share", "x"], ["--tags", "a", "-a"], ["--min-priority", "2", "--max-priority", "1"]):
            with self.subTest(argv):
                code, _, err = self.run_main("--background", "xx", *argv)
                self.assertEqual(code, 2)
                self.assertTrue(err.startswith("error: "))

    def test_unknown_option(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.run_main("--tag", "x")

    def test_check(self):
        self.assertEqual(self.run_main("--check")[0], 0)
        self.source.dialects["dialect-one"]["words"] = [factory.word("b"), factory.word("a")]
        self.assertEqual((self.run_main("--check")[0], self.run_main("--check", "--strict")[0]), (0, 1))

    def test_check_goes_on_after_a_broken_dialect(self):
        self.source.dialects["another"] = {"meta": DataError("another/meta.json is empty")}
        code, out, _ = self.run_main("--check")
        self.assertEqual(code, 1)
        self.assertIn("another/meta.json is empty", out)
        self.assertIn("dialect-one: rules 1", out)

    def test_check_without_dialects(self):
        self.source = MemorySource({})
        self.assertEqual(self.run_main("--check")[0], 2)

    def test_list(self):
        self.assertEqual(self.run_main("--list-dialects")[1], "dialect-one\tbackgrounds: xx, yy\tstatus: draft\n")
