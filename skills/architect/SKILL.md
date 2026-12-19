---
name: architect
description: Design an interface, assign ownership of shared state or plan a migration across components. Use when multiple callers must agree on behavior. If the question is whether to build a feature at all, evaluate its scope first.
---

# Design the boundary

Which fact must stay true even if two callers act at once or one of them stops halfway through? Start there. For a design request, leave the implementation unchanged.

## Follow one change of state

Trace one real operation from caller to storage and back to its observers. Distinguish who may request a change, who commits it and which values can be derived. Identify any path that can bypass the decision.

Sketch the smallest contract a caller needs. Give the inputs, result and meaningful failures. Place each invariant where all its writers can enforce it. A single function can still race if it checks a condition and writes later without protecting the gap.

Compare your proposal with the closest workable alternative. Replay the same awkward case on each. Show the state that remains after a conflict or interruption and what the caller observes. Explain which constraint decides the choice.

## Plan the transition

When changing an existing contract, name the first caller that can move, the last one that still needs the old behavior and a way to detect remaining use. Check whether old and new versions can coexist with the same stored data. Retire the old path only once its consumers have moved.

Give the proposed interface, the ownership decision and a concrete acceptance check. Mark assumptions that could change the design.
