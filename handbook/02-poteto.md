# What Lauren Tan’s skills actually do

A useful way to read these repositories is to follow a single decision. **What would cause a reviewer to withdraw a finding?** A cleanup suggestion, a reproduced defect and a path nobody could exercise deserve different answers. Lauren Tan’s examples make those distinctions concrete.

## What the sources establish

In the [pstack introduction](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/README.md#L1-L11), Tan describes using these skills at Cursor. The [AI Engineer summary of her talk](https://ai.engineer/code/2026/talks/lauren-tan) explains her preference for architecture, types and automated checks when they can enforce a rule. She reserves instructions for work that needs judgment. That is a practitioner’s account. These sources give us no controlled estimate of how many defects the skills catch or how often they flag correct code.

The [verification example](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/README.md) is a separate, deliberately fictional desktop application called Atlas. Its author omitted the driver. We can study its test design and evidence requirements. We cannot run Atlas from this repository or infer that a particular check passed.

## Follow a change through pstack

[Poteto mode](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/poteto-mode/SKILL.md#L13-L41) acts as a dispatcher. A task selects a [playbook](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/poteto-mode/SKILL.md#L106-L110). Decisions inside that task can trigger narrower guidance. A bug fix that later produces a performance claim needs two distinct kinds of evidence.

| Decision | What changes once the skill applies |
|---|---|
| Can I explain this bug? | The [bug fix playbook](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/poteto-mode/playbooks/bug-fix.md#L5-L11) calls for a reproduction on the affected interface, a test that separates competing explanations, and another run of the original reproduction after the fix. |
| Is this addition necessary? | [Subtract before you add](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/principle-subtract-before-you-add/SKILL.md#L9-L18) prompts a search for dead branches, stale instructions and redundant checks before introducing another layer. |
| Can I claim this is faster? | The [benchmark checklist](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/benchmark-checklist/SKILL.md#L13-L33) asks whether both runs completed equivalent work, whether errors were counted, and whether the difference exceeds normal variation. An early return can look impressively fast. |
| Will we keep making this mistake? | [Encode lessons in structure](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) favors a reproducible check for a recurring, machine-detectable error. Where judgment remains essential, record one example that distinguishes the cases. |

Each row has a reason to open a file. A spelling correction can skip all four. The more skills a repository accumulates, the more useful it becomes to test whether ordinary requests still take the short route.

## Keep cleanup separate from defect reports

Poteto mode calls [`deslop`](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/cursor-team-kit/skills/deslop/SKILL.md) from **cursor-team-kit**, a separate plugin. This short instruction reviews changes relative to `main` for local inconsistencies such as awkward nesting or casts that suppress type errors. It leaves judgment to the reviewer. It supplies no executable detector for the origin of code.

Consider a proposed deletion of a second range check. Trace which callers can reach it. An internal function might only receive values from a validated constructor. A CSV import might also pass raw values to that function. [Boundary discipline](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/principle-boundary-discipline/SKILL.md) makes this a question about where the program first establishes the guarantee. For the local toolkit, keep the check if the assumption is uncertain. Test a malformed row before accepting a cleanup that could change the importer’s behavior.

[`interrogate`](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/interrogate/SKILL.md#L9-L31) has a different job. It reports findings and leaves repairs for a separate task. It borrows [arena’s isolated workspaces](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/arena/SKILL.md#L11-L24) so reviewers can probe the same change independently, including uncommitted edits. Each reviewer supplies the command, observed result and expected behavior. The lead repeats the experiment, checks whether the outcome violates the user’s intent, combines duplicates and records why other claims were discarded.

This filters two common false alarms. A command can fail because a dependency is missing. A command can also succeed in demonstrating behavior the product deliberately supports. Neither observation proves a defect. A blocked reproduction can still matter. Record the coverage gap separately so a reader can distinguish an untested path from one that passed.

## A worked trace through Atlas

Suppose a user submits a second message while a cloud conversation is still being created. The following is a **reading of the example’s test design**.

1. Check the running build and target instance using the [verification entry point](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/.cursor/skills/verify-atlas/SKILL.md#L82-L100). A recording from an older build cannot establish the new behavior.
2. Follow the [queue instructions](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/.cursor/skills/verify-atlas/references/features/follow-ups.md#L12-L33). Submit the second message while the first turn is still running. Observe it in the queue before that turn ends.
3. Consult the [journey across features](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/.cursor/skills/verify-atlas/references/features/multi-surface-journeys.md#L12-L16). The client can assign a temporary conversation ID that the server replaces. Exercise that transition and check for exactly one copy of the follow-up in the final conversation.
4. Use [transcript identifiers and roles](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/.cursor/skills/verify-atlas/references/features/transcript.md#L30-L34) to distinguish the user’s message from an assistant echo. If ID replacement never occurred, report that limitation under the [coverage rules](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/.cursor/skills/verify-atlas/references/features/README.md#L19-L26).

A screenshot of the queue would satisfy step two even if the application later lost the message. Step three supplies the condition that makes this case worth keeping.

## Applying this to the winter study

For [the hydropower winter study](https://github.com/sonndre/norwegian-hydropower/blob/e9332e5014a8817f4104b471b1d1f9caecdd3442/results/winter/summary.md#L5-L21), the equivalent transition is switching the chart’s comparison from Fixed to Mean. Check that Scenario’s gross sales gap moves from −11,250.34 NOK to −4,506.60 NOK. Read both the chart and the accompanying explanation. The forecast score improvement of 11.4% still refers to Mean. A valid number beside the wrong benchmark is a useful failure case.

Keep that example with the project. The reusable skill only needs to ask which user action changes the comparison, which output must change and which reference stays fixed. Leave [Cursor’s model choices and worker configuration](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/skills/poteto-mode/SKILL.md#L84-L100) to the host. A reviewer can repeat a test locally without claiming a second model reviewed it.
