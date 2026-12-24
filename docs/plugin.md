# Install the Codex plugin

[繁體中文](#繁體中文) · [Overview](../README.md) · [Optional collaboration rules](setup.md)

**The plugin installs all four Skills.** It leaves global instructions alone and ships no hooks, services or account integrations. For modes only, [merge the rules](setup.md#rules-only) and skip this page. For both, complete each setup once.

**Check for duplicates first.** Look in `~/.agents/skills/`, `$CODEX_HOME/skills/`, project Skills and the enabled plugin list. [Doctor](setup.md#read-only-check) can preview the user folders and plugin cache. Confirm the active copies in Codex. Skip installation if the plugin is already installed. If you manage standalone copies, keep that method or back up and reconcile them before switching.

Confirm the owner, complete path, version and included files. A directory rank cannot establish identity. In [Codex CLI 0.176.0 and later](https://learn.chatgpt.com/docs/build-skills) the default initial list omits descriptions. Test natural requests and explicit invocation separately.

## From GitHub

Use a recent Codex CLI with the `plugin` commands and Git. Review the [catalog](../.agents/plugins/marketplace.json) and [package](../managed/plugin.json) before installing. If `qbiexyz` already appears in `codex plugin marketplace list`, check its source and skip registration if it matches. If the name points elsewhere, stop and resolve the conflict before installing.

```sh
codex plugin marketplace add qbiexyz/q-burstcore
codex plugin add q-burstcore@qbiexyz
```

The first line registers a GitHub catalog. The second installs the plugin. This is a repository marketplace, separate from the public OpenAI directory.

- To follow a specific branch or tag, append `--ref` and the chosen ref to the first line.
- To use a reviewed checkout, replace the first line with `codex plugin marketplace add .` from the repository root. Keep that checkout in place.

**Check the result.** Run `codex plugin list --marketplace qbiexyz --json` and check the installed version and enabled state. Start a new session and look for these four entries in the skills list.

| Skill | Try a read-only task |
| --- | --- |
| `q-burstcore:q-data-work` | Reconcile two totals with different filters. |
| `q-burstcore:q-design-work` | Check whether a returning reader can find their last page. |
| `q-burstcore:q-research-work` | Find the original study behind two articles. |
| `q-burstcore:q-software-work` | Trace why a retry exports an order twice. |

Select one skill explicitly and give it a sample task. Check the files it reads when the host exposes them. Discovery alone cannot confirm the quality of its answer. For the three modes and modifiers, add the [shared rules](../managed/rules/shared.md) separately using [setup](setup.md), then try the [cookbook](cookbook.md).

## Update or remove

- **Update a GitHub source** with `codex plugin marketplace upgrade qbiexyz`. For a local checkout, update that checkout instead. Review changes, run `codex plugin add q-burstcore@qbiexyz` again, then verify the version in a new session.
- **Remove the plugin** with `codex plugin remove q-burstcore@qbiexyz`. If nothing else uses the catalog, remove it separately with `codex plugin marketplace remove qbiexyz`. Restart and check that the four prefixed entries are gone. Standalone skills and separately merged rules stay in place.

## Just one skill

Skip the plugin. Choose one folder under [managed/skills](../managed/skills/). The [Skill Installer](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md) defaults to `$CODEX_HOME/skills/` (usually `~/.codex/skills/`). The [Codex user directory](https://developers.openai.com/codex/skills/) is `~/.agents/skills/`. Check both before choosing a destination. Use the installer's `--dest` option for a specific directory. Here is a sample request.

> Install only managed/skills/q-data-work from qbiexyz/q-burstcore on GitHub into my ~/.agents/skills/ directory. Check both standalone roots, project Skills and the plugin first. Skip existing copies. Stop if the destination or active copy is unclear. Leave global rules and other Skills untouched. /do

Restart and look for `q-data-work` without the plugin prefix. Use [manual setup](setup.md) if your client lacks these tools.

## 繁體中文

[回首頁](../README.zh-TW.md) · [設定與更新](setup.md#安裝與更新)

**外掛一次安裝四個 Skills。** 安裝時保留既有的全域指示。套件沒有執行掛鉤、背景服務或帳號整合。只要模式就[合併規則](setup.md#只裝規則)，略過本頁。兩者都要就各做一次。

**先檢查重複副本。** 核對 `~/.agents/skills/`、`$CODEX_HOME/skills/`、專案 Skills 和已啟用的外掛清單。[Doctor](setup.md#唯讀檢查)可預覽使用者目錄和快取，再到 Codex 確認實際啟用的副本。已有外掛就略過安裝。若已經單獨管理同名 Skills，沿用原方式即可。切換前先備份並比對差異。

安裝前核對維護者、完整路徑、版本及隨附檔案。別依排行或同名判斷來源。[Codex CLI 0.176.0 起](https://learn.chatgpt.com/docs/build-skills)初始清單預設省略描述。自然選用和明確點名要分開確認。

### 從 GitHub 安裝

使用支援 `plugin` 指令的新版 Codex CLI 和 Git。先看[外掛目錄](../.agents/plugins/marketplace.json)與[套件資訊](../managed/plugin.json)。若 `codex plugin marketplace list` 已列出 `qbiexyz`，核對來源相同後可略過第一行。若同名目錄指向其他來源，先停下來釐清，再安裝。

```sh
codex plugin marketplace add qbiexyz/q-burstcore
codex plugin add q-burstcore@qbiexyz
```

第一行加入 GitHub 上的外掛目錄，第二行安裝外掛。這個目錄由專案自行維護，與 OpenAI 公開外掛目錄分開。

- 若只想追蹤特定分支或標籤，在第一行末尾加上 `--ref` 和選定的名稱。
- 若要使用已檢查的本機副本，請在儲存庫根目錄把第一行換成 `codex plugin marketplace add .`，並保留該資料夾。

**確認安裝。** 用 `codex plugin list --marketplace qbiexyz --json` 核對已安裝版本與啟用狀態。另開對話，在 Skills 清單尋找下列四項。

| Skill | 可試的唯讀任務 |
| --- | --- |
| `q-burstcore:q-data-work` | 核對兩份篩選條件不同的報表總額。 |
| `q-burstcore:q-design-work` | 檢查讀者回來時是否找得到上次閱讀的位置。 |
| `q-burstcore:q-research-work` | 查兩篇文章是否引用同一項研究。 |
| `q-burstcore:q-software-work` | 追查重試後為什麼會重複匯出訂單。 |

挑一項明確指定試做，有工具紀錄時確認它讀了哪些檔案。清單能確認 Codex 找得到 Skill，回答品質還要看結果。想使用三種模式和修飾詞，另依[設定指南](setup.md#安裝與更新)合併[共用規則](../managed/rules/shared.md)，再試[實戰指南](cookbook.zh-TW.md)。

### 更新或移除

- **更新**　GitHub 來源使用 `codex plugin marketplace upgrade qbiexyz`。本機來源則更新原本的儲存庫副本。檢查差異後重新執行 `codex plugin add q-burstcore@qbiexyz`，再開新對話核對版本。
- **移除**　用 `codex plugin remove q-burstcore@qbiexyz` 解除安裝。若沒有其他外掛使用這個目錄，再用 `codex plugin marketplace remove qbiexyz` 移除來源。重開後確認四個帶前綴的項目都已消失。單獨安裝的 Skills 和自行合併的規則仍會保留。

### 只裝一個 Skill

略過外掛，從 [managed/skills](../managed/skills/) 選一個資料夾。[Skill Installer](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md) 預設使用 `$CODEX_HOME/skills/`（通常是 `~/.codex/skills/`）。[Codex 使用者目錄](https://developers.openai.com/codex/skills/) 則是 `~/.agents/skills/`。兩處都查過再選一處，可用安裝工具的 `--dest` 指定目錄。例如這樣交辦。

> 請從 GitHub 的 qbiexyz/q-burstcore 只安裝 managed/skills/q-data-work 到我的 ~/.agents/skills/。先檢查兩個單獨安裝位置、專案 Skills 和外掛。已有副本就略過。若目標或生效版本不明，先停下來。保留全域規則和其他 Skills。 /實作

重新啟動後，找沒有外掛前綴的 `q-data-work`。若目前的工具不支援以上方式，可依[設定指南](setup.md#安裝與更新)手動安裝。

[Plugin packaging](https://developers.openai.com/plugins/build/plugins) · [Codex CLI reference](https://learn.chatgpt.com/docs/cli/reference) · [Plugin directory](https://learn.chatgpt.com/docs/plugins)
