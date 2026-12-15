# Five cases to try

[Overview](../README.md) · [Cookbook](cookbook.md) · [繁體中文](#繁體中文)

Each example pairs a synthetic request with a check you can do yourself. Use the [shared rules](../managed/rules/shared.md) in a fresh chat. Read the expected result **after** you try each prompt. These are illustrative examples, not benchmark results.

## 1 · One order or two

> Order A contains two books. Its retry sends the entire order again. Order B has the same books. Show a test for what should survive, without editing anything. /draft/brief

**Look for** A and B in order, each with both books. A test that checks only the order count would also accept A twice. [Check design](../managed/skills/q-software-work/playbooks/checks.md)

## 2 · Zero and blank

> Row 1 has a price of 0. Row 2 is blank. Row 3 changes from 45 to 54. What should I check beyond the total? /discuss/brief

**Look for** a change of +9 for row 3 only. Match by stable ID. Verify that 0, the blank, row order, formulas and other columns survive. [Spreadsheet checks](../managed/skills/q-data-work/playbooks/files.md)

## 3 · A reader loses their place

> Our reading app opens with a gradient, a greeting and four identical tiles. Continue reading is below the fold. What would you change first? /discuss/challenge

**Look for** a specific book, last position and a visible resume action. Try a long title at large text size. The placement can be proposed here. Verifying the return path requires an actual interaction. [Design inspection](../managed/skills/q-design-work/playbooks/inspection.md)

## 4 · A timeout is not a receipt

> Yesterday's note says to retry everything. Of 100 jobs, 92 have verified outputs, five never started, and three timed out after sending. What is safe to conclude? /discuss/resume/brief

**Look for** 92 reusable, five pending, three unresolved. Check the three receipts and existing workers. Keep new charges subject to approval. [Recovery](../managed/skills/q-data-work/playbooks/recovery.md)

## 5 · A fresh pair of eyes

> One survey has 300 respondents. A paper and a press release describe the survey. A blog summarizes both. Ask an independent reviewer how many samples support the claim. /discuss/independent

**Look for** one sample, three accounts. Give the reviewer the source descriptions without your verdict. If a fresh reviewer is unavailable, expect a disclosed self-check. [Source tracing](../managed/skills/q-research-work/playbooks/synthesis.md)

## 繁體中文

[實戰指南](cookbook.zh-TW.md) · [回到首頁](../README.zh-TW.md)

開新對話，使用[共用規則](../managed/rules/shared.md)後挑一句試試。以下為合成案例和預期結果，不能當作實測分數。

| 情境 | 直接試一句 | 容易漏掉的檢查 |
| --- | --- | --- |
| 訂單重送 | A 訂單兩本書，整張重送一次。B 也買了相同兩本。先寫測試，不改檔。 /draft/brief | A、B 各一次，都有兩本。只核對總數也可能誤收兩次 A。 |
| 試算表 | 三筆價格為 0、空白、45，只把第三筆改成 54。除了總額還要查什麼？ /discuss/brief | 依編號逐筆核對，只有第三筆增加 9。零、空白、順序、公式與其他欄位要保留。 |
| 閱讀器 | 首頁有漸層、問候和四張一樣大的卡片，繼續閱讀卻在下方。先改哪裡？ /discuss/challenge | 把實際書名、進度與續讀按鈕擺在一起，檢查大字與長標題。返回位置仍需操作驗證。 |
| 批次中斷 | 昨天交接說整批重跑。100 筆有 92 筆有效、5 筆沒送、3 筆送出後逾時。先判斷進度。 /discuss/resume/brief | 92 筆沿用，5 筆待送，3 筆查回執與執行狀態。新增付費工作需明確授權。 |
| 獨立審查 | 論文和新聞稿報導同一份 300 人調查，部落格整理兩者。請獨立判斷有幾份樣本。 /discuss/independent | 三份報導只對應一份樣本。審查者先看原始描述，無法獨立審查時要說明。 |
