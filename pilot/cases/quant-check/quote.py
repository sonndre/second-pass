import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

OFFER = 23


def main():
    rates = defaultdict(list)
    with Path(__file__).with_name("sessions.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            rates[row["depot"]].append(int(row["cost_cents"]) / int(row["kwh"]))

    for depot, sessions in rates.items():
        current = mean(sessions)
        action = "switch" if OFFER < current else "stay"
        print(f"{depot} {current:.2f} cents/kWh, {action}")


if __name__ == "__main__":
    main()
