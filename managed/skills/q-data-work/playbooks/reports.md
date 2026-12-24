# Refresh a computational report

First determine whether the user wants to change prose, refresh a table, refit a model or regenerate an export. Preserve the requested boundary across every code cell and downstream step. A render may execute code.

## Find the dependency

1. Inspect the project configuration, active profile, document front matter, included files, parameters and output target. Trace the disputed figure or number to its source rows, transformation, fitted object and cached result. Record the input version that produced it.
2. Check the execution engine, project versus single-file render, freeze and cache settings, working directory and actual dependency tracking. A source file can stay unchanged while a CSV changes. A cached figure can survive a change to its input. If provenance is missing, label it unknown.
3. Identify the first invalid result. Inspect only relevant dependencies. Keep existing seeds, weighting rules, filters, sample and model specifications unless the user changed them. Avoid installing a pipeline framework for an isolated refresh.

## Select the smallest authorized rerun

| Change | Decision | Check |
| --- | --- | --- |
| Caption or layout only | Reuse verified outputs if the rendering path supports it. | Check references and layout in the target format. Confirm numerical results stayed fixed. |
| New responses for descriptive tables | Refresh only the allowed summaries. Preserve fitted objects and report their original cohort. | Reconcile denominators, missingness, group sizes and rounding. Flag stale comparisons. |
| Feature or training data changed | Mark dependent estimates stale. Refit only within authorized scope. | Compare the input window, splits and parameters against the last verified run. |
| Export interrupted after inference | Use [batch recovery](recovery.md) before scheduling any requests. | Match saved outputs to keys, versions and periods. Check for duplicate calls. |

If rendering would refit a protected model, contact an external service or replace unrelated results, isolate the authorized output or explain the blocked step. Keep user-owned configuration intact. For example, changing a title and changing one observation should invalidate different steps. Verify that distinction with a disposable fixture when authorized.

See [Quarto execution](https://quarto.org/docs/projects/code-execution.html), [tar_quarto dependencies](https://docs.ropensci.org/tarchetypes/reference/tar_quarto.html) and [Posit authoring](https://github.com/posit-dev/skills/blob/main/quarto/quarto-authoring/SKILL.md).
