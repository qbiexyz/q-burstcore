# Correct values and deliver Excel or CSV

Use the relevant section and the [change safeguards](../references/changes.md) for source freshness, sampling and preservation.

## Derive the exact change

1. From the latest authoritative source, map each rule to row keys, duplicate occurrences and allowed fields. Count hits, overlaps, conflicts, missing matches and already-correct values. Separate matched rows from cells that actually need edits. Preserve source labels when matching aliases.
2. Trace the approved formula, units, rounding stage and treatment of blanks through boundary cases. Two amounts of 1.005 rounded half up to cents give 2.02 when rounded separately and 2.01 when summed first. Quantify the affected rows if the project leaves the choice open.
3. Reuse a small verification script when practical and permitted. Derive expected values from original inputs with exact decimal or integer arithmetic. Verify the script on a hand-worked case. Keep it independent of the transformation under test. For weighting, reconcile sampled keys, copies and exclusions against the actual project settings.
4. For authorized edits, compare the complete expected and actual change sets by location, old value and new value. Check untouched fields, types, order and missingness separately. Hold conflicting cells until precedence is settled.

## Choose the comparison

Match a stable key and occurrence to find changed values. Compare the sequence separately when order matters. Without keys, compare by position if fixed, or count copies of each whole row if reordering is allowed. A swap can pass a keyed comparison. Replacing one duplicate with another can pass a set comparison. Neither proves a formula or format survived. See [Pointblank's comparison modes](https://posit-dev.github.io/pointblank/reference/compare.html).

## Check the consumer

- For **Excel**, reopen through the downstream importer when available. Check the expected sheet, header, dimensions and last record. A reader using stale worksheet dimensions can miss populated rows. Verify relevant formulas, calculated results and protected workbook features separately.
- For **CSV**, parse with the recipient's dialect and types. Check quoted delimiters, embedded newlines, text IDs such as `0007`, blank prices and numeric zeros. Reconcile logical records and control totals.

Stage consequential replacements, verify source freshness again and read back the final destination. Stop publication on unexpected changes or failed required checks. If the consumer is unavailable, identify the compatible reader used and leave product acceptance unconfirmed.
