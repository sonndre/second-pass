---
name: investigate
description: Diagnose why a bug, regression or intermittent failure occurs. Use when explanations compete or a fix failed. For a simple check that an outcome works, verify it directly.
---

# Isolate the cause

A diagnosis should predict when the symptom disappears. Keep source files unchanged for a diagnosis request. If the user also wants a fix, carry the reproduction through the repair.

## Find the first wrong observation

1. Pin the build, input, settings and starting state. Reproduce through the reported interface where possible. Record what should have happened and why. If the symptom is intermittent, count attempts and failures.
2. Find the closest working example. Trace both from input to outcome until their states first diverge in a way the contract cannot explain. Inspect the boundary immediately before that point.
3. Choose a cheap test whose outcomes distinguish the leading explanations. State the prediction first. Change one variable, restore the starting state between runs and check the control. If the result disagrees, discard the explanation and move upstream.

If two fixes fail the same check, ask what both assumed. Test any shared assumption before trying another fix. If they share none, revisit the first divergence.

If restarting fixes a repeated request, reproduce the failure with the reused client and existing data. Change only the client. Restore the failing state, then change only the data. Compare each run with the original failure.

## Stop at the supported conclusion

Report the smallest reproducer, the first divergence and how it causes the symptom. Cite the responsible code or data. Distinguish a trigger from its cause. If the evidence supports multiple explanations, give the next discriminating experiment and the missing input.

When repairing, put a regression check at the boundary that allowed the error. Replay the original failure and the working case. If a workaround only moves a threshold, exercise the new boundary before calling it fixed.
