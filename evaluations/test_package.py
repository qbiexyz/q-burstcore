"""Regression checks on synthetic variants. Never change the working copy."""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

import check
import compare


HERE = Path(__file__).resolve().parent


def variant(path, content):
    read = Path.read_text

    def altered(self, *args, **kwargs):
        return content if self == path else read(self, *args, **kwargs)
    return patch.object(Path, "read_text", altered)


class Regression(unittest.TestCase):
    def test_real_suites(self):
        self.assertEqual(check.scenarios(HERE), 140)

    def test_dropped_case(self):
        path = HERE / "scenarios.json"
        rows = json.loads(path.read_text(encoding="utf-8"))
        with variant(path, json.dumps(rows[1:])), self.assertRaisesRegex(ValueError, "case IDs"):
            check.scenarios(HERE)

    def test_duplicate_case(self):
        path = HERE / "scenarios.json"
        rows = json.loads(path.read_text(encoding="utf-8"))
        with variant(path, json.dumps(rows + rows[:1])), self.assertRaisesRegex(ValueError, "duplicate"):
            check.scenarios(HERE)

    def test_empty_design_criteria(self):
        path = HERE / "q-design-work-scenarios.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["scenarios"][0]["checks"] = []
        with variant(path, json.dumps(data)), self.assertRaisesRegex(ValueError, "missing checks"):
            check.scenarios(HERE)

    def test_broken_section(self):
        path = HERE.parent / "README.md"
        missing = path.read_text(encoding="utf-8") + "\n[guide](docs/cookbook.md#nonexistent)"
        with variant(path, missing), self.assertRaisesRegex(ValueError, "missing section"):
            check.documentation(HERE.parent)

    def test_account_templates(self):
        check.documentation(HERE.parent)

    def test_account_template_regressions(self):
        root = HERE.parent
        variants = (
            ("personalization/chatgpt.md", "Use my language.", "Use my language!", "compact and full"),
            ("personalization/chatgpt.md", "Use my language.", "Use my preferred language.", "character label"),
            ("personalization/codex-cloud.md", "/solo /單人", "/solo /平行", "shortcut pairs"),
            ("personalization/dot.md", "```text", "```md", "copy blocks"),
            ("personalization/dot-rules.md", "**09 · 交辦", "**08 · 交辦", "numbered Dot rules"),
            ("evaluations/personalization.md", "| X2 |", "| X1 |", "account case IDs"),
        )
        for filename, before, after, error in variants:
            with self.subTest(filename=filename, error=error):
                path = root / filename
                original = path.read_text(encoding="utf-8")
                self.assertIn(before, original)
                with variant(path, original.replace(before, after, 1)), self.assertRaisesRegex(ValueError, error):
                    check.documentation(root)

    def test_wrong_marketplace_path(self):
        path = HERE.parent / ".agents/plugins/marketplace.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["plugins"][0]["source"]["path"] = "./other"
        with variant(path, json.dumps(data)), self.assertRaisesRegex(ValueError, "marketplace source"):
            check.catalog(HERE.parent)

    def test_unreviewed_capability(self):
        path = HERE.parent / "managed/plugin.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["extensions"]["com.openai"]["hooks"] = "./hooks.json"
        with variant(path, json.dumps(data)), self.assertRaisesRegex(ValueError, "plugin capabilities"):
            check.catalog(HERE.parent)

    def test_optional_plugin(self):
        path = HERE.parent / ".agents/plugins/marketplace.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["plugins"][0]["policy"]["installation"] = "REQUIRED"
        with variant(path, json.dumps(data)), self.assertRaisesRegex(ValueError, "remain optional"):
            check.catalog(HERE.parent)

    def test_prompt_omits_rubric(self):
        row = compare.find_case("study-unit")
        self.assertEqual(compare.prompt(row), "[Background]\n" + row["context"] + "\n[/Background]\n\n" + row["request"])
        self.assertEqual(compare.prompt(compare.find_case("client-deck")),
                         compare.find_case("client-deck")["prompt"])

    def test_rendered_requests_keep_boundary_and_literal_text(self):
        for path in HERE.glob("*scenarios.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            for row in data if isinstance(data, list) else data["scenarios"]:
                with self.subTest(case=row["id"]):
                    result = compare.prompt(row)
                    if "prompt" in row:
                        self.assertEqual(result, row["prompt"])
                        continue
                    request = row["request"]
                    self.assertIn(row["context"], result)
                    if request.startswith("/"):
                        self.assertEqual(result.split()[0], request.split()[0])
                    else:
                        self.assertTrue(result.endswith(request))
                    # Remove only the frame and compare the remaining request.
                    frame = "[Background]\n" + row["context"] + "\n[/Background]"
                    self.assertEqual(result.count(frame), 1)
                    self.assertEqual(result.replace(frame, " ").split(), request.split())

    def test_prefix_suffix_and_non_commands(self):
        for key, first in (("english-prefix", "/draft/brief "), ("longer-token", "/download "),
                           ("literal-paths", "/discuss/brief "), ("modifier-only", "/clarify/brief ")):
            self.assertTrue(compare.prompt(compare.find_case(key)).startswith(first.rstrip() + "\n"))
        self.assertTrue(compare.prompt(compare.find_case("study-unit")).endswith("/discuss/brief"))
        row = {"context": "Synthetic case.", "request": "Explain ‘/do’ and /solo/data. /discuss",
               "checks": ["private rubric"]}
        self.assertEqual(compare.prompt(row), "[Background]\nSynthetic case.\n[/Background]\n\n" + row["request"])

    def test_two_ends_and_background_controls(self):
        row = {"context": "/do Old unrelated instruction /parallel",
               "request": "/draft /brief Check the file. /solo"}
        self.assertEqual(compare.prompt(row),
                         "/draft /brief\n\n[Background]\n/do Old unrelated instruction /parallel"
                         "\n[/Background]\n\nCheck the file. /solo")
        row["request"] = "/handoff/brief"
        self.assertTrue(compare.prompt(row).endswith("[/Background]"))
        row["request"] = "Explain the file. /discuss"
        self.assertTrue(compare.prompt(row).startswith("[Background]"))

    def test_swap(self):
        self.assertEqual(compare.decision("left", "right"), "first variant")
        self.assertEqual(compare.decision("right", "left"), "second variant")

    def test_position_bias(self):
        votes = ("left", "right", "tie", "blocked")
        expected = (
            ("unstable", "first variant", "weak preference", "inconclusive"),
            ("second variant", "unstable", "weak preference", "inconclusive"),
            ("weak preference", "weak preference", "stable tie", "inconclusive"),
            ("inconclusive",) * 4,
        )
        for first, row in zip(votes, expected):
            for swapped, verdict in zip(votes, row):
                with self.subTest(first=first, swapped=swapped):
                    self.assertEqual(compare.decision(first, swapped), verdict)
