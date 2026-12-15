# Develop, refactor or optimize

## Establish the impact

Trace the proposed change from its owner to the consumers that could observe a difference. Include indirect use through defaults, generated clients or stored values when relevant. For each exposed boundary, identify the intended difference or the guarantee to preserve. Stop expanding the search when remaining callers share an already checked contract and have no distinct risk.

Challenge the assumption behind the most consequential guarantee in a controlled case. If the UI hides an unavailable action, check how the underlying operation handles a caller without permission. Verify both the denial and the absence of unintended state changes. Include an allowed case to catch a guard that rejects everyone.

Keep coupled edits together. For permitted parallel edits, separate ownership by interface and agree on the check that exercises both sides after integration.

## Add a feature

If a design choice depends on an observable difference, identify the smallest experiment that could change the choice. For example, replay a delayed response against one control to compare a disabled button with a cancellable request. Within an authorized implementation use an isolated prototype with synthetic data. Define what would disqualify each option and keep prototype dependencies out of the delivered change. In planning, describe the test and the unresolved question.

Choose a representative user journey and the smallest complete path through the existing system. Define what a consumer should observe on success and on a likely failure. Consider removing a redundant step before adding another layer. Exercise the new path and a protected existing path, including the previous default when new options are absent. Finish when the requested journey works at the target surface and relevant failure handling preserves the contract.

## Refactor

Capture representative outputs, errors and observable side effects before moving responsibilities. Compare both versions on the same cases. Normalize only differences known to be irrelevant to consumers. A change in ordering may affect pagination even when the returned items match. Resolve unexplained differences before claiming equivalence. Treat a newly discovered behavior change as a separate decision if it falls outside scope.

## Improve performance

Use [runtime performance](performance.md) for a comparable baseline. For example, batching reads should reduce round trips while preserving item order and partial failure reporting. Measure the mechanism and the end user outcome. Check any cost shifted elsewhere, such as higher peak memory.
