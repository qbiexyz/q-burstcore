# Verify extracted records against their source

Choose a representative document or page and one that could fail silently. Agree on the unit and expected fields before combining them. For unstructured material keep a pointer back to the permitted original, such as page and bounding box, stable item ID or track and time range. Keep private text and identifiers out of shared logs.

## Separate missing data from extraction failure

- **Web lists.** Reconcile page or cursor coverage, distinct IDs and repeated occurrences. Detect repeated pages, partial loads, missing required fields and renamed columns. Confirm a real empty state before replacing the last good collection with zero rows.
- **PDF and OCR.** Compare reading order, repeated headers, merged cells, footnotes, signs, decimal separators and leading zeros against the rendered source. Inspect ambiguous digits before casting. Preserve unrecognized values separately from blanks and zero. Confidence scores alone cannot establish accuracy.
- **Audio and captions.** Preserve track identity, language, units and time base. Check offsets at the start, middle and end. Identify unintended overlaps and missing segments. Keep uncertain speakers or words unresolved until checked against the source.

## Decide what can be delivered

Retain source values beside normalized values where needed. Compare the required schema, types, null rates, key coverage and distribution against the last compatible version. Distinguish additive optional fields from a unit change, an ID format change or a missing required field. Quarantine affected units. Verify independent units and state the denominator of every coverage claim. Reconcile [recovery](recovery.md) with the durable destination before resuming.

A catalog reports three rows on both days. Yesterday had A, B, C. Today has A, A, C and a price field renamed from cents to dollars. A row-count check passes. Identify missing B and repeated A, verify the unit conversion on a known record and establish why B is absent before merging. Keep the prior good snapshot until replacement is justified.
