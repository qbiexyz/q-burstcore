# Dashboards

Determine the decision and cadence. Start monitoring with current status, urgency and freshness. Start analysis with a comparison and ways to investigate. Start operational review with exceptions and the next action. For a decision brief, foreground the finding, evidence and tradeoff. Avoid a default strip of equal-sized KPIs.

- Arrange overview, comparison and detail so the reader can trace an exception back to evidence. Use aligned tables for exact values and small multiples for like-for-like patterns. Prioritize the few signals that change what someone does. Use [chart guidance](charts.md) for encoding and scales.
- Make time range, population, units, denominators, active filters and comparison baseline visible. A partial month needs an appropriate comparison. Distinguish total, filtered total and selection. Never invent thresholds or imply live updates.
- Put controls near affected views. Make cross-filtering, selection, drill-down and clearing filters understandable. Preserve context on return. Important values must be available without hover. On small screens keep the decision visible before secondary controls.
- Distinguish stale, partial, empty, loading, error and offline states as applicable. Show the age of retained results. Avoid wiping a useful comparison on reconnect or mixing two refresh times without warning.
- Verify the initial and a filtered state against the same source. Trace a mark to its supporting rows, reset and reconcile totals again. Check long names, dense data, all-zero results, empty filters, outliers and exports as relevant. Report numerical checks separately from interaction checks.

For a month-to-date ranking, display both windows and specify whether “largest drop” means units or percentage. Include ties, missing dates and a zero baseline. Verify the same leading item in the source and in the narrow touch layout without hover. A keyboard user must be able to reach the detail, clear the filter and recover the original focus and comparison.
