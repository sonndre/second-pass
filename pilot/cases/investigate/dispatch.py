from itertools import groupby


def route_totals(pickups):
    schedule = sorted(pickups, key=lambda row: row[0])
    totals = {}
    for route, stops in groupby(schedule, key=lambda row: row[1]):
        totals[route] = sum(totes for _, _, totes in stops)
    return totals


if __name__ == "__main__":
    monday = [("10:00", "Hill", 3), ("08:00", "Hill", 2), ("09:00", "Bay", 1)]
    tuesday = [("09:00", "Hill", 3), ("08:00", "Hill", 2), ("10:00", "Bay", 1)]
    print("Monday", route_totals(monday))
    print("Tuesday", route_totals(tuesday))
