# Reliability and measurement

## Interrupted work

Check the actual version and live state first. A log line identifies the last recorded step. Confirm a process, new output or a current service response before claiming active progress. Distinguish a stale log, a blocked step and a failed job.

Design repeatable operations to converge on the same result. Read current state, compute the remaining change and verify its postcondition. After an ambiguous response, reconcile the destination before retrying. Use unique operation keys or checkpoints for duplicate-sensitive work. Address partial success, cancellation and concurrent writers explicitly. Separate independent state before adding locks.

For a migration, inventory consumers, preserve compatible data and plan recovery. Verify a representative old state, an interrupted attempt and a repeat. Remove legacy paths only when dependants are accounted for and removal is in scope. A signed upgrade should preserve user data. A published artifact needs readback of its identity, visibility and content when release is authorized.

## Performance and optimization

Reproduce the affected journey on representative input. Identify the bottleneck with direct measurements. Fix the workload, build type, cache state, comparison metric and correctness checks. Record completed work and error counts so a skipped job cannot look faster.

For iterative work, isolate one hypothesis and compare like for like. Repeat noisy measurements and report spread when it affects the decision. Check tail latency or peak memory where relevant. Keep only demonstrated improvements that respect the agreed constraints. Stop at acceptance, budget, or when the evidence cannot separate the alternatives. Explain the limiting factor and the strongest supported result without inventing a speedup.
