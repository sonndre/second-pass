---
name: benchmark
description: Evaluate a speed, throughput, memory or cost claim, or run a local comparison of two implementations. Use when performance evidence may change a decision. Use a numerical audit for scientific or business comparisons without a performance question.
---

# Measure equivalent work

Write the claim in terms of an operation, input size, baseline, metric and direction. Identify the smallest improvement that would change a decision if known. If the request concerns existing measurements, audit them first. Leave the application unchanged unless optimization is requested.

## Decide which runs count

- Check correctness before timing. Reconcile attempted, completed, failed and skipped units on **both** sides. Compare outputs or a meaningful invariant. A fast partial result can explain the entire gap.
- Match builds, flags, concurrency, data, environment, cache state and measured interval. Separate warm and cold starts. For paired measurements, identify pairs first. Retain failed runs in the report and explain exclusions. Do not silently pair unrelated samples.
- If no fair comparison survives, say which observation is missing. Give the narrowest supported result and a concrete rerun design. A median cannot fix incompatible workloads.

## Measure and explain

For a new run, use the project's harness or a bounded, reproducible local command. Protect real data. Use a monotonic clock for elapsed time. Alternate order across repetitions and report counts, typical values and spread. Check whether reversing order reverses the result. Distinguish repeat measurements of one input from coverage of many inputs.

For positive elapsed times, speedup is baseline time divided by candidate time. Time saved as a fraction is one minus candidate time divided by baseline time. Compare throughput using useful completed units per elapsed time. A ratio of totals and a median of ratios answer different questions.

Report the comparison at the scope actually timed. If the variation can explain the effect, leave the improvement unresolved. When explaining a bottleneck, cite an observed counter or profile from a separate run. A faster component alone does not establish a faster user journey.

Give the conclusion, replay command or data location, raw counts and decisive limitation. Include enough numbers to recompute the claim.
