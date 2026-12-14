# Data edits and repeatable runs

## Bound the change

- Identify the latest user-edited source, including manual edits since planning. Preserve it unless replacement is requested. If a saved copy may lag an open workbook, establish which version is authoritative before replacing it.
- Define allowed rows, columns, sheets and incidental changes. Use stable keys plus occurrence or position for duplicates. Matching aliases are search aids, never implicit renames. Resolve precedence, overlaps and zero denominators with a worked example when they matter.
- Preserve type and precision. Follow the project's units, decimal arithmetic, rounding stage and missing-value semantics. For sampling, preserve the actual eligible set, ordering, grouping, seed and generator. Reconcile original, copied and excluded counts separately.

## Prevent duplicate effects

Check source, settings, model and output versions before reusing a checkpoint. Separate attempted, skipped, cached, failed, completed and billable work. A task count alone cannot establish the number of external calls. Recover compatible, verified results first. Resume only outstanding authorized work. Do not silently mix runs, double-apply weights, repeat paid calls or recompute delivered periods. If an operation cannot safely resume, stop that part and explain the smallest safe recovery.

## Verify both sides

For consequential replacements, stage the result separately and check the source has not changed before publishing. Compare intended vs actual changed cells or keys, unmatched rows, totals, order, untouched fields and missing-value counts. A file hash detects identity, not which cells changed. Compare unchanged fields directly when the task promises preservation.

For CSV preserve delimiter, encoding, quoting semantics and leading zeros. For workbooks check formulas, manual annotations, formatting, validation, filters, chart links and sheet order where exposed to change. Distinguish formula text from recalculated values. Test the next reader's sheet, header, dimensions and type expectations. Report what could not be checked. Keep a safe recovery path for risky writes.
