# Trace a runtime problem and measure improvement

## Reproduce the symptom

Choose an action and a user-visible outcome such as time to first usable result, scroll smoothness or retained memory after returning to the same screen. Define the start and end events, input size, expected completed work, baseline revision, environment and cache state. Separate startup, steady-state and recovery.

Use an existing trace when it covers the affected build and action. If capture is authorized, collect the narrowest relevant interval and protect sensitive traces. Account for instrumentation overhead. When only static code is available, label the suspected cause and the observation needed to test it.

## Diagnose an existing capture

Identify the format, clock, sampling interval, build and covered action. Check gaps and dropped samples. For a CPU profile distinguish self time from inclusive time and trace a hot stack to the caller. For a heap snapshot follow the retaining path to a root. For a blocked thread align wait time with the resource owner. Map frames through the matching symbols or source map. If the mapping is missing, stop at the supported frame.

Compare matched before and after captures if available. A single capture can show where time went. It rarely establishes why a version regressed. Report the observed interval, source location, strongest competing explanation and next discriminating measurement. A request to interpret an artifact alone does not authorize new instrumentation or repairs.

## Choose evidence that separates causes

| Symptom | Useful discriminator |
| --- | --- |
| High latency with little CPU work | Align request spans with queue delays, locks, disk or network waits. |
| Busy CPU | Compare sampled hot stacks with invocation counts. Separate expensive calls from unexpectedly repeated work. |
| Memory grows over time | Repeat a fixed cycle, return to the same idle state and compare retained objects or allocations. Distinguish bounded cache growth from continued retention. |
| UI stutters | Align slow frames with input, main-thread work, rendering and image preparation. For native Android use [device checks](android.md). |

## Iterate against a target

Set the target, tolerated regressions and stop budget before tuning. Keep a simple baseline and the best supported candidate. For each change, predict the observable effect, vary one factor where possible, rerun the same work and compare the outcome with the mechanism. Recheck completed items, errors and any shifted cost such as peak memory.

For example, a cache may reduce repeat visits while making first display slower. Report cold and warm results separately. Alternate variants for noisy measurements, record run counts and spread, and avoid tail claims from sparse samples. If the improvement vanishes on a fresh workload, keep the conclusion narrow. Stop when the target is met, the budget expires or evidence cannot distinguish candidates.
