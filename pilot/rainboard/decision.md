# Why the chart uses UTC

[Handbook](index.md) / [Calculate daily totals](totals.md) / [Reboot test](reboot.md)

**2 November 2026.** The [original plan](../cases/bible/design.md) kept timestamps in UTC but grouped readings by the school's calendar day to match the timetable.

**4 November.** The [bench replay](../cases/bible/replay.md) exposed a problem. The display laptops used different local time zones and assigned the same tips to different days. A viewer's laptop clock could change the chart.

**8 November.** The [fair team](../cases/bible/handoff.md) replaced the school-clock rule with UTC calendar days for both gauges. Both screens can now use the date in each logged timestamp without converting it to local time. See the [midnight example](totals.md).

**11 November.** A visitor proposed starting the day at 06:00 to keep overnight storms together. The [follow-up](../cases/bible/handoff.md) records this as a suggestion only. The UTC midnight boundary still applies.
