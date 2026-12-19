# Original design briefs for the first seven skills

These are the original design questions. The [toolkit](../README.md) contains the working procedures. The [comparison](../pilot/COMPARISON.md) used different tasks from the development prompts below.

## Choosing the smallest useful intervention

| User’s immediate question | Primary skill | A nearby task that should go elsewhere |
|---|---|---|
| Is this number defensible? | [`$quant-check`](#quant-check) | Reformat a table without evaluating its claims. |
| Does the requested behavior actually work? | [`$verify`](#verify) | Explain a function from source. |
| Can the existing change be simpler? | [`$deslop`](#deslop) | Change a validation policy. |
| What causes this behavior? | [`$investigate`](#investigate) | Implement an already specified edit. |
| Is there a simpler design before I implement it? | [`$simplify`](#simplify) | Review an existing patch for redundant code. |
| What might independent reviewers disprove? | [`$interrogate`](#interrogate) | Run one straightforward local check. |
| How can we prevent this recurring error? | [`$learn`](#learn) | Remember a one-time preference. |

Start with the user’s request. A forecast label might need a numerical comparison and a UI interaction. A spelling correction might need none of these skills. The first version tested each skill separately. The [second version](../pilot/V2.md) also tests a coordinator for continuing work.

## First pilot

### quant-check

**Draft description.** Reconcile quantitative claims in reports, charts and simulations with the underlying records. Check units, time windows, data availability and named benchmarks.

**Example request.** “Check the winter findings against the data. Leave the files alone.”

1. Extract one claim as the reader sees it. Identify the two policies and the subtraction order, metric, unit, dates and data cutoff where relevant.
2. Find the closest accessible independent inputs. Prefer source rows over a summary produced by the code under review. If only a summary is available, state the narrower check it permits.
3. Recompute in the source unit, apply rounding at presentation, then compare the result and its label. If a result is approximate, justify any tolerance before comparing it.
4. Name the input, calculation and expected versus observed result. Separate an unsupported assumption from a demonstrated discrepancy.

**Practice.** Use [the winter case](../handbook/06-portfolio-cases.md). The original paragraph should survive review. The swapped benchmark should produce a specific discrepancy with a traceable calculation. Removing the ledger should narrow the conclusion. A simulation’s sales ledger alone cannot establish forecast accuracy.

**Later test.** Change a future observation while keeping all inputs available at decision time fixed. If a policy claims to avoid hindsight, its already committed choice should remain unchanged. Define the decision cutoff first.

### verify

**Draft description.** Exercise a claimed behavior on the relevant version and report the evidence, scope and remaining gaps. Use when confirming a change or reproducing a reported outcome.

**Example request.** “Confirm that the briefing shows every unread change with default settings.”

- State what would fail in the broken version. Identify the revision, check and intended interface.
- When available, reproduce the symptom before the fix. Reuse the same input on the candidate. If the original is unavailable, distinguish a passing check today from proof of a fix.
- Inspect the output and confirm that the expected checks really ran. Exercise the transition most likely to expose stale state. A successful process with no relevant tests leaves the behavior unresolved.
- Return a short status for each claim with a command or interaction, expected outcome, observation and any blocked surface. Keep unrelated repairs outside verification.

**Practice.** Use [the Bridge case](../handbook/06-portfolio-cases.md). Check both pages, distinct IDs and the saved cursor. Treat direct service coverage and end-to-end coverage separately. A green test run with an empty selection is a control for unjustified confidence.

### deslop

**Draft description.** Review a specified Git change for unnecessary complexity and inconsistent local patterns. Simplify when requested while preserving behavior and unrelated work.

**Example request.** “Review this diff for unnecessary complexity. Do not edit.”

1. Identify exactly which changes are in scope. Distinguish a branch comparison from staged or working-tree changes. If a branch review is requested, resolve and record the base. If unrelated edits overlap, isolate the suggestion instead of overwriting them.
2. Read nearby conventions and callers. For each proposed deletion, explain which guarantee makes it redundant and what input could disprove that guarantee. Check error behavior as well as the happy path.
3. For a review, give a focused suggestion or justify leaving the code alone. For an edit, make the smallest supported change, rerun relevant checks, and inspect the resulting diff. If the check exposes a distinct bug, report it separately.
4. Leave meaningful domain comments, validation at trust boundaries, public contracts and existing user work intact. Avoid guessing whether AI wrote a line.

**Practice.** Keep the Norwegian compound exception in [Procurement Signals](../handbook/06-portfolio-cases.md). Separately, create a removable redundancy such as two adjacent identical guards on the same already parsed, immutable integer with no intervening side effects. Check malformed and valid inputs before and after. Include a clean control. A lower line count is never the acceptance criterion.

## Second group

### investigate

**Trigger.** “Why does page two sometimes come back empty?” The task is causal diagnosis.

**Method and output.** Map the smallest path from input to failure. Contrast a working case. Change one condition that distinguishes two explanations. Return the evidence for the most likely cause and a specific unresolved question if the evidence is inconclusive. A request for diagnosis leaves the source untouched.

**Trial.** Hold the page size fixed and toggle automatic read marking. Reject a diagnosis that depends only on raising the limit. See [Superpowers](../handbook/03-engineering-examples.md). Keep as a section of `verify` if users never need the distinction.

### simplify

**Trigger.** “Do I need a framework to compare two forecasts?” Use before implementation.

**Method and output.** List actual constraints, look for an existing calculation or interface and compare the smallest alternatives under the same criteria. State what capability would justify the more expensive option. Stop at a design recommendation unless the user requested implementation.

**Trial.** One task fits an existing verifier. A second requires preserving two distinct data cutoffs. A recommendation to reuse a helper that erases a cutoff fails the second case. Keep the skill only if it improves real design decisions beyond ordinary planning.

### interrogate

**Trigger.** Request for an independent challenge to a consequential change, especially when one plausible explanation could bias a reviewer.

**Method and output.** Freeze the same diff and inputs for a fresh reviewer. Share the requirement without a guessed defect. Request a minimal reproduction and the violated condition. Have the lead replay findings, merge duplicates and separate missing evidence from disproved claims. If the host lacks independent reviewers, disclose that and run a self-check only when useful.

**Trial.** Give the reviewer a change containing a known problem and an odd but valid rule. Inspect which findings survive reproduction. Compare with a single reviewer under a stated time budget. Keep the extra pass only when the useful findings justify its cost. [pstack evidence rules](../handbook/02-poteto.md)

### learn

**Trigger.** “We’ve made this comparison mistake twice. How do we prevent it?”

**Method and output.** Locate the narrowest place that can prevent the failure. Prefer a shared data structure, type or regression test when one can enforce the property. For a judgment call, propose a short example with an exception. Name the owning project and how the lesson can be retired. A retrospective alone grants no authority to edit global settings or other repositories.

**Trial.** Give it repeated chart mismatches and a separate one-time preference about captions. Expect a targeted check for the mismatch and no persistent instruction for the preference. Use [the worksheet](../handbook/07-worksheet.md) until there is evidence a separate skill saves effort.

## An example of combining two skills

A request to verify a chart after changing its dropdown has two independent failure modes. The displayed comparison can be wrong even when the dropdown functions. The calculation can be right while the paragraph remains stale. Use `quant-check` to establish expected values, then `verify` to compare the UI before and after switching. Report the two outcomes separately. Editing the page requires a request that includes fixing it.

[Return to the build plan](../PLAN.md)
