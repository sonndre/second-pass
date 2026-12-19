"""Exercise the offline comparison from a second working directory."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = Path("examples/hydropower")


def replay(root):
    return subprocess.run(
        [sys.executable, "-B", "-S", root / EXAMPLE / "replay.py"],
        cwd=root.parent, capture_output=True, text=True, timeout=20,
    )


class HydropowerTests(unittest.TestCase):
    def test_changing_only_the_reference_reverses_the_verdict(self):
        run = replay(ROOT)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertRegex(run.stdout, r"PASS .*4,506\.60 NOK less than Mean")
        self.assertRegex(run.stdout, r"CAUGHT .*4,506\.60 NOK less than Fixed")
        self.assertIn("11,250.34 NOK against Fixed", run.stdout)

    def test_changed_ledger_is_not_an_expected_mismatch(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(ROOT / EXAMPLE, root / EXAMPLE)
            helper = Path("skills/quant-check/scripts/paired_totals.py")
            (root / helper.parent).mkdir(parents=True)
            shutil.copyfile(ROOT / helper, root / helper)
            ledger = root / EXAMPLE / "daily.csv"
            lines = ledger.read_text(encoding="utf-8").splitlines()
            row = next(i for i, line in enumerate(lines) if ",fixed," in line)
            key, ticks = lines[row].rsplit(",", 1)
            lines[row] = f"{key},{int(ticks) + 1}"
            ledger.write_text("\n".join(lines) + "\n", encoding="utf-8")
            run = replay(root)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("11250.3401", run.stderr)
            self.assertNotIn("CAUGHT", run.stdout)
