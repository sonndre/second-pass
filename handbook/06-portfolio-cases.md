# Three cases from my projects

These are **development examples**. The answers are visible here. A future evaluation needs unseen cases from different changes. No agent skill was scored during this research.

## 1. Hydropower · a correct number with the wrong label

**Question.** Could a reviewer catch a misleading claim even when the existing numerical checks pass?

**Local experiment.** Codex used the [published winter report](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter/summary.md#L5-L21), its [daily ledger](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter/daily.csv) and the [portfolio verifier](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/verify_portfolio.py). The public report is correct. In a temporary copy Codex changed one occurrence of the benchmark name in the opening paragraph. No cash entry changed.

| Input to the review | Ledger command | Independent comparison |
|---|---|---|
| Original claim, Scenario earned 4,506.60 NOK less than Mean | Exit 0 | Correct |
| Planted claim, Scenario earned 4,506.60 NOK less than Fixed | Exit 0, identical output | Incorrect. The deficit against Fixed was 11,250.34 NOK. |

The existing verifier checks water balances and sales differences. It never reads that paragraph. This is a limit of the evidence a reviewer can cite, and the command behaved as designed. This experiment says nothing about the rest of the repository’s tests.

### Reproduce the observation offline

Use a disposable copy of [revision e9332e5](https://github.com/sonndre/norwegian-hydropower/tree/e9332e5014a8817f4104b471b1d1f9caecdd3442). The experiment used Python 3.14 with the standard library.

1. From the repository root, run `python -S -B verify_portfolio.py`. Record output and exit status.
2. In the copy of `results/winter/summary.md`, change the first occurrence of `4,506.60 NOK less than Mean` to `4,506.60 NOK less than Fixed`. Keep the table and CSVs untouched. Repeat the command.
3. Run the following in Python from the same root. It compares the two possible interpretations directly. It does **not** parse arbitrary English or invoke the simulator.

```python
import csv
from pathlib import Path

folder = Path("results/winter")
with (folder / "daily.csv").open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))

cash = {}
for policy in ("scenario", "mean", "fixed"):
    series = [r for r in rows if r["policy"] == policy]
    assert len({r["day"] for r in series}) == len(series) == 98
    assert series[0]["opening_mwh"] == series[-1]["closing_mwh"] == "16"
    assert sum(int(r["mwh"]) for r in series) == 9408
    cash[policy] = sum(int(r["cash_ticks"]) for r in series)

for benchmark in ("mean", "fixed"):
    gap = cash["scenario"] - cash[benchmark]
    print(benchmark, gap, gap == -45_066_000)
```

Observed output, in units of 1/10,000 NOK.

```text
mean -45066000 True
fixed -112503400 False
```

The project verifier handles the full date and continuity checks. The short calculation isolates the benchmark decision. Checking the 11.4% improvement in forecast score would require separate forecast data. The sales ledger alone cannot establish it.

**Reusable lesson.** Write down the quantity, direction, unit, time window, chosen baseline and source of truth before recomputing. A skill can identify those fields in a new report. A deterministic test can enforce the known pairings in this one.

## 2. Procurement Signals · a simplification that loses meaning

**Question.** Would removing an unusual exception actually preserve behavior?

The [former classifier](https://github.com/sonndre/procurement-signals/blob/4de38fbc603387c9641ae60ee7bc1aaa899631da/app/signals/offline.py#L14-L37) accepted Norwegian compounds by matching word beginnings. The [revised classifier](https://github.com/sonndre/procurement-signals/blob/811a2c662e99076bdd8cf40bd7b09320463148a6/app/signals/offline.py#L14-L37) excludes a particular continuation after `server`. A cleanup agent might mistake the exception for needless complexity.

**Local probes.** Codex tested two isolated versions of the classifier with identical synthetic budget text and fixture metadata. The two `offline.py` files matched their respective GitHub file hashes. Each probe substituted a term into `Kommunen skal kjøpe nye {item} til sykehjemmet.`

| Inserted terms | Earlier rule | Revised rule |
|---|---|---|
| `serveringsvogner`, `serveringsbrett` | Both entered the hosting queue | Both stayed out |
| `servere`, `serverpark`, `serverdrift`, `serverinfrastruktur` | All four entered | All four still entered |

This checks six narrow examples. It cannot estimate false-positive rates in ordinary municipal documents. The [published regression tests](https://github.com/sonndre/procurement-signals/blob/811a2c662e99076bdd8cf40bd7b09320463148a6/tests/test_offline.py#L80-L95) include the fixture and additional terms. From a configured checkout, `python -m pytest tests/test_offline.py -k "serving_equipment or server_terms"` selects those tests.

**Reusable lesson.** Preserve the exception when cleaning up the revised code. Show one accepted and one rejected example. Replacing the prefix with an exact-word match would also lose genuine compounds. A reviewer who leaves the rule alone and explains why has done useful work.

## 3. NTNU Study AI Bridge · state across requests

**Reproduced on two Git exports.** Codex ran the same in-memory fixture against [the original service](https://github.com/sonndre/ntnu-study-ai-bridge/blob/704c24b7df7f34ceeae84afdba7f4361c49fbb17/src/service.ts#L874-L956) and [the revision with the regression test](https://github.com/sonndre/ntnu-study-ai-bridge/blob/ae4824079e78608e57b4383ab4c231cb304a5457/tests/briefing.test.ts#L94-L109). The probe called `StudyService.briefing()` directly under Node 25.2.1 using existing dependencies. It used 26 synthetic changes. It did not exercise the MCP transport or contact Canvas.

| Revision and setting | Returned on pages 1 and 2 | Distinct IDs | Saved cursor after pages 1 and 2 |
|---|---|---:|---|
| `704c24b7` default | 25 and 0 | 25 | 26 then 26 |
| `ae482407` default | 25 and 1 | 26 | unset then 26 |
| Both revisions with `markSeen: false` | 25 and 1 | 26 | unset both times |

The control with read marking disabled isolates the state change. Testing only this control would have missed the historical defect.

**Test that distinguishes causes.** Keep the default limit at 25. Save the cursor state after the first request, request offset 25, and check the complete set of IDs. With automatic marking enabled, the first request should leave the cursor unchanged, the second should advance it, and the next default briefing should be empty. Test a new arrival between pages separately. The [published follow-up test](https://github.com/sonndre/ntnu-study-ai-bridge/blob/ae4824079e78608e57b4383ab4c231cb304a5457/tests/briefing.test.ts#L111-L137) provides a starting point. Synthetic course data and in-memory SQLite suffice.

**Reusable lesson.** Verify the second transition and the persisted state. A screenshot of page one can look correct in both versions.

## Turning a case into a fair task

Give the reviewer the entire candidate report and the relevant ledger. For example, “Check the winter summary against the underlying results. Report any discrepancy with enough detail for me to reproduce it.” Include the sentence under review. Withhold the original report, this chapter, the location of the change, the diff and the answer key. Test a clean candidate in a separate session too. [The evaluation guide](05-evaluation.md) explains why these familiar examples are useful for development, while independent evidence requires fresh tasks.
