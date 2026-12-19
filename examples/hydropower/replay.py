"""Replay a benchmark-label error against the winter gross sales ledger."""

from decimal import Decimal
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
HELPER = HERE.parents[1] / "skills/quant-check/scripts/paired_totals.py"
CLAIM = Decimal("4506.60")


def shortfall(benchmark):
    run = subprocess.run(
        [
            sys.executable, "-B", "-S", HELPER, HERE / "daily.csv",
            "--date-column", "day", "--group-column", "policy", "--value-column", "cash_ticks",
            "--start", "2024-12-16", "--end", "2025-03-23", "--unit", "NOK", "--places", "4",
            "--left", "scenario", "--right", benchmark,
        ],
        stdout=subprocess.PIPE, text=True,
    )
    if run.returncode:
        raise SystemExit(run.returncode)
    result = json.loads(run.stdout)
    if (result["left"], result["right"]) != ("scenario", benchmark):
        raise SystemExit("The ledger returned the wrong comparison.")
    return -Decimal(result["left_minus_right"])


def main():
    for name, expected in (("Mean", CLAIM), ("Fixed", Decimal("11250.34"))):
        gap = shortfall(name.lower())
        if gap != expected:
            raise SystemExit(f"Unexpected shortfall against {name}. Expected {expected}, got {gap} NOK.")
        sentence = f"Scenario earned {CLAIM:,.2f} NOK less than {name}."
        if gap == CLAIM:
            print(f"PASS     Published claim    {sentence}")
        else:
            print(f"CAUGHT   Relabeled claim    {sentence}")
            print(f"The ledger shows a shortfall of {gap:,.2f} NOK against {name}.")


if __name__ == "__main__":
    main()
