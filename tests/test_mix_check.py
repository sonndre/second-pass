"""Exercise the stratified count comparison through its public CLI."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


COMMAND = Path(__file__).resolve().parents[1] / "skills/quant-check/scripts/mix_check.py"
ROWS = """reader,label_condition,photos,correct_reads
baseline,clean,100,90
baseline,worn,300,180
revised,clean,300,264
revised,worn,100,56
"""


class MixCheckTests(unittest.TestCase):
    def invoke(self, rows, left="revised", right="baseline"):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "run log.csv"
            source.write_text(rows, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-B", "-S", COMMAND, source.name, "--series", "reader",
                 "--stratum", "label_condition", "--trials", "photos",
                 "--successes", "correct_reads", "--left", left, "--right", right],
                cwd=folder, capture_output=True, text=True, timeout=15,
            )

    def result(self, rows, **kwargs):
        run = self.invoke(rows, **kwargs)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_apparent_gain_reverses_at_either_common_mix(self):
        result = self.result(ROWS)
        self.assertEqual((result["left"], result["right"]), ("revised", "baseline"))
        self.assertEqual(result["observed"], {
            "left_pct": 80.0, "right_pct": 67.5, "left_minus_right_pp": 12.5,
        })
        self.assertEqual(result["at_left_mix"]["right_pct"], 82.5)
        self.assertEqual(result["at_left_mix"]["left_minus_right_pp"], -2.5)
        self.assertEqual(result["at_right_mix"]["left_pct"], 64.0)
        self.assertEqual(result["at_right_mix"]["left_minus_right_pp"], -3.5)
        self.assertEqual(result["by_stratum"]["clean"]["left_minus_right_pp"], -2)
        self.assertEqual(result["by_stratum"]["worn"]["left_minus_right_pp"], -4)
        reverse = self.result(ROWS, left="baseline", right="revised")
        self.assertEqual(reverse["observed"]["left_minus_right_pp"], -12.5)
        self.assertEqual(reverse["at_right_mix"]["left_minus_right_pp"], 2.5)

    def test_same_mix_preserves_gain_with_unequal_sample_sizes(self):
        rows = ROWS.replace("clean,300,264", "clean,20,20").replace("worn,100,56", "worn,60,48")
        result = self.result(rows)
        self.assertEqual(result["observed"]["left_minus_right_pp"], 17.5)
        self.assertEqual(result["observed"], result["at_left_mix"])
        self.assertEqual(result["observed"], result["at_right_mix"])

    def test_unusable_cells_do_not_produce_estimates(self):
        for rows, problem in [
            (ROWS.replace("worn,100,56", "clean,100,56"), "duplicate"),
            (ROWS.replace("worn,100,56", "other,100,56"), "strata"),
            (ROWS.replace("worn,100,56", "worn,0,0"), "trials"),
            (ROWS.replace("worn,100,56", "worn,10,11"), "successes"),
            (ROWS.replace("worn,100,56", "worn,100,1.5"), "integer"),
            (ROWS.replace("worn,100,56", "worn,100"), "fields"),
        ]:
            with self.subTest(rows=rows):
                run = self.invoke(rows)
                self.assertEqual(run.returncode, 2)
                self.assertIn(problem, run.stderr)
                self.assertEqual(run.stdout, "")
