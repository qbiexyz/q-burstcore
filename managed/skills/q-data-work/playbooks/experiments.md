# Compare experimental runs

Use this for repeated experiments or a disputed gain. Keep the existing project tracker if present. A one-off analysis can report run details in chat. Uploads to external trackers, paid compute, publishing and promotion require their own applicable authority.

## Record the baseline

Identify the data revision, eligible cohort and split, feature or label version, code revision and local differences, environment, seed, model initialization, hyperparameters, score definition and compute budget. Use an existing identifier or a safe fingerprint for sensitive inputs. Keep raw private records and credentials out of logs.

## Improve one decision at a time

1. Choose the target metric, minimum useful gain, unacceptable regressions and stopping rule before comparing candidates. Hold out final evaluation data.
2. Name the hypothesis and a diagnostic that could refute it. Change one factor when attributing an improvement. If several factors change, label the result as a comparison of configurations.
3. Record the run ID, parent, changed setting, validation score, coverage, elapsed time, cost, failed attempts and checkpoint location as relevant. Pair seeds or splits when possible. Report spread and the number of runs when variation matters.
4. Keep the simplest configuration that meets the goal. Stop at the agreed gain, cost limit or lack of discriminating evidence. Include failed or inconclusive attempts in the decision.

For example, a model cuts validation error by 2% but takes twice as long to score. If the allowed latency increase is 10%, keep the baseline unless the constraint changes.

## Reproduce the selected result

Reload the chosen artifact and transforms in a clean authorized context. Check a frozen input and recompute a metric from predictions. Explain remaining nondeterminism or missing state. Separate a promising validation run from a final holdout result and a production decision. For interrupted jobs see [batch recovery](recovery.md).
