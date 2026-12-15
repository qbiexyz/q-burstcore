# Migrate or verify a release

## Migrate existing state

Identify the oldest supported input, active readers and writers, and the last point where the previous version can safely resume. Use the reliability guidance for interruption and retry checks. When versions coexist, test whether an older writer can discard a field introduced by a newer one. Choose a compatible transition or defer that step until consumers can move together.

Use an authorized isolated copy or representative fixture to exercise the upgrade. Reopen it with the intended reader. Compare stable identities, relationships, user settings and the meaning of transformed values. Matching row counts can conceal reassigned records. Verify the proposed recovery path against the supported state before an irreversible step. Pause that step if data loss remains unexplained or recovery depends on an unverified assumption.

## Verify the delivered artifact

For a repository handoff, check [Git and CI](git.md) against the exact revision intended for distribution. Verify the resulting attachment or installed package independently of the branch state.

Match the requested revision and target to the actual package, configuration and signature where applicable. Distinguish build success, installation, upgrade and runtime observations. A clean install leaves the upgrade path untested. For a signed upgrade, start with the supported prior version and verify existing data through a user journey after restart.

For an authorized publication, read back the target and access settings, then match the distributed content to the verified artifact using a digest or equivalent identity. Check availability from the intended audience's perspective when permitted. Record which version and surface each result covers. Leave unverifiable stages open and identify the missing evidence. A verification request alone grants no permission to publish, repair or roll back.

## Resume across stages

For long jobs, retain the last verified stage, artifact identity, operation identifier and unresolved side effects in the conversation or an authorized project record. Exclude secrets. If a transfer timed out, reconcile destination state and artifact identity before another attempt. A changed build invalidates checks tied to the old artifact. Continue from the earliest unresolved dependency within the current authorization.
