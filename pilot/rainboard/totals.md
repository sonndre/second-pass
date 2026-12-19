# From gauge tips to daily rainfall

[Handbook](index.md) / [Why UTC?](decision.md) / [Reboot test](reboot.md)

1. Read the station, sequence number and UTC timestamp from each row. Each tip represents **0.2 mm** at either gauge. [Logger design, 2 November](../cases/bible/design.md)
2. Count each `(station, sequence number)` pair once across the input, before grouping by day. The two gauges assign numbers independently, so matching numbers at different stations both count. [Bench replay, 4 November](../cases/bible/replay.md) and [logger design](../cases/bible/design.md)
3. Group the remaining tips by station and UTC calendar date. Exactly 00:00:00 UTC starts the new day. Multiply each group's count by 0.2 mm, keep the stations separate and label the chart **UTC**. [Fair team decision, 8 November](../cases/bible/handoff.md)

## Check the four-row replay

In the [replay table](../cases/bible/replay.md), the second yard 17 is a retry. Roof 17 is a different tip. Yard 18 lands exactly at midnight, so it opens the next day.

| UTC date | Station | Sequence counted | Rainfall |
| --- | --- | --- | --- |
| 2026-11-03 | yard | 17 | 0.2 mm |
| 2026-11-03 | roof | 17 | 0.2 mm |
| 2026-11-04 | yard | 18 | 0.2 mm |

Three tips survive. The replay gives no roof reading for 4 November. It does not establish how the display should show a missing reading.

Before relying on the same counting rule after a restart, [test whether the logger reuses numbers](reboot.md).
