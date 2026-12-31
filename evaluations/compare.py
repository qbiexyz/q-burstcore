"""Prepare a prompt or compare two blinded judgments. No API or file writes."""
import argparse
import json
import re
from pathlib import Path


def find_case(case_id):
    found = []
    for path in Path(__file__).parent.glob("*scenarios.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data["scenarios"] if isinstance(data, dict) else data
        found.extend(row for row in rows if row["id"] == case_id)
    if len(found) != 1:
        raise ValueError(f"Expected one case for {case_id!r}")
    return found[0]


def prompt(row):
    """Keep the rubric, suite name and identifiers out of the candidate input."""
    if "prompt" in row:
        return row["prompt"]
    request, context = row["request"], row["context"]
    # Frame context so a slash in a fixture never becomes an edge command.
    # Preserve the leading group verbatim, including paths and misspellings.
    frame = "[Background]\n" + context + "\n[/Background]"
    leading = re.match(r"/\S+(?:[ \t]+/\S+)*", request)
    if leading:
        prefix, body = request[:leading.end()], request[leading.end():]
        if body.strip():
            return prefix + "\n\n" + frame + "\n\n" + body.lstrip()
        return prefix + "\n\n" + frame
    return frame + "\n\n" + request


def decision(first, reversed_order):
    """Each judgment is a position. The second pass shows the outputs in reverse."""
    if "blocked" in (first, reversed_order):
        return "inconclusive"
    if first == reversed_order == "tie":
        return "stable tie"
    if first == reversed_order:
        return "unstable"
    if "tie" in (first, reversed_order):
        return "weak preference"
    return "first variant" if first == "left" else "second variant"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("prompt", "rubric"):
        commands.add_parser(action).add_argument("case_id")
    judge = commands.add_parser("result")
    for arg in ("original", "swapped"):
        judge.add_argument(arg, choices=["left", "right", "tie", "blocked"])
    args = parser.parse_args()
    if args.action == "result":
        print(decision(args.original, args.swapped))
    else:
        case = find_case(args.case_id)
        print(prompt(case) if args.action == "prompt" else "\n".join(case["checks"]))
