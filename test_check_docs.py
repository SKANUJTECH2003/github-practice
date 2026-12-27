import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import redirect_stderr
from io import StringIO

from check_docs import main, problems


class MarkdownChecks(unittest.TestCase):
    def test_conflict_line_numbers(self):
        issues = list(problems("Intro\n<<<<<<< HEAD\nA\n=======\nB\n>>>>>>> main"))
        self.assertEqual([n for n, _ in issues], [2, 6])

    def test_heading_is_valid(self):
        self.assertFalse(list(problems("Title\n========")))

    def test_literal_example(self):
        self.assertFalse(list(problems("~~~text\n<<<<<<< HEAD\n~~~~")))

    def test_shorter_fence_does_not_close(self):
        self.assertEqual(list(problems("Intro\n````sh\n```")), [(2, "unclosed code fence")])

    def test_mixed_fences(self):
        self.assertTrue(list(problems("```\n~~~")))

    def test_exit_codes(self):
        with TemporaryDirectory() as folder, redirect_stderr(StringIO()) as log:
            file = Path(folder) / "example.md"
            self.assertEqual(main([]), 2)
            self.assertEqual(main([file]), 1)
            file.write_text("Intro\n~~~", encoding="utf-8")
            self.assertEqual(main([file]), 1)
            self.assertIn("example.md:2:", log.getvalue())
            file.write_text("OK", encoding="utf-8")
            self.assertEqual(main([file]), 0)
