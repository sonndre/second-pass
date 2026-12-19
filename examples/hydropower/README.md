# Which benchmark was 4,506.60 NOK ahead?

The [winter report](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter/summary.md#L5-L21) correctly names Mean. What happens if someone changes that single word to Fixed and leaves the number alone?

Run this from the toolkit root with Python 3.10 or newer. The replay works offline.

```sh
python -B examples/hydropower/replay.py
```

| Benchmark | Simulated gross sales | Benchmark minus Scenario | Does the stated shortfall match? |
|---|---:|---:|---|
| Mean | 2,729,943.88 NOK | 4,506.60 NOK | Yes |
| Fixed | 2,736,687.62 NOK | 11,250.34 NOK | No |

Scenario earned 2,725,437.28 NOK. The [replay](replay.py) gives the [daily totals helper](../../skills/quant-check/scripts/paired_totals.py) the same ledger and changes only the benchmark. The helper checks one observation per day and policy, then subtracts the benchmark from Scenario. The replay reverses the sign to express a shortfall. A successful run confirms the published comparison and catches the deliberately relabeled one. An unexpected gap or missing observation makes the command fail.

## Source and limits

[daily.csv](daily.csv) keeps the `day`, `policy` and `cash_ticks` fields from the [original winter ledger](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter/daily.csv) at revision `e9332e5`. All 294 rows remain in source order. The three policies each cover 98 NO3 delivery days from 16 December 2024 through 23 March 2025. One NOK equals 10,000 ticks.

The two comparisons are specified in the script. This checks the arithmetic behind those claims. It does not read arbitrary prose, rerun the optimization or verify forecast quality. The [original experiment](../../handbook/06-portfolio-cases.md) also checks the common energy budget using the full ledger.

The CSV contains simulated daily sales. The original study used third-party electricity prices, which are excluded from this package and its license. See the [study’s data sources](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/DATA-SOURCES.md) for the inputs and their terms.

Strømpriser levert av [Hva koster strømmen?](https://www.hvakosterstrommen.no/strompris-api)
