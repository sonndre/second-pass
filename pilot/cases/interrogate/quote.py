def quote_cents(lines, rush=False):
    print_price = 0
    credits = 0
    for copies, unit_price in lines:
        print_price += copies * unit_price
        credits += copies // 10

    rush_fee = print_price // 10 if rush else 0
    return print_price + rush_fee - credits * 150
