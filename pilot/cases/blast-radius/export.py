import argparse
import csv
import sys


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("version", choices=["current", "proposed"])
    version = parser.parse_args().version
    fields = ["item", "loans", "returns"]
    if version == "proposed":
        fields = ["item", "returns", "loans"]
    output = csv.DictWriter(sys.stdout, fieldnames=fields, lineterminator="\n")
    output.writeheader()
    output.writerow({"item": "drill", "loans": 4, "returns": 1})
    output.writerow({"item": "saw", "loans": 2, "returns": 2})
