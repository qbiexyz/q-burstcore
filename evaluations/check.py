"""Optional, read-only checks for the repository's scenario and Skill conventions."""

import json
import re
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def scenarios(folder):
    ids = {}
    suites = sorted(folder.glob("*scenarios.json"))
    required = {"scenarios.json", "q-design-work-scenarios.json", "workflow-scenarios.json",
                "delegation-scenarios.json", "playbook-scenarios.json"}
    missing = required - {path.name for path in suites}
    require(not missing, f"missing suites: {missing}")
    for path in suites:
        data = json.loads(path.read_text(encoding="utf-8"))
        short = path.name == "q-design-work-scenarios.json"
        rows = data["scenarios"] if short else data
        require(isinstance(rows, list) and rows, f"empty or invalid suite: {path}")
        for row in rows:
            key = row["id"]
            require(isinstance(key, str) and key.strip(), f"missing id: {path}")
            require(key not in ids, f"duplicate {key}: {ids.get(key)} and {path}")
            ids[key] = path.name
            fields = [row["prompt"]] if short else [row["context"], row["request"]]
            if not short:
                checks = row["checks"]
                require(isinstance(checks, list) and checks, f"missing checks: {key}")
                fields.extend(checks)
            require(all(isinstance(x, str) and x.strip() for x in fields), key)
    return len(ids)


def skills(folder):
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    roots = {p.name for p in (folder / "skills").iterdir() if p.is_dir()}
    require(manifest["schema"] == 1, "unknown manifest schema")
    require(sorted(manifest["skills"]) == sorted(roots) == sorted(manifest["directories"]),
            "Skill list differs from directories")
    count = 0
    for name in sorted(roots):
        root = folder / "skills" / name
        files = list(root.rglob("*"))
        dirs = sorted(p.relative_to(root).as_posix() for p in files if p.is_dir())
        require(dirs == sorted(manifest["directories"][name]), f"directories: {name}")
        entry = root / "SKILL.md"
        text = entry.read_text(encoding="utf-8")
        header = text.split("---\n", 2)
        require(len(header) == 3 and not header[0] and f"name: {name}" in header[1].splitlines()
                and re.search(r"^description: [^\s]", header[1], re.M), f"header: {name}")
        routes = set()
        for page in root.rglob("*.md"):
            for link in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                target = (page.parent / link.split("#")[0]).resolve()
                require(root.resolve() in target.parents and target.is_file(),
                        f"invalid Skill link: {page} -> {link}")
                if page == entry:
                    routes.add(target)
        guides = {p.resolve() for p in (root / "playbooks").rglob("*.md")}
        require(guides and guides <= routes, f"unlinked playbook: {name} {guides - routes}")
        count += len(guides)
    return len(roots), count


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    total = scenarios(here)
    owners, guides = skills(here.parent / "managed")
    print(f"Structure OK: {total} cases, {owners} Skills, {guides} playbooks")
