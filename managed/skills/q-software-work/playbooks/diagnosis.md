# Investigate a failure or fix a bug

## Locate the first divergence

Start with the affected version, input and expected outcome. Compare a failing case with a nearby success. Trace the same request or record from entry to the consumer. Locate the last correct observation and the first incorrect one. Check whether a stale cache, wrong build or misleading test double could explain the symptom.

Choose an observation that separates plausible causes. For example, when an item disappears after restart, compare its stored identity with the identity requested on reload. An absent write and a mismatched lookup call for different fixes.

If attempts stall, test the assumption they share before another patch. When useful and permitted, split independent hypotheses or noisy logs among investigators. Ask each for a distinguishing observation and a source location. Keep dependent fixes with one owner.

For diagnosis alone, stop with the evidence, remaining uncertainty and next discriminating check. If reproduction is unavailable, bound the claim to the paths and versions inspected.

## Correct an authorized defect

Reduce the failure to a check that exposes the original symptom. Fix the first violated contract at its owner. For recurring defects, consider a single source of truth, a type that excludes invalid states or a guard at the input boundary. Keep larger redesigns outside a small fix.

Show the check detects the old failure for the expected reason. Repeat it on the corrected version, then confirm a valid neighboring case still works through the affected consumer. If the original case still fails, revisit the diagnosis before extending the patch.
