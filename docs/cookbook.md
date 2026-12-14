# q-burstcore usage cookbook

[繁體中文](cookbook.zh-TW.md) · [Home](../README.md) · [Shared rules](../managed/rules/shared.md)

[Switching chats](#switching-chats) · [Recommended combinations](#recommended-combinations) · [Quick reference](#quick-reference) · [Full workflow](#full-workflow) · [Four everyday tasks](#four-everyday-tasks) · [Advanced examples](#advanced-examples) · [Common mistakes](#common-mistakes)

These examples assume Codex has loaded the shared rules. Pick a prompt and substitute your task, constraints, and acceptance criteria. To try the rules first, start with the [one-chat test](../README.md#try-it-in-one-chat).

## Switching chats

**Start with `/handoff/brief`** in the current chat.

> /handoff/brief I'm switching chats. Summarize the order export fix, how you checked it, and the first thing the next person should do.

Here's a sample note you could paste into a new conversation. The revision and test results are fictional.

> **Goal and scope** — Export each order once when a batch retries. Limit changes to the exporter. Preserve the columns and their order.
>
> **Decision** — Identify duplicates by order ID. Keep both A and B even if they contain the same items.
>
> **Version and evidence** — Branch `fix/retry`, base `a1b2c3d`, fix still uncommitted. Local test `test_retry_once` passed. Input A, A produced A.
>
> **Gap and next step** — Distinct IDs with identical items remain untested. Check that the uncommitted changes are still present, then add a test that expects A, B for input A, A, B.

**Paste the note into the new chat and add one of these requests.** `/handoff` doesn't forward messages or sync files. If you're changing computers, check that the new workspace has the uncommitted changes too.

- **Check progress only** — `/discuss/resume/brief` Compare the note with the current branch and files. Which findings still hold? What's missing?
- **Continue editing** — `/do/resume/brief` Check the revision and local changes. If the fix is present and the case above is missing, add and run that test. If the fix is missing, report the difference first. Leave the exporter unchanged.

Keep secrets, account details, and sensitive data out of the note. To save it, name the destination explicitly, for example, “`/do/handoff` Save the note as HANDOFF.md in the project root. Stop if the file already exists.” Editing in a new chat requires a fresh `/do`.

## Recommended combinations

| When | Try this |
| --- | --- |
| Requirements are ambiguous | `/discuss/clarify` An order can contain several items. What counts as a duplicate row? Ask only about decisions that affect the result. |
| You want to see a concrete change first | `/draft/brief` Show only the smallest patch and one test that would catch this bug. |
| Someone else will implement the plan | `/discuss/handoff` Summarize the chosen approach, rejected alternatives, and acceptance criteria for the implementer. |
| You want to wrap up quickly | `/handoff/brief` Give me one paragraph I can paste into a new chat with progress, evidence, and the next step. |
| You need to check results before handing off | `/handoff/verify` Compare the existing test records with the revision. List what passed, failed, went untested, or was blocked in the handoff. |
| The problem keeps coming back | `/handoff/deep` Compare both failures. Record which causes you ruled out and the one check that would best distinguish the remaining explanations. |
| You want a fix, checks, and a note in one turn | `/do/verify/handoff` Fix duplicate exports on retry. Check that orders with different IDs survive and include a handoff note. |

## Quick reference

Choose **one mode**, then add modifiers as needed. `/draft/brief`, `/草稿 /簡短`, and `/draft /簡短` are equivalent. Modifiers alone inherit the current mode, which defaults to read-only. These are conversation conventions. Your environment determines available tools and permissions.

| Mode | Scope | Example |
| --- | --- | --- |
| `/discuss` · `/方法` | Read-only analysis without runnable output | `/discuss` A retry adds an extra order. Where is the likely fault? |
| `/draft` · `/草稿` | Show a draft, including code, without saving or running it | `/draft` Show me the SQL to check for duplicate orders. |
| `/do` · `/實作` | Carry out and check the requested task | `/do` Add and run a retry regression test. Change only the test file. |

| Modifier | Purpose | Example |
| --- | --- | --- |
| `/clarify` · `/釐清` | Settle decisions that affect the result | `/discuss/clarify` Which month gets a refund? Check the existing rules before asking me. |
| `/brief` · `/簡短` | Keep the reply short and retain evidence | `/discuss/brief` What's blocking progress? Include the latest reliable log entry. |
| `/challenge` · `/挑戰` | Find counterexamples and failure conditions | `/discuss/challenge` Which orders would we lose if we merged identical items? |
| `/verify` · `/驗收` | Check the result and what should stay unchanged | `/discuss/verify` Compare the two reports. Check totals and column order. |
| `/handoff` · `/交接` | Leave a note in chat | `/handoff` Summarize the batches checked today and tomorrow's first step. |
| `/resume` · `/續接` | Reconcile the note with current evidence | `/discuss/resume` Compare yesterday's note with the outputs. Which batches are complete? |
| `/compare` · `/比較` | Judge options under the same conditions | `/discuss/compare` On the same orders, how often would each rule drop a valid order? |
| `/improve` · `/改進` | Trace a recurring mistake to its cause | `/discuss/improve` We've missed refunds twice. Where would a check help most? |
| `/deep` · `/深入` | Investigate alternatives and edge cases | `/discuss/deep` What happens if retries cross midnight or run concurrently? |
| `/parallel` · `/平行` | Split independent work | `/discuss/parallel` Investigate export logic and test gaps separately, then combine the findings. |
| `/independent` · `/獨立` | Ask a fresh reviewer to use raw evidence | `/discuss/independent` Give the reviewer only the original request and both reports. Have them recalculate the difference. |
| `/solo` · `/單人` | Keep the work and checks with one agent | `/discuss/solo` Check the edited text for missing links yourself. |

## Full workflow

Assume each order can contain multiple items and each retry resends the entire order. Send each step as a separate message. If you've settled the requirements, you can skip straight to implementation.

1. **Define the problem** — `/discuss/clarify` Some exports contain duplicates. Check how the exporter works. Clarify whether we should skip a resent order or remove repeated item rows.
2. **Set the rule** — Skip only whole orders resent in the same batch. Keep all items from the first occurrence in order. Keep orders with different IDs separate.
3. **Preview a test** — `/draft/brief` Show a regression test for A, A, B. A contains two items. B contains the same items. The second A is a retry.
4. **Implement and verify** — `/do/verify` Fix the exporter and run the regression test. Check that A and B each appear once, with both items in their original order.
5. **Hand off** — `/handoff/brief` Record the actual revision, test results, and gaps. Say whether anyone tested retries across batches.
6. **Open a new chat** — Paste the note and add `/discuss/resume/brief` Check the current revision and test records. Has anyone defined the expected behavior across batches?

Add `/handoff` to step 4 to skip step 5. If step 6 exposes an unresolved decision about batches, settle it before deciding whether to change the exporter.

## Four everyday tasks

| Task and further reading | Prompt | What to look for |
| --- | --- | --- |
| [Software](../managed/skills/q-software-work/playbooks/checks.md) | `/do/verify` Fix the crash on blank searches. Test an empty string, spaces, and a normal query. | Did normal search results change? Which cases actually ran? |
| [Data analysis](../managed/skills/q-data-work/playbooks/recovery.md) | `/discuss/resume` Yesterday's run stopped partway through 10 batches. Check input versions, row counts, and completion records. Which outputs can we reuse? | How did the agent treat output files without a completion record? |
| [Research](../managed/skills/q-research-work/playbooks/comparison.md) | `/discuss/compare` Read both original benchmarks. Which tool is faster? Flag differences in samples and hardware. | Are the numbers comparable? Is the evidence strong enough to pick a winner? |
| [Interface design](../managed/skills/q-design-work/playbooks/inspection.md) | `/discuss/challenge` From this mobile screenshot, why might returning readers miss “Continue reading”? Suggest one bolder layout. | Does the answer separate visible layout problems from questions that require interaction? |

## Advanced examples

### Split work across agents

> /discuss/parallel Have one agent trace the retry path and another inspect existing tests. Cite file locations and summarize the missing evidence together.

Parallel work helps when each investigation can proceed on its own. If designing the test depends on finding the cause, do those steps in sequence.

### Get a fresh review

> /discuss/verify/independent Give a fresh reviewer only the original requirements, changes, and raw test logs. Have them reach a verdict before comparing it with the original conclusion.

Give the reviewer a chance to spot gaps on their own. If independent review is unavailable, label the check as a self-review.

### Compare fairly

> /discuss/compare/deep On the same 1,000 cases, A answers all and gets 950 right. B answers only 800, all correctly. Which should we choose if skips need manual review?

B gets 100% of attempted cases right with 80% coverage. Counting only the cost of handling errors and skips, compare A's 50 errors with B's 200 skips. The options break even when an error costs four times as much as a skip. Above that, B costs less.

## Common mistakes

- **Combining two modes** — Use `/draft` to see a patch first. Send `/do` separately when you want it applied. The current mode carries through the same unfinished task. “Looks good” alone doesn't start implementation.
- **Assuming verification includes repairs** — Asking only to check and hand off with `/do/verify/handoff` ends with the check and the note. Name the fix if you want it made. Pushing, production deployment, and spending each require explicit authorization.
- **Expecting a questionnaire** — `/clarify` has no question quota. Settled decisions need no questions. During planning, `Status: Ready to implement` means decisions are settled. Send `/do` to proceed.
- **Confusing depth with length** — `/discuss/deep/brief` asks for a thorough investigation and a short reply. `/deep` doesn't switch models automatically.
- **Asking for solo and parallel work together** — `/solo` takes precedence. Omit `/solo` to allow delegation. Simple questions rarely need a team size.

[Home](../README.md) · [Separate settings for ChatGPT and Dot](../personalization/README.md)
