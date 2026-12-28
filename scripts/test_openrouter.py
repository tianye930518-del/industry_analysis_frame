"""Run with python3 -B -m unittest discover -s scripts."""
import unittest
from datetime import date

from openrouter import parse


class DailyRankings(unittest.TestCase):
    def setUp(self):
        self.day = date(2026, 1, 1)
        self.rows = [
            dict(date=str(self.day), model_permaslug=f"test/{i:02}", total_tokens=str(2**54 + i))
            for i in range(50)
        ]
        self.rows.append(dict(date=str(self.day), model_permaslug="other", total_tokens=str(2**60)))
        self.payload = dict(meta=dict(as_of="2026-01-02T04:00:00Z", version="v1"), data=self.rows)

    def test_precision_and_other(self):
        result = parse(self.payload, self.day, self.day)[str(self.day)]
        self.assertEqual(result["models"][0], ("test/49", str(2**54 + 49)))
        self.assertEqual(result["other"], str(2**60))

    def test_duplicate(self):
        self.rows.append(self.rows[0])
        with self.assertRaises(ValueError):
            parse(self.payload, self.day, self.day)

    def test_missing_day(self):
        with self.assertRaises(ValueError):
            parse(self.payload, self.day, date(2026, 1, 2))

    def test_no_other(self):
        self.rows.pop()
        with self.assertRaises(ValueError):
            parse(self.payload, self.day, self.day)

    def test_mirror_allows_only_whole_day_gaps(self):
        days = parse(self.payload, self.day, date(2026, 1, 2), mirror=True)
        self.assertEqual(list(days), [str(self.day)])
        self.rows.pop()
        with self.assertRaises(ValueError):
            parse(self.payload, self.day, date(2026, 1, 2), mirror=True)
