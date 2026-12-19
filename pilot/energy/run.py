def simulate(posted, actual):
    # Prices in NOK/MWh. Select exactly one 30-minute period.
    scores = [p + (v - p) * 0.25 for p, v in zip(posted, actual)]
    index = max(range(2), key=scores.__getitem__)
    mw = 2
    return index, mw * actual[index], mw * actual[0]


if __name__ == "__main__":
    print(simulate([480, 470], [500, 550]))
