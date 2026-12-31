# Build or maintain a project check

## Choose the smallest useful proof

Look for an existing test, fixture, diagnostic or CI job that observes the disputed behavior. Identify what it misses. A one-off comparison may settle a diagnosis. A repeated failure or a costly manual check can justify a reusable project test.

Use the smallest input that preserves the failure mechanism. Observe a public result or durable effect. Derive the expected outcome from the contract, a trusted example or a separate calculation. Reusing the implementation to compute its own expected value can hide the defect.

For example, to check a retry after an interrupted import, use two distinct records and replay one. Read the result through the normal consumer. Both original identities and their values should survive exactly once. A duplicate paired with a missing record should fail even when the total count matches.

## Learn from repeated corrections

Treat a prior transcript as evidence only. Check which rule or test already covered the problem and whether the agent could find it. Distinguish missing guidance from poor discovery, failed execution and an unavailable host feature. Prefer one reproducible case in the owning project. Escalate a principle to shared instructions only when it transfers across tasks. Skip transient versions, private examples and repeated reminders. Keep proposals in chat until saving is requested.

## Prove and maintain the check

When the same investigation recurs, isolate the operation that consumes the most judgment or manual effort. Automate a stable observation such as comparing expected IDs with those read from an exported file. Keep ambiguous business decisions visible. A useful failure identifies the mismatched key, the expected property and enough context to reproduce it without disclosing private values.

When execution is allowed, demonstrate a known failure and a known success. Confirm the failure points to the intended mismatch. Distinguish fixture setup errors and skipped cases from a tested outcome. If the check cannot separate the examples, refine the observation before relying on it.

Persist a helper, test or project workflow only within user-authorized scope. Keep it with the existing project checks and follow local conventions. Installation or CI changes require scope covering those actions. Keep project-specific checks local. A global Skill is unnecessary.

For a retained check, make its inputs, prerequisites, invocation, expected result and failure signal clear. Use sanitized fixtures and isolate side effects. Run it from the documented starting state and repeat to detect stale state. When a contract or fixture changes, confirm the intended behavior with its owner, update the expectation from that evidence and rerun both cases. Retire redundant checks only within scope and after confirming equivalent coverage.

For repeated instruction failures, prefer an enforceable type, boundary check or focused test where practical. Before removing a reminder compare behavior with and without it on matched cases. Keep user preferences and authorization explicit. Suggest durable changes briefly and persist them only when requested.
