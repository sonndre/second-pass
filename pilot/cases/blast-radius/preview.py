import csv
import sys


if __name__ == "__main__":
    for row in csv.DictReader(sys.stdin):
        print(row["item"], int(row["returns"]) - int(row["loans"]))
