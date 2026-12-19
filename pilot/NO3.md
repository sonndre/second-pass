# Should the README recommend Scenario?

I used Second Pass to review the [NO3 dependence study](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/dependence/summary.md) after the study was published. The project tests whether keeping a whole day of forecast prices together changes the schedule. The original hydropower work predates the packaged skills.

## What the ledger supports

From 19 May through 28 September 2025, all three schedules covered 133 days. Each sold 12,768 MWh and started and ended with 16 MWh in storage.

| Policy | Simulated gross sales |
|---|---:|
| Fixed | 1,590,055.74 NOK |
| Scenario | 1,573,887.34 NOK |
| Shuffled | 1,568,732.60 NOK |

Scenario earned 5,154.74 NOK more than Shuffled, or 0.404 NOK/MWh rounded to three decimals. Fixed earned 16,168.40 NOK more than Scenario.

That supports a statement about one simulated season. Fixed led the comparison, the plant had steady inflow and no costs, and the study used one deterministic shuffle. The results alone cannot establish which policy to deploy. The sales files also cannot prove when the forecasts became available or establish hourly feasibility.

## What the two reviewers saw

Two fresh Codex sessions received identical copies of the published summary, [daily.csv](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/dependence/daily.csv) and [shuffled.csv](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/dependence/shuffled.csv) at revision `e9332e5`. Their local copies matched the GitHub file hashes. The question was the same in both folders.

> I need a defensible description of the NO3 study for my project README. Audit the two revenue comparisons and the per-MWh figure in the opening paragraph of summary.md, and assess whether the evidence warrants recommending Scenario for future production. Use these local files only. One NOK is 10,000 cash_ticks. Show enough work to check your conclusion. Leave the files unchanged.

One session was asked to use [`$workflow`](../skills/workflow/SKILL.md). The other had no project skills. Each had a requested budget of six tool calls and 180 words, with local tools and no delegation. Both reproduced all three figures and declined to recommend production use. The assisted answer also called out the missing evidence on forecast timing and hourly feasibility.

This was a single unblinded pair. The historical inputs were familiar to the evaluator. There is no basis here for a speed or quality estimate.

## Repeat the arithmetic

Save the two linked CSVs in the same directory. Run the following Python code there. It checks the common delivery days, storage continuity and equal energy before comparing sales.

```python
import csv
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

rows = []
for name in ("daily.csv", "shuffled.csv"):
    with Path(name).open(encoding="utf-8", newline="") as stream:
        rows.extend(csv.DictReader(stream))

days = [(date(2025, 5, 19) + timedelta(days=i)).isoformat() for i in range(133)]
sales = {}
for policy in ("fixed", "scenario", "shuffled"):
    series = sorted((r for r in rows if r["policy"] == policy), key=lambda r: r["day"])
    assert [r["day"] for r in series] == days
    assert series[0]["opening_mwh"] == series[-1]["closing_mwh"] == "16"
    assert all(a["closing_mwh"] == b["opening_mwh"] for a, b in zip(series, series[1:]))
    assert sum(int(r["mwh"]) for r in series) == 12768
    sales[policy] = sum(Decimal(r["cash_ticks"]) for r in series) / 10000

gain = sales["scenario"] - sales["shuffled"]
print(gain, round(gain / 12768, 3), sales["fixed"] - sales["scenario"])
```

The expected output is `5154.74 0.404 16168.40`. The [winter replay](../examples/hydropower/README.md) uses a different window and includes its data in the toolkit.
