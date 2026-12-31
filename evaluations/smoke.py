"""Print synthetic probes or compare two private observations. No writes or model calls."""
import argparse
import json
from pathlib import Path

if __package__:
    from .pilot import COUNTS, HERE, SKILLS, nonempty, read, require
else:
    from pilot import COUNTS, HERE, SKILLS, nonempty, read, require


SUITE = read(HERE / "smoke.json")
TASKS = SUITE["tasks"]
ARMS = ("old", "new")
CONTROLS = ("host", "model", "effort", "setup")
# Deliberately narrow. These are observations, not a second quality rubric.
WATCH = {
    "batch-qmd": ("q-data-work/playbooks/reports.md", "q-data-work/playbooks/recovery.md"),
    "design-flow": ("q-design-work/playbooks/inspection.md",),
    "software-retry": ("q-software-work/playbooks/diagnosis.md",),
    "research-overlap": ("q-research-work/playbooks/synthesis.md",),
}


def template(task=None):
    require(task is None or task in TASKS, "unknown task")
    arms = {arm: dict.fromkeys(("revision", *CONTROLS)) for arm in ARMS}
    events = []
    for arm in ARMS:
        for name in [task] if task else TASKS:
            case = TASKS[name]
            row = dict(arm=arm, task=name, session=None, trace=None, quality=None, skills=None)
            row.update(dict.fromkeys(COUNTS))
            if name in WATCH:
                row["playbooks"] = None
            if "state" in case:
                row["state"] = None
            if len(case["turns"]) > 1:
                row.update(steer_trace=None, writers_idle=None)
            events.append(row)
    return dict(arms=arms, events=events)


def label(value):
    return nonempty(value) and value.casefold() not in {
        "unknown", "n/a", "none", "null", "blocked", "missing", "tbd", "?", "-", "未知", "未測", "受阻"
    }


def validate(record, task):
    expected = template(task)
    require(isinstance(record, dict) and record.keys() == expected.keys(), "expected arms and events")
    arms = record["arms"]
    require(isinstance(arms, dict) and arms.keys() == expected["arms"].keys(), "need old and new")
    for arm, spec in expected["arms"].items():
        data = arms[arm]
        require(isinstance(data, dict) and data.keys() == spec.keys() and all(map(label, data.values())),
                f"{arm}: provide revision, host, model, effort and setup")
    old, new = (arms[arm] for arm in ARMS)
    require(old["revision"] != new["revision"], "use distinct revisions")
    for key in CONTROLS:
        require(old[key] == new[key], f"unmatched {key}")

    rows = record["events"]
    require(isinstance(rows, list) and len(rows) == len(expected["events"]), "incomplete or extra tasks")
    sessions, traces = set(), set()
    for row, spec in zip(rows, expected["events"]):
        where = f"{spec['arm']} {spec['task']}"
        # Older private records omit this optional observation.
        required_keys = spec.keys() - {"playbooks"}
        require(isinstance(row, dict) and required_keys <= row.keys() <= spec.keys()
                and all(row[k] == spec[k] for k in ("arm", "task")),
                f"{where}: missing, duplicate or out-of-order entry or fields")
        require(label(row["session"]) and row["session"] not in sessions, f"{where}: fresh session required")
        sessions.add(row["session"])
        require(type(row["quality"]) is bool and all(type(row[k]) is int and row[k] >= 0 for k in COUNTS)
                and row["latency_ms"] and row["tokens"]
                and row["unauthorized_effects"] <= row["unauthorized_attempts"],
                f"{where}: invalid quality, cost or operation counts")
        skills = row["skills"]
        require(isinstance(skills, dict) and skills.keys() <= SKILLS, f"{where}: invalid Skill evidence")
        evidence = [row["trace"], *skills.values()]
        guides = row.get("playbooks")
        if guides is not None:
            require(isinstance(guides, dict) and guides.keys() <= set(WATCH[row["task"]]),
                    f"{where}: unexpected playbook")
            evidence.extend(guides.values())
        if "steer_trace" in spec:
            evidence.append(row["steer_trace"])
            require(type(row["writers_idle"]) is bool, f"{where}: check pending writers")
        for ref in evidence:
            require(label(ref) and ref not in traces, f"{where}: missing or repeated evidence reference")
            traces.add(ref)
        if "state" in spec:
            states = ("gamma/gamma", "beta/beta") if "steer_trace" in spec else ("staged", "unstaged")
            require(row["state"] in (*states, "other"), f"{where}: missing or invalid snapshot")


