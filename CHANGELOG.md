# Changelog

[English](README.md) · [繁體中文](README.zh-TW.md)

## Unreleased

- Refresh the [ChatGPT and Dot templates](personalization/README.md) and add standalone [Codex Cloud instructions](personalization/codex-cloud.md). The [cookbook](docs/cookbook.md#cross-platform) covers a handoff without transferring permission. Add bilingual checks for copy length, shortcut coverage and example pairs. Account setup remains manual. The installed rules and Skills are unchanged.

**繁體中文**　重整 [ChatGPT 和 Dot 範本](personalization/README.md#繁體中文)，新增 [Codex Cloud 獨立版](personalization/codex-cloud.md#繁體中文)、[跨平台實戰](docs/cookbook.zh-TW.md#cross-platform)和雙語驗收。帳號仍由本人手動設定，無須重裝本機規則或 Skills。

## 0.5.0 · 2027-01-01

- Keep all three modes, twelve modifiers and four Skill names. Distinguish withdrawal of consent from a technical block on one operation. Recommendations exclude optional alternatives. Configured services still need permission for separately billed requests.
- Add four [task guides](docs/cookbook.md#fieldwork) for source discovery, extraction quality, media review and automation. Extend existing guides for visual training data, design systems, trace analysis and recurring corrections.
- Preserve leading controls when exporting offline comparisons. The previous formatter placed background ahead of 38 requests beginning with a primary mode. This counts affected inputs, not model failures.
- Add 14 synthetic cases and separate [observed guide reads](evaluations/smoke.md) from Skill entry, task quality and side effects. Older observations remain readable. No account migration or new service is required.

**繁體中文**　保留既有指令與四個 Skills，新增[跨領域實戰](docs/cookbook.zh-TW.md#fieldwork)。修正評測組題順序，區分使用者暫停、工具受阻與付費授權。升級時請更新完整的四個資料夾，規則仍可單獨使用。

## 0.4.0 · 2026-12-25

**Keep work moving, preserve the boundary.** A plain status question keeps an active task going. A pause stops new writes and propagates to helpers. Reconcile in-flight effects before retrying. Editing alone leaves the Git index unchanged.

- Keep the three modes, twelve modifiers and four Skill names. Use a smaller entry for each Skill and 28 playbooks, including [computational reports](managed/skills/q-data-work/playbooks/reports.md) and [evidence updates](managed/skills/q-research-work/playbooks/refresh.md).
- Separate design feedback from technical inspection, device and browser journeys from screenshots, and confirmed work from permission to retry.
- Align Doctor and package validation with the manifest's file inventory. When maintaining a fork, list each Skill file before validating. Existing installs require no account changes.
- [Compare small old/new samples](evaluations/smoke.md) with task outcome, authorization, activation and cost kept separate. The original [pilot](evaluations/pilot.md) is still available.

### 本版重點

查進度可繼續原工作，明確暫停時同步通知子代理。只修檔不動暫存區。四個 Skills 維持原名，新增 QMD 報告與研究更新流程，補強跨領域分工、介面驗收和重試判斷。套件與 Doctor 共用檔案清單，另附小型新舊版對照工具。詳見[實戰指南](docs/cookbook.zh-TW.md)與[驗收方式](evaluations/smoke.md#中文操作)。

## 0.3.0 · 2026-12-15

**Discuss. Draft. Do.** A repository asking for commits no longer qualifies on its own. Automatic local commits require explicit user adoption for that project, initially clean task paths and a verified milestone. Current exclusions take precedence. Push still needs separate authorization.

- Distinguish waiting for an answer from suspended work. Keep all three modes and twelve modifiers. Reuse the four Skills and 26 playbooks.
- [Check your installation](docs/setup.md#read-only-check). Review the [recorded update procedure](docs/managed.md) only if you use it.
- [Compare real behavior](evaluations/pilot.md) in 14 tasks, separately from 114 static cases. See [actual evidence and gaps](evaluations/results.md).
- **Grader change** — callers consuming `tie` should now handle `stable tie`, `unstable` and `weak preference`. The other three outputs are unchanged.

### 本版重點

保留既有指令與四個 Skills。專案檔自行要求提交無法授權。只有本人當次要求，或明確採納該專案自動提交政策並符合條件時才提交。回答格式問題可以接續已授權的工作，暫停後則要重新授權。新增[安裝檢查](docs/setup.md#唯讀檢查)、[行為評估](evaluations/pilot.md#中文操作)和[實測紀錄](evaluations/results.md#繁體中文)。盲評改為區分穩定平手、結果不穩與微弱偏好。

## 0.2.0 · 2026-12-15

- Install the four Skills together from the [project marketplace on GitHub](docs/plugin.md) or choose individual folders. Shared rules and personal preferences stay separate.
- Follow the [cookbook](docs/cookbook.md) from the first request to independent review. Try [five small cases](docs/examples.md) without sharing private inputs.
- Choose among 26 playbooks. New coverage includes evidence appraisal, statistical inference, ML, neural network checkpoints, Android profiling, visual comparison and Git delivery.
- Keep one copy of each Skill. Prefixes and suffixes both work when the host delivers them. Check which files load after an update.
- The package check now covers case identities, criteria, internal links and plugin metadata. See [evaluation scope](evaluations/README.md) for behavioral limits.

### 繁體中文

本版新增 GitHub 外掛入口，重寫[實戰指南](docs/cookbook.zh-TW.md)，四個 Skills 共含 26 份流程。新增研究設計與引用查核、統計與神經網路續訓、Android 效能與畫面比對、Git 交付驗證。檢查流程可偵測遺漏案例與失效的內部連結。

**既有使用者**　若已單獨管理四個 Skills，沿用原方式更新即可。更新前比對本機差異並保留備份。全域規則、個人偏好與帳號範本分開管理。[更新與復原](docs/setup.md#安裝與更新)

## Initial public snapshot · 2026-12-14

[First public rules and Skills](https://github.com/qbiexyz/q-burstcore/commit/2f9e59e8433dfe16c06283779271ee1b539b1773) and [first bilingual cookbook](https://github.com/qbiexyz/q-burstcore/commit/a2eea9ab422e8bf3ab25ce26c35e0e2d5ae94fd9).
