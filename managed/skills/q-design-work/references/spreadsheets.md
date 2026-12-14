# Spreadsheet design reference

Use alongside the selected spreadsheet or provider skill, which owns workbook editing, formulas, validation, rendering, and export mechanics. Add missing design checks and reuse its verification. q-data-work owns numerical and data correctness. Retain settled requirements, brand conventions, workbook format, original data, and formulas; adapt within the chosen platform.

## Organize around recurring work

Design a personal tracker around what the user repeatedly locates, updates, filters, and compares. Prioritize the record identifier, relevant status, next action, and timing where those fields fit the existing purpose. Preserve useful density: a working view should expose enough records for scanning without oversized banners, decorative cards, or excessive whitespace pushing the table below the fold. Add a summary only when it supports a real decision.

Keep a coherent data table with clear column headers, one field per column, and an understood row meaning. Never merge cells inside the data table. Avoid blank spacer rows or columns that interrupt filtering and navigation. Preserve existing table boundaries and references when styling. [Microsoft's Excel accessibility guidance](https://support.microsoft.com/en-us/accessibility/excel/accessibility-best-practices-with-excel-spreadsheets) supports simple table structures, explicit headers, and accessible navigation.

Keep headers and identifying columns visible with appropriate freeze settings. Make filters discoverable and preserve their ranges and behavior. Set column widths and row heights from realistic long labels, dates, identifiers, and notes. Wrap selectively; allow detailed notes to expand without making every row unnecessarily tall. Maintain readable text at the user's normal working zoom.

## Encode roles and meaning

Use restrained borders or banding to support row tracking, stronger hierarchy for headers and totals, and consistent alignment for comparable values. Distinguish editable inputs from calculated or reference cells through clear labels or a small legend as well as styling. Preserve existing protection; formatting must not make an input unusable or invite users to overwrite formulas.

Choose number formats that expose units, currency, date meaning, and useful precision while preserving underlying values and types. Retain identifiers with leading zeros. Keep zero visibly distinct from missing or unavailable data; do not conceal zeros or replace blanks with zero for cosmetic consistency. Preserve existing missing-value semantics, referring unresolved interpretation to q-data-work.

Drive conditional formatting from explicit, understood rules and ranges. Preserve thresholds, precedence, and behavior for blanks, errors, and newly added records. Never invent a business threshold to create a pleasing color pattern. Pair status color with text such as "Overdue" or "逾期", or another interpretable cue. Use [WCAG 2.2 color and contrast guidance](https://www.w3.org/WAI/WCAG22/quickref/) qualitatively; it does not certify spreadsheet compliance.

Check Traditional Chinese glyphs, mixed Latin/CJK baselines, punctuation, wrapping, and font fallback at normal zoom and in exports. Keep essential instructions in readable cells or labels. Use the [chart checks](charts.md) for visual comparisons. For interactive summaries, check [dashboard scope and filters](dashboards.md). Show readable values or scales, units, legends, and useful alt text. Keep exact values available in the table when labeling every mark would overcrowd the chart.

## Accept appearance and operation together

Inspect actual rendered sheets in the intended application or a rendering pipeline, including dense regions, long text, filtered views, and zero/missing states. Reuse the provider workflow's checks for sorting, filtering, scrolling, input validation, formula preservation, and row extension. Cosmetic edits must not break formulas, named ranges, validations, filters, or conditional formatting. Route calculation discrepancies to q-data-work rather than disguising them with formatting.

Deliver an editable original with requested exports. If PDF is requested, check the selected range and filter state, repeated headers, page breaks, clipping, and readable scaling; compare displayed values, units, status labels, and formatting with the source. Avoid shrinking an entire wide tracker onto one illegible page. Markdown validity and a successful save do not prove visual quality or usability. Explicitly mark unavailable application, render, interaction, or export checks as unverified.
