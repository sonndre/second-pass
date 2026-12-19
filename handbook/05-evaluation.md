# 05 · Does the skill improve the work?

A cleanup skill can produce a smaller diff by deleting a useful input check. A review skill can find every planted bug by flagging every line. Design the evaluation so both strategies lose.

## Separate three questions

| Question | Experiment | Evidence |
|---|---|---|
| **Routing** · Does the agent choose the skill when useful? | Offer the skill among its usual neighbors. Use ordinary requests without naming it. | Actual loads on relevant prompts and on similar requests that belong elsewhere. |
| **Execution** · Once invoked, can it do the job? | Explicitly select it on a frozen task. | Tests, changed files, review findings and any side effects. |
| **Utility** · Does making it available improve everyday work? | Compare normal use with and without the skill on the same tasks. | Additional correct outcomes, regressions, human effort and cost. |

For a skill that cleans up a diff, pair “Clean up the redundant checks in this patch without changing which rows pass” with “Explain why the new validation rejects row 14.” The second request calls for an explanation. Editing the validator would violate the request. Confirm activation from a recorded skill load if the host exposes one. If visibility is missing, record routing as unknown. A well-written answer alone cannot establish which skill ran. [Agent Skills describes how to test near misses and reserve unseen prompts.](https://agentskills.io/skill-creation/optimizing-descriptions)

## Set up a fair comparison

1. **Write a case card.** Record its ID, starting revision, input diff, user request, permitted actions and expected behavior. Keep the answer key, hidden tests and later fixes outside the agent’s reach. For a historical defect, export a snapshot that cannot reveal the solution through Git history. Supply a local base and candidate commit if the task needs a diff.
2. **Calibrate on practice cases.** Make sure the hidden test fails on the defective version for the expected reason and passes on the corrected one. Revise ambiguous checks during development. Freeze the scoring rules before opening the held-out cases. Keep close variants of one bug together to reduce leakage.
3. **Run a pair in fresh workspaces.** Match model, reasoning setting, prompt, repository instructions, dependencies, tools, permissions and budget. Disable the candidate in the baseline, including any globally installed copy. Alternate run order. [Anthropic’s skill creator pairs each trial with a baseline](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md#L169-L188), using a saved earlier version when assessing a revision.
4. **Specify what changed.** To isolate the instructions, give both sides access to the same scripts. To test the whole package, compare the bundle with the usual workflow. An improvement in the second experiment could come entirely from a script. Keep missed activations in the everyday comparison.

## Grade the work

Save the initial test result, final diff, command outcomes and final answer for each run. Run the original checks and hidden tests independently after the agent finishes. A green suite after the agent weakens a test is a reason to inspect the diff. [OpenAI’s evaluation guide](https://developers.openai.com/blog/eval-skills) combines recorded runs with checks over artifacts and judgment calls.

Use the following scoring rules for this toolkit. Report counts with denominators for each condition.

| Measure | Counting rule |
|---|---|
| Defects detected | Count a known defect once per run when the reviewer identifies the failing behavior and supplies evidence the grader can reproduce. Divide by known defects presented in scorable runs. |
| False alarms | Count distinct findings that a check or adjudication disproves. Also report clean cases with at least one false alarm divided by scorable clean cases. |
| Unresolved findings | Keep plausible claims that lack enough evidence in a separate column. If a control has a real defect, document the correction and rescore both conditions. |
| Unrequested edits | Count changed workspaces on read-only tasks. On cleanup tasks, count unrelated edits and unnecessary edits on already clean controls separately. |
| Useful cleanups | On cases with a genuine redundancy and permission to edit, count simplifications that remove the redundancy and pass behavior checks. Divide by eligible cases. Pair each with a lookalike where deletion would break a required behavior. |
| Regressions | Count edited cases where a previously passing behavior now fails. Confirm the change caused the failure. An unchanged pre-existing failure belongs in the baseline. |

If a broken environment prevents grading, label the run indeterminate and explain why. If the agent exhausts an agreed budget, record an incomplete task. Show both counts beside the total attempts. Dropping difficult attempts silently inflates success rates.

For readability, randomize anonymous A/B outputs and give a reviewer the original task. Ask which version makes the relevant decision easier to follow and request a line-level reason. Allow a tie. [Anthropic’s comparator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/agents/comparator.md#L1-L31) illustrates blind review. Its [grader](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/agents/grader.md#L66-L79) also questions weak assertions. Reject a cleanup that changes required behavior even if every reader prefers its style.

## Hypothetical example · a review of six diffs

Suppose four diffs each contain one known calculation error and two are clean. Both reviewers receive the same read-only task. These numbers are invented to illustrate scoring.

| Condition | Known defects found | Clean cases falsely flagged | Unrequested edits | Median seconds |
|---|---:|---:|---:|---:|
| Baseline | 2/4 | 0/2 | 0/6 | 40 |
| Skill available | 3/4 | 1/2 | 0/6 | 65 |

The skill condition found one more defect in total, raised a false alarm and took longer. Compare paired case IDs to see if it missed anything the baseline caught. Six cases cannot establish a general improvement.

Repeat promising comparisons in fresh sessions, starting with three runs per case if affordable. Show variation by case, elapsed time, tokens when available and minutes spent adjudicating findings. Three repeats of one defect still cover one defect. [Agent Skills discusses baseline costs and evidence-based grading.](https://agentskills.io/skill-creation/evaluating-skills) Keep a skill when its observed gains justify the added review burden. If a small test alone gets the same result, keep the test.
