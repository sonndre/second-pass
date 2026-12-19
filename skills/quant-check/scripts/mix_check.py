"""Compare success rates as observed and at each series' mix of trials."""

import argparse
import csv
from fractions import Fraction
import json
from pathlib import Path


def read_cells(stream, args):
    if args.left == args.right or not args.left.strip() or not args.right.strip():
        raise ValueError("select two different nonempty series")
    columns = (args.series, args.stratum, args.successes, args.trials)
    rows = csv.reader(stream, strict=True)
    header = next(rows, [])
    if len(set(columns)) != 4 or any(header.count(c) != 1 for c in columns):
        raise ValueError(f"expected four distinct, unique columns {columns}")
    series_i, stratum_i, success_i, trials_i = map(header.index, columns)
    cells = {args.left: {}, args.right: {}}
    for row in rows:
        if len(row) != len(header):
            raise ValueError(f"line {rows.line_num} has the wrong number of fields")
        series, stratum = row[series_i], row[stratum_i]
        if series not in cells:
            continue
        if not stratum.strip() or stratum in cells[series]:
            raise ValueError(f"line {rows.line_num} has a blank or duplicate stratum for {series}")
        hits, trials = row[success_i], row[trials_i]
        if not hits.isdecimal() or not trials.isdecimal():
            raise ValueError(f"line {rows.line_num} requires nonnegative integer counts")
        hits, trials = int(hits), int(trials)
        if trials == 0 or hits > trials:
            raise ValueError(f"line {rows.line_num} requires positive trials and successes <= trials")
        cells[series][stratum] = (Fraction(hits, trials), trials)
    left, right = cells[args.left], cells[args.right]
    if not left or left.keys() != right.keys():
        raise ValueError("both series must cover the same nonempty set of strata")
    return left, right


def weighted_rate(series, mix):
    total = sum(count for _, count in mix.values())
    return sum(series[key][0] * count for key, (_, count) in mix.items()) / total


def percentages(left, right):
    return {
        "left_pct": float(100 * left),
        "right_pct": float(100 * right),
        "left_minus_right_pp": float(100 * (left - right)),
    }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, epilog="One row per series and stratum. Differences are percentage points.",
    )
    parser.add_argument("csv_file", type=Path, help="UTF-8 CSV with a header row")
    for column in ("series", "stratum", "successes", "trials"):
        parser.add_argument(f"--{column}", required=True, help=f"name of the {column} column")
    parser.add_argument("--left", required=True, help="series to check")
    parser.add_argument("--right", required=True, help="benchmark to subtract")
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            left, right = read_cells(stream, args)
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))

    left_rate, right_rate = weighted_rate(left, left), weighted_rate(right, right)
    print(json.dumps({
        "left": args.left,
        "right": args.right,
        "observed": percentages(left_rate, right_rate),
        "at_left_mix": percentages(left_rate, weighted_rate(right, left)),
        "at_right_mix": percentages(weighted_rate(left, right), right_rate),
        "by_stratum": {
            key: {
                "left_trials": left[key][1],
                "right_trials": right[key][1],
                **percentages(left[key][0], right[key][0]),
            }
            for key in left
        },
    }, indent=2))


if __name__ == "__main__":
    main()
