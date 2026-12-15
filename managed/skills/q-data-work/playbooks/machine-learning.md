# Build a defensible prediction pipeline

Use [model evaluation](models.md) for the authorized stage, coverage and acceptance criteria. Start from the information available at the actual prediction time.

## Choose the split by deployment

| Intended use | Validation design | Typical leak |
| --- | --- | --- |
| Predict a later period | Rolling or expanding windows, with a gap when labels arrive late | Features revised after the cutoff |
| Score unseen customers or products | Hold out entire entities or related groups | Different rows for the same entity in both splits |
| Predict future outcomes for new entities | Enforce the time boundary and entity constraint together | A group-only split trained on future data |
| Score exchangeable independent rows | Random or stratified folds if justified | Duplicates or augmented copies crossing folds |

For a one-month-ahead forecast, reconstruct each feature as it stood at each historical forecast origin. A monthly total published later is unavailable even if its period label precedes the forecast.

## Fit, tune and explain

1. Establish a simple baseline such as a seasonal forecast, regularized model or majority rule. Compare under a consistent scoring and coverage policy.
2. Fit imputers, encoders, scalers, feature selection and resampling inside training folds. Produce target-derived encodings out of fold with the same grouping and time restrictions. Test missing values and unseen categories.
3. Select parameters, calibration and thresholds on validation data. Match the objective to error costs and class prevalence. If the evaluation must estimate the whole selection procedure, use an untouched holdout or appropriate nested validation.
4. Freeze transforms and parameters before final scoring. Verify schema, feature order, units, class mapping and predictions after loading the saved pipeline. Compare errors on shared cases and inspect rare classes separately.

For feature attribution, state the predicted quantity, reference data and dependence between inputs. Correlated predictors can redistribute importance. Avoid turning attribution into a causal claim.

See [scikit-learn cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) for splitter assumptions.
