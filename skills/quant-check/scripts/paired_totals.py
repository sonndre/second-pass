"""Compare two complete daily series of integer amounts using only the standard library."""

import argparse
import csv
import json
import re
from datetime import date
from pathlib import Path


def day(text):
    value = date.fromisoformat(text)
    if value.isoformat() != text:
        raise ValueError("expected a date in YYYY-MM-DD format")
    return value


def exact_amount(ticks, places):
    """Shift the decimal point without rounding, even for large integer totals."""
    if not places:
        return str(ticks)
    digits = str(abs(ticks)).zfill(places + 1)
    sign = "-" if ticks < 0 else ""
    return f"{sign}{digits[:-places]}.{digits[-places:]}"


def compare(stream, args):
    if args.start > args.end:
        raise ValueError("start must be on or before end")
    if args.left == args.right or not args.left.strip() or not args.right.strip():
        raise ValueError("use two distinct, nonempty series names")

    columns = (args.date_column, args.group_column, args.value_column)
    rows = csv.reader(stream, strict=True)
    headers = next(rows, [])
    if len(set(columns)) != 3 or any(headers.count(c) != 1 for c in columns):
        raise ValueError(f"expected three distinct, unique columns {columns}")
    date_i, group_i, value_i = map(headers.index, columns)
    dates = {args.left: set(), args.right: set()}
    totals = dict.fromkeys(dates, 0)
    for row in rows:
        if len(row) != len(headers):
            raise ValueError(f"line {rows.line_num} has the wrong number of fields")
        group = row[group_i]
        if group not in dates:
            continue
        try:
            when = day(row[date_i])
        except ValueError as exc:
            raise ValueError(f"line {rows.line_num} has an invalid date") from exc
        if not args.start <= when <= args.end:
            continue
        if when in dates[group]:
            raise ValueError(f"duplicate observation for {group} on {when}")
        dates[group].add(when)
        if not re.fullmatch(r"[+-]?[0-9]+", row[value_i]):
            raise ValueError(f"line {rows.line_num} requires an integer in {args.value_column}")
        totals[group] += int(row[value_i])

    days = (args.end - args.start).days + 1
    for group, observed in dates.items():
        if len(observed) != days:
            raise ValueError(f"{group} covers {len(observed)} of {days} expected days")

    return {
        "start": args.start.isoformat(),
        "end": args.end.isoformat(),
        "days_per_series": days,
        "unit": args.unit,
        "decimal_places": args.places,
        "left": args.left,
        "right": args.right,
        "left_total": exact_amount(totals[args.left], args.places),
        "right_total": exact_amount(totals[args.right], args.places),
        "left_minus_right": exact_amount(totals[args.left] - totals[args.right], args.places),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Sum integer observations over an inclusive calendar window. "
        "Require one row per group per day. Output exact decimal strings in JSON.",
        epilog="Only additive quantities are supported. Specify dates as YYYY-MM-DD. "
        "A successful run checks coverage and arithmetic only.",
    )
    parser.add_argument("csv_file", type=Path, help="UTF-8 CSV with a header row")
    for col in ("date", "group", "value"):
        parser.add_argument(f"--{col}-column", required=True, help=f"exact {col} column name")
    parser.add_argument("--left", required=True, help="series to compare")
    parser.add_argument("--right", required=True, help="baseline series to subtract")
    parser.add_argument("--start", type=day, required=True)
    parser.add_argument("--end", type=day, required=True)
    parser.add_argument("--unit", required=True, help="label for the output unit")
    parser.add_argument(
        "--places", type=int, choices=range(19), metavar="0..18", required=True,
        help="integer decimal places, e.g. 2 for cents or 4 for 10,000 ticks per unit",
    )
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            result = compare(stream, args)
        print(json.dumps(result, indent=2))
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
