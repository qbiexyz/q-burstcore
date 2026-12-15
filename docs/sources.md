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
| What belongs in an account? | [ChatGPT personalization](https://openai.com/academy/personalization/), [Dot controls](https://learn.chatgpt.com/docs/dots/controls) | Separate writing preferences, task instructions and approval controls. |

## Changes evaluated in 0.3.0

The [GPT-6.3 guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices) motivates testing removed instructions on matched tasks. We separate [event evidence](https://developers.openai.com/codex/noninteractive/) from answer quality, using [App Server](https://developers.openai.com/codex/app-server/) for small probes. The [OpenCode fallback rules](https://opencode.ai/docs/instructions/#claudemd-fallback) inform the install preview. [GitHub Releases](https://docs.github.com/en/rest/releases/releases) are verified separately from a Git push.

## 來源與取捨

這套規則借鏡上列工具和文件，保留可獨立採用的協作習慣。共用規則界定權限，Skill 按需求補充檢查。專案驗收使用合成情境，手動設定的帳號文字與本機安裝分開。MIT 適用於本專案自有內容，外部資料依各來源條款使用。
