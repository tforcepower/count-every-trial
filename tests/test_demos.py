import importlib.util
import os
import subprocess
import sys
import unittest

DEMO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "demo")


def run(name, *args):
    return subprocess.run([sys.executable, os.path.join(DEMO, name + ".py"), *args], capture_output=True, text=True, check=True).stdout


@unittest.skipUnless(importlib.util.find_spec("numpy"), "the demonstrations need numpy")
class Demos(unittest.TestCase):
    """the claims, not the digits: another numpy may give slightly other numbers"""

    def test_more_tries_look_better(self):
        best = [float(line.split()[1]) for line in run("more_tries").splitlines()[1:]]
        self.assertEqual(best, sorted(best))
        self.assertLess(abs(best[0]), 0.2)
        self.assertGreater(best[3], 2.0)

    def test_the_best_setting_is_nothing_a_year_later(self):
        year1, year2 = (float(line.split()[-1]) for line in run("tune").splitlines()[2:])
        self.assertGreater(year1, 1.0)
        self.assertLess(abs(year2), 0.2)

    def test_the_good_one_is_often_not_first(self):
        share = [int(line.split()[-1].rstrip("%")) for line in run("needle").splitlines()[1:]]
        self.assertLess(share[0], 20)
        self.assertEqual(share, sorted(share))

    def test_the_strict_bar_stops_the_false_winners(self):
        loose, strict = (int(line.split()[-1].rstrip("%")) for line in run("bar").splitlines()[1:])
        self.assertGreater(loose, 97)
        self.assertLess(strict, 8)

    def test_lucky_runs(self):
        self.assertIn("100", run("lucky"))
        self.assertIn("pass again", run("lucky", "fresh"))


if __name__ == "__main__":
    unittest.main()
