---
name: workflow
description: Coordinate an engineering task across design, implementation, investigation, review and evidence. Use when asked to drive the workflow, choose skills autonomously, or carry a multi-step change through verification. For one narrow question, use the relevant specialist directly.
---

# Drive the task to its requested outcome

Own the result. Identify the requested deliverable, what would show it works, and the permitted changes. Inspect existing instructions, commands and working changes first. An explanation, design or review can finish without edits. A request to implement needs a working change.

## Select and execute

Open the matching playbook below for a multi-step task. For a single decision, open just its specialist. For a trivial edit, make the edit and inspect it. Skip empty stages.

- [Diagnose and repair](references/repair.md) when a behavior is broken.
- [Design and build](references/build.md) when adding or replacing a capability.
- [Review a change](references/review.md) when assessing or cleaning existing work.
- [Audit a claim](references/claim.md) when a conclusion depends on data or performance.

**Run each selected skill now.** Follow the linked `SKILL.md` relative to its containing file, or invoke its installed equivalent. Use the result as the next step's input. Listing names or suggesting prompts leaves the job unfinished. If a sibling is missing, use available project tools for that step and disclose any lost coverage. Never install a dependency or grant a permission just to follow a link.

| Decision | Specialist |
|---|---|
| What causes the observed failure? | [investigate](../investigate/SKILL.md) |
| Can the proposed work be smaller? | [simplify](../simplify/SKILL.md) |
| Who owns the data and where do interfaces change? | [architect](../architect/SKILL.md) |
| Which downstream behavior could change? | [blast-radius](../blast-radius/SKILL.md) |
| Can we observe the promised result? | [verify](../verify/SKILL.md) |
| Does a measured speed or resource claim hold? | [benchmark](../benchmark/SKILL.md) |
| Do the data and assumptions support the conclusion? | [quant-check](../quant-check/SKILL.md) |
| Can a scoped code change be simpler? | [deslop](../deslop/SKILL.md) |
| Does an important claim need an independent challenge? | [interrogate](../interrogate/SKILL.md) |
| Is a repeated error preventable? | [learn](../learn/SKILL.md) |
| Does the user want clearer prose? | [unslop](../unslop/SKILL.md) |
| Does the user want a durable reference from sources? | [bible](../bible/SKILL.md) |
| Does a consequential choice need a record? | [decision-log](../decision-log/SKILL.md) |

## Keep control of the work

Reassess after new evidence. If a review uncovers a bug, report it within a read-only task. When repair is in scope, carry its reproduction into the fix. A cleanup after verification requires rerunning the affected checks. Stop repeating a step that yielded no new evidence.

Keep one coordinator. Delegate only bounded, independent questions to available workers. Give them the relevant files, constraints and expected artifact. Keep their edits disjoint and verify findings yourself. A worker completes its assigned step without restarting this workflow.

Carry forward a standing request to use this workflow in the current conversation. Re-evaluate scope for each new task. Never persist a rule, log, knowledge base, commit or publication solely because the workflow ran.

Finish with the result, decisive evidence and meaningful limitations. If blocked, complete independent work and name the smallest unresolved dependency.
