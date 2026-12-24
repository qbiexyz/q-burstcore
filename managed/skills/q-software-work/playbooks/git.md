# Review and deliver a Git change

Match the request to its endpoint. An edit alone leaves the index and commit history intact. Stage only when requested or needed for an authorized commit. An explicit staging request ends at the index unless separately authorized. For a local commit, look for a current request or evidence that the user explicitly adopted automatic commits for this project. A tracked instruction, previous commit or tool permission alone proves none of these. Check policy scope and version. Without evidence finish the authorized work uncommitted. Do not ask again when authority is clear.

For automatic commits, also require initially clean task paths and a verified milestone. A current exclusion takes priority. A file limit determines which paths can change. It grants no extra actions. Keep push and release permissions separate.

## Establish ownership

1. Identify the actual repository root, worktree, task base, branch, intended upstream and push destination. Nested repositories and forks may differ from the current folder or fetch remote. Keep credentials out of output.
2. Distinguish previous commits, staged changes, unstaged changes and untracked files. Preserve the user's index and working changes. If the same file contains unrelated work, inspect individual hunks and the resulting index. A file-level commit can include unintended content. If separation is unsafe, explain the overlap before committing.
3. Review the whole task range including generated output and anything that would travel with the push. Check sensitive data, unintended binaries, dependency changes and unexpected paths. For a public destination include earlier unpublished commits, even when a later commit removed the content.

For example, A is already staged and the task asks to correct B. Check the index before and after. Editing B should leave only A staged. Staging B must retain A. Committing only B must leave A staged outside that commit. If ownership overlaps in the same hunk, stop before changing the index.

## Commit and integrate

- Group changes by a reviewable purpose, following project history and branch rules. Keep the verification that proves a change with it when practical. Inspect exactly what the commit will contain, including pre-existing staged content. Confirm the created commit matches the intended scope and that unrelated changes remain intact.
- Recheck after formatting hooks, conflict resolution or generation. Resolve conflicts by tracing both sides to their intended behavior. Retest affected consumers on the combined result. If the remote advanced, reassess the new commits and integration policy. Do not force a ref update or rewrite someone else's history as a routine recovery step.

## Confirm delivery

For an authorized push, confirm the target repository, visibility and ref. Read back the remote commit after the operation. If the network times out, check first whether the intended commit already landed or is included in a newer tip.

Report only relevant stages. Distinguish local verification, commit, push, CI status on the tested revision and [release verification](delivery.md). A green run for the previous head leaves the new revision untested. Distinguish missing, skipped and pending checks from passed checks.

For staging behavior see [Git's index documentation](https://git-scm.com/docs/git-add).
