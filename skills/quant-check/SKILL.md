---
name: quant-check
description: Audit numbers in reports, charts, forecasts, backtests and simulations. Check benchmarks, units, data leakage, feasibility, sensitivity or uncertainty. Skip purely visual edits and general code review.
---

# Audit a quantitative claim

Which comparison would change the decision? State the claim in the reader's words. Work read-only unless the request includes a correction.

## Reconstruct the comparison

- Identify the series, benchmark, subtraction order, units, population, period and preferred direction. What alternative was actually available at decision time? Label hindsight comparisons separately. For a selector, switch it and check both the value and the benchmark name.
- Trace the figure to observations or an independent ledger. A report, its chart and its exported totals can share the same error. Check for duplicate or missing observations, unequal exposure and selection after outcomes were known.
- Recompute from source units. Carry units through the formula, convert once and round at display precision. For approximate results, justify a tolerance from the data or solver first. For a pooled rate, divide summed events by summed exposure. Distinguish a relative change from a percentage-point difference. A zero baseline has no ordinary relative change.

## Follow the risk

- **Forecast or backtest** · [Replay the decision cutoff](references/forecast-replay.md). Change future observations and check whether the earlier decision moves.
- **Simulation or optimization** · [Reproduce the run and check feasibility](references/simulation.md). Check physical and cash balances, then find what would reverse the recommendation.
- **Rate, sample or uncertain estimate** · [Check the mix and uncertainty](references/rates-and-uncertainty.md). The optional [mix_check.py](scripts/mix_check.py) compares two sets of success counts under common weights.
- **Paired daily totals** · [paired_totals.py](scripts/paired_totals.py) checks one additive integer amount per series per calendar day over an inclusive window. Every row must match the header width. Selected series need valid dates even outside the window. Only in-window values contribute. Use a separate calculation for rates, partial calendars or intraday data.

Run either script with Python 3.10+ and `--help`. Resolve the script from this folder and the input from the project.

## Report the result

Lead with the conclusion the evidence supports. Give the source location, calculation, expected and observed values, and effect on the decision. If only summary figures are available, call the result an internal arithmetic check. State which assumption or missing input could change the verdict.
