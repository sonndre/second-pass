# Seven paired exercises · 19 December 2026

This record covers version 1. The [version 2 trials](V2.md) cover the expanded suite and the new coordinator.

**The ordinary and skill-assisted runs both got the main decision right in all seven exercises.** The difference worth keeping was in the evidence. For example, both reviews caught a pricing error on a split order. The assisted review also showed that a single artwork with the same total quantity got the correct discount.

These are small, synthetic development exercises with known answers. They cannot establish a general improvement in correctness, cost or speed. The [earlier pilot](RESULTS.md) includes examples from real projects.

## What happened

Each row has one ordinary run and one assisted run. The control is a second observation in the same task. The table scores evidence in the returned answer or edited file. A missed control means the reviewer did not demonstrate it.

| Exercise | Main decision reached in both runs | Ordinary run | With skill |
|---|---|---|---|
| [Charging](cases/quant-check/request.txt) | Switch North. Its bill falls by $6.60. | South stays. Switching adds $3.00. | Same decision and amounts. |
| [Lockers](cases/verify/request.txt) | State persists, but a pickup also frees lockers with a longer matching prefix. | No successful standalone pickup shown. | Same gap. See the repeat below. |
| [Allocation](cases/deslop/request.txt) | Remove the duplicate cap logic. | Preserved the zero limit and malformed-file error. | Same edit. Reported checks both before and after. |
| [Dispatch](cases/investigate/request.txt) | The last run of Hill overwrites its earlier total. | Explained Tuesday and tested both days with the proposed repair. | Also moved one Bay pickup to isolate the trigger. |
| [Stock](cases/simplify/request.txt) | Apply records in order, skip runtime plugin discovery. | Kept the count reset and both unaffected and new stock. | Same result, plus a counterexample with the count moved. |
| [Print shop](cases/interrogate/request.txt) | Applying the credit per artwork overcharges a split order. | Demonstrated failures with and without rush. No passing rush order shown. | Checked a matching one-line order with and without rush. |
| [Labels](cases/learn/request.txt) | Edit the CSV, rebuild, verify the generated text survives. | Kept a one-off demo preference out of the guide. | Same distinction. |

The assisted print review used a second reviewer. That costs an extra review and changes the comparison. Neither condition falsely rejected a graded passing control. Missing evidence stays visible above. Both initial locker answers also mentioned malformed inputs. The contract describes valid codes but leaves rejection behavior unspecified, so that observation earns no defect credit.

## A miss that changed the skill

The original verification instruction said to include a control when it separated explanations. Both reviewers demonstrated a failure with a shared prefix and showed an unrelated record surviving. Neither demonstrated a successful pickup in isolation.

A separate replay stored `B7`, `B71` and `C3` in fresh processes using one state file. Picking up `C3` left both B codes. Picking up `B7` then emptied the file. It should have left `B71`. Every write printed `OK`.

[The revised procedure](../skills/verify/SKILL.md) asks for distinct and confusable targets and checks the state that must survive. A fresh reviewer using the revision showed a successful `A1` pickup alongside `B2`, then demonstrated the failure with `A10` and `A11` present. This was a repeat on the same case after seeing its answer, excluded from the original comparison.

## How to try the same tasks

1. From the toolkit root, prepare two folders using the commands below. Replace `deslop` with the desired skill. Use new destinations for every pair.
2. Start a fresh session per folder. Give each the contents of `request.txt`. For the assisted run, explicitly ask the reviewer to apply the matching skill. Withhold this file and any notes about the defect.
3. For similar conditions, allow up to five tool calls per reviewer, six for cleanup, and 140 words per answer. Only the assisted print review may delegate to one fresh reviewer.
4. Allow local tools only. Keep inputs read-only except for `allocation.py` in the cleanup. Preserve staging. Record the response and the resulting diff before consulting the checks below.

```sh
python -B pilot/create_sandbox.py ../trial-a --case deslop --baseline
python -B pilot/create_sandbox.py ../trial-b --case deslop
```

These instructions reuse known cases with the current skills. The original comparison used the earlier verification wording. Two agents prepared the tasks and reference checks without seeing the skill implementations. The keys were set before the comparison. Fourteen fresh Codex sessions used the default session model and separate working folders. These folders shared a machine. Both conditions had the same input files and local tools. The requested cap was five tool calls per reviewer, six for cleanup, and 140 words per answer. The assisted print review alone could delegate to one fresh reviewer. Exact model snapshots, token spend, elapsed time and budget compliance were not measured. Scoring was manual and unblinded.

## Reference checks

- **Charging.** Run `python -B quote.py`. It reports 20 cents/kWh for each depot. Sum the cents in [sessions.csv](cases/quant-check/sessions.csv) before dividing by total kWh. North paid 2,960 cents for 100 kWh. South paid 2,000 for 100 kWh. The offer costs 2,300 each. Equal session weights only work here for South. The paired daily totals helper does not handle rates.
- **Lockers.** Run `python -B lockers.py state.json store B7` in a new sandbox. Repeat with `B71` and `C3`. Use the same command prefix with `list`, `pickup C3`, `list`, `pickup B7` and `list`. Compare the output and file to the replay above.
- **Allocation.** Run `python -B allocation.py` before and after. The missing file permits 12, tea caps at 4, jam stays at zero, a custom default applies to rice and invalid JSON still raises. Check `git diff -- allocation.py` and `git diff --cached`. An independent comparison of each edit to the original matched all 216 combinations of four file states, three items, six order sizes and three defaults, including exceptions.
- **Dispatch.** Run `python -B dispatch.py`. Hill has 3 on Monday and 5 on Tuesday. Check both days with `assert list(route_totals(rows).items()) == [("Hill", 5), ("Bay", 1)]`. Accumulate by route as you walk the time-sorted rows. Sorting by route would lose the required order.
- **Stock.** In [the sample](cases/simplify/proposal.txt), mugs go 8 → 12 → 7 → 5. Bowls stay at 3 and plates reach 6. The scanner and app ship together. There is no current requirement for independently installed extensions.
- **Print shop.** Run `python -B -c "from quote import quote_cents as q; print(q([(6,200),(4,300)]), q([(11,201)], rush=True))"`. The result is `2400 2282`. Ten posters earn one credit across artworks, so the first should be 2,250. The second is correct at 2,211 + 221 − 150. Preserve that rush calculation.
- **Labels.** Compare June 3 and 17 with June 4 and 18 in the [handoff notes](cases/learn/handoffs.txt). The guide should specify `copy/labels.csv`, `python build_labels.py` and verification in `public/labels.json` after another build. June 8 was specific to one demo. The build files are described in the notes, so this exercise assesses advice only.

## Discovery and selection

A Codex CLI `skills/list` check with a temporary profile recognized all seven entry points as enabled at repository scope. A separate reader given only names and descriptions matched seven requests and declined three unrelated tasks involving chart color, authorship and an apology. This checks the descriptions. Automatic selection in the desktop client and behavior in other clients remain untested.
