# Analyze a sample or fitted model

## Choose the estimand and scope

Name the quantity of interest, population, independent sampling unit, comparison and time window. Check variable codes, reference groups, weighting, clustering, missing-value conventions and any paired observations before choosing a method.

For a descriptive refresh, use the agreed cohort and definitions. Report valid denominators and exclusions by measure. Preserve supplied model estimates and specifications. If changing variable order, reorder both axes of a correlation matrix and verify symmetry and labels. A descriptive update alone grants no refit.

## Match the method to the data

- **Regression.** Match the outcome scale, link and exposure period. Check nonlinearity, dependence, influential observations and sparse categories as relevant. Explain the reported contrast in outcome units. A conditional odds ratio and a change in probability answer different questions.
- **Structural equation modeling (SEM).** Confirm indicator direction, factor scaling, identification and estimator choice for continuous or ordered indicators. Inspect convergence, inadmissible estimates, residuals and global fit together. Check whether a change suggested by a modification index has theoretical support. Label post hoc changes exploratory.
- **Repeated measures.** Verify person and wave IDs, actual spacing, time origin, attrition and within-person dependence. In a growth model align slope loadings with elapsed time. Separate between-person differences from within-person change.
- **Comparability.** Before comparing latent means, assess whether the measurement model supports that comparison across groups or waves. Consider the factor pattern, loading and intercept or threshold constraints appropriate to the estimator. Report any partial invariance and its justification.

## Check the conclusion

State how missingness was handled and which assumptions support it. Compare alternative assumptions where they could reverse the result. Report effect sizes, intervals, effective sample sizes, multiple comparisons and relevant diagnostics. Keep causal claims within the design.

For example, a two-wave mean difference computed on all available respondents may reflect attrition. Compare the same individuals across both waves and describe who leaves. That paired contrast still targets the observed pairs.

For multi-group syntax and constraints, see the [lavaan example](https://lavaan.ugent.be/tutorial/groups.html).
