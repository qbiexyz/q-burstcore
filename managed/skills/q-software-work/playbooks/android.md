# Verify Android behavior and diagnose jank

Use only the branch relevant to the request. Keep project-specific build variants, package names, devices and test data in the project. An emulator is useful for interaction checks. Confirm performance conclusions on representative physical hardware.

## Reproduce the user journey

- Confirm the intended device, package, installed build, account state and test fixture. Prefer isolated, non-sensitive data. Avoid capturing private screens, login fields, UI trees or logs containing account details. Preserve existing device data and settings.
- Start from a known screen and follow one complete action through visible controls. Use a stable semantic target when possible. Confirm the resulting state and one adjacent case such as returning with Back or reopening after interruption. Distinguish configuration change, activity recreation and process restart when persistence matters.
- If the build or device cannot be exercised, describe exactly which checks remain open. A screenshot can show clipping but cannot establish navigation or restored state.

## Match the proof to the risk

- For clipping, compare the same content, theme, font scale and viewport. Inspect the diff before updating a baseline. Check the existing Android Gradle Plugin and test setup before choosing [Compose screenshot testing](https://developer.android.com/studio/preview/compose-screenshot-testing-with-testsuites). Keep build upgrades separate.
- For navigation, exercise a visible control, go back and check the restored selection and scroll anchor. For a persistence claim, relaunch the app. A project using [Maestro](https://docs.maestro.dev/get-started/supported-platform/android/jetpack) can reuse its existing flows.
- For a system picker, permission dialog or another app, check cancellation as well as success on the intended build. [UI Automator](https://developer.android.com/training/testing/other-components/ui-automator) is one option. Do not infer physical device behavior from emulator evidence alone.

## Diagnose performance

1. Fix the build type, device, refresh rate, input, cache state and action boundaries. Prefer a representative release-like build configured for the measurement. Separate diagnostic captures from benchmark runs.
2. Distinguish slow content arrival from slow rendering. Correlate a delayed frame with main-thread work, RenderThread, image decoding, scheduling or garbage collection using a trace such as Perfetto. Use CPU sampling for hot code and repeated memory snapshots for suspected retention.
3. For Compose, investigate repeated expensive work, list item identity, state reads and cache keys when evidence implicates them. A recomposition count alone cannot prove jank. Check any stability annotation against actual mutability.
4. After a scoped fix, repeat the same journey and measure both the symptom and completed work. A gallery that skips images can appear faster. Compare image count, order, quality and peak memory under matched conditions. Report sample size and limitations.

Consult [Android benchmarking](https://developer.android.com/topic/performance/benchmarking/benchmarking-overview) when choosing a measurement method.
