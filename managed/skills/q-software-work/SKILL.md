---
name: q-software-work
description: Diagnose failures and performance regressions, implement software, verify Android behavior or review Git delivery. Skip concept questions and routine lookups.
metadata:
  short-description: Software changes, debugging, performance and Git delivery
---

# Q Software Work

Stay within the active mode and scope. Diagnosis, review and verification alone grant no repair or release authority. Reuse project workflows and valid evidence. When a local commit depends on project policy, verify explicit user adoption and check current exclusions first.

Define observable success and what must stay unchanged. Trace affected callers, configuration, interfaces, state and tests. Prefer the smallest complete change that preserves other contracts. For a local copy or styling edit, inspect the affected surface directly.

## Choose by goal

Read only the sections needed for the current decision.

- [Investigate a failure or fix a bug](playbooks/diagnosis.md) to isolate the cause and prove a correction.
- [Develop a feature, refactor or optimize](playbooks/changes.md) to assess impact and compare outcomes.
- [Investigate runtime performance](playbooks/performance.md) for profiles, regressions and measured optimization.
- [Verify Android behavior](playbooks/android.md) for emulator QA, Compose performance and device evidence. For layout-only feedback, inspect the design directly.
- [Review and deliver Git changes](playbooks/git.md) for scope, commits, integration, pushes and CI.
- [Migrate or verify a release](playbooks/delivery.md) to check compatibility and the delivered artifact.
- [Build or maintain a project check](playbooks/checks.md) when evidence is missing, fragile or costly to repeat.
- [Reliability and measurement](references/reliability.md) covers retries, shared state, long jobs, migrations, deployments and performance claims.

When resuming, match the last verified checkpoint to the live revision, inputs and destination. Recheck invalidated results before continuing authorized work. Reuse any data or design checks for protected values and visible behavior. Review underlying code only where it affects the requested result.

## Review and verify

For risky changes, identify the assumption protecting users or data and a case that could break it. When permitted, give a fresh reviewer the requirements, diff and fixtures before the author's reasoning. Reconcile findings against project checks. Label any fallback self-review.

Verify the outcome and protected behavior through a real consumer on the delivered version. Recheck affected paths after integration, conflicts or generation. Distinguish observations, expectations and untested environments. Report task defects separately from environment failures and optional improvements.
