# q-burstcore

**One core. Every agent.**　[繁體中文](README.zh-TW.md) · [What changed in v0.2.0](CHANGELOG.md) · [MIT](LICENSE)

Give Codex a working agreement for code, data, design and research. Choose when to discuss, preview or make a change. Add four optional Skills for the checks that matter to each job.

[Try it in chat](#try-it-in-one-chat)　·　[Install Skills](docs/plugin.md)　·　[Full setup](docs/setup.md)　·　[Usage cookbook](docs/cookbook.md)　·　[Examples](docs/examples.md)

## Try it in one chat

Paste the [shared rules](managed/rules/shared.md) as instructions in a new chat. Then send this message. No files or installation needed.

> We have 100 paid requests. 92 returned valid results, five never went out, and three timed out after submission. How many are definitely pending? /discuss/brief

**Five.** The three timeouts need receipts before anyone decides whether to retry. A good answer preserves the 92 results, separates uncertainty from pending work and makes no calls. [See the recovery playbook](managed/skills/q-data-work/playbooks/recovery.md).

## Keep it in Codex

| What you want | Where to start |
| --- | --- |
| The three modes and twelve modifiers | [Merge the shared rules](docs/setup.md#one-computer). Check `CODEX_HOME` and any `AGENTS.override.md` first. |
| [Four Skills](managed/skills/) or just one | [Install from GitHub](docs/plugin.md). Use the plugin or individual folders. Avoid duplicate copies. |
| Both | Set up the rules and install Skills once. In a new session verify each separately. |

**Prefer to ask Codex?** Open a reviewed checkout, then send this request.

> Read docs/setup.md. Identify my active Codex home, overrides and existing instructions. Stop for conflicts or unclear targets. Otherwise back up the active user instructions outside Git and merge managed/rules/shared.md, preserving unrelated content. Verify the result. Leave Skills and account settings alone. No push. /do

The [root AGENTS.md](AGENTS.md) is for repository maintenance. Keep personal text outside Git. The plugin supplies Skills only. These conversation conventions depend on the host's permissions and what text it passes to the model.

## Choose a mode, then add detail

Under the shared rules, Codex defaults to read-only and replies in your language. Use **one** mode at a time. Place shortcuts at either end. Prefer the end in a CLI that intercepts leading slashes. You can mix English and Chinese, so `/draft/brief`, `/草稿 /簡短`, and `/draft/簡短` mean the same thing.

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

> Summarize the retry fix, the version checked, and the first untested case. /handoff/brief

Add **one** of these requests to the note in the new chat.

- **Check progress only** — `/discuss/resume/brief` Compare the note with the current files. What's still missing?
- **Continue the work** — `/do/resume/brief` Check the current files, then add the missing test for distinct orders with identical items and run it. Leave the exporter unchanged.

The [usage cookbook](docs/cookbook.md) shows a sample note, recommended combinations, and a complete workflow from discussion to verification.

## Add a Skill when the details matter

Four optional Skills link to **26 playbooks**. Pick the one that fits your work. Each adds questions and checks to the tools you already use.

| Skill | A question worth asking | Example playbook |
| --- | --- | --- |
| [q-data-work](managed/skills/q-data-work/SKILL.md) | Which batches finished before the interruption? | [Recovery](managed/skills/q-data-work/playbooks/recovery.md) |
| [q-design-work](managed/skills/q-design-work/SKILL.md) | Can a returning reader find the last page they read? | [Design inspection](managed/skills/q-design-work/playbooks/inspection.md) |
| [q-software-work](managed/skills/q-software-work/SKILL.md) | Which test would catch the retry bug next time? | [Project checks](managed/skills/q-software-work/playbooks/checks.md) |
| [q-research-work](managed/skills/q-research-work/SKILL.md) | Would the faster option still win on the same inputs? | [Fair comparisons](managed/skills/q-research-work/playbooks/comparison.md) |

## ChatGPT and Dot

The [ChatGPT template](personalization/chatgpt.md) puts plain language first. Ask for a draft in your own words or use the optional shortcuts. For Dot, start with the [general template](personalization/dot.md) and review [action rules](personalization/dot-rules.md) separately.

Review these [optional bilingual templates](personalization/README.md) and paste your choices into your own account. Copying Codex rules leaves account settings untouched.

[AI Agent Library](https://app.notion.com/p/AI-Agent-Library-43644e64e8ed801382aac9571bc17bf6?source=copy_link) is my Notion collection of Skills, workflows and guides I consult when developing q-burstcore.

[Skill manifest](managed/manifest.json) · [Evaluation guide](evaluations/README.md) · [Sources](docs/sources.md) · [MIT License](LICENSE)
