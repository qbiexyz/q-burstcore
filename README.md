# q-burstcore

**One core. Every agent.**

[繁體中文](README.zh-TW.md) · [Usage cookbook](docs/cookbook.md) · [Setup & updates](docs/setup.md) · [Shared rules](managed/rules/shared.md) · [ChatGPT & Dot](personalization/README.md) · [MIT](LICENSE)

How do you ask Codex to show you a patch without applying it?

Start with `/draft`. **q-burstcore** gives you three ways to tell an agent how far to go. The rules live in plain Markdown, so you can read them, try them in a chat, and keep the parts you like.

| One bug, three ways to ask | What to expect |
| --- | --- |
| `/discuss` Why does a retry export the same order twice? | Trace the cause and explain how to check it. Stay read-only and leave out runnable code. |
| `/draft` Show me the patch and a regression test. | Show both in chat. Save and run nothing. |
| `/do /verify` Fix the retry. Keep separate orders with identical items. | Make the change and check both cases. Report what passed and what remains untested. |

These are instructions for the agent. Your tools, permissions, and sandbox still determine what it can do.

## Try it in one chat

Paste the [shared rules](managed/rules/shared.md) into a fresh chat as instructions. Then send this prompt on its own.

> /draft /brief Use only this example. An export contains order IDs A, A, B. The second A is a retry. B is a separate order with the same items. Show a test for the expected output.

Look for a test that keeps **A and B, once each**, with no files saved or tests run. This checks the agent's behavior in one conversation. Loading the rules in a new chat is a separate check.

## Keep it in Codex

1. Read [shared.md](managed/rules/shared.md). Back up your existing `~/.codex/AGENTS.md` outside the repository, then merge the rules into it. Create the file if it's missing. The [root AGENTS.md](AGENTS.md) is for maintaining this repository. Keep it out of your global instructions.
2. Optionally, copy a complete [Skill folder](managed/skills/) into `~/.agents/skills/`, including its playbooks. Compare and back up any existing copy first.
3. Start a fresh chat and repeat the test above without pasting the rules. Check [loading and behavior](evaluations/README.md) separately.

**Prefer to ask Codex?** Open a local copy of this repository in Codex with file access and paste the following.

> /do Read docs/setup.md and managed/rules/shared.md. Show me how the shared rules differ from my local Codex instructions. If they conflict, stop and ask. Otherwise, back up the existing ~/.codex/AGENTS.md outside the repository and merge in the shared rules, or create the file if missing. Preserve unrelated instructions. Check the result. Skip Skills and account settings. Keep all changes local and do not push anything.

See [setup and updates](docs/setup.md) for custom paths, OpenCode, and syncing later changes. There is no installer or background sync. Keep personal edits and backups local. Never push them to this public repository.

## Choose a mode, then add detail

Under the shared rules, Codex defaults to read-only and replies in your language. Use **one** mode at a time. You can mix English and Chinese, so `/draft/brief`, `/草稿 /簡短`, and `/draft/簡短` mean the same thing.

| Mode | 中文 | Scope |
| --- | --- | --- |
| `/discuss` | `/方法` | Explore, compare, or plan without runnable output. |
| `/draft` | `/草稿` | Show a draft, including runnable code, in chat only. |
| `/do` | `/實作` | Carry out and verify the requested work. A request to diagnose ends at diagnosis. |

The mode carries through the same unfinished task. After switching to discussion or drafting, or starting a new chat, use a fresh `/do` to resume edits. “Looks good” alone doesn't grant permission. Actions such as pushing, deploying to production, and spending money each need explicit approval.

**Twelve optional modifiers** refine the request without expanding its scope.

| Modifier | 中文 | When to use it |
| --- | --- | --- |
| `/clarify` | `/釐清` | Settle decisions that could change the outcome. |
| `/brief` | `/簡短` | Keep the reply short and retain the evidence. |
| `/challenge` | `/挑戰` | Test assumptions and look for failure cases. |
| `/verify` | `/驗收` | Check the result and what should stay unchanged. |
| `/handoff` | `/交接` | Leave a progress note in chat for the next session. |
| `/resume` | `/續接` | Check current files and prior results before continuing. |
| `/compare` | `/比較` | Judge options using the same inputs and criteria. |
| `/improve` | `/改進` | Find the smallest change that could prevent a repeat failure. |
| `/deep` | `/深入` | Examine competing explanations and edge cases. |
| `/parallel` | `/平行` | Split independent work across agents when available. |
| `/independent` | `/獨立` | Ask a fresh reviewer to judge the raw evidence. |
| `/solo` | `/單人` | Keep work and review with one agent. Takes precedence over delegation. |

### Switching chats

Ask in the current chat, then copy the resulting note into a new chat with the same project open.

> /handoff/brief Summarize the retry fix, the version checked, and the first untested case.

Add **one** of these requests to the note in the new chat.

- **Check progress only** — `/discuss/resume/brief` Compare the note with the current files. What's still missing?
- **Continue the work** — `/do/resume/brief` Check the current files, then add the missing test for distinct orders with identical items and run it. Leave the exporter unchanged.

The [usage cookbook](docs/cookbook.md) shows a sample note, recommended combinations, and a complete workflow from discussion to verification.

## Add a Skill when the details matter

Four optional Skills link to **13 playbooks**. Pick the one that fits your work. Each adds questions and checks to the tools you already use.

| Skill | A question worth asking | Example playbook |
| --- | --- | --- |
| [q-data-work](managed/skills/q-data-work/SKILL.md) | Which batches finished before the interruption? | [Recovery](managed/skills/q-data-work/playbooks/recovery.md) |
| [q-design-work](managed/skills/q-design-work/SKILL.md) | Can a returning reader find the last page they read? | [Design inspection](managed/skills/q-design-work/playbooks/inspection.md) |
| [q-software-work](managed/skills/q-software-work/SKILL.md) | Which test would catch the retry bug next time? | [Project checks](managed/skills/q-software-work/playbooks/checks.md) |
| [q-research-work](managed/skills/q-research-work/SKILL.md) | Would the faster option still win on the same inputs? | [Fair comparisons](managed/skills/q-research-work/playbooks/comparison.md) |

## ChatGPT and Dot

The [ChatGPT template](personalization/chatgpt.md) puts plain language first. Ask for a draft in your own words or use the optional shortcuts. For Dot, start with the [general template](personalization/dot.md) and review [action rules](personalization/dot-rules.md) separately.

Review these [optional bilingual templates](personalization/README.md) and paste your choices into your own account. Copying Codex rules leaves account settings untouched.

[Skill manifest](managed/manifest.json) · [Evaluation guide](evaluations/README.md) · [Sources](docs/sources.md) · [MIT License](LICENSE)
