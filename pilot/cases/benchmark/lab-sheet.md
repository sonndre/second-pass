# Tile renderer timing lab

Each row times one render. A complete courtyard frame has 40 tiles and a complete skyline frame has 400. The tile counter is our only completeness check. A faster incomplete render doesn't count.

Pair the old and new builds by scene and trial. Each scene starts with a warm-up. Score only complete pairs from the measured phase. Record any exclusions.

For each scene, report the median of the paired speedups (old elapsed time divided by new elapsed time). Compare the result with the poster threshold before rounding.
