# Check saved credit-spread predictions against simple baselines

Use Team Submartingale’s [2019 test predictions](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/PRED_TEST_BART.csv) to reproduce a score and ask whether a simpler rule did better. The test file pairs actual and predicted credit spreads from the team’s Bayesian additive regression trees (BART) experiment.

From the cloned repository, run the script with Python 3. It reads the existing CSV locally and uses Python’s standard library.

```sh
python3 lessons/evaluate-bart/evaluate.py
```

The script uses the same 1,825 consecutive comparisons for all four results. Each level error is expressed in the CSV’s spread units.

| Question | Saved BART predictions | Simple baseline |
| --- | ---: | ---: |
| How close was each level, on average? Lower mean absolute error is better. | 0.020202 | 0.015129 using the previous observed level |
| How often did the change agree on rise versus no rise? Higher agreement is better. | 912/1,825 (50.0%) | 1,122/1,825 (61.5%) by always saying no rise |

For the level comparison, take the absolute difference between the current observation and the estimate. The baseline uses the preceding observed level as its estimate. For the direction comparison, compare changes **within** the observed and predicted series. A tie counts as no rise in either series. The directional baseline always chooses no rise, so its score equals the share of observed changes that were flat or down.

The baselines scored better on their respective measures in this saved historical test file. The exercise evaluates the archived outputs as provided. The [historical report](https://github.com/israeldi/IAQF_Repo/blob/aaac6f6d59bee4c127118e1e24266370c2064cd1/IAQF_Umich_Report.pdf) explains the original comparison and model design.

Try changing your own scoring copy to report rising, falling, and flat changes separately. Compare those counts with the single no-rise total before deciding which score answers your question.

[Follow updates to this exercise in an Atom reader](https://github.com/israeldi/IAQF_Repo/commits/master/lessons/evaluate-bart.atom).
