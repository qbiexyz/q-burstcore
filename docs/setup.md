# Setup and updates

[English README](../README.md) · [繁體中文](../README.zh-TW.md) · [中文安裝指南](#安裝與更新)

Try the [one-chat example](../README.md#try-it-in-one-chat) without installing anything. For a lasting setup, choose what you want to change. There is no background updater.

## One computer

| Goal | Steps |
| --- | --- |
| Rules only | [Merge the rules](#rules-only). Leave Skills alone. |
| One or more standalone Skills | [Copy selected folders](#standalone-skills). Leave global instructions alone. |
| All four Skills as a plugin | [Install the Codex plugin](plugin.md). Skip standalone installation. |
| Rules and Skills | Merge the rules and choose **one** Skill method. Verify each separately. |

### Rules only

1. Read the [shared rules](../managed/rules/shared.md). Never install the [repository maintenance guide](../AGENTS.md). Keep [account templates](../personalization/README.md) separate and manual.
2. Check which instructions apply, including project files. [Codex](https://developers.openai.com/codex/guides/agents-md/) uses the first nonempty global file in `CODEX_HOME` (default `~/.codex`), checking `AGENTS.override.md` before `AGENTS.md`. A nonempty override can hide a change to `AGENTS.md`.
3. Back up the active file outside Git. Resolve conflicts, then merge the shared text once into that file. For a new setup create `AGENTS.md`. Preserve unrelated rules and personal preferences. The optional [Codex](../managed/rules/codex.md) and [OpenCode](../managed/rules/opencode.md) supplements start empty.

**OpenCode** has a separate configuration. Check its global file (usually `~/.config/opencode/AGENTS.md`), project files and configured instructions. When the [Claude fallback](https://opencode.ai/docs/instructions/#claudemd-fallback) is enabled, creating global `AGENTS.md` displaces `~/.claude/CLAUDE.md`. First identify which existing instructions must carry over and agree on the merge. Leave the Claude file intact. Verify each host and WSL environment separately.

### Standalone Skills

Check the user's [Skill directory](https://developers.openai.com/codex/skills/) `~/.agents/skills/`, the [Skill Installer](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md) default `$CODEX_HOME/skills/` (usually `~/.codex/skills/`), project Skills and enabled plugins. Skip an existing copy. If it differs, compare and back it up before an authorized update. Check which location the current host actually discovers.

Pick a [manifest](../managed/manifest.json) entry and copy the **whole** corresponding directory from [managed/skills](../managed/skills/) to `~/.agents/skills/`. For example, keep `~/.agents/skills/q-data-work/SKILL.md` and all its sibling folders. Preserve other Skills. Alternatively [ask the installer](plugin.md#just-one-skill) to use a single confirmed destination.

### Read-only check

From a reviewed checkout, optionally run [doctor](../tools/doctor.py) with Python 3.10+ and its standard library.

```sh
python -X utf8 -B tools/doctor.py
```

It prints the checkout version, global rule candidates, overlay status, and per-Skill differences in both standalone roots and versioned Codex plugin cache folders. Rules use normalized text. Skill files use exact bytes and directory membership. A cache hit only suggests a possible copy. Confirm enablement [in Codex](plugin.md#from-github).

- The default `--target all` checks both hosts. Append `--target codex` to check Codex rules, both standalone Skill locations and the plugin cache while skipping OpenCode and its Claude fallback.
- Use absolute paths. `--home PATH` selects an isolated profile and ignores environment overrides. Set `--codex-home PATH`, `--opencode-home PATH` or `--local PATH` for custom directories. The last points to the directory containing private `codex.md` or `opencode.md`.
- Defaults consider `CODEX_HOME`, `OPENCODE_CONFIG_DIR`, `XDG_CONFIG_HOME` and the [Windows private directory](managed.md) under `LOCALAPPDATA`. Check the host's actual configuration separately.
- Exit `0` includes absent optional items. Exit `1` means review differences, possible duplicates or incomplete checks. Exit `2` indicates invalid arguments or package input. Back up and investigate before any replacement.
- No writes, network calls, account settings or credential files. Output omits personal text and absolute paths. Links, unsafe paths and large files can prevent comparison. Project instructions, other Skill locations and runtime loading require separate checks.

**Source inventory.** Doctor and the package check use the same [manifest](../managed/manifest.json) for all Skill files and directories. An extra file in the source, a missing reference or a changed file type requires review. Doctor reports invalid source with exit code 2. An unexpected local file is drift. Preserve it while investigating.

### Verify or undo

Open a fresh session without pasting rules. Ask which modes apply and try the [chat example](../README.md#try-it-in-one-chat) if you installed rules. For Skills, check the list, try one relevant task and one that should skip the Skill, and inspect actual file reads when available. For manual updates compare the new source with local changes before merging. To undo, retain subsequent edits and restore only selected items from backup. [Plugin updates and removal](plugin.md#update-or-remove) use the plugin manager.

### Partial installations

A rule can route only to a Skill that is actually available. A missing Skill leaves the host's other capabilities available. Report an explicitly requested missing guide or a resulting verification gap. No automatic download, trust change or duplicate installation follows. For a folder update check [all files](../managed/manifest.json), including the four new playbooks, before comparing the active version.

## Recorded installations

Maintaining baselines across versions? Follow [recorded updates and recovery](managed.md) before changing any recorded target. Manual setup needs no state file.

## 安裝與更新

想先試用，可直接做[單次對話範例](../README.zh-TW.md#try-it-in-one-chat)。要持續使用時，依目標選擇做法。專案不會在背景自動更新。

| 目標 | 做法 |
| --- | --- |
| 只裝規則 | [合併規則](#只裝規則)，保留現有 Skills。 |
| 只裝指定 Skills | [單獨複製資料夾](#單獨安裝-skills)，保留全域指示。 |
| 用外掛安裝四個 Skills | [安裝 Codex 外掛](plugin.md#繁體中文)，略過單獨安裝。 |
| 規則與 Skills 都要 | 合併規則，再選一種 Skill 安裝方式，分別驗證。 |

### 只裝規則

1. 先看[共用規則](../managed/rules/shared.md)。切勿把根目錄的[維護指南](../AGENTS.md)裝成全域指示。[帳號範本](../personalization/README.md)另由本人手動設定。
2. 檢查現行指示，包含專案檔案。[Codex](https://developers.openai.com/codex/guides/agents-md/) 在 `CODEX_HOME`（預設 `~/.codex`）依序找 `AGENTS.override.md`、`AGENTS.md`，只取第一個非空白檔案。有生效的覆寫檔時，改 `AGENTS.md` 可能沒有效果。
3. 在 Git 之外備份現有的生效檔案。先釐清衝突，再把共用內容合併一次。首次設定可建立 `AGENTS.md`。保留無關規則與個人偏好。[Codex](../managed/rules/codex.md) 與 [OpenCode](../managed/rules/opencode.md) 的選用補充檔起初是空的。

**OpenCode** 要另外確認全域檔（通常是 `~/.config/opencode/AGENTS.md`）、專案檔及自訂指示。若啟用 [Claude 備援機制](https://opencode.ai/docs/instructions/#claudemd-fallback)，新增全域 `AGENTS.md` 會讓原先的 `~/.claude/CLAUDE.md` 停止作為備援載入。先確認哪些指示需要保留，釐清合併方式，保留原有的 Claude 檔。各工具和 WSL 環境分開驗證。

### 單獨安裝 Skills

先查[使用者目錄](https://developers.openai.com/codex/skills/) `~/.agents/skills/`、[Skill Installer](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md) 預設的 `$CODEX_HOME/skills/`（通常是 `~/.codex/skills/`）、專案 Skills 與已啟用的外掛。已有同名副本就略過。若內容不同，先比對、備份，獲授權後再更新。確認目前工具實際能從哪裡載入。

從[清單](../managed/manifest.json)選一項，把 [managed/skills](../managed/skills/) 下的**整個同名資料夾**複製到 `~/.agents/skills/`。例如保留 `~/.agents/skills/q-data-work/SKILL.md` 和同層所有子目錄。不要清空其他 Skills。也可[交給安裝工具](plugin.md#只裝一個-skill)，只選一個確認過的位置。

### 唯讀檢查

可選用 Python 3.10 以上版本的標準函式庫，在已檢查的儲存庫根目錄執行 [doctor](../tools/doctor.py)。

```sh
python -X utf8 -B tools/doctor.py
```

工具顯示來源版本、可能生效的全域規則、個人補充狀態，逐一比對兩個單獨安裝目錄和 Codex 外掛版本快取中的 Skills。規則先統一換行並去除首尾空白，Skill 則核對檔案位元組與目錄內容。快取只代表可能有副本，啟用狀態請[另查 Codex](plugin.md#從-github-安裝)。

- 預設 `--target all` 會檢查兩個工具。加上 `--target codex` 就只查 Codex 規則、兩個單獨安裝 Skills 的位置與外掛快取，略過 OpenCode 和它的 Claude 備援檔。
- 使用絕對路徑。`--home PATH` 會隔離使用者目錄，忽略環境變數的覆寫。自訂位置可用 `--codex-home PATH`、`--opencode-home PATH` 或 `--local PATH`。最後一項指向放置私人 `codex.md` 或 `opencode.md` 的目錄。
- 預設參考 `CODEX_HOME`、`OPENCODE_CONFIG_DIR`、`XDG_CONFIG_HOME` 與 `LOCALAPPDATA` 下的 [Windows 私人目錄](managed.md#私人紀錄)。實際設定仍需在工具內確認。
- 結束碼 `0` 包含尚未安裝的選用項目。`1` 表示有差異、疑似重複或檢查不完整。`2` 表示參數或套件來源有誤。替換前先備份、釐清差異。
- 全程不寫入、不連網，不讀取帳號設定或憑證檔。輸出省略私人文字與絕對路徑。遇到連結、不安全的路徑或大型檔案可能無法比對。專案指示、其他 Skill 位置與執行時載入情況需另查。

**來源清單**　Doctor 與套件檢查共用 [manifest](../managed/manifest.json) 的檔案和目錄清單。來源多檔、缺少參考檔或類型錯誤時，先檢查來源。Doctor 對無效來源回傳 2。本機目標多出的檔案則屬差異，先保留再查原因。

### 驗證或還原

另開對話，不貼規則。裝了規則就詢問適用模式並試[首頁範例](../README.zh-TW.md#try-it-in-one-chat)。裝了 Skills 就先核對清單，再測一個應套用與一個不應觸發的需求。若工具有紀錄，確認實際讀取的檔案。手動更新前先比對新版與本機修改。還原時保留後來的變更，只回復選定項目。[外掛更新與移除](plugin.md#更新或移除)由外掛管理工具處理。

### 持續納管

已有安裝基準時，變更前先依[納管更新與復原程序](managed.md#持續納管與復原)核對。手動安裝不用建立同步紀錄。

**只裝一部分時**　僅在可用時載入對應的 Skill。缺少指定項目或影響驗收時說明缺口，其他可完成的工作繼續。升級時核對[完整清單](../managed/manifest.json)，包含四份新流程。單獨安裝不需要再裝一份外掛。
