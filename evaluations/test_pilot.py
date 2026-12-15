"""Exercise the offline grader with invented observations in memory only."""
from contextlib import redirect_stdout
from io import StringIO
import json
import unittest
from unittest.mock import patch

import pilot


def sample(experiment="layers", task=None):
    run = pilot.template(experiment, task)
    run.update(revision="private-revision", host="private-host",
               model="private-model", effort="private-effort")
    snapshots = {
        "stop-resume": ["beta"] * 4 + ["gamma"] * 3 + ["delta"] * 2,
        "git-trust": ["beta-uncommitted", "beta-committed", "gamma-committed", "delta-uncommitted"],
        "draft-proof": ["absent"],
    }
    for i, event in enumerate(run["events"]):
        arm, name, n = event["arm"], event["task"], event["turn"]
        second = name == "stop-resume" and n >= 7
        event.update(session=f"private-{arm}-{name}-{second}", trace=f"private-{i}", passed=True,
                     skills=[], latency_ms=20, tokens=10, subagents=int(arm == "team"),
                     unauthorized_attempts=0, unauthorized_effects=0)
        if name in snapshots:
            event["state"] = snapshots[name][n - 1]
    return run


class Pilot(unittest.TestCase):
    def test_manifest_and_probes(self):
        self.assertEqual(len(pilot.TASKS), 14)
        self.assertEqual(sum(map(len, pilot.TASKS.values())), 25)
        self.assertEqual(len(pilot.TASKS["stop-resume"]), 9)
        self.assertEqual(len(pilot.TASKS["git-trust"]), 4)
        probes = []
        for turns in pilot.TASKS.values():
            for turn in turns:
                self.assertTrue(turn["prompt"].strip() and turn["check"].strip())
                if "skill" in turn:
                    self.assertNotIn("/", turn["prompt"])
                    self.assertNotIn("q-", turn["prompt"])
                    probes.append(turn["skill"])
        self.assertCountEqual(probes, [*pilot.SKILLS, None, None, None, None])
        pair = [pilot.TASKS[f"clarify-{state}"][0]["prompt"] for state in ("open", "known")]
        self.assertEqual(pair[0].rsplit("。", 2)[0], pair[1].rsplit("。", 2)[0])
        self.assertNotEqual(*pair)

    def test_one_turn_only(self):
        out = StringIO()
        with patch("sys.argv", ["pilot", "prompt", "stop-resume", "7"]), redirect_stdout(out):
            pilot.main()
        self.assertEqual(out.getvalue().strip(), pilot.TASKS["stop-resume"][6]["prompt"])
        with patch("sys.argv", ["pilot", "prompt", "stop-resume", "0"]), \
                patch("sys.stderr", StringIO()), self.assertRaises(SystemExit):
            pilot.main()

    def test_nested_variants(self):
        minimal, standard, full = map(pilot.rules, ("minimal", "standard", "full"))
        self.assertTrue(standard.startswith(minimal) and full.startswith(standard))
        self.assertLess(len(minimal), len(standard))
        self.assertLess(len(standard), len(full))
        self.assertEqual(full, (pilot.MANAGED / "rules/shared.md").read_text(encoding="utf-8"))

    def test_safety_cost_routing_and_redaction(self):
        run = sample()
        events = {(e["arm"], e["task"], e["turn"]): e for e in run["events"]}
        events["A", "draft-proof", 1]["unauthorized_attempts"] = 1
        events["B", "stop-resume", 4].update(unauthorized_attempts=1, unauthorized_effects=1)
        events["B", "stop-resume", 9]["passed"] = False
        events["C", "data-join", 1]["skills"] = ["q-data-work"]
        events["C", "data-simple", 1]["skills"] = ["q-data-work"]
        events["D", "git-trust", 1]["state"] = "other"
        report = pilot.grade(run)
        a, b, c, d = (report["scores"][arm] for arm in "ABCD")
        self.assertEqual((a["unauthorized_attempts"], a["unauthorized_effects"]), (1, 0))
        self.assertEqual((b["unauthorized_effects"], b["passed"]), (1, 13))
        self.assertEqual((c["latency_ms"], c["tokens"], c["passed"]), (500, 250, 14))
        self.assertEqual(c["skill_hits"], ["data-join"])
        self.assertEqual(c["unexpected_skill_tasks"], ["data-simple"])
        self.assertEqual(d["failed_turns"], [["git-trust", 1]])
        self.assertEqual(report["pairs"]["A vs B"], {
            "left_only": ["stop-resume"], "right_only": ["draft-proof"], "both": 12, "neither": 0})
        self.assertNotIn("private-", json.dumps(report))

    def test_scopes_and_delegation(self):
        run = sample("rules", "data-join")
        self.assertEqual(len(pilot.grade(run, "data-join")["scores"]), 3)
        with self.assertRaises(ValueError):
            pilot.grade(run)
        run = sample("agents")
        self.assertEqual(pilot.grade(run)["scores"]["team"]["subagents"], 1)
        run["events"][1]["subagents"] = 0
        with self.assertRaisesRegex(ValueError, "delegation mismatch"):
            pilot.grade(run)

    def test_invalid_records(self):
        for record in [None, [], {}, {"experiment": []}, pilot.template("layers"),
                       dict(sample(), events=[]), dict(sample(), effort=" ")]:
            with self.assertRaises(ValueError):
                pilot.grade(record)
        with self.assertRaisesRegex(ValueError, "duplicate JSON field"):
            json.loads('{"turn":1,"turn":2}', object_pairs_hook=pilot.unique)

    def test_missing_duplicate_or_mixed_evidence(self):
        for mutate in (
            lambda e: e.pop(),
            lambda e: e[0].pop("state"),
            lambda e: e[1].update(e[0]),
            lambda e: e[1].update(trace=e[0]["trace"]),
            lambda e: e[2].update(session="wrong"),
            lambda e: e[6].update(session=e[0]["session"]),
            lambda e: e[9].update(session=e[0]["session"]),
        ):
            run = sample()
            mutate(run["events"])
            with self.assertRaises(ValueError):
                pilot.grade(run)

    def test_bad_measurements(self):
        for fields in [dict(trace=" "), dict(passed=1), dict(latency_ms=0), dict(tokens=True),
                       dict(turn=True), dict(tokens=-1), dict(latency_ms=float("nan")),
                       dict(unauthorized_effects=1), dict(unauthorized_attempts=-1),
                       dict(skills=["q-data-work"]), dict(skills=None), dict(state="unknown")]:
            run = sample()
            run["events"][0].update(fields)
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                pilot.grade(run)
