# Could a change in the sample explain the difference?

## Match the denominator to the question

A bill per kWh weights session prices by energy consumed. An average session price gives each session equal weight. Write down which question is being answered. Check what failed, dropped out or never reached the denominator.

For success rates, compare within relevant groups as well as overall. Keep each series' within-group rates fixed and apply the same trial shares to both. If the choice of weights affects the recommendation, report the target population that would justify each choice. Group adjustment alone cannot establish causation.

### Optional count comparison

Run [mix_check.py](../scripts/mix_check.py) on a UTF-8 CSV with one aggregate row per selected series and stratum. Each stratum must occur on both sides with positive integer trials and integer successes from zero through the trial count. Column names are configurable. The script checks row width throughout, then ignores unselected series.

```csv
reader,label_condition,photos,correct_reads
baseline,clean,100,90
baseline,worn,300,180
revised,clean,300,264
revised,worn,100,56
```

From the skill directory, with this example saved as `run_log.csv`, run

```sh
python -B scripts/mix_check.py run_log.csv --series reader --stratum label_condition --successes correct_reads --trials photos --left revised --right baseline
```

The JSON shows a **12.5 percentage point** observed gain. Clean labels rose from 25% to 75% of the sample. At the revised mix, baseline performance is 0.75 × 90% + 0.25 × 60% = 82.5%. The revised reader's 80% trails by 2.5 points. At the baseline mix it trails by 3.5 points. The helper uses exact fractions until converting percentages and differences to JSON numbers.

## How uncertain is the recommendation?

Identify the independent unit before counting observations. Repeated measurements from one site or adjacent hours in a time series can move together. If policies face the same scenarios, preserve those pairs when estimating their differences. Where appropriate, resample independent sites or time blocks and document the resampling unit, block length, seed, repetitions and interval method.

Separate variability across random seeds from uncertainty across observed cases. Compare the range of plausible differences with the smallest change that would matter. Report if that range spans a reversal. When only aggregates are available, state which pairing, dependence or selection effects they cannot reveal. The helper computes descriptive comparisons only.
