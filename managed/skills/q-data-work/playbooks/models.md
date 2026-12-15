# Train and evaluate

Use the [evaluation reference](../references/evaluation.md) for leakage, inference, AI labels and comparison controls. For a specific modeling decision, follow [statistical analysis](statistics.md), [machine learning](machine-learning.md) or [deep learning](deep-learning.md). Use [experiment tracking](experiments.md) when comparing runs.

## Set the decision

1. Separate a descriptive refresh, scoring a frozen model, fitting a candidate and promoting it. Perform only the requested stages. Preserve approved weights, settings, manual definitions and delivered periods.
2. Trace training sources and dates to the approved inputs. Check the prediction cutoff, feature availability, entity overlap and label maturity. Freeze eligible IDs, splits, baseline, metric and budget before fitting. Fit preprocessing inside each training split.
3. For a statistical claim, check the estimand, assumptions, missing data, effect size and uncertainty. Label exploratory analyses. For AI labels, test valid classes, abstentions, ambiguous inputs and near misses against reviewed examples.

## Measure the tradeoff

1. Reconcile eligible, excluded, matched and unmatched cases by reason. Compare paired predictions on common cases. Show coverage over the original eligible population for each method.
2. Check a costly error class and a meaningful slice. Recompute a key metric from raw outcomes. Retain regressions, run settings and relevant variability.

**Example**

A baseline gets 90 of 100 correct. A candidate gets 88 of 90 correct and abstains on ten. The baseline got 84 of those same 90 correct. The candidate gains four correct answers on shared cases and covers 90% of eligible cases. Count abstentions as errors only if the scoring rule requires it.

Stop at the agreed decision or budget. If evaluation cases guided tuning, label those results exploratory. Withhold a claim of improvement when leakage, selection or incomparable coverage could explain the gain. Keep experiments separate from production.
