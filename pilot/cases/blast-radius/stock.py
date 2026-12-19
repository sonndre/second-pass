import csv
import sys


if __name__ == "__main__":
    opening = {"drill": 10, "saw": 5}
    rows = csv.reader(sys.stdin)
    next(rows)
    for item, loans, returns in rows:
        print(item, opening[item] - int(loans) + int(returns))
