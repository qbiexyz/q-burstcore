# Explore data and reconcile tables

## Size the question

1. Find the source version, data dictionary and existing report logic. State what one row represents and how the metric counts it. Identify the time zone, window boundaries, units and denominator.
2. Inspect schema, encoding and a few boundary records. Measure relevant missing values, parsing failures, duplicates, outliers and coverage gaps by period or source. A sample supports a hypothesis. Use full checks for file-wide claims or state the coverage limit.
3. Separate eligibility, sampling and action. If a shopper buys one qualifying item and two others, an item rule touches one line and a shopper rule touches three. Count affected shoppers, invoices and lines under each plausible rule before asking about an unresolved business choice.

## Reconcile a chain of joins

1. Record counts, distinct keys and control totals on each side at the intended grain. Check null keys and collisions introduced by normalization. Retain original labels.
2. For each join, check expected cardinality and key multiplicities. Predict expansion from matching pairs per key. Count unmatched keys and rows in both directions. Check filters that drop unmatched records after a left join.
3. Reconcile measures at their own grain after each step. Trace the first divergence back to raw records. Aggregate or allocate only under an established rule.

**Counterexample**

Orders A, B and C total 20, 60 and 20 respectively. Detail keys are A, A, B and E. An inner join still gives three rows totaling 100 in order amounts. A doubled, C vanished and E has no order.

Finish when each discrepancy is explained or explicitly bounded. Hold affected conclusions if unresolved grain, missing coverage or row expansion could change the decision. Keep valid findings from unaffected groups.
