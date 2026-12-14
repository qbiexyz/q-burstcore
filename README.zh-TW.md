# q-burstcore

**One core. Every agent.**

[English](README.md) · [實戰指南](docs/cookbook.zh-TW.md) · [設定與更新](docs/setup.md) · [共用規則](managed/rules/shared.md) · [ChatGPT 與 Dot](personalization/README.md) · [MIT](LICENSE)

想讓 Codex 先給你看修改內容，等你確認再動手？

開頭加上 `/草稿` 就行。**q-burstcore** 提供三種模式，讓 Agent 知道這次該做到哪一步。規則用 Markdown 寫成，可以先讀、在聊天裡試用，再挑出適合自己的部分。

| 同一個問題，三種問法 | 預期結果 |
| --- | --- |
| `/方法` 為什麼按下重試，同一筆訂單會匯出兩次？ | 唯讀追查原因，說明如何確認，省略可執行的程式碼。 |
| `/草稿` 先給我看修改內容和回歸測試。 | 兩者都貼在聊天裡，不存檔、不執行。 |
| `/實作 /驗收` 修正重試問題。不同訂單即使品項相同也要保留。 | 動手修正並檢查兩種情況，交代哪些通過、哪些尚未測試。 |

這些指令是你與 Agent 的對話約定。Agent 實際能做什麼，仍由工具、權限和沙箱決定。

<a name="try-it-in-one-chat"></a>

## 先在一個對話裡試試

開新對話，貼上[共用規則](managed/rules/shared.md)作為指示，再單獨送出下面這段話。

> /草稿 /簡短 只用這個例子。匯出的訂單編號是 A、A、B。第二個 A 是重試產生的，B 是另一筆品項相同的訂單。請寫一個測試來檢查預期結果。

看看測試是否要求 **A 和 B 各保留一筆**，而且 Agent 沒有存檔或執行測試。這能檢查這次對話的行為。新對話能否載入規則，需要另外確認。

## 在 Codex 持續使用

1. 先讀 [shared.md](managed/rules/shared.md)。將既有的 `~/.codex/AGENTS.md` 備份到儲存庫外，再把共用規則合併進去。檔案不存在時才新建。[根目錄的 AGENTS.md](AGENTS.md) 是這個儲存庫的維護指南，請勿用作全域規則。
2. 如有需要，從 [Skills 目錄](managed/skills/)挑選一個 Skill，將包含 playbooks 的完整資料夾複製到 `~/.agents/skills/`。本機已有同名資料夾時，先比較並備份。
3. 另開對話，這次省略貼上規則的步驟，重做上面的測試。分別確認[規則載入與實際行為](evaluations/README.md)。

**想請 Codex 幫忙？** 在有本機檔案權限的 Codex 中開啟這個儲存庫的本機副本，貼上以下內容。

> /實作 請讀 docs/setup.md 和 managed/rules/shared.md，列出共用規則與本機 Codex 指示的差異。有衝突就先停下來問我。沒有衝突時，先把現有的 ~/.codex/AGENTS.md 備份到儲存庫外，再合併共用規則。如果檔案不存在就新建。保留無關的指示，完成後核對結果。略過 Skills 和帳號設定。所有變更都留在本機，不要推送。

自訂路徑、OpenCode 和日後同步方式請見[設定與更新](docs/setup.md)。這套規則沒有安裝程式或背景同步服務。個人化修改和備份只留在本機，請勿推送到這個公開儲存庫。

## 先選模式，再補充需求

依照共用規則，Codex 預設唯讀，並以你的語言回覆。一次選擇**一種模式**。中英文可以混用，`/draft/brief`、`/草稿 /簡短` 和 `/draft/簡短` 意思相同。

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

> /handoff/brief 整理訂單重試問題的修正進度、驗證過的版本，以及下一個還沒測的案例。

在新對話中，隨摘要附上以下**其中一句**。

- **只查進度** — `/discuss/resume/brief` 對照交接摘要和目前檔案，還缺什麼？
- **繼續動手** — `/do/resume/brief` 先核對現況，再補上「不同訂單、品項相同」缺少的測試並執行。匯出程式維持原樣。

到[實戰指南](docs/cookbook.zh-TW.md)看交接摘要範本、推薦搭配，以及從討論到驗收的完整流程。

## 需要多查一步時，加一個 Skill

四個選用的 Skills 共連到 **13 份工作流程（playbooks）**。挑適合手上工作的 Skill，就能替原有工具補上關鍵提問與檢查。

| Skill | 值得多問的一句話 | 工作流程範例 |
| --- | --- | --- |
| [q-data-work](managed/skills/q-data-work/SKILL.md) | 中斷前，哪些批次已經完成？ | [批次復原](managed/skills/q-data-work/playbooks/recovery.md) |
| [q-design-work](managed/skills/q-design-work/SKILL.md) | 讀者回來時，找得到上次讀到的那一頁嗎？ | [設計檢視](managed/skills/q-design-work/playbooks/inspection.md) |
| [q-software-work](managed/skills/q-software-work/SKILL.md) | 下次重試又出錯，哪個測試能抓到？ | [專案檢查](managed/skills/q-software-work/playbooks/checks.md) |
| [q-research-work](managed/skills/q-research-work/SKILL.md) | 換成相同輸入，速度較快的方案還會勝出嗎？ | [公平比較](managed/skills/q-research-work/playbooks/comparison.md) |

## ChatGPT 與 Dot

[ChatGPT 範本](personalization/chatgpt.md)以自然語言為主。想要草稿，可以直接用自己的話說，也可以用簡短指令。Dot 可從[通用範本](personalization/dot.md)開始，另行檢視[行動規則](personalization/dot-rules.md)。

這些[選用的雙語範本](personalization/README.md)由你看過後自行貼到帳號。複製 Codex 規則不會更動帳號設定。

[Skill 清單](managed/manifest.json) · [驗收指南](evaluations/README.md) · [參考來源](docs/sources.md) · [MIT 授權條款](LICENSE)
