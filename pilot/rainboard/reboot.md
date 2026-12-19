# Can a reboot cause a real tip to be discarded?

[Handbook](index.md) / [Calculate daily totals](totals.md) / [Why UTC?](decision.md)

**Still untested as of 11 November 2026.** The [fair team follow-up](../cases/bible/handoff.md) leaves open whether the logger reuses sequence numbers after a restart. If the same station reuses a number, the [retry rule](../cases/bible/replay.md) could discard a genuine new tip and understate rainfall by 0.2 mm for each discarded tip. See the [calculation](totals.md).

## Suggested bench test

1. Save the raw rows for a known set of tips at one station. Keep the station and sequence numbers visible.
2. Reboot the logger. Trigger fresh tips at that same station and save the raw rows before retry filtering.
3. Compare the new pairs with the earlier pairs. If one repeats for a fresh tip, save both rows and flag the counting rule for review. If none repeat, record the number of tips and restarts tested. A single run cannot rule out later reuse.

Repeat at the other gauge. A number shared by two different gauges is expected because [each station numbers tips independently](../cases/bible/design.md).
