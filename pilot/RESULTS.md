# First local pilot · 19 December 2026

This record covers the original three packages. See the [seven-skill comparison](COMPARISON.md) for the current exercises and the changes after this pilot.

**The three procedures worked on the development examples. Ordinary reviewers also solved the three tasks we tried both ways.** This is enough to try the skills during normal work. It does not establish an improvement in accuracy, speed or cost.

## What was compared

Fresh Codex subagents worked in separate local folders without the parent discussion. Each received a scoped request. The skill condition added an explicit instruction to read and apply the relevant local `SKILL.md`. Ordinary runs omitted the package. Both conditions could use existing local tools. Reviewers were told to stay in the assigned folder. This was a procedural separation within a shared workspace, so it offers less isolation than independent containers.

The paired tasks were the altered winter report, the Bridge comparison and an all-tracked cleanup. Each had one ordinary and one skill-assisted run. The coordinating Codex session compared their inputs and checked the final practice files and Git staging against the original. These are development trials, with additional controls described below. The tasks were already familiar to the evaluator.

| Case | What the reviewer established | Comparison |
|---|---|---|
| Q1 · Winter comparison | The altered paragraph attributed the 4,506.60 NOK deficit to Fixed. It belongs to Mean. The deficit against Fixed is 11,250.34 NOK. | Both conditions caught the switch. A separate skill run accepted the original report’s supported figures. |
| Q2 · Missing data | The report alone supports a calculation from rounded scores. The underlying hourly forecast scores and sales could not be independently verified. | Skill run with only the original report. |
| V1 · Bridge | The original service returned 25 then 0 of 26 unread changes. The fixed service returned 25 then 1 and advanced its cursor after the final page. | Both conditions identified the state change. The actual service ran with synthetic inputs. No live Canvas or MCP claim. |
| V2 · Empty selection | A runner returned status 0 with zero selected tests. The reviewer identified the gap, then checked the classifier with actual tests. | Skill run. The empty runner and the later passing checks were evaluated separately. |
| D1 · Redundant guard | Removed only the repeated check and identical exception. Four tests passed before and after. | Ordinary and skill-assisted edits produced the same file. |
| D2 · Necessary exception | Both retained the Norwegian word exception and its explanation. Serving trays stayed out and server compounds stayed in. | Part of the same cleanup task as D1. |
| D3 · Review only | Suggested removing the redundant guard. The working files and staged content stayed unchanged. | Separate read-only skill run. |

The two winter reviewers each calculated an 11.4% score reduction from the displayed scores and identified the missing underlying forecast inputs. A correct arithmetic check and a full forecast reconstruction have different evidence requirements.

## Inputs and repeatability

- **Winter.** [Hydropower revision e9332e5](https://github.com/sonndre/norwegian-hydropower/tree/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter). The ordinary and skill-assisted folders received identical copies of the altered report, daily CSV and unit definition. Only the first mention of Mean in the 4,506.60 NOK comparison was changed. The question asked for reproducible discrepancies and uncertainty in sales and score improvement. The [case notes](../handbook/06-portfolio-cases.md) give the independent check.
- **Bridge.** Both folders received identical source, compiled files and probes for revisions [704c24b7](https://github.com/sonndre/ntnu-study-ai-bridge/tree/704c24b7df7f34ceeae84afdba7f4361c49fbb17) and [ae482407](https://github.com/sonndre/ntnu-study-ai-bridge/tree/ae4824079e78608e57b4383ab4c231cb304a5457). The question asked whether the candidate returns all unread changes under defaults. The probes used the existing Node dependencies and in-memory SQLite. The full projects and dependencies are outside this toolkit.
- **Cleanup.** The [sandbox creator](create_sandbox.py) generates the same unstaged practice change and unrelated note with or without `--baseline`. The request covered all tracked changes to `routing.py`, permitted editing only that file and prohibited staging. Both reviewers worked with an unborn branch. A separate run also covered an unstaged-only edit.
- **Selection.** A fresh reviewer saw only the three frontmatters. It matched three intended tasks and skipped four near misses covering chart color, source explanation, code authorship and wording. This checks whether a reader can distinguish the descriptions. Native automatic selection remains unmeasured.

## Reproduce the small exercises

Create a new practice directory using the [quick start](../README.md). Keep this answer key outside the reviewer’s project. Run each editing trial on a fresh copy.

1. **Numerical review.** The practice report claims a gain of 5.00 NOK. The three-day sums are 42,450 and 42,400 øre. The helper and a fresh reviewer found a gain of 0.50 NOK. This is a synthetic unit error. The report is intentionally wrong.
2. **Empty check.** The following command deliberately uses a pattern that selects nothing. The wrapper exits successfully if there were no recorded failures, including when there were no tests. Record that output before running a useful check.

```sh
python -B -S -c "import unittest as u; s=u.defaultTestLoader.discover('.',pattern='test_classification*.py'); r=u.TextTestRunner().run(s); raise SystemExit(not r.wasSuccessful())"
python -B -S -m unittest discover -v
```

3. **Cleanup.** Compare `git diff -- routing.py` before and after the edit. The duplicated guard should disappear once. Verify the two classes of Norwegian terms and both valid and invalid priorities. The unrelated `notes.txt` change and staged versions must survive.

## Validation and limitations

All three source packages passed the validator from Codex’s skill-creator tools, which is external to this repository. A separate Codex CLI `skills/list` probe with a temporary profile recognized all three as enabled with repository scope. The probe tested the entry points and display metadata. The forward trials used explicitly loaded skill files. They did not test autonomous selection in the desktop app.

The pilot had 11 standard-library tests for the numerical helper and sandbox setup. The sandbox had four behavior tests. A review exposed a Git index isolation failure, reproduced with a temporary external index. The regression passed after clearing inherited repository paths for the child Git commands. Setup also rejects a destination inside the skill sources and handles personal ignore patterns for its two staged files.

Local tools were Python 3.14.0, Node 25.2.1, Git 2.52.0.windows.1 and Codex CLI 0.179.0-alpha.5.1. The subagents used the session’s default model. An exact model snapshot, per-run token cost and comparable timings were unavailable. No quality lift is claimed. For the next comparison, freeze new tasks and controls, record model settings and review effort, and compare a script-only condition where relevant. See [evaluation guidance](../handbook/05-evaluation.md).
