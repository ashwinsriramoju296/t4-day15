import csv
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, score_row, summarize

class TestScore(unittest.TestCase):
    def test_load_rows_count(self):
        rows = load_rows()
        self.assertEqual(len(rows), 7)

    def test_score_row_keys(self):
        rows = load_rows()
        s = score_row(rows[0])
        self.assertIn("band", s)
        self.assertIn("index", s)
        self.assertIn("wind", s)

    def test_bands_valid(self):
        rows = load_rows()
        for r in rows:
            self.assertIn(score_row(r)["band"], {"HIGH YIELD", "MEDIUM YIELD", "LOW YIELD"})

    def test_summarize_n(self):
        rows = load_rows()
        res = summarize(rows)
        self.assertEqual(res["n"], 7)
        self.assertEqual(sum(res["counts"].values()), 7)

    def test_avg_index_positive(self):
        rows = load_rows()
        res = summarize(rows)
        self.assertGreater(res["avg_index"], 0)

    def test_high_wind_day_high_yield(self):
        rows = load_rows()
        s = score_row(rows[0])
        self.assertEqual(s["band"], "HIGH YIELD")

if __name__ == "__main__":
    unittest.main()
