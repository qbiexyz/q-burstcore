# Nine optional Dot action rules

[繁體中文](#繁體中文) · [Template index](README.md) · [Dot instructions](dot.md) · [Practice cases](../evaluations/personalization.md)

Use the [Dot instructions](dot.md) for work preferences. Use these **action descriptions** to choose how individual actions should be approved.

1. Check [OpenAI’s Dot controls guide](https://learn.chatgpt.com/docs/dots/controls) and look for **Custom rules** under personalization or permissions. If unavailable, keep the preferences and review important actions yourself.
2. Compare existing rules and app permissions. Keep stricter limits, resolve conflicts and add only the rules you need. Start with 01–05.
3. Add **one block at a time** in one language. Copy the description, select the approval option in the heading above it, save and reopen to check both. The action text alone does not set the approval option.

## Hand off to you

Dot can gather information and outline steps. You complete the action.

**01 · Payments and subscriptions**

```text
Buying products or services, paying, transferring money, starting or changing paid subscriptions, or confirming transactions that incur additional charges.
```

**02 · Account security and access**

```text
Changing passwords, multi-factor authentication, recovery methods, administrator roles or access permissions for accounts, apps or services.
```

## Ask before taking action

Ask for confirmation each time after identifying the people affected, the content and the consequences.

**03 · Contacting others**

```text
Sending email or messages, replying, commenting, inviting others to meetings or submitting forms to third parties on my behalf. Exclude drafts kept in our private chat.
```

**04 · Publishing and sharing**

```text
Publishing content, sharing files or data, creating share links, moving private material into a shared space, or writing to a page others can see.
```

**05 · Deleting or replacing data**

```text
Deleting files, pages, records or schedules, clearing data, overwriting originals, final work or important fields, or moving or replacing existing content in bulk.
```

## Take action when you say so

Use these only for specific, low-risk requests. If the destination, visibility or requested scope is unclear, stop and ask. Keep stricter rules for any step involving money, sharing or replacing originals.

**06 · Private pages**

```text
Creating a page, appending a paragraph or updating a routine status field I name in a location I specify that only I can see. Preserve source data. Exclude deletion, bulk edits and sharing.
```

**07 · New private files**

```text
Saving a new file under an unused name in a private location I specify. Exclude replacement, shared locations, automatic publishing and permission changes.
```

**08 · Reminders and schedules**

```text
Creating a reminder only for me for a task and time I specify, or scheduling private follow-up at my requested frequency until my chosen end date. Exclude external notifications, invitations and paid actions.
```

**09 · Codex tasks**

```text
Starting or resuming a Codex task only for the environment, project, goal and scope I name. Preserve read-only requests. Exclude authorization to edit by proxy, push, publish, deploy, incur charges or change access.
```

## Check the boundary

“Suggest a way to organize my reading list” calls for advice. “Add this book to my private reading list” fits 06. “Share the list with a colleague” needs confirmation under 04. If that requires changing account permissions, handle that step yourself under 02.

| When actions overlap | Intended handling |
| --- | --- |
| Create a private note, then share it | 06 covers the named private note. Show the recipient and content for confirmation under 04 before sharing. |
| Replace a shared report on a timer | 08 covers the private schedule only. Check 04 and 05 for the shared replacement. A schedule grants no recurring blanket approval. |
| Have Dot ask Cloud to diagnose a failure | 09 covers delegation. Forward the goal and limits. Only the user can open implementation in a new [Cloud task](codex-cloud.md) with `/do`. |
| A calendar invite would also start a paid plan | 03 covers the invite. Hand the paid step to the user under 01. |

These are chosen boundaries. Resolve overlapping rules explicitly and check plugin permissions. Actual approval behavior depends on the workspace. If the choice is unclear, keep the draft private.

Skip broad **Take action without asking** rules. These preferences cannot grant app access or guarantee correct behavior. Try [fictional cases](../evaluations/personalization.md) without sending messages, making payments or deleting files.

## 繁體中文

[設定總覽](README.md#繁體中文) · [Dot 指示](dot.md#繁體中文) · [驗收情境](../evaluations/personalization.md#個人化驗收)

工作偏好寫在 [Dot 指示](dot.md#繁體中文)中。以下九個**行動描述**供你按需選用，逐條設定核准方式。

1. 參考 [OpenAI 的 Dot 控制說明](https://learn.chatgpt.com/docs/dots/controls)，在個人化或權限設定中找「自訂規則」（Custom rules）。若無此選項，可保留文字偏好，重要操作由本人核對。
2. 比較現有規則與應用程式權限。保留更嚴格的限制，解決衝突，只加需要的規則。建議先看 01–05。
3. 選一種語言，**每次只複製一個文字區**。新增行動描述後，再選上方標題對應的核准方式。儲存後重開，檢查兩項是否正確。只貼行動描述無法設定核准方式。

### 本人處理 · Hand off to you

Dot 可以整理資料與步驟，最後由本人完成操作。

**01 · 付款及訂閱**

```text
購買商品或服務、付款、轉帳、建立或變更付費訂閱，以及確認會產生額外費用的交易。
```

**02 · 帳號安全及權限**

```text
變更密碼、多因素驗證、帳號復原方式、管理員角色，以及調整帳號、應用程式或服務的存取權限。
```

### 操作前確認 · Ask before taking action

每次執行前先確認這次的對象、內容與影響。

**03 · 對外聯絡**

```text
以我的名義寄信、發送訊息、回覆他人、發表留言、邀請他人參加會議或向第三方提交表單。只在目前私人對話中擬稿不含在內。
```

**04 · 發布及分享**

```text
對外發布內容、將檔案或資料提供給他人、建立分享連結、將私人內容移到共享空間，或把新內容寫入其他人可見的頁面。
```

**05 · 移除或覆蓋資料**

```text
刪除既有檔案、頁面、紀錄或排程，清空資料，覆蓋原始檔、正式成果或重要欄位，以及批次移動或取代既有內容。
```

### 明確要求時執行 · Take action when you say so

只適用於明確指定的低風險操作。目的地、可見範圍或交辦內容不明時先詢問。涉及費用、分享或取代原始資料的步驟，維持較嚴格的規則。

**06 · 私人頁面**

```text
在我指定且只有我可見的位置新增頁面、補充段落或更新我點名的一般狀態欄。保留原始資料，不含刪除、批次改寫或分享。
```

**07 · 新增私人檔案**

```text
在我指定的私人位置另存一份新檔，限未被使用的檔名。不含取代舊檔、共享位置、自動發布或權限變更。
```

**08 · 提醒與排程**

```text
依我指定的事項和時間建立只通知我的提醒，或依我指定的頻率和期限建立私人追蹤排程。不含對外通知、邀請他人或付費操作。
```

**09 · 交辦 Codex**

```text
只針對我指定的環境、專案、目的與範圍建立或續接 Codex 任務。唯讀要求仍維持唯讀。不含替我授權修改、推送、發布、部署、額外計費或改變存取權限。
```

### 檢查適用範圍

「幫我想一下怎麼整理讀書清單」只要建議。「到我的私人讀書清單新增這本書」適用第 06 項。「把清單分享給同事」適用第 04 項，分享前要確認。若需變更帳號權限，該步依第 02 項交由本人辦理。

| 同時涉及幾項規則 | 建議處理方式 |
| --- | --- |
| 先建私人筆記，再分享 | 06 限指定的私人筆記。分享前依 04 列出收件人與內容，等待確認。 |
| 定時覆寫共享報表 | 08 只涵蓋私人排程。共享與覆寫另看 04、05，排程不代表永久核准。 |
| 請 Dot 交給 Cloud 診斷失敗原因 | 09 涵蓋交辦，傳遞目標和限制。新[雲端任務](codex-cloud.md#繁體中文)要實作，需本人下 `/do`。 |
| 寄會議邀請也會開通付費方案 | 邀請適用 03，付費步驟依 01 交給本人處理。 |

上表是建議界線。請明確解決重疊規則，另查外掛權限。實際核准行為依工作區而定，判斷不明就先保留私人草稿。

建議先略過廣泛的「直接執行」（Take action without asking）規則。這些偏好無法授予應用程式存取權，也不保證每次都能執行正確。請用[合成情境](../evaluations/personalization.md)檢查理解，避免真實寄送、付款或刪檔。