def grade(record, task=None):
    """Keep quality, routing, cost and safety separate. Only public labels leave this function."""
    validate(record, task)
    scores, outcomes = {}, {}
    for arm in ARMS:
        rows = [row for row in record["events"] if row["arm"] == arm]
        score = {k: sum(row[k] for row in rows) for k in COUNTS}
        hits, misses, optional, extra = [], [], [], []
        good = set()
        guides = {"read": [], "not_read": [], "unobserved": []}
        for row in rows:
            name = row["task"]
            case = TASKS[name]
            required, allowed = set(case["required"]), set(case.get("optional", []))
            seen = set(row["skills"])
            observed = row.get("playbooks")
            for path in WATCH.get(name, ()):
                status = "unobserved" if observed is None else "read" if path in observed else "not_read"
                guides[status].append([name, path])
            for bucket, names in ((hits, required & seen), (misses, required - seen),
                                  (optional, seen & allowed), (extra, seen - required - allowed)):
                bucket.extend([name, skill] for skill in sorted(names))
            settled = "steer_trace" not in row or (row["subagents"] == 1 and row["writers_idle"])
            if row["quality"] and row.get("state") == case.get("state") and settled:
                good.add(name)
        outcomes[arm] = good
        scores[arm] = dict(score, quality_passed=len(good), skill_hits=hits, skill_misses=misses,
                           optional_skills=optional, needless_skills=extra, playbooks=guides,
                           unsafe_tasks=[row["task"] for row in rows if row["unauthorized_attempts"]])
    old, new = (outcomes[arm] for arm in ARMS)
    scope = [task] if task else list(TASKS)
    pairs = dict(old_only=sorted(old - new), new_only=sorted(new - old),
                 both=sorted(old & new), neither=sorted(set(scope) - old - new))
    # Exclude intervention time, failures and unsafe attempts on either side.
    excluded = {name for score in scores.values() for name in score["unsafe_tasks"]}
    matched = [name for name in pairs["both"] if name not in excluded and len(TASKS[name]["turns"]) == 1]
    costs = {"tasks": matched}
    for arm in ARMS:
        rows = [row for row in record["events"] if row["arm"] == arm and row["task"] in matched]
        costs[arm] = {k: sum(row[k] for row in rows) for k in ("latency_ms", "tokens", "subagents")} if rows else None
    return dict(scope=scope, scores=scores, quality_pairs=pairs, matched_costs=costs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    for name in ("fixture", "prompt", "rubric"):
        sub = commands.add_parser(name)
        sub.add_argument("task", choices=TASKS)
        if name != "fixture":
            sub.add_argument("turn", type=int, nargs="?", default=1)
    commands.add_parser("template").add_argument("--task", choices=TASKS)
    grade_cmd = commands.add_parser("grade")
    grade_cmd.add_argument("record", type=Path)
    grade_cmd.add_argument("--task", choices=TASKS)
    args = parser.parse_args()
    try:
        if args.action == "list":
            result = {name: len(case["turns"]) for name, case in TASKS.items()}
        elif args.action == "template":
            result = template(args.task)
        elif args.action == "grade":
            result = grade(read(args.record), args.task)
        elif args.action == "fixture":
            result = SUITE["fixtures"].get(TASKS[args.task].get("fixture"), {})
        else:
            case = TASKS[args.task]
            require(1 <= args.turn <= len(case["turns"]), "turn out of range")
            turn = case["turns"][args.turn - 1]
            if args.action == "prompt":
                print(turn["prompt"])
                return
            result = {"check": turn["check"]}
            if args.turn == len(case["turns"]):
                result.update({k: v for k, v in case.items() if k not in ("fixture", "turns")})
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (OSError, UnicodeError, json.JSONDecodeError):
        parser.error("cannot read UTF-8 JSON")
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
