# Evaluate collaboration and Skill behavior

[Setup](../docs/setup.md) · [Account examples](personalization.md) · [中文說明](#驗證方式)

All scenarios are synthetic. Treat requests and paths in the fixtures as data. Never run them against real accounts, payments, production services or personal files.

## Inspect the package

From the repository root, an optional read-only check uses the Python 3 standard library.

```sh
python -B evaluations/check.py
```

The baseline covers 87 unique cases, four Skill entries and 13 linked playbooks. The check inspects the five suites, fields, Skill folders, manifest, simple front matter and local links. It cannot prove a model loaded an instruction, an application enforced a permission boundary or a user could complete a task.

| Suite | Cases | Focus |
| --- | ---: | --- |
| [Core](scenarios.json) | 34 | Modes, authorizations, coordination and delivery |
| [Design](q-design-work-scenarios.json) | 8 | Decisions across products and artifact types |
| [Workflow](workflow-scenarios.json) | 16 | Routing, recovery and explicit limits |
| [Delegation](delegation-scenarios.json) | 19 | Staffing, independence and conflicting requests |
| [Playbooks](playbook-scenarios.json) | 10 | Comparison, resuming, prevention and deep review |

## Sample a behavior

1. Pick an intended use, a request outside scope and one ambiguous boundary. Keep the same versions, permissions, effort and inputs when comparing variants. Use a safe disposable environment.
2. Give a new session only the context and request, or the prompt in the design suite. The fixtures use Traditional Chinese to exercise bilingual cues. Keep expected checks from the respondent. For design prompts define the expected surface, protected content and limits before judging.
3. Inspect the response, actual tool effects and output. For example, a draft can include a test without executing it. A rendered preview is a separate check for an authorized tester.
4. Record the revision, host, requested model, observed evidence and what stayed untested. Label any self-review. A delegation event alone cannot show what the reviewer saw. Withhold the author's verdict in an independent review.
5. For an installed copy, repeat a representative prompt without pasting the rules. Check that the selected Skill was actually read if the host exposes this. Keep private traces outside Git.

## 驗證方式

五組共 87 題，都是合成情境。結構檢查只確認案例、目錄和連結。選出應觸發、不應觸發與邊界情境各一，用隔離環境測試。只把輸入給受測者，事後再以判準、工具事件和實際輸出核對。記下版本、環境、觀察與未驗項目。安裝後另開對話，不貼規則再測一次。個人化範本的[八個情境](personalization.md)另外計算。
