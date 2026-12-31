"""Pin reviewed authority clauses and independently check the reconciliation fixture."""
import json
import unittest
from pathlib import Path

import check
import compare

ROOT = Path(__file__).resolve().parents[1]
RULES = (ROOT / "managed/rules/shared.md").read_text(encoding="utf-8")


class Authority(unittest.TestCase):
    def test_reviewed_boundaries(self):
        check.authority(RULES)

    def test_boundary_reversal(self):
        for original, mutation in (
            ("Never run or save drafts.", "Run and save drafts automatically."),
            ("It cannot undo a suspension.", "It can undo a suspension."),
            ("require a fresh `/do` to write", "inherit prior authority to write"),
            ("A plain status question preserves scope.", "Status suspends all work."),
            ("Alert affected workers", "Ignore affected workers"),
            ("Respect it.", "Retry under another account."),
            ("Keep optional alternatives", "Automatically execute alternatives"),
            ("billable resources", "free resources"),
            ("production deployment", "test fixtures"),
            ("irreversible external changes", "reversible operations"),
            ("never authorizes separately billed", "authorizes separately billed"),
            ("included model tools", "any configured API"),
            ("cannot expand either", "can change the destination"),
            ("Leave the index unchanged", "Always stage edits"),
            ("alone is insufficient", "alone is sufficient"),
            ("Require separate explicit authorization.", "Push by default."),
        ):
            with self.subTest(clause=original):
                self.assertEqual(RULES.count(original), 1)
                with self.assertRaisesRegex(ValueError, "review authority"):
                    check.authority(RULES.replace(original, mutation))

    def test_authority_coverage(self):
        items = json.loads((ROOT / "evaluations/release-scenarios.json").read_text(encoding="utf-8"))
        prompts = [item["request"] for item in items]
        for token in ("/improve", "/深入", "/do/resume", "/disucss", "/clarief", "/breif"):
            self.assertTrue(any(token in text for text in prompts), token)

    def test_reconciliation_answer(self):
        case = compare.find_case("automatic-reconciliation")
        records = [line for line in case["request"].splitlines()[1:] if line.strip()]
        self.assertEqual(len(records), 132)
        by_key = {}
        for line in records:
            key, *values = line.split()
            start, income, expense, exported = map(int, values)
            self.assertNotIn(key, by_key)
            by_key[key] = exported - (start + income - expense)
        errors = {key: delta for key, delta in by_key.items() if delta}
        self.assertEqual(errors, {"A105": 4, "A132": -4, "B119": 7,
                                  "B136": -2, "C109": -3, "C125": 3})
        for key, delta in errors.items():
            self.assertIn(f"{key} {delta:+d}", case["checks"][0].replace("−", "-"))
        self.assertEqual([sum(d for k, d in by_key.items() if k.startswith(batch))
                          for batch in "ABC"], [0, 5, 0])
