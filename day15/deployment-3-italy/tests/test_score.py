import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, score_row, summarize

class TestScore(unittest.TestCase):
    def test_load_rows_count(self):
        self.assertEqual(len(load_rows()), 7)

    def test_score_row_keys(self):
        s = score_row(load_rows()[0])
        self.assertIn("band", s)
        self.assertIn("index", s)

    def test_bands_valid(self):
        for r in load_rows():
            self.assertIn(score_row(r)["band"], {"HIGH RISK", "MEDIUM RISK", "LOW RISK"})

    def test_summarize_n(self):
        res = summarize(load_rows())
        self.assertEqual(res["n"], 7)
        self.assertEqual(sum(res["counts"].values()), 7)

    def test_avg_index_positive(self):
        res = summarize(load_rows())
        self.assertGreater(res["avg_index"], 0)

    def test_high_wind_day_high_risk(self):
        # row 6 has wind 16.3 -> HIGH RISK
        s = score_row(load_rows()[6])
        self.assertEqual(s["band"], "HIGH RISK")

if __name__ == "__main__":
    unittest.main()
