# Recover an interrupted batch

Use the [repeatable run safeguards](../references/changes.md) when results, settings or source versions may have changed.

## Establish what finished

1. Check live workers, output timestamps and the latest durable checkpoint. A final log line identifies a recorded step. Verify whether a worker still owns the batch before starting another.
2. Reconstruct expected units by stable key and period. Match source, rules, code, model and parameters to the run. Isolate incompatible outputs. Check schema, completeness, duplicate keys and result validity even for files marked complete.
3. Reconcile each unit against saved responses, cache entries, request IDs and destination state. Track attempts and billing separately. Distinguish verified results, intentional skips, confirmed pending work and unknown outcomes. A timeout after submission leaves the outcome unknown.

## Resume only within scope

- Recover valid existing results first. If raw predictions survived an export failure, rebuild only the authorized downstream output from those predictions. Preserve the original run settings.
- Assign retries to one owner. Exclude completed periods, already applied weights, paid requests and unresolved submissions from automatic retries. Check provider or destination records before considering any resubmission. New paid work requires explicit authorization.
- Keep unknown outcomes isolated while processing independent authorized units. If safe continuation depends on missing evidence, report the exact keys and the smallest check that could resolve them.

**Example**

Of 100 expected units, 92 have valid results, five were never submitted and three timed out after submission. Five are confirmed unsent. Without authority for paid requests, zero new submissions are authorized. The three uncertain calls need reconciliation, even if a retry budget exists. Check billing evidence separately.

Reconcile every expected key to one outcome. Verify the combined output for gaps, duplicate effects and protected periods. Report recovered, newly processed, skipped, failed and unresolved counts separately. Claim completion only when all required units are verified.

When asked to pause, stop scheduling new work you control. Reconcile outstanding requests without assuming cancellation. Leave a concise pickup note with the last verified unit, unresolved IDs, live owners, next safe action and any authority still needed. Keep it in chat unless saving is explicitly authorized.
