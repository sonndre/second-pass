# What makes a skill worth keeping?

A good skill changes a decision the agent would otherwise get wrong, or makes an expensive decision cheaper to get right. Give that decision a test.

Imagine reviewing a change to a hydropower simulator. Every number on the screen appears somewhere in a published table. The table has two benchmarks. A general instruction to double-check the numbers can still let a mislabeled comparison through. One question exposes the problem.

> For the comparison the reader selected, which two amounts did we subtract, in what order, over which dates?

That question is a candidate for a reusable skill. The exact expected winter amount belongs in a project test. See the [reproduction](06-portfolio-cases.md) for what happened when we deliberately changed a label.

## Decide where the correction belongs

Work down the table until the problem has an owner. Several layers may help, but each should earn its place.

| Recurring mistake | Cheapest durable control | Example |
|---|---|---|
| Two outputs silently use different benchmarks | Make them share one input | Pass one selected comparison to both the chart and the paragraph. |
| A known property can be checked mechanically | Type, constraint, linter or regression test | Check that the amount and label both change when the benchmark changes. |
| A claim needs the running application | Exercise the user action | Switch policies twice and inspect the visible explanation after each switch. |
| Review requires choosing which evidence would settle a claim | Skill | Ask which comparison, unit and time window the claim implies and how to derive it independently. |
| A fact applies to one repository | Local documentation or project instructions | Record the command that replays its ledgers and the inputs it excludes. |
| A preference applies to one task | User request | Use a short caption in this particular report. |

This ordering adapts [Lauren Tan’s account of recurring agent mistakes](https://ai.engineer/code/2026/talks/lauren-tan). A skill can help discover a missing test. Once the project enforces the property, remove the repeated warning if it no longer changes a decision.

## What the evidence supports

[SkillsBench v4](https://arxiv.org/abs/2602.12670v4) compared the same 87 tasks with and without curated skills across 18 model and harness combinations. Mean pass rate went from 33.9% to 50.5%. Gains varied considerably between configurations. The authors also found that focused sets of skills performed well. Those results belong to that task distribution. They tell us little about how often a cleanup skill would delete a useful check here.

[A separate study of repository context files](https://arxiv.org/abs/2602.11988v3) found little general improvement in completion rates and an average inference cost increase above 20%. It studied repository instructions, a different intervention from loading a relevant skill on demand. Putting the whole handbook into every session would be a poor way to test its value.

Our working hypothesis is that a small amount of guidance at a difficult decision point will help. Measure both the outcome and the effort required to reach it. [Chapter 5](05-evaluation.md) explains how to compare a skill to an ordinary run and to a script alone.

## Write the instruction from a mistake

Start with one observed error and one nearby case where the obvious fix would be harmful. Ask a new reviewer what they would need to tell the two apart. The [Agent Skills guidance on authoring](https://agentskills.io/skill-creation/best-practices) recommends mining real work for these details.

| Draft | What the reviewer still has to guess |
|---|---|
| “Remove AI slop.” | What qualifies? Is editing allowed? Would leaving everything alone count as success? |
| “Delete duplicate validation.” | Does another caller send raw data? Is a repeated check protecting a separate boundary? |
| “For a repeated check in the changed lines, trace where each caller establishes the guarantee. Preserve it when a raw input can reach it. If proposing deletion, name the test that exercises the rejected input.” | The reviewer still has to exercise judgment, but the evidence for keeping or removing a check is visible. |

Consider an even smaller case. A comment that restates a variable assignment can be removed when cleanup is requested. A nearby comment explaining why the result is multiplied by 10,000 may be the only record of its unit. A blanket comment ban would lose useful information.

## Review a draft before using it

| Question | A convincing answer |
|---|---|
| When should it run? | One real request and one similar request that belongs elsewhere. |
| What knowledge does it supply? | A decision, exception or failure mode that another capable agent might miss. |
| What may it change? | An explicit boundary that preserves the user’s request and existing edits. |
| What counts as done? | An observable outcome, a valid no-change outcome and a path for missing evidence. |
| Can a check replace part of it? | The repeatable calculation lives in code. The skill explains when the calculation applies. |
| Can we remove it later? | A way to compare with the default workflow and retire redundant instructions. |

Use this as a review aid. A two-line skill can satisfy these questions if it solves one narrow problem. Adding sections to satisfy the table would defeat its purpose.

**Next reading** · [How pstack routes work](02-poteto.md) · [How other engineering skills handle uncertainty](03-engineering-examples.md) · [Authoring worksheet](07-worksheet.md)
