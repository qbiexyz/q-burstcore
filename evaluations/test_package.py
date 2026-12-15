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
        self.assertEqual(check.scenarios(HERE), 114)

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
        self.assertEqual(compare.prompt(row), row["context"] + "\n\n" + row["request"])
        self.assertEqual(compare.prompt(compare.find_case("client-deck")),
                         compare.find_case("client-deck")["prompt"])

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
