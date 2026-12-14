# Inspect or change a database

Use the [SQL safeguards](../references/sql.md) for backend-specific access, plans and transaction behavior. Perform ordinary authorized inspection yourself. Keep executable queries out of discussion replies.

## Inspect a discrepancy

1. Confirm the actual connection target, schema or attached file, role and snapshot. Check whether read-only access is enforced. Keep sensitive values out of evidence when aggregate counts suffice.
2. Locate the narrowest relevant partition or key range. Estimate scan and lock impact before expanding. Stop an unsafe operation and use available metadata or a bounded check. State which population it covers.
3. Reproduce filters in stages. Count rows, distinct entities, nulls and totals after each restriction. Compare sources on a consistent snapshot or watermark. Recheck the first divergent group.
4. For missing matches, inspect nulls on both sides. A single null in a SQL `NOT IN` subquery can hide every unmatched non-null key. Cross-check with an anti-join and count missing identifiers separately.

Finish inspection with the cause, affected scope and remaining uncertainty. A discrepancy grants no repair authority.

## For an expressly authorized change

1. Preview exact keys, current values, expected differences and protected controls. Check dependent effects such as cascades and triggers.
2. Use a reversible boundary where supported. Match expected source versions or prior values to catch concurrent edits. Reconcile actual differences and controls before committing. Roll back on drift where possible.
3. Read back committed values from a fresh view of the intended target. If the connection drops during commit, establish the durable state before any retry. Hold unresolved keys when that evidence is unavailable.
