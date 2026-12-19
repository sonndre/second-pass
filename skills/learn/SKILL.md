---
name: learn
description: Turn repeated engineering failures or a postmortem into a targeted regression check, design constraint or local convention. Use for preventing recurrence. Skip isolated preferences and general requests to remember something.
---

# Prevent a repeat

Start from concrete incidents. Which decision was wrong each time, what evidence links the incidents, and what correct behavior must remain possible? Similar symptoms can have different causes.

## Choose one owner

Look for the earliest layer that knows enough to distinguish the failure from a valid exception.

| If the failure arises because… | Consider first |
|---|---|
| Two values can silently disagree | Derive them from the same input or represent the valid combinations directly. |
| A property can be checked mechanically | Use the existing type checker, lint rule or focused regression test closest to that property. |
| The failure spans a state transition | Exercise that transition and the state on the other side. |
| The decision still needs judgment | Record a short local example with a counterexample and a reason. |

Check whether a control already exists. A skipped test may need its selection fixed. Adding another test that also never runs buys nothing. Keep one-off preferences in their original task.

## Make the lesson falsifiable

Name the owner, proposed change and smallest failing example. Include a legitimate neighboring case that must continue to pass. Identify any redundant rule the change would replace and when it could be retired.

A retrospective is advisory. Do not write to other projects, memory, global configuration or skills on the strength of an incident alone. When implementation is requested, demonstrate the failure before changing the responsible layer, then rerun both cases. If recurrence is unproven, say so and identify the next observation that would justify a lasting rule.
