import contextlib
import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import trials as t  # noqa: E402


class Trials(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.book = os.path.join(d.name, "trials.tsv")

    def run_tool(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = t.main(list(args))
        return code, out.getvalue()

    def plan(self):
        return self.run_tool("plan", self.book, "an idea", "random numbers, year 1", "t above 1.645")

    def test_count_travels_with_the_result(self):
        for _ in range(3):
            self.assertEqual(self.plan()[0], 0)
        self.run_tool("result", self.book, "1", "fail", "")
        self.run_tool("result", self.book, "2", "pass", "")
        self.assertIn("1 passed out of 3 tried  (failed 1, crashed 0, no result yet 1)", self.run_tool("report", self.book)[1])

    def test_no_result_without_a_plan(self):
        self.plan()
        self.assertEqual(self.run_tool("result", self.book, "2", "pass", "")[0], 1)

    def test_no_second_result(self):
        self.plan()
        self.assertEqual(self.run_tool("result", self.book, "1", "fail", "")[0], 0)
        self.assertEqual(self.run_tool("result", self.book, "1", "pass", "looked again")[0], 1)

    def test_nothing_may_be_left_out(self):
        self.assertEqual(self.run_tool("plan", self.book, "an idea", "data", " ")[0], 1)
        self.assertEqual(self.run_tool("result", self.book, "1", "nearly", "")[0], 1)
        self.assertFalse(os.path.exists(self.book))

    def test_the_arithmetic(self):
        for _ in range(100):
            self.plan()
        text = self.run_tool("report", self.book)[1]
        self.assertIn("about 5.0 of them", text)
        self.assertIn("lucky pass: 99%", text)
        self.assertIn("p below 0.00050", text)


if __name__ == "__main__":
    unittest.main()
