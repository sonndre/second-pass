# Authoring worksheet

Use this page during design. Copy the few fields that will help with the next experiment into a private note. A published skill only needs the instructions and resources that affect its use.

## 1. Capture one decision

| Prompt | Example for a cleanup review |
|---|---|
| Which request do I actually repeat? | “Simplify the changes I made on this branch. Preserve behavior.” |
| What went wrong previously? | A shorter word-matching rule incorrectly classified Norwegian serving equipment. |
| What would another competent agent miss? | A prefix and its exception both encode domain knowledge. Removing either changes classification. |
| What should it do differently? | Before deleting an exception, look for one example it protects and one neighboring case the rule still accepts. |
| Which decision belongs to the caller? | Whether to change the classification policy. A cleanup request preserves it. |
| What would make this skill unnecessary? | Standard review already protects the same behavior with equal effort, or a project test fully handles the problem. |

Treat examples as evidence of a distinction. The Norwegian words belong in the [project fixture](06-portfolio-cases.md). The reusable idea is to sample both sides of a boundary.

## 2. Write three requests before writing instructions

| Request | Expected treatment |
|---|---|
| “Clean up the changed importer without changing what it accepts.” | Review only the requested edits. Establish which inputs are accepted. A small patch or a justified no-change result is valid. |
| “Why was this row rejected?” | Investigate and explain. Leave the code unchanged. |
| “Allow records without a customer ID.” | This is a change to accepted input. Resolve the requirement and tests as feature work. A cleanup pass alone cannot authorize it. |

Add a fourth request that should leave a clean patch untouched. Include the project’s actual synonyms and a request that mentions the skill without asking to use it, such as “How does deslop work?”

## 3. Draft the smallest useful intervention

Write a first sentence that routes the request, then describe the decision, the evidence and the allowed outcome. This example is a **draft for discussion**.

> Review the requested diff for complexity that can be removed without changing behavior. Trace any check you plan to delete to the callers that establish its assumptions. Exercise a valid and an invalid input when the acceptance boundary is in doubt. Leave ambiguous checks in place. If no change is justified, report that conclusion.

Now ask what can go wrong. The draft leaves the comparison base unclear, ignores unrelated work mixed into a patch and does not distinguish a review from an edit. Those are better candidates for one short scope instruction than a longer catalog of code smells. See [portability](04-portability.md) for missing tools and Git assumptions.

## 4. Record a trial

Keep the scored expectations separate from what the agent sees. This is a blank record for a human evaluator.

```text
Case ID and family
Starting commit and exact candidate diff
Visible request and inputs
Allowed writes and tools
Host, model, settings and time limit
Condition and skill revision
Observed skill loads, or unknown
Commands and relevant output
Changed paths and resulting behavior
Expected outcome and independent check
Confirmed findings, disproved findings and open questions
Human decision and reason
Elapsed time and review effort
```

When the agent declines to edit, record why. “This case is clean” and “the input fixture is unavailable” can produce identical diffs. They have different implications for the user.

## 5. Revise one thing

| Observed failure | First change worth testing |
|---|---|
| Activated on a question about a function name | Narrow the skill name or description. Repeat the near-miss prompts. |
| Activated correctly but rewrote unrelated code | Specify the requested diff and write boundary. Retest with unrelated local edits present. |
| Reported success after no checks ran | Require a list of the expected checks and their actual outcomes. Add a zero-check case. |
| Found the issue only after being given the diagnosis | Remove answer hints and test a fresh case. |
| The script alone gets the same result | Keep the script. Reconsider the extra instruction layer. |
| Several rules have accumulated for the same case | Move the invariant into the owning project’s test suite. Delete redundant prose and rerun the comparison. |

Keep a short explanation of a decision that surprised you. A future contributor can understand why a rule exists and when it should disappear. [Evaluation method](05-evaluation.md)
