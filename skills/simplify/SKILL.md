---
name: simplify
description: Compare designs before implementation and challenge unnecessary abstractions, frameworks or migrations. Use for questions about the smallest viable approach. For cleanup of an existing diff, use a patch review instead.
---

# Choose the smallest design that works

Start with the outcome and the constraints the user actually gave. A design question calls for a recommendation. Leave implementation for a request that includes it.

## Test the premise

Identify the current path from input to result. Find the closest existing interface and one real caller. Ask what breaks if the proposed new layer never exists. If the caller already gets the required behavior, show how and stop.

Compare the most direct change with the strongest plausible alternative under the same criteria. Trace one ordinary input and the edge case most likely to invalidate the smaller option. Focus on the information each design must retain, who owns it and what each caller would need to understand.

Two reports can share arithmetic while requiring different observation cutoffs. Combining the calculations is safe only when the caller can still express both cutoffs. Conversely, a hypothetical third report alone gives little reason to introduce a registry.

## Recommend a concrete change

Name the existing path to keep, the smallest addition or deletion, and the constraint that decides the choice. Include a check that would falsify the recommendation and a concrete reason to revisit it later.

When a replacement is warranted, identify callers that must migrate and the condition for removing the old path. Preserve compatibility where a real consumer depends on it. If a missing fact would change the choice, state how the recommendation depends on it.
