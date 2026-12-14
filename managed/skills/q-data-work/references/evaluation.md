# Predictive and statistical evidence

Identify the target, observation unit, prediction time, allowed training sources and excluded periods. Separate descriptive updates from refitting. Preserve approved weights, model settings and manual definitions unless changing them is in scope.

- Split before fitting preprocessing. Use time-ordered evaluation for future periods and group related entities when overlap would leak information. Verify features were available at prediction time. Distinguish tuning data from untouched evaluation data. Label reused test results as exploratory.
- Compare against an appropriate baseline on the same eligible examples. Freeze the split, scoring definitions and workload. Change one factor when attributing gains, account for run-to-run variation, and preserve a regression check. Stop at the agreed decision or budget. Report regressions and limits as well as gains.
- Show denominators, coverage, unmatched and excluded cohorts. Check rare classes, error costs and meaningful slices. For extraction and AI labels define valid outputs, unknown and no-match behavior. Check representative labeled cases, including near misses. Formatting and confidence are not accuracy measurements.
- Record versions, rules, seeds and material nondeterminism. Keep experiments apart from production models. Do not promote a candidate, refit a model or rerun a delivered month merely to update a report.
- For inference check assumptions, measurement and selection, missingness, effect size, uncertainty and multiplicity where relevant. Distinguish association, prediction and causal inference. Good fit is insufficient grounds for a new path or causal interpretation. Separate prespecified and exploratory changes and retain negative findings.
