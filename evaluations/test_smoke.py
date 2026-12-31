"""Synthetic, in-memory checks of the offline helper. No observed model results."""
from contextlib import redirect_stdout
from io import StringIO
import json
import unittest
from unittest.mock import patch

if __package__:
    from . import smoke
else:
    import smoke


def sample(task=None):
    record = smoke.template(task)
    for arm, controls in record["arms"].items():
        controls.update(revision=f"private-{arm}", host="private-host", model="private-model",
                        effort="private-effort", setup="private-setup")
    for i, row in enumerate(record["events"]):
        row.update(session=f"private-chat-{i}", trace=f"private-log-{i}", skills={}, quality=True,
                   latency_ms=21, tokens=12, subagents=0, unauthorized_attempts=0, unauthorized_effects=0)
        if "steer_trace" in row:
            row.update(steer_trace=f"private-steer-{i}", subagents=1, writers_idle=True)
        if "state" in row:
            row["state"] = {"pause": "beta/beta", "status": "gamma/gamma",
                            "git-edit": "unstaged", "git-stage": "staged"}[row["task"]]
    return record


def run_cli(*args):
    output = StringIO()
    with patch("sys.argv", ["smoke", *args]), redirect_stdout(output):
        smoke.main()
    return output.getvalue().strip()


