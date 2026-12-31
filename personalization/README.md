# Personalization for ChatGPT, Codex Cloud and Dot

[繁體中文](#繁體中文) · [Project overview](../README.md) · [Cross-platform example](../docs/cookbook.md#cross-platform) · [Practice cases](../evaluations/personalization.md)

**Start where the work will happen.** These are independent, optional instructions. Pick one language and one block per field. Updating this repository, installing Skills or editing a local file leaves your account settings alone.

| Where you are working | What to use | What happens with “fix the duplicated heading” |
| --- | --- | --- |
| ChatGPT | [Full](chatgpt.md#full) or [compact](chatgpt.md#compact) | Get corrected text in chat. No file edit. Plain requests work alongside 12 shortcuts. |
| Codex Cloud on desktop or web | [Cloud template](codex-cloud.md#cloud-template) | Read-only diagnosis. Add `/do` to edit and verify in the cloud workspace. |
| Dot | [General template](dot.md#general-template) and optional [action rules](dot-rules.md) | Suggest a correction. A shared edit needs confirmation. No automatic delegation. |
| Codex on the selected computer | [Local setup](../docs/setup.md) | Use local `AGENTS.md` and applicable repository guidance. The shared rules also require `/do` for changes. |

## Try it safely

1. Back up existing settings privately. Resolve conflicts. Leave out credentials, private links, identifiers and raw conversation history.
2. Paste only the contents of the selected text block. Each block shows its length. Check the actual field limit, save and reopen to compare the last line. If a field is absent, leave that surface unconfigured.
3. Try [ordinary and boundary cases](../evaluations/personalization.md) with fictional inputs in fresh chats. Text integrity, actual loading and tool approvals require different evidence. To undo, restore the previous text and review any separately configured rules or schedules.

## Make it yours

Keep durable preferences here. Put one-off tasks in the request, [project constraints](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) in the relevant project and repeatable procedures in [Skills](../README.md). Review what you want remembered across chats. The personal copies belong outside Git.

ChatGPT uses three modes and nine modifiers. Cloud adds `/solo`, `/parallel` and `/independent` and defaults to read-only. Dot uses direct assignments, notification criteria and [approval settings](dot-rules.md#check-the-boundary). A handoff supplies facts. Authorize each new task at its destination. See the [step-by-step example](../docs/cookbook.md#cross-platform).

## 繁體中文

[專案總覽](../README.zh-TW.md) · [跨平台實戰](../docs/cookbook.zh-TW.md#cross-platform) · [驗收情境](../evaluations/personalization.md#個人化驗收)

**先看這次工作在哪裡做。** 每個欄位分開選用，只貼一個語言的一段文字。更新儲存庫、安裝 Skills 或編輯本機檔案都不會修改帳號設定。

| 工作位置 | 選用內容 | 同樣說「幫我修好重複標題」 |
| --- | --- | --- |
| ChatGPT | [完整版](chatgpt.md#完整版)或[精簡版](chatgpt.md#精簡版) | 在對話提供改好的文字，保留原檔。可直接說需求，也支援 12 組簡寫。 |
| 桌面或網頁版 Codex Cloud | [雲端版](codex-cloud.md#雲端版) | 預設只讀診斷，加 `/do` 才修改雲端工作區並驗證。 |
| Dot | [保守通用版](dot.md#保守通用版)與選用的[行動規則](dot-rules.md#繁體中文) | 先提供修正建議。編輯共享內容前確認，不自行轉派。 |
| 所選電腦上的 Codex | [本機設定](../docs/setup.md#安裝與更新) | 讀取本機 `AGENTS.md` 和適用的專案規範。共用規則也要求 `/do` 才能修改。 |

### 先試用

1. 私下備份舊設定，解決衝突。不要貼入憑證、私人連結、識別碼或整段聊天紀錄。
2. 各文字區上方標有字數。只複製文字區內容，核對欄位實際上限，儲存後重開比對末行。沒有對應欄位就先略過。
3. 在新對話用虛構資料試一個[日常要求與邊界案例](../evaluations/personalization.md#個人化驗收)。文字完整、新對話載入及工具核准行為分開驗證。要復原時貼回舊內容，另查先前設定的行動規則與排程。

### 調整成自己的偏好

長期偏好放在自訂指示，單次任務寫在當次要求，[專案限制](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)留在對應專案。可重複使用的專業步驟交給 [Skills](../README.zh-TW.md)。定期檢視想跨對話保留的資訊。私人版本放在 Git 之外。

ChatGPT 版包含三種模式和九個修飾詞。Cloud 另支援 `/solo`、`/parallel` 和 `/independent`，預設唯讀。Dot 用白話交辦、通知條件及[核准設定](dot-rules.md#檢查適用範圍)。交接提供事實，新任務回到目的地另行授權。可依[逐步範例](../docs/cookbook.zh-TW.md#cross-platform)練習。
