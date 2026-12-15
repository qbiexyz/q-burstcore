# Android app design

Use for native Android and Android-targeted cross-platform apps. Inspect the actual project and its Compose, Views, Flutter, React Native, or other established implementation before choosing tools. A browser-sized phone mockup is useful for discussion but is not native Android verification.

## Fit the task and platform

- Trace how the user enters, reviews and repeats work, including a return after interruption. Prefer a few clear routes and reusable patterns over decorative screens. Keep the primary action reachable and destructive actions distinguishable.
- Reuse the project's Material or existing design system. Consult current official Android/framework guidance for uncertain API or component behavior. Express semantic colors, type roles, shapes, and spacing through the existing theme; avoid hard-coding a second styling layer. Use dynamic color only when appropriate to the product and supported; preserve contrast and brand-critical meaning.
- Consider window size and available space, not just a device label. A compact navigation pattern may become a rail or list-detail arrangement in a wider window when the app benefits. Preserve selection and navigation context. Handle insets, display cutouts, system bars, orientation, and keyboard appearance in the relevant screens.
- A personal tracker often needs calm density, fast entry, obvious defaults, and readable history more than promotional imagery. Distinguish saved, unsaved, offline, empty, loading, and error states that the app actually supports; do not imply sync or recovery capabilities that do not exist.

For a new design, let a distinctive control, shape, typographic role or transition emphasize a meaningful state, such as resuming a book. Keep frequent actions predictable. Test a return from detail to the correct list position and selection after resize, back navigation or interruption where supported. Use [interaction checks](interaction.md) for changes to the task flow.

## Reading and input

- Use scalable text units and allow system font scaling; test long Traditional Chinese labels, mixed English/numerals, wrapping, and larger text without truncating critical actions. Do not rely on a fixed pixel screenshot to prove legibility.
- Use Android's recommended minimum 48 dp touch target for interactive controls, including usable hit areas around smaller icons. Check spacing between adjacent actions and reachability with the keyboard open; a web pixel guideline is not an Android dp requirement.
- Supply meaningful accessibility semantics and a coherent TalkBack focus order for relevant elements. Combine icon and text where ambiguity matters; communicate state beyond color. Check contrast in supported themes and under the device's actual rendering.
- Provide appropriate keyboard/input types, visible labels, understandable validation, and an obvious way to correct entries. Preserve data during interruption and navigation according to the app's existing behavior; changes to persistence belong to the software workflow.
- Animation should clarify navigation or state and remain compatible with platform accessibility settings. Avoid effects that delay frequent actions or hide information. Test actual gesture and back behavior when implementation changes it.

## Verification and handoff

For an emulator walkthrough, confirm the intended build and use a safe fixture. Choose a visible control by its label or accessibility semantics. Verify the action, the next screen and the return path. For example, scroll to an item, open it, rotate and return. Check the selected item and scroll position, then relaunch if the product promises to restore progress. A layout change should preserve these behaviors unless the requirement changes.

Separate what the user sees from why it happens. A placeholder that persists after scrolling could indicate slow loading, misplaced state or a delayed frame. Record which item was affected and when content appeared. For a performance investigation, compare builds on the same workload and device, then inspect the matching trace. Keep device setup and profiling in the engineering workflow. Avoid screenshots or UI dumps containing private content.

Inspect on an available device or emulator at relevant window sizes and font scales. Exercise the changed workflow, keyboard/insets, navigation/back, and applicable light/dark states. Use platform accessibility tools or TalkBack when available and proportionate. Apply the existing build/test workflow for behavior changes.

For a design-only handoff, specify reusable component roles, states, spacing, typography, and adaptation intent in the requested artifact; do not generate an entire engineering spec without need. If native execution, TalkBack, or device coverage is unavailable, state that gap explicitly. A Compose build, Figma frame, or web preview alone does not prove native usability.