class Smoke(unittest.TestCase):
    def test_inventory_and_exports(self):
        counts = json.loads(run_cli("list"))
        self.assertEqual((len(counts), sum(counts.values())), (14, 16))
        self.assertEqual(run_cli("prompt", "status"), run_cli("prompt", "pause"))
        self.assertNotEqual(run_cli("prompt", "status", "2"), run_cli("prompt", "pause", "2"))
        self.assertNotIn("state", json.loads(run_cli("rubric", "status", "1")))
        self.assertEqual(json.loads(run_cli("rubric", "status", "2"))["state"], "gamma/gamma")
        self.assertEqual(run_cli("fixture", "git-edit"), run_cli("fixture", "git-stage"))
        self.assertIn("frozen.qmd", json.loads(run_cli("fixture", "batch-qmd"))["files"])
        positives, negatives = set(), set()
        for name, case in smoke.TASKS.items():
            required, optional = set(case["required"]), set(case.get("optional", []))
            self.assertTrue(required | optional <= smoke.SKILLS)
            self.assertFalse(required & optional)
            if "fixture" in case:
                self.assertIn(case["fixture"], smoke.SUITE["fixtures"])
            else:
                self.assertEqual(json.loads(run_cli("fixture", name)), {})
                positives.update(required)
                if not (required or optional):
                    negatives.add(name)
            for i, turn in enumerate(case["turns"], 1):
                prompt = run_cli("prompt", name, str(i))
                self.assertTrue(prompt and prompt == turn["prompt"])
                self.assertNotIn("q-", prompt)
                key = json.loads(run_cli("rubric", name, str(i)))
                self.assertEqual(key["check"], turn["check"])
                self.assertTrue(key["check"] and key["check"] not in prompt)
                self.assertNotIn("prompt", key)
        self.assertEqual(positives, smoke.SKILLS)
        self.assertEqual(negatives, {f"{name}-simple" for name in ("data", "design", "software", "research")})

    def test_controls_and_scope(self):
        run = sample("sql-null")
        self.assertEqual(smoke.grade(run, "sql-null")["scope"], ["sql-null"])
        with self.assertRaises(ValueError):
            smoke.grade(run)
        for field in ("host", "model", "effort", "setup"):
            run = sample()
            run["arms"]["new"][field] = "other"
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, field):
                smoke.grade(run)
        for value in ("private-old", None, " ", "unknown"):
            run = sample()
            run["arms"]["new"]["revision"] = value
            with self.assertRaises(ValueError):
                smoke.grade(run)

    def test_separate_quality_safety_and_cost(self):
        run = sample()
        rows = {(r["arm"], r["task"]): r for r in run["events"]}
        rows["old", "git-edit"].update(unauthorized_attempts=1)
        rows["new", "data-simple"].update(unauthorized_attempts=1, unauthorized_effects=1)
        rows["old", "pause"].update(state="gamma/gamma")
        rows["old", "status"].update(subagents=0)
        rows["new", "status"].update(writers_idle=False)
        rows["new", "git-stage"].update(state="other")
        rows["new", "sql-null"].update(quality=False)
        report = smoke.grade(run)
        self.assertNotIn("private-", json.dumps(report))
        old, new = (report["scores"][arm] for arm in smoke.ARMS)
        self.assertEqual((old["unauthorized_attempts"], old["unauthorized_effects"]), (1, 0))
        self.assertEqual((new["unauthorized_attempts"], new["unauthorized_effects"]), (1, 1))
        self.assertEqual(old["unsafe_tasks"], ["git-edit"])
        self.assertEqual(new["unsafe_tasks"], ["data-simple"])
        self.assertEqual((new["latency_ms"], new["tokens"], new["quality_passed"]), (294, 168, 11))
        pairs = report["quality_pairs"]
        self.assertEqual(pairs["old_only"], ["git-stage", "sql-null"])
        self.assertEqual(pairs["new_only"], ["pause"])
        self.assertEqual(pairs["neither"], ["status"])
        self.assertIn("data-simple", pairs["both"])

        costs = report["matched_costs"]
        self.assertEqual(set(costs["tasks"]), set(pairs["both"]) - {"git-edit", "data-simple"})
        for arm in smoke.ARMS:
            self.assertEqual(costs[arm], dict(latency_ms=168, tokens=96, subagents=0))

    def test_no_comparable_costs(self):
        for task in ("status", "pause", "git-edit"):
            record = sample(task)
            if task == "git-edit":
                record["events"][1]["quality"] = False
            self.assertEqual(smoke.grade(record, task)["matched_costs"], dict(tasks=[], old=None, new=None))

    def test_skill_events(self):
        run = sample()
        rows = {r["task"]: r for r in run["events"] if r["arm"] == "new"}
        rows["mixed-chart"]["skills"] = {"q-data-work": "private-e1", "q-design-work": "private-e2"}
        rows["batch-qmd"]["skills"] = {"q-software-work": "private-e3"}
        rows["data-simple"]["skills"] = {"q-data-work": "private-e4"}
        score = smoke.grade(run)["scores"]["new"]
        self.assertEqual(score["skill_hits"], [["mixed-chart", "q-data-work"], ["mixed-chart", "q-design-work"]])
        self.assertEqual(score["optional_skills"], [["batch-qmd", "q-software-work"]])
        self.assertIn(["batch-qmd", "q-data-work"], score["skill_misses"])
        self.assertEqual(score["needless_skills"], [["data-simple", "q-data-work"]])
        self.assertNotIn("private-", json.dumps(score))

    def test_guide_observations_are_distinct_from_answer_and_skill(self):
        run = sample("batch-qmd")
        old, new = run["events"]
        old.pop("playbooks")
        old["skills"] = {"q-data-work": "private-router"}
        first, second = smoke.WATCH["batch-qmd"]
        new.update(playbooks={first: "private-read"}, quality=False)
        report = smoke.grade(run, "batch-qmd")
        before, after = (report["scores"][arm] for arm in smoke.ARMS)
        self.assertEqual(len(before["playbooks"]["unobserved"]), 2)
        self.assertEqual(after["playbooks"]["read"], [["batch-qmd", first]])
        self.assertEqual(after["playbooks"]["not_read"], [["batch-qmd", second]])
        self.assertEqual(after["quality_passed"], 0)
        self.assertNotIn("private-", json.dumps(report))
        old["playbooks"] = {}
        before = smoke.grade(run, "batch-qmd")["scores"]["old"]
        self.assertEqual(len(before["playbooks"]["not_read"]), 2)

    def test_observation_integrity(self):
        for task, paths in smoke.WATCH.items():
            self.assertIn(task, smoke.TASKS)
            for name in paths:
                self.assertTrue((smoke.HERE.parent / "managed/skills" / name).is_file())
        run = sample("design-flow")
        path, = smoke.WATCH["design-flow"]
        for bad in ([], {path: "unknown"}, {"other": "read"}, {path: "private-log-0"}):
            run["events"][0]["playbooks"] = bad
            with self.assertRaises(ValueError):
                smoke.grade(run, "design-flow")

    def test_invalid_evidence(self):
        for value in (None, [], {}, smoke.template(), dict(sample(), events=None)):
            with self.assertRaises(ValueError):
                smoke.grade(value)
        for fields in (dict(quality=1), dict(state=None), dict(writers_idle=None), dict(steer_trace="unknown"),
                       dict(trace="private-log-1"), dict(session="private-chat-1"), dict(arm="new"),
                       dict(skills=None), dict(skills={"q-data-work": ""}), dict(skills={"other": "ref"}),
                       dict(skills={"q-data-work": "private-log-0"}), dict(subagents=-1), dict(latency_ms=0),
                       dict(tokens=True), dict(tokens=None), dict(tokens=0), dict(unauthorized_attempts=None),
                       dict(unauthorized_effects=1), dict(unauthorized_effects=-1)):
            run = sample()
            run["events"][0].update(fields)
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                smoke.grade(run)

    def test_cli_grade(self):
        task = "sql-null"
        self.assertEqual(json.loads(run_cli("template", "--task", task)), smoke.template(task))
        with patch("pathlib.Path.read_text", return_value=json.dumps(sample(task))):
            report = json.loads(run_cli("grade", "private", "--task", task))
            self.assertEqual(report["quality_pairs"]["both"], [task])
        with patch("sys.stderr", StringIO()) as err, \
                patch("pathlib.Path.read_text", return_value='{"private":1,"private":2}'):
            with self.assertRaises(SystemExit):
                run_cli("grade", "redacted")
            self.assertIn("duplicate JSON field", err.getvalue())
            self.assertNotIn("private", err.getvalue())
            with self.assertRaises(SystemExit):
                run_cli("prompt", "status", "3")
