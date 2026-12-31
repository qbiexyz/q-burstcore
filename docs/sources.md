# Sources and design choices

[Overview](../README.md) · [繁體中文](../README.zh-TW.md) · [Evaluation guide](../evaluations/README.md)

The [MIT license](../LICENSE) covers this project's own material. The external projects and publications below retain their respective terms. Links point to sources of ideas, documentation and further reading. This repository does not bundle third-party Skill packages, model weights, fonts or images.

| Question | Sources | What we kept |
| --- | --- | --- |
| Where does a rule belong? | [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md/), [Skills](https://developers.openai.com/codex/skills/), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Short shared defaults, deeper checks selected per task, and explicit ownership. |
| How can a change fail? | [pstack](https://github.com/cursor/plugins/tree/main/pstack), [Superpowers](https://github.com/obra/superpowers), [gstack](https://github.com/garrytan/gstack) | Trace affected consumers, challenge a key assumption, reproduce a fault, and verify the result. |
| How do we compare options fairly? | [Eval](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md), [Arena](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md), [OpenAI Skill evals](https://developers.openai.com/blog/eval-skills) | Matched inputs and anonymized judgments where useful. Allow a tie or an inconclusive result. |
| What survives a handoff? | [GSD Core](https://github.com/open-gsd/gsd-core), [ECC](https://github.com/affaan-m/ECC), [pstack session pickup](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/session-pickup.md) | Verify live state, identify uncertain effects, keep the minimum context needed to resume. |
| What should a reader see first? | [Impeccable](https://github.com/pbakaus/impeccable), [FT Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary), [full design references](../managed/skills/q-design-work/references/sources.md) | Judge the task, information hierarchy, real content and accessibility on the intended surface. |
| How do we trace a conclusion? | [PRISMA 2020](https://www.prisma-statement.org/prisma-2020), [Cochrane chapter 4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04) | Track search scope, exclusions and reports from the same underlying study. |
| Can training resume from these files? | [PyTorch checkpoints](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html), [reproducibility](https://docs.pytorch.org/docs/main/notes/randomness.html) | Check optimizer state, progress and random state before promising an exact continuation. |
| What explains a visible change? | pstack [Visual Parity](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/visual-parity.md) and [Runtime Forensics](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) | Compare matched screens and tie pauses to the action that caused them. |
| How do people install the Skills? | [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins), [Skill Installer](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md) | Offer one plugin or standalone folders, with a separate choice for shared rules. |
| Which settings belong in ChatGPT? | [Field limits](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions), [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | Keep everyday preferences portable and put project-specific detail in that project. |
| What can Cloud assume? | [Environment differences](https://learn.chatgpt.com/docs/environments/modes), [Codex customization](https://learn.chatgpt.com/docs/customization/overview) | Check actual resources and project instructions. Our `/do` convention is a preference. It cannot enforce tool permissions. |
| What can Dot carry over? | [Tasks and memory](https://learn.chatgpt.com/docs/dots/tasks-and-memory), [Dot controls](https://learn.chatgpt.com/docs/dots/controls) | Distinguish a handoff, a saved schedule, an approval rule and application access. |

## What informed 0.5.0

| Decision | Sources and limits |
| --- | --- |
| Keep four entry points | [OpenAI on writing Skills](https://learn.chatgpt.com/docs/build-skills) and [writing for agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) informed conditional links. Test implicit discovery separately on each host. |
| Reuse evidence | [Trace Forensics](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/trace-forensics.md) and [Reflect](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) informed artifact diagnosis and recurring corrections. No automatic edits to installed Skills. |
| Collect and reconcile records | [Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309), [Scrapy job recovery](https://docs.scrapy.org/en/latest/topics/jobs.html) and [Pandera validation](https://pandera.readthedocs.io/en/stable/lazy_validation.html) separate access, crawl progress and valid data. |
| Inspect media | [Image generation](https://learn.chatgpt.com/docs/image-generation), [glTF Validator](https://github.com/KhronosGroup/glTF-Validator) and [Audacity normalization](https://manual.audacityteam.org/man/normalize.html) inform edit boundaries, file checks and stereo balance. |
| Keep external data within scope | [OpenAI guardrails and review](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals) informs destination checks. Written guidance cannot enforce permissions. |

## What informed 0.4.0

| Decision | Source and limits |
| --- | --- |
| Start small and expand by task | [OpenAI on routing](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), [OpenSpec 2.4.2](https://github.com/Fission-AI/OpenSpec/releases/tag/v2.4.2) and [Superpowers 7.1.0](https://github.com/obra/superpowers/releases/tag/v7.1.0). Keep local edits small. Check the [current CLI's initial Skill list](https://learn.chatgpt.com/docs/build-skills) before blaming a description. |
| Keep a short decision trail | pstack's [Show Me Your Work](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) and [no-prose](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) informed handoffs and paired comparisons. No automatic log files or extra providers. |
| Compare results and routing separately | [Agent Skills evaluation](https://agentskills.io/skill-creation/evaluating-skills), [SkillsBench](https://arxiv.org/abs/2602.12670) and [downstream utility](https://arxiv.org/abs/2610.08875). The studies share tasks, and results can change with the host. |
| Bound the cost of a refresh | [Quarto](https://quarto.org/docs/projects/code-execution.html), [targets](https://docs.ropensci.org/tarchetypes/reference/tar_quarto.html) and [Pointblank](https://posit-dev.github.io/pointblank/reference/compare.html). Borrow dependency and comparison checks without requiring the packages. |
| Verify the actual surface | [Impeccable](https://github.com/pbakaus/impeccable), [Google DESIGN.md](https://github.com/google-labs-code/design.md), [Compose screenshot tests](https://developer.android.com/studio/preview/compose-screenshot-testing-with-testsuites) and [Playwright](https://github.com/microsoft/playwright-cli). A rendered frame has different evidence from an interaction. |
| Check distribution identity | [Vercel source advisory](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh). Check the actual publisher and bundled files before installation. |

## Changes evaluated in 0.3.0

The [GPT-6.3 guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices) motivates testing removed instructions on matched tasks. We separate [event evidence](https://developers.openai.com/codex/noninteractive/) from answer quality, using [App Server](https://developers.openai.com/codex/app-server/) for small probes. The [OpenCode fallback rules](https://opencode.ai/docs/instructions/#claudemd-fallback) inform the install preview. [GitHub Releases](https://docs.github.com/en/rest/releases/releases) are verified separately from a Git push.

## 來源與取捨

這套規則借鏡上列工具和文件，保留可獨立採用的協作習慣。共用規則界定權限，Skill 按需求補充檢查。專案驗收使用合成情境，[個人化設定](../personalization/README.md#繁體中文)把對話偏好、雲端工作範圍和 Dot 通知分開管理，實際權限仍由平台控制。MIT 適用於本專案自有內容，外部資料依各來源條款使用。
