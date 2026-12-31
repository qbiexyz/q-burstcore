---
name: q-data-work
description: Reconcile tables, SQL, Excel or CSV, check OCR and extraction, recover batches, audit QMD, statistics, ML or neural networks. Skip definitions and simple arithmetic.
metadata:
  short-description: Data checks, SQL, reports, statistics and model runs
---

# Q Data Work

Establish the authoritative input and what one record represents. Trace ambiguous rules through one record and count their impact. Preserve blanks, duplicates and order unless a change was requested.

## Choose the first uncertain step

- [Explore data and reconcile tables](playbooks/explore.md) for unfamiliar sources, joins or unexplained totals.
- [Verify extracted records](playbooks/extraction.md) for scraped lists, PDFs, OCR, transcripts or schema drift.
- [Correct values and deliver Excel or CSV](playbooks/files.md) for scoped edits, weighting, exports or reader failures.
- [Inspect or change a database](playbooks/database.md) for SQL access, query cost and committed state.
- [Refresh a QMD or analytical report](playbooks/reports.md) for changed inputs, frozen output or selective reruns.
- [Statistical analysis](playbooks/statistics.md) for descriptive summaries, inference, regression, SEM and longitudinal designs.
- [Model evaluation](playbooks/models.md) for scope, prediction coverage, baseline comparisons and AI labels.
- [Machine learning](playbooks/machine-learning.md) for features, splits, tuning, thresholds and interpretation.
- [Deep learning](playbooks/deep-learning.md) for neural architectures, training, inference, debugging and checkpoint recovery.
- [Experiment tracking](playbooks/experiments.md) for iterative optimization, run provenance and reproducibility.
- [Recover an interrupted batch](playbooks/recovery.md) for partial outputs, retries and uncertain charges.

## Check the result

For exact changes, query boundaries or prediction metrics use [edit safeguards](references/changes.md), [SQL](references/sql.md) or [evaluation](references/evaluation.md) as needed. Check identities and multiplicity before totals. Derive expected changes independently, read back the output and check protected content separately. Refresh stale evidence.

Let the workbook or chart producer handle rendering. Verify the numbers behind the visible result. Send runtime failures to engineering and published claims to research. Keep one writer and one retry owner per shared batch. When review is warranted, give the same inputs and rules before revealing proposed totals. Report material discrepancies and limits.
