"""Exercise the public command in a different directory with no site packages."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


COMMAND = Path(__file__).resolve().parents[1] / "skills/quant-check/scripts/paired_totals.py"
ROWS = """date,plan,cents
2025-01-01,a,100
2025-01-02,b,23
2025-01-01,b,100
2025-01-02,a,-40
"""


class PairedTotalsTests(unittest.TestCase):
    def invoke(self, rows, left="a", right="b", places=2):
        with tempfile.TemporaryDirectory(prefix="trial data ") as folder:
            filename = "daily amounts.csv"
            (Path(folder) / filename).write_text(rows, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-B", "-S", str(COMMAND), filename,
                 "--date-column", "date", "--group-column", "plan", "--value-column", "cents",
                 "--left", left, "--right", right, "--unit", "NOK", "--places", str(places),
                 "--start", "2025-01-01", "--end", "2025-01-02"],
                cwd=folder, text=True, capture_output=True, timeout=15,
            )

    def result(self, rows, **kwargs):
        run = self.invoke(rows, **kwargs)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def rejected(self, rows, message, **kwargs):
        run = self.invoke(rows, **kwargs)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn(message, run.stderr)
        self.assertEqual(run.stdout, "")

    def test_signed_amounts_and_reversed_benchmark(self):
        value = self.result(ROWS)
        self.assertEqual((value["left"], value["right"]), ("a", "b"))
        self.assertEqual(value["days_per_series"], 2)
        self.assertEqual(value["left_total"], "0.60")
        self.assertEqual(value["right_total"], "1.23")
        self.assertEqual(value["left_minus_right"], "-0.63")
        reverse = self.result(ROWS, left="b", right="a")
        self.assertEqual((reverse["left"], reverse["right"]), ("b", "a"))
        self.assertEqual((reverse["left_total"], reverse["right_total"]), ("1.23", "0.60"))
        self.assertEqual(reverse["left_minus_right"], "0.63")

    def test_filters_by_window_and_group_and_reads_bom(self):
        rows = "\ufeff" + ROWS + "2025-01-03,a,50\n2025-01-02,c,200\n"
        self.assertEqual(self.result(rows)["left_minus_right"], "-0.63")

    def test_equal_large_totals_and_single_tick_differences_are_exact(self):
        big = "9" * 30
        rows = ROWS.replace(",100", "," + big).replace(",-40", ",23")
        self.assertEqual(self.result(rows)["left_minus_right"], "0.00")
        rows = rows.replace(",a,23", ",a,24")
        self.assertEqual(self.result(rows, places=4)["left_minus_right"], "0.0001")
        self.assertEqual(self.result(rows, places=0)["left_minus_right"], "1")

    def test_missing_day_even_if_missing_from_both_groups(self):
        self.rejected(ROWS.replace("2025-01-02,a,-40\n", ""), "covers 1 of 2")
        self.rejected(ROWS.replace("2025-01-02", "2025-01-03"), "covers 1 of 2")

    def test_duplicates_cannot_cancel_missing_days(self):
        self.rejected(ROWS.replace("2025-01-02,b", "2025-01-01,b"), "duplicate observation")

    def test_bad_input_does_not_produce_a_number(self):
        for rows, error in [
            ("", "unique columns"),
            (ROWS.replace("plan,cents", "plan,cents,cents"), "unique columns"),
            (ROWS.replace("01-01,a", "02-30,a"), "invalid date"),
            (ROWS.replace("-40", "-0.4"), "requires an integer"),
            (ROWS.replace("a,-40", "a"), "wrong number of fields"),
            (ROWS + "2025-01-03,c\n", "wrong number of fields"),
        ]:
            with self.subTest(error=error):
                self.rejected(rows, error)
        self.rejected(ROWS, "distinct", right="a")
        self.rejected(ROWS, "covers 0 of 2", right="unknown")
