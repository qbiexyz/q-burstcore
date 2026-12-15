# Detect unintended visual changes

Use for migrations, matching an approved reference or reviewing a change against an existing product. For an open redesign, compare protected behavior and content while allowing the requested new direction.

## Establish a fair reference

Identify the reference revision, affected component, target renderer and expected differences. Prefer the same viewport, pixel density, font files, text scale, locale, color scheme, content, scroll position and animation state. Record unavoidable mismatches. Compare only artifacts available within scope. Avoid capturing personal information.

## Inspect the difference

1. Start at normal reading size. Compare the main action, information hierarchy, visible labels and reading order. Confirm that values and units match.
2. Choose a difficult state the change could break, such as a long translated title, empty list, narrow viewport or open keyboard. For [Android](../references/android.md), include the relevant navigation or interruption state.
3. Where authorized and useful, align both images and inspect an overlay or pixel difference. Treat rasterization noise and expected dynamic content separately. Document any excluded regions. Never mask a representative failure or approve a change solely by a global pixel threshold.
4. Exercise the affected interaction separately. A matching screenshot can hide a displaced hit area, broken keyboard navigation or lost selection.

For example, a toolbar moved only two pixels after a font change. With large text, the last action disappears. Report the missing action and affected text scale before incidental alignment drift.

Separate accepted changes, regressions and unverified states. For each important mismatch give the surface, triggering condition and effect on the user. Recheck corrected states and a nearby unchanged control.
