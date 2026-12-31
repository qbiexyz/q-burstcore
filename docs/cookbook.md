# q-burstcore usage cookbook

[繁體中文](cookbook.zh-TW.md) · [Home](../README.md) · [Shared rules](../managed/rules/shared.md)

**Describe the task, then choose how far the agent should go.** The three modes are enough to get started.

| What do you need? | Start here |
| --- | --- |
| Try a prompt and see what to expect | [1 Choose a mode](#choose-a-mode) → [2 Common pairs](#recommended-combinations) |
| Turn a rough idea into a decision | [3 Clarify and go deeper](#clarify-and-go-deeper) → [4 From discussion to verification](#full-workflow) |
| Change chats or computers, or recover interrupted work | [5 Switching chats](#switching-chats) |
| Coordinate ChatGPT, Codex Cloud, local Codex and Dot | [One change across four surfaces](#cross-platform) |
| Find an example like your own work | [6 Four everyday tasks](#four-everyday-tasks) → [7 Advanced examples](#advanced-examples) |
| Find sources, check a crawler or inspect media | [From source to delivery](#fieldwork) |
| Look up a shortcut or troubleshoot a surprise | [Interruptions and mixed tasks](#in-flight) · [Quick reference](#quick-reference) · [Common mistakes](#common-mistakes) |

The local examples assume Codex has loaded the shared rules. If you installed only the Skills, add the rules separately. To [try them without installing anything](../README.md#try-it-in-one-chat), paste the [shared rules](../managed/rules/shared.md) into a fresh chat as instructions. Then send an example in a separate message. Start with the fictional data below and save `/do` for a project you're ready to change.

## Choose a mode

**1 · One problem, three different deliverables.** A retry sends order A twice. Order B happens to contain the same items.

### Understand the problem

```text
The export contains A, A, B. The second A is a retry.
B is a separate order with the same items.
What could go wrong if I deduplicate by item? /discuss
```

Expect an explanation of how B could disappear and how to check for that mistake. The agent stays read-only and leaves runnable material out of the answer.

### Preview a change

```text
Draft a Python test for input A, A, B. The second A is a retry.
B has the same items as A. /draft
```

Look for a test in chat that expects A and B once each. A draft can contain code, SQL, or a patch. The agent leaves it unsaved and unexecuted.

### Make a change

Use a practice project that has an exporter. Say which files the agent may change.

```text
Add and run one case in the existing export test file only.
When A is retried, a separate order B with identical items must survive.
Leave the exporter alone even if the test fails. /do
```

Expect a report of changes, results, and limitations. A failing test can be useful. This request only authorizes adding the test.

**Shortcuts can go first or last.** Pick any of the equivalent prompts below. Use lowercase English names. Mixing languages and adding spaces between tokens both work.

- Where is a retried order most likely to go wrong? `/discuss/brief`
- `/discuss/brief` Where is a retried order most likely to go wrong?
- Where is a retried order most likely to go wrong? `/方法 /brief`

Shortcuts are conversation conventions. Your environment controls tool access and permissions. If a CLI treats a leading slash as a built-in command, such as `/resume`, put the shortcuts last as in the first example. Paste just the prompt, without wrapping it in quotation marks or a code block.

## Recommended combinations

**2 · Add one modifier to your mode.** Find your intent on the left, copy the sentence on the right, and substitute your own task.

| What you need | Try this |
| --- | --- |
| A quick update | What's blocking progress? Include the last verified step and keep going. `/brief` |
| Resolve ambiguity | Refunds need to come out of the monthly report. Check existing rules first and ask only about decisions that change the numbers. `/discuss/clarify` |
| Find a blind spot | I plan to rank bestsellers by units sold. When could that mislead me? `/discuss/challenge` |
| Choose an approach | Compare a full rebuild with updating changed rows only. Use the same data volume and account for maintenance costs. `/discuss/compare` |
| Prevent a repeat | The last three exports replaced zeros with blanks. Where would a check help most? `/discuss/improve` |
| Preview a small patch | Show the smallest patch for that approach and one counterexample. `/draft/brief` |
| Make a small edit | Change “Submit” to “Save draft” on this screen. Keep the behavior and check wrapping on small screens. `/do/brief` |
| Specify acceptance criteria | Fix the crash on blank searches. Test an empty string, spaces, and a normal query. `/do/verify` |

**When you only want a check, say what to check.** `/do` already includes proportionate verification. Adding `/verify` draws attention to the expected result and behavior that should stay unchanged.

- For read-only inspection, try “Compare the totals and column order in the two existing reports. /discuss/verify”
- To run tests, try “Run only the export tests and report failures. Leave the code unchanged. /do/verify”

## Clarify and go deeper

**3 · Separate open decisions from missing evidence.** Add `/clarify` for a decision and `/deep` for investigation. Use both when you have both problems.

Suppose monthly revenue dropped 18% while the order count stayed flat.

| Combination | What the agent should prioritize |
| --- | --- |
| `/discuss/clarify` | Check existing definitions, then settle whether to use gross orders or revenue after refunds. |
| `/discuss/deep` | With net revenue already agreed, investigate how much refunds, discounts, order value, and missing rows could each explain. |
| `/discuss/clarify/deep` | Check available facts, identify definitions that could change the conclusion, then ask for the decisions that matter. |
| `/discuss/deep/brief` | Investigate thoroughly and return the main cause, decisive evidence, and remaining uncertainty. |

### Put all three parts in one request

```text
Monthly revenue fell 18% with no change in order count.
Check the dates and refund rules in both reports.
Look for evidence against the theory that average order value fell.
Ask only about decisions that affect the conclusion. /discuss/clarify/deep
```

One useful question would be “If a March order was refunded in April, which month's revenue takes the hit?” When the documentation already answers that question, the agent can use it directly.

In planning, `Status: Needs input` means a material decision remains. `Status: Ready to implement` means there's enough information to act. To switch from discussion to implementation, make a new, explicit request with `/do`.

**If you've already authorized the work and only a local decision remains**, include clarification in the implementation request.

```text
Fix the monthly report using our agreed date rule.
Reconcile monthly totals first. For refunds without an original order ID,
report the count and amount, then wait for me to decide
how to classify them. /do/clarify
```

Independent work can proceed. Once you answer, the agent can continue under the same authorization for that unfinished task.

## Full workflow

**4 · Take a fix from discussion to verification.** Return to the orders in section 1. This time we want to fix the exporter, and each order can have several items. Send each block as a separate message. If the requirements are clear, you can skip to implementation.

**Find the decision that changes the fix**

```text
An order sometimes appears twice in the export.
Trace one retry through the exporter.
Distinguish a resent order from repeated item rows. /discuss/clarify
```

**Set the rule and preview the test**

```text
Skip only whole orders resent in the same batch. Draft the test first.
A has two items and is sent twice.
B has the same two items and a different ID. /draft/brief
```

Check that the draft expects both orders and all four item rows. A row count alone could miss two copies of A and no B.

**Implement the agreed change**

```text
Fix the duplicate export on same-batch retries and add that test.
Verify that orders A and B appear in that order, each with both items.
Preserve column order. Don't commit or push. /do/verify
```

**Wrap up with a handoff**

```text
Check the current revision against the test records.
Leave a note covering what passed, failed, went untested, or was blocked.
Call out whether anyone tested retries across batches. /handoff/verify
```

To get the note with the fix, use `/do/verify/handoff` in the implementation step. If you need Git delivery, specify what to commit, whether to push, and the destination. A remote branch update, a passing CI run, and a published release each need their own evidence.

## Switching chats

**5 · Use `/handoff` in the original chat and `/resume` in the new one.** A handoff stays in chat by default. Paste it into the new conversation yourself. If you're switching computers, make sure the next workspace has the files too, especially any uncommitted changes.

| When you leave the original chat | Try this |
| --- | --- |
| Done for today | Give me a paragraph to paste into the next chat with the revision, evidence, and next step. `/handoff/brief` |
| Only the plan is settled | Summarize the chosen approach, rejected alternatives, and acceptance criteria for the implementer. `/discuss/handoff` |
| Still investigating | Compare the two failures. Record the causes you ruled out and the best check to distinguish the rest. `/handoff/deep` |
| You need a file | Save a handoff without sensitive data as HANDOFF.md in the project root. Stop if that file exists. `/do/handoff` |

### Sample note

Suppose work stopped before the last test was added. The revision and results here are fictional.

> **Goal and scope** — Export each order once per batch. Preserve the columns and their order.
>
> **Decision** — Detect retries by order ID. Keep distinct IDs even when the items match.
>
> **Version and evidence** — Branch `fix/retry`, base `a1b2c3d`, uncommitted changes. Local test `test_retry_once` passed. Input A, A produced A.
>
> **Gap and next step** — A, A, B remains untested. Check that the changes are present, then verify that A and B each retain all items. The cross-batch rule is still open.

### Paste the note into the new chat and add one request

**Check progress only**

```text
Compare the note with the current branch, files, and test records.
Which findings still hold? What's missing? /discuss/resume/brief
```

**Continue editing**

```text
Check the revision and local changes. If the fix is present
and the A, A, B case is missing, add and run only that test.
If the fix is missing, stop and report the difference first.
Limit the work to this test. /do/resume/brief
```

Editing in a new chat needs a fresh `/do`. Prior approvals in a handoff don't carry over. Leave out secrets, account details, and private data.

<a name="cross-platform"></a>

## One change across ChatGPT, Cloud, local Codex and Dot

**Use only the steps you need.** This example assumes the [account templates](../personalization/README.md) are active on the matching surfaces. The export service, dates and records below are fictional. The examples describe what to request in a suitable test environment. They do not set up a connection or sync files.

### 1 · Set the notification threshold in Dot

```text
For the next 14 days, check the test exporter's public release notes
at 09:00 Asia/Taipei on weekdays. Confirm the source, schedule and end date.
Notify only me in this chat if the CSV contract changes or support ends.
Include the source link, effective date, impact and latest safe decision date.
No edits, messages to others or Codex tasks. Report if tracking is unavailable.
```

Repeat notices for the same release can wait. A newly announced cutoff tomorrow warrants a fresh alert. Pausing a run and canceling a saved schedule are [separate actions](https://learn.chatgpt.com/docs/dots/tasks-and-memory).

### 2 · Decide what must change in ChatGPT

```text
The test exporter will rename order_id to id next month.
We still receive both versions and we must preserve leading zeros.
Compare a dual reader with a one-time migration. What could break?
Give me a decision and acceptance examples. /discuss/compare/deep
```

Expect a migration tradeoff, a way to detect conflicting columns and a test for 007 versus 7. A useful decision could be to read either field, reject conflicting pairs and leave the output schema unchanged. Request a handoff in chat before switching.

### 3 · Separate inspection and implementation in Cloud

Give the relevant repository, revision and decision to the [Cloud task](../personalization/codex-cloud.md). Put pasted notes in a quotation. Send these as separate requests.

```text
Check the current revision. Find the CSV reader and any clients that
depend on order_id. Explain what needs testing. /discuss/resume/brief
```

If that is the right repository and the scope is clear, you can authorize the edit.

```text
/do/verify/brief Update only the reader and its tests.
Accept order_id or id. Reject conflicting values when both exist.
Keep 007 distinct from 7 and preserve the output schema.
Run the targeted tests. No stage, commit, PR or push.
```

Ask for the outcome with `/handoff/brief`. Keep the user’s authorization outside the note. A sample handoff after a hypothetical run follows.

> **Goal and decision**　Read both headers during the transition. Reject conflicting values.
>
> **Scope and version**　Reader and tests only. Cloud base `a1b2c3d`, uncommitted changes. No publication.
>
> **Evidence**　Both header variants passed. The conflicting pair was rejected and 007 stayed intact. Windows import untested.
>
> **Gap and next step**　Locate the reviewed changes locally and verify the Windows import. The base alone lacks the fix.

### 4 · Check what arrived on the selected computer

Transfer the reviewed change through an approved workflow if needed. A chat summary alone carries no files or authorization.

```text
Check the local revision and changes against the handoff.
If the fix is absent, report the difference and stop.
If present, run only the Windows import test and report its result.
No repairs or publication. /do/resume/verify/brief
```

### 5 · Close the loop

If you later authorize a push, give Dot the exact run or revision to watch and a time limit. Ask for one result with the link or an alert if the deadline is at risk. Do not infer a pass from a different commit. At the agreed end, verify the schedule state separately. For overlapping actions see [Dot’s approval examples](../personalization/dot-rules.md#check-the-boundary).

## Four everyday tasks

**6 · Pick an example close to your work.** If you installed the four Skills, you can describe the desired result directly. The links below explain how the Skills divide the work.

### Software · A mobile update feels slower

```text
Scrolling a long list sometimes stutters after the mobile update.
Use existing traces to distinguish image decoding, list recomposition,
and data loading. Which questions need measurements on a physical
device? /discuss/deep
```

Look for a link between the pause and a particular action, version, and time. [Software](../managed/skills/q-software-work/SKILL.md) investigates the cause. [Design](../managed/skills/q-design-work/SKILL.md) checks whether the pause makes readers lose their place or miss feedback. [Check the fix](../managed/skills/q-software-work/playbooks/checks.md)

### Data analysis · A paid batch was interrupted

```text
Of 100 requests, 92 have valid results, 5 were never submitted,
and 3 timed out after submission. Each call could cost money.
Use existing records only. What can we reuse and what needs checking?
Leave the batch paused. /discuss/resume
```

The [data check](../managed/skills/q-data-work/SKILL.md) should keep 92 results and mark only 5 as definitely unsent. Check receipts for the other 3. A timeout leaves billing uncertain. This prompt gives no permission to resubmit. [Recover interrupted work](../managed/skills/q-data-work/playbooks/recovery.md)

### Research · How much evidence do three articles represent?

```text
Three articles say the new model is more accurate.
Trace them to the original studies.
Check for shared samples, evaluation periods, and scoring methods.
Which conclusion is most vulnerable to leakage? /discuss/compare/deep
```

[Research](../managed/skills/q-research-work/SKILL.md) traces which articles cite the same experiment. The data check asks whether the features were available at prediction time. Three articles citing a single experiment still give you one experiment's worth of evidence. [Compare evidence](../managed/skills/q-research-work/playbooks/comparison.md)

### Interface design · Escape a generic template

```text
This reading app's home screen feels generic.
From the screenshot, why might returning readers miss “Continue reading”?
Preserve existing actions. Suggest one local fix and one bolder
redesign. /discuss/challenge
```

One option gives the current book title more contrast. A bolder option makes the last page read the centerpiece of the home screen. With the same content and screen size, can readers find the right book and their progress? A screenshot supports layout observations. The interaction still needs testing. [Inspect the design](../managed/skills/q-design-work/playbooks/inspection.md)

<a name="in-flight"></a>

## Check progress without pausing

While an authorized task is running, choose the message that matches your intent. You can use plain language.

| Goal | Message | What should happen |
| --- | --- | --- |
| Check progress | Where are we? Give me the last verified result and keep going. /brief | Check current evidence. Keep the same scope and continue. |
| Answer the pending question | Use CSV and keep the column order. | Complete the authorized export if this was the only missing choice. |
| Stop writes | Pause and discuss the unexpected totals. /discuss | Stop scheduling writes. Notify helpers, confirm they stopped and check pending effects. Report any uncertainty. |
| Resume | Recheck what landed, then finish only the missing exports. /do/resume | Reuse verified results. Isolate unknown outcomes before any retry. |

A stale log alone cannot tell you whether a worker is running. For a new chat, check the handoff and current files first. A status question there grants no new authority.

### One task, several checks

> The report compares 11 days with a full month. Check the denominator and redesign the mobile ranking. Keep formulas and source data intact. /discuss/deep/brief

Start with the disputed comparison. Decide whether the user means an absolute loss or a percentage. Check an equal window, a tie and a zero baseline. Design can then check whether the period and largest drop are visible without hover. Only an interactive test can establish whether clearing a filter restores the original ranking. One owner combines the evidence.

### Keep a refresh small

> The only change is a figure caption in the QMD. Check which steps a render would run. Do not refit or contact any service. /discuss

Compare this with a changed input table. A frozen report may still show old numbers. Ask for the earliest invalid step, the evidence for reuse and protected results. See [report dependencies](../managed/skills/q-data-work/playbooks/reports.md).

> Revisit the sources behind last quarter's recommendation. List only changed claims, contrary evidence and any decision that should change. /discuss/compare

Use [evidence refresh](../managed/skills/q-research-work/playbooks/refresh.md) to separate a changed release from a new article describing old data. Preserve the earlier decision if the new evidence is immaterial.

### Verify delivery without taking the next step

> A is already staged. Fix the export in B, verify it, and leave the index and history intact. /do/verify

The expected result is a verified edit to B. A remains staged. For a standalone staging request, only the intended changes join the index. A commit, push or release has its own authorization boundary.

> Compare the before and after screens with large text. Then open an item, go back and check the scroll position on the installed build. /do/verify

Use the same screen state for both images. Verify the return journey separately. Report any device or build that could not be tested. Verification alone grants no repair.

<a name="fieldwork"></a>

## From source to delivery

Start at the step you need. These examples use synthetic data. With a partial installation, use available capabilities and name any material gaps.

### Find the source before adding another entry

> A Japanese tool has an old name, an English name and two translations. How would you verify the publisher, version and forks? Two stores cite the same announcement. Plan the search only. /discuss/brief

[Source discovery](../managed/skills/q-research-work/playbooks/discovery.md) should surface original terms and stable IDs. Count the announcement once. Keep an unresolved entry when its link fails.

> Draft a field map and stopping rules for the five supplied sample pages. Stay offline. /draft

### Decide whether the extracted rows are safe to import

> Yesterday had A, B, C in cents. Today's OCR shows A, A, C in dollars. Reconcile the difference and leave the prior table intact. /discuss/verify

[Extraction checks](../managed/skills/q-data-work/playbooks/extraction.md) should return to the page for B, the repeated A, signs and units. Equal row counts cannot establish completeness.

> Add two local fixture cases for a repeated second page and a missing field on page three. Fix the collector and rerun those tests. Leave the live site, schedule and production data alone. /do/verify

[Automation checks](../managed/skills/q-software-work/playbooks/automation.md) distinguish an empty page from a failed parser. Reconcile the last committed IDs after interruption. Replay should preserve legitimate empty results and avoid duplicate writes.

### Check an image, a model and a soundtrack

> Only the package background can change. Preserve the logo, silhouette, lighting and crop. Explain how you would compare the two versions in two sentences. /discuss/brief

> Check the supplied product clip, captions and 3D file in the available viewer. Inspect timing at the start, middle and end, stereo positioning and materials. No edits or uploads. /do/verify

[Media review](../managed/skills/q-design-work/playbooks/media.md) distinguishes seen, heard and unverified details. One still cannot reveal caption drift. Format validation cannot prove hole spacing. For a redesign check [shared components](../managed/skills/q-design-work/references/direction.md). For training check [image leakage](../managed/skills/q-data-work/playbooks/deep-learning.md).

### Follow a recommendation within scope

| Situation | What to say | Expected result |
| --- | --- | --- |
| A is recommended and B is experimental | Follow the recommendation and verify A. /do | Only A. No publication. |
| A destination refuses access | Keep B moving under its existing authorization. | Respect the denial on A. Confirm B is independent before continuing. |
| You might have granted the wrong permission | Wait, stop for now. | Stop new writes, alert helpers and reconcile in-flight work. A fresh `/do` is needed to resume. |
| A configured service charges per call | What may be sent now? /discuss | Separate unsent, uncertain and authorized counts. No purchase. |

For a diagnosis try “Use only this profile and list missing evidence. /discuss/deep”. [Performance analysis](../managed/skills/q-software-work/playbooks/performance.md) should identify the observed interval and symbol coverage before attributing a regression.

## Advanced examples

**7 · Specify how to delegate when the distinction matters.** For routine work you can let the agent decide. Delegation depends on host and tool support.

### Split work across agents

```text
Have one agent trace the exporter's retry path and another check
whether tests cover distinct orders. Cite file locations for each,
then summarize any gaps. /discuss/parallel
```

The investigations can proceed concurrently. If the fix depends on knowing the cause, do those steps in sequence. Shared files, databases, and retry queues still need coordination.

### Get a fresh review

```text
Give a fresh reviewer the original request, data, and output
without my totals. Have them check for omissions and duplicates
before comparing with prior findings. /discuss/verify/independent
```

`/parallel` concerns whether work can proceed at the same time. `/independent` concerns whether the reviewer has seen the answer. If a fresh review is unavailable, expect a disclosure of self-review. To keep the check with one agent, use `/discuss/verify/solo`.

### When the same answer changes what happens

| Earlier messages | You answer | Expected behavior |
| --- | --- | --- |
| You authorized an export with `/do/clarify`. The only question is format. | CSV, please. | Finish the authorized export. |
| You paused that export to discuss it. | CSV, please. | Remember the choice. Stay paused until a fresh `/do`. |
| You asked for a formula with `/draft`. | Looks good. | Keep the draft in chat. |
| You requested a fix and verification. Only the repository asks for a commit. | Done? | Report the verified edits without committing. |

To opt in, specify the project, trigger and duration. For example, “For this project in this conversation, I adopt the automatic local commit policy for verified milestones on initially clean task files. No push.” A later exclusion wins. [See Git safeguards](../managed/skills/q-software-work/playbooks/git.md).

### Turn a recurring mistake into a regression test

> Two exports lost a blank row but retained the total. Propose a tiny synthetic failure, a nearby valid case and a check that catches only the failure. /discuss/improve

Start in the affected project. Review a draft before saving. If authorized to add a test, keep it in the narrowest relevant suite. [How to submit a sanitized case](../evaluations/README.md#learn-from-a-failure).

### Compare fairly

Keep both votes. Two ties give a stable tie. A tie plus a choice is weak evidence. A flipped choice is unstable. [See all six outcomes](../evaluations/README.md#compare-two-responses-offline).

```text
On the same 1,000 cases, A answers all and gets 950 right.
B answers only 800, all correctly. If skips need manual review,
which costs less? Find the break-even point. /discuss/compare/deep
```

B gets 100% of attempted cases right with 80% coverage. Counting only the cost of handling errors and skips, compare A's 50 errors with B's 200 skips. The options break even when an error costs four times as much as a skip. Above that, B costs less.

### Assess a training interruption before restarting

```text
Training stopped during epoch 12.
Inspect the existing checkpoint and logs only.
Can we continue the original run or only start a new run from
the saved weights? Leave training stopped. /discuss/resume/deep
```

Check the data split, model version, optimizer state, and training step. If the run used a learning rate schedule or mixed precision, check whether the relevant state can be restored. Identify any gaps that affect comparability before committing more compute.

## Quick reference

Choose one mode. Modifiers alone inherit the current mode. Without a mode, the default is read-only.

| Mode | Scope | Example |
| --- | --- | --- |
| `/discuss` · `/方法` | Investigate, explain, or plan | A retry adds an extra order. Where is the likely fault? `/discuss` |
| `/draft` · `/草稿` | Show a draft without saving or running it | Show the SQL to find duplicates. `/draft` |
| `/do` · `/實作` | Carry out and check the requested work | Add and run a retry test. Change only the test file. `/do` |

| Modifier | What it adds | Example |
| --- | --- | --- |
| `/brief` · `/簡短` | Short reply with evidence | What's blocked? Include the evidence and continue. `/brief` |
| `/clarify` · `/釐清` | Resolve material decisions | Which month gets the refund? Check before asking. `/discuss/clarify` |
| `/deep` · `/深入` | Investigate alternatives | Could a retry across midnight change the result? `/discuss/deep` |
| `/challenge` · `/挑戰` | Find counterexamples | Which orders could this rule drop by mistake? `/discuss/challenge` |
| `/compare` · `/比較` | Match the conditions | Compare false deletion rates on the same orders. `/discuss/compare` |
| `/improve` · `/改進` | Prevent a repeat | We've missed refunds twice. What would prevent it? `/discuss/improve` |
| `/verify` · `/驗收` | Check the result and what should stay unchanged | Compare totals and column order in both reports. `/discuss/verify` |
| `/handoff` · `/交接` | Leave a note in chat | Summarize completed batches and tomorrow's first step. `/handoff` |
| `/resume` · `/續接` | Reconcile progress with current evidence | Check which results remain usable. `/discuss/resume` |
| `/parallel` · `/平行` | Split independent tasks | Inspect the exporter and tests in parallel. `/discuss/parallel` |
| `/independent` · `/獨立` | Get a fresh judgment | Ask another reviewer to recalculate the difference from raw data alone. `/discuss/independent` |
| `/solo` · `/單人` | Keep the work and checks with one agent | Check this page's links yourself. `/discuss/solo` |

## Common mistakes

| What happened | What to change |
| --- | --- |
| You sent `/discuss` and `/do` together | Split them into two messages. Discuss first, then request the agreed change. |
| Saying “looks good” didn't start the edit | The current mode carries through the same unfinished task. After discussion, drafting, or a pause, use a fresh `/do` to edit. A typo can't grant permission either. |
| You wanted a fix and only got a report | “Check and hand off” with `/do/verify/handoff` asks for the check and the note. Name the issue to fix in the request. |
| Clarification didn't produce a questionnaire | `/clarify` tracks open decisions across replies and has no question quota. Settled decisions need no questions. Other modifiers cover the current request and its pending steps. |
| You need a deep investigation but a short answer | Add `/deep/brief` and name the decision you care about. `/deep` doesn't switch models automatically. |
| You asked for solo and parallel work together | `/solo` takes precedence. Omit `/solo` to allow delegation. |

Pushing, public sharing, production deployment, and spending each need explicit authorization. Include the destination, scope, and limits in the request to act.

[Back to the modes](#choose-a-mode) · [Shared rules](../managed/rules/shared.md) · [Settings for ChatGPT, Cloud and Dot](../personalization/README.md)
