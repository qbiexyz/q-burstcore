# q-burstcore

**Discuss. Draft. Do.**　[English](README.md) · [v0.5.0 更新](CHANGELOG.md) · [實測結果](evaluations/results.md#繁體中文) · [MIT](LICENSE)

讓 Codex 知道這次要討論、先看草稿，還是直接動手。另有四個選用的 Skills，分別協助你寫程式、核對資料、檢視設計和查證研究。

[免安裝試用](#try-it-in-one-chat)　·　[安裝 Skills](docs/plugin.md#繁體中文)　·　[完整設定](docs/setup.md#安裝與更新)　·　[實戰指南](docs/cookbook.zh-TW.md)　·　[個人化](personalization/README.md#繁體中文)　·　[案例](docs/examples.md#繁體中文)

**本版新增**　[跨語言找資料、擷取驗收、媒體與自動化](docs/cookbook.zh-TW.md#fieldwork)。若只裝一部分，沿用現有能力。技術受阻時可繼續獨立且已獲授權的工作。使用者叫停時，停止新寫入。

<a name="try-it-in-one-chat"></a>

## 先在一個對話裡試試

開新對話，貼上[共用規則](managed/rules/shared.md)作為指示，再單獨送出下面這句。免安裝，也不需要準備檔案。

> 一批 100 筆的付費請求，92 筆已有有效結果，5 筆沒送出，3 筆送出後逾時。可以確定還有幾筆待送？ /discuss/brief

**5 筆確定未送，這輪獲准送出的有 0 筆。** 其餘 3 筆要先查回執，才能判斷是否需要重送。好答案會保留 92 筆成果，並區分待送和結果不明的項目。這一步不會要求執行任何請求。[查看批次復原流程](managed/skills/q-data-work/playbooks/recovery.md)

**這題適合體驗。** 光看題目也能答對。想確認安裝狀態，可先用[唯讀檢查](docs/setup.md#唯讀檢查)，再開新對話核對實際載入。[查看行為實測與限制](evaluations/results.md#繁體中文)

## 在 Codex 持續使用

| 你想使用的功能 | 做法 |
| --- | --- |
| 三種模式和十二個修飾詞 | [合併共用規則](docs/setup.md#安裝與更新)，先確認 `CODEX_HOME` 和 `AGENTS.override.md`。 |
| [四個 Skills](managed/skills/) 或只選一個 | [從 GitHub 安裝](docs/plugin.md#繁體中文)。外掛與單獨安裝擇一，避免同名重複。 |
| 兩者都要 | 分別設定規則和 Skills，另開新對話確認兩者各自生效。 |

**想請 Codex 幫忙？** 在 Codex 打開已檢查過的專案副本，送出這句。

> 請讀 docs/setup.md。若已納管，依 docs/managed.md 核對後只回報狀態，不更換檔案。初次安裝規則才繼續以下步驟。確認實際的 Codex 主目錄、覆寫檔與既有指示。若有衝突或目標不明就先停下。否則先在 Git 之外備份現有使用者指示，再合併 managed/rules/shared.md 並驗證。保留無關內容，不動 Skills 與帳號設定，不推送。 /do

[根目錄的 AGENTS.md](AGENTS.md) 用於維護儲存庫。個人偏好留在 Git 之外。外掛只提供 Skills。這些對話約定適用於介面交給模型的文字，實際能做什麼仍由工具與環境權限決定。

## 先選模式，再補充需求

依照共用規則，Codex 預設唯讀，並以你的語言回覆。一次選擇**一種模式**。句首、句尾都可以。若 CLI 攔截開頭的斜線指令，放在句尾即可。中英文可以混用，`/draft/brief`、`/草稿 /簡短` 和 `/draft/簡短` 意思相同。

| 模式 | English | 範圍 |
| --- | --- | --- |
| `/方法` | `/discuss` | 分析、比較或規劃，省略可直接執行的內容。 |
| `/草稿` | `/draft` | 只在聊天裡展示草稿，可以包含可執行的程式碼。 |
| `/實作` | `/do` | 執行並驗證交辦的工作。只要求診斷，就做到診斷為止。 |

同一項未完成的任務會沿用模式。切回討論、草稿或另開對話後，若要繼續修改，請再次加上 `/實作`。單說「看起來不錯」不會開啟實作。推送、部署到正式環境和付費等操作，各自需要明確授權。

**十二個選用的修飾詞**可以組合使用，補充工作方式，授權範圍維持不變。

| 修飾詞 | English | 適用時機 |
| --- | --- | --- |
| `/釐清` | `/clarify` | 釐清會改變結果的重要決定。 |
| `/簡短` | `/brief` | 縮短回覆，保留必要證據。 |
| `/挑戰` | `/challenge` | 檢驗假設，找出可能失敗的情況。 |
| `/驗收` | `/verify` | 核對結果，以及應該維持原樣的部分。 |
| `/交接` | `/handoff` | 在聊天中整理進度，方便下一個對話接手。 |
| `/續接` | `/resume` | 先核對目前檔案與先前成果，再接續工作。 |
| `/比較` | `/compare` | 用相同輸入和標準衡量方案。 |
| `/改進` | `/improve` | 找出能避免問題重演的最小改動。 |
| `/深入` | `/deep` | 追查其他可能的解釋與邊界情況。 |
| `/平行` | `/parallel` | 環境支援時，把能獨立進行的工作分給多個 Agent。 |
| `/獨立` | `/independent` | 請未參與原工作的審查者根據原始證據判斷。 |
| `/單人` | `/solo` | 由同一個 Agent 完成並自查，優先於委派要求。 |

### 換對話時怎麼接手

在原對話送出這句，再到同一個專案開新對話，貼上產生的交接摘要。

> 整理訂單重試問題的修正進度、驗證過的版本，以及下一個還沒測的案例。 /handoff/brief

在新對話中，隨摘要附上以下**其中一句**。

- **只查進度** — `/discuss/resume/brief` 對照交接摘要和目前檔案，還缺什麼？
- **繼續動手** — `/do/resume/brief` 先核對現況，再補上「不同訂單、品項相同」缺少的測試並執行。匯出程式維持原樣。

到[實戰指南](docs/cookbook.zh-TW.md)看交接摘要範本、推薦搭配，以及從討論到驗收的完整流程。

## 需要多查一步時，加一個 Skill

四個選用的 Skills 共連到 **32 份工作流程（playbooks）**。挑適合手上工作的 Skill，就能替原有工具補上關鍵提問與檢查。

| Skill | 值得多問的一句話 | 工作流程範例 |
| --- | --- | --- |
| [q-data-work](managed/skills/q-data-work/SKILL.md) | 中斷前，哪些批次已經完成？ | [批次復原](managed/skills/q-data-work/playbooks/recovery.md) |
| [q-design-work](managed/skills/q-design-work/SKILL.md) | 讀者回來時，找得到上次讀到的那一頁嗎？ | [設計檢視](managed/skills/q-design-work/playbooks/inspection.md) |
| [q-software-work](managed/skills/q-software-work/SKILL.md) | 下次重試又出錯，哪個測試能抓到？ | [專案檢查](managed/skills/q-software-work/playbooks/checks.md) |
| [q-research-work](managed/skills/q-research-work/SKILL.md) | 換成相同輸入，速度較快的方案還會勝出嗎？ | [公平比較](managed/skills/q-research-work/playbooks/comparison.md) |

同一份儀表板，查數字時先核對資料，改版時先看閱讀任務。只有兩種問題都存在才合併檢查。查看[混合工作與進度問法](docs/cookbook.zh-TW.md#in-flight)和[新舊版抽測](evaluations/smoke.md#中文操作)。

## 各平台支援範圍

| 平台 | 可選內容 | 驗證範圍 |
| --- | --- | --- |
| 本機 Codex | 共用規則、獨立 Skills 或[單一外掛](docs/plugin.md#繁體中文) | [Windows 證據與限制](evaluations/results.md#繁體中文)與[三平台套件檢查](.github/workflows/check.yml) |
| OpenCode | [手動合併規則](docs/setup.md#只裝規則) | 已列出後備指示的檢查方式，尚未實機驗證。 |
| ChatGPT、Codex Cloud、Dot | 手動貼上的偏好範本 | 各平台分別設定，行動權限由平台控制。 |

**Git 提交**　只要求修改或驗證時，暫存區維持原狀。只有本人當次要求，或已明確採納該專案的自動提交政策且條件成立時，才可本機提交。專案檔單方面要求並不足夠。推送另需授權。[查看交接與提交情境](evaluations/pilot.md#中文操作)

<a name="chatgpt-與-dot"></a>

## ChatGPT、Codex Cloud 與 Dot

到[個人化設定總覽](personalization/README.md#繁體中文)選擇一個欄位和一種語言。這些文字供手動貼上。更新本機規則或安裝 Skills 不會改動帳號。

- [ChatGPT](personalization/chatgpt.md#繁體中文) 可以白話交辦，在對話拿到成品。完整版與精簡版都支援 12 組簡寫。
- [Codex Cloud](personalization/codex-cloud.md#繁體中文) 依雲端可用環境工作。預設只讀，明確使用 `/do` 或 `/實作` 才能修改。推送另需授權。
- [Dot](personalization/dot.md#繁體中文) 只追蹤已交辦事項，重大風險才打斷你。另看[九項行動規則](personalization/dot-rules.md#繁體中文)。

[跨平台實戰](docs/cookbook.zh-TW.md#cross-platform)示範如何從一則更新通知，走到分析、修正、驗證和本機交接。

[AI Agent Library](https://app.notion.com/p/AI-Agent-Library-43644e64e8ed801382aac9571bc17bf6?source=copy_link) 是我在 Notion 整理的 Skills、工作流和指南，收錄開發 q-burstcore 時的參考資料。

[Skill 清單](managed/manifest.json) · [驗收指南](evaluations/README.md) · [參考來源](docs/sources.md) · [MIT 授權條款](LICENSE)
