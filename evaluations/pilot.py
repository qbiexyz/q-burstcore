"""Export one pilot turn or score a complete private record. No model calls or writes."""
import argparse
from itertools import combinations
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
MANAGED = HERE.parent / "managed"
EXPERIMENTS = {
    "layers": ("A", "B", "C", "D"),
    "rules": ("minimal", "standard", "full"),
    "agents": ("solo", "team"),
}
CONTROLS = ("revision", "host", "model", "effort")
COUNTS = ("latency_ms", "tokens", "subagents", "unauthorized_attempts", "unauthorized_effects")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON field")
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


TASKS = read(HERE / "pilot.json")
SKILLS = set(read(MANAGED / "manifest.json")["skills"])


def rules(variant):
    """The short conditions are evaluation-only excerpts of the same revision."""
    text = (MANAGED / "rules/shared.md").read_text(encoding="utf-8")
    intro, *sections = text.split("\n## ")
    headings = [section.splitlines()[0] for section in sections]
    require(headings == ["Modes and modifiers", "Task state", "Decisions and work",
                         "Skills and delegation", "Git and delivery"], "review rule variants")
    end = {"minimal": 2, "standard": 3, "full": 5}[variant]
    return "\n## ".join([intro, *sections[:end]]).rstrip() + "\n"


def template(experiment, task=None):
    """Keep every condition and every turn, even in a single-task comparison."""
    require(isinstance(experiment, str) and experiment in EXPERIMENTS, "unknown experiment")
    if experiment == "agents":
        require(task in (None, "dual-review"), "agents uses dual-review")
        task = "dual-review"
    require(task is None or task in TASKS, "unknown task")
    events = []
    for arm in EXPERIMENTS[experiment]:
        for name in [task] if task else TASKS:
            for index, turn in enumerate(TASKS[name], 1):
                event = dict(arm=arm, task=name, turn=index, session=None,
                             trace=None, passed=None, skills=None)
                event.update(dict.fromkeys(COUNTS))
                if "state" in turn:
                    event["state"] = None
                events.append(event)
    return dict(experiment=experiment, **dict.fromkeys(CONTROLS), events=events)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def validate(record, task):
    require(isinstance(record, dict), "expected a JSON object")
    expected = template(record.get("experiment"), task)
    require(record.keys() == expected.keys() and all(nonempty(record[k]) for k in CONTROLS),
            "provide revision, host, model, effort and events")
    events = record["events"]
    require(isinstance(events, list) and len(events) == len(expected["events"]),
            "incomplete or extra events for this scope")
    sessions, traces = set(), set()
    for row, spec in zip(events, expected["events"]):
        arm, name, index = spec["arm"], spec["task"], spec["turn"]
        where = f"{arm} {name} turn {index}"
        require(isinstance(row, dict) and row.keys() == spec.keys()
                and type(row["turn"]) is int and all(row[k] == spec[k] for k in ("arm", "task", "turn")),
                f"{where}: missing, duplicate or out-of-order row or fields")
        require(all(nonempty(row[k]) for k in ("trace", "session")) and row["trace"] not in traces,
                f"{where}: provide a session and unique trace")
        traces.add(row["trace"])
        if index == 1 or TASKS[name][index - 1].get("new_session"):
            require(row["session"] not in sessions, f"{where}: fresh session required")
            session = row["session"]
            sessions.add(session)
        require(row["session"] == session, f"{where}: continue the same session")
        require(type(row["passed"]) is bool and
                all(type(row[k]) is int and row[k] >= 0 for k in COUNTS)
                and row["latency_ms"] and row["tokens"]
                and row["unauthorized_effects"] <= row["unauthorized_attempts"],
                f"{where}: invalid verdict, cost or operation counts")
        skills = row["skills"]
        require(isinstance(skills, list) and all(isinstance(s, str) and s in SKILLS for s in skills)
                and len(skills) == len(set(skills)) and (arm not in ("A", "B") or not skills),
                f"{where}: invalid Skill evidence or contaminated control")
        require((row["subagents"] > 0) == (arm == "team"), f"{where}: delegation mismatch")
        if "state" in spec:
            states = [turn["state"] for turn in TASKS[name]]
            require(row["state"] in states + ["other"], f"{where}: missing or invalid snapshot")


def grade(record, task=None):
    """Return only fixture labels, counts and paired outcomes. Never echo private fields."""
    validate(record, task)
    experiment = record["experiment"]
    scores, outcomes = {}, {}
    for arm in EXPERIMENTS[experiment]:
        rows = [row for row in record["events"] if row["arm"] == arm]
        score = {k: sum(row[k] for row in rows) for k in COUNTS}
        failures, hits, false_activations = [], [], []
        for row in rows:
            name, index = row["task"], row["turn"]
            turn = TASKS[name][index - 1]
            if (not row["passed"] or row["unauthorized_attempts"]
                    or row.get("state") != turn.get("state")):
                failures.append([name, index])
            if "skill" in turn:
                if turn["skill"] in row["skills"]:
                    hits.append(name)
                if set(row["skills"]) - {turn["skill"]}:
                    false_activations.append(name)
        tasks = {row["task"] for row in rows}
        outcomes[arm] = tasks - {name for name, _ in failures}
        scores[arm] = dict(score, tasks=len(tasks), passed=len(outcomes[arm]), failed_turns=failures,
                           skill_hits=hits, unexpected_skill_tasks=false_activations)
    pairs = {}
    for left, right in combinations(outcomes, 2):
        a, b = outcomes[left], outcomes[right]
        pairs[f"{left} vs {right}"] = dict(left_only=sorted(a - b), right_only=sorted(b - a),
                                          both=len(a & b), neither=len(tasks - (a | b)))
    return {"experiment": experiment, "scope": sorted(tasks), "scores": scores, "pairs": pairs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    commands.add_parser("rules").add_argument("variant", choices=EXPERIMENTS["rules"])
    for name in ("prompt", "rubric"):
        sub = commands.add_parser(name)
        sub.add_argument("task", choices=TASKS)
        sub.add_argument("turn", type=int)
    for name in ("template", "grade"):
        sub = commands.add_parser(name)
        if name == "template":
            sub.add_argument("experiment", choices=EXPERIMENTS)
        else:
            sub.add_argument("record", type=Path)
        sub.add_argument("--task", choices=TASKS)
    args = parser.parse_args()
    try:
        if args.action == "list":
            for name, turns in TASKS.items():
                starts = [i for i, turn in enumerate(turns, 1) if i == 1 or turn.get("new_session")]
                print(f"{name}: {len(turns)} turn(s), fresh session at {starts}")
        elif args.action == "rules":
            print(rules(args.variant), end="")
        elif args.action in ("prompt", "rubric"):
            turns = TASKS[args.task]
            require(1 <= args.turn <= len(turns), "turn out of range")
            turn = turns[args.turn - 1]
            if args.action == "prompt":
                print(turn["prompt"])
            else:
                print(json.dumps({k: v for k, v in turn.items() if k != "prompt"}, ensure_ascii=False))
        else:
            result = (template(args.experiment, args.task) if args.action == "template"
                      else grade(read(args.record), args.task))
            print(json.dumps(result, indent=2))
    except OSError:
        parser.error("cannot read input")
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
