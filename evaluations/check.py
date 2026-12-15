"""Optional, read-only checks for the repository's scenario and Skill conventions."""

import json
import re
from pathlib import Path
from urllib.parse import unquote


def require(condition, message):
    if not condition:
        raise ValueError(message)


def scenarios(folder):
    ids = {}
    suites = sorted(folder.glob("*scenarios.json"))
    required = {"scenarios.json", "q-design-work-scenarios.json", "workflow-scenarios.json",
                "delegation-scenarios.json", "playbook-scenarios.json", "release-scenarios.json"}
    inventory = json.loads((folder / "inventory.json").read_text(encoding="utf-8"))
    require(set(inventory) == required, "unexpected suite inventory")
    changed = required ^ {path.name for path in suites}
    require(not changed, f"missing or unexpected suites: {changed}")
    for path in suites:
        actual = set()
        data = json.loads(path.read_text(encoding="utf-8"))
        short = path.name == "q-design-work-scenarios.json"
        rows = data["scenarios"] if short else data
        require(isinstance(rows, list) and rows, f"empty or invalid suite: {path}")
        for row in rows:
            key = row["id"]
            require(isinstance(key, str) and key.strip(), f"missing id: {path}")
            require(key not in ids, f"duplicate {key}: {ids.get(key)} and {path}")
            ids[key] = path.name
            actual.add(key)
            fields = [row["prompt"]] if short else [row["context"], row["request"]]
            checks = row["checks"]
            require(isinstance(checks, list) and checks, f"missing checks: {key}")
            fields.extend(checks)
            require(all(isinstance(x, str) and x.strip() for x in fields), key)
        require(sorted(actual) == sorted(inventory[path.name]), f"case IDs changed in {path.name}")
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
        ui = (root / "agents" / "openai.yaml").read_text(encoding="utf-8")
        require("display_name:" in ui and "allow_implicit_invocation: true" in ui, f"discovery: {name}")
        guides = {p.resolve() for p in (root / "playbooks").rglob("*.md")}
        require(guides and guides <= routes, f"unlinked playbook: {name} {guides - routes}")
        count += len(guides)
    return len(roots), count


def catalog(root):
    entry = json.loads((root / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
    plugin, = entry["plugins"]
    require(entry["name"] == "qbiexyz" and plugin["source"] == {"source": "local", "path": "./managed"},
            "unexpected marketplace source")
    require(plugin["policy"]["installation"] == "AVAILABLE", "plugin must remain optional")
    package = json.loads((root / "managed/plugin.json").read_text(encoding="utf-8"))
    require(plugin["name"] == package["name"] == "q-burstcore", "plugin identity")
    require(package.get("skills", "./skills/") == "./skills/", "plugin Skill location")
    # The installation guide promises a Skills-only plugin. Review any new capability.
    known = {"$schema", "name", "version", "description", "author", "homepage", "repository",
             "license", "keywords", "extensions", "skills"}
    require(set(package) <= known and set(package["extensions"]) == {"com.openai"}
            and set(package["extensions"]["com.openai"]) == {"interface"}, "review plugin capabilities")
    require({p.name for p in (root / "managed").iterdir() if p.name not in {".DS_Store", "Thumbs.db"}} ==
            {"manifest.json", "plugin.json", "rules", "skills"}, "review plugin root")
    require(f'## {package["version"]} ' in (root / "CHANGELOG.md").read_text(encoding="utf-8"),
            "package version missing from changelog")


def anchors(md):
    headings = re.findall(r"^#{1,6} (.+)$", md, re.M)
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings} | set(
        re.findall(r'<a (?:name|id)="([^"]+)"', md))


# Review these high-impact sentences deliberately when changing permissions.
# This text check cannot tell whether an agent actually follows them.
AUTHORITY = (
    "| `/discuss` · `/方法` | Read-only analysis, research and planning. No runnable code, commands, SQL, regular expressions or patches in the answer. |",
    "| `/draft` · `/草稿` | Inspect read-only and show drafts including runnable content. Never run or save drafts. |",
    "| `/do` · `/實作` | Execute and verify the explicit task. Diagnosis alone excludes repair. Inspection alone excludes installation. |",
    "- **Discuss and draft.** No deliberate downloads, file writes, backups, installs or write-producing tests. Incidental host logs and caches are fine.",
    "- **Execute.** Only `/do` or `/實作` opens execution for the stated scope. Assent, typos and unknown tokens never grant it. Cancelled, completed or materially different tasks carry no authority forward.",
    "- **Awaiting clarification.** While blocked, continue independent work within scope. An answer unblocks the same authorized task without another `/do`. It cannot undo a suspension.",
    "- **Suspended.** Stop writes on discussion intent, a pause or a possible permission error. After suspension or in a new chat require a fresh `/do` to write. A handoff carries facts only. Obvious brevity or clarification typos may guide discussion.",
    "- **Local commit.** During `/do` commit only on a current user request or a project-specific automatic commit policy explicitly adopted by the user. A repository instruction alone is insufficient. If adoption is uncertain, finish authorized edits and verification without committing. Explicit exclusions win. Automatic commits also require initially clean task paths and a verified milestone.",
    "- **Push.** Require separate explicit authorization. Confirm destination, visibility, outgoing range and sensitive content. Follow branch and CI rules. Recheck after hooks or integration. Read back the remote ref and commit before claiming success or retrying. Check CI separately and verify requested releases at the download destination.",
)


def authority(text):
    lines = text.splitlines()
    for clause in AUTHORITY:
        require(lines.count(clause) == 1, f"review authority clause: {clause.split('.')[0][:45]}")


def documentation(root):
    pages = [*root.glob("*.md")]
    for sub in ("docs", "managed", "personalization", "evaluations"):
        pages.extend((root / sub).rglob("*.md"))
    texts = {p: p.read_text(encoding="utf-8") for p in pages}
    count = 0
    for page, text in texts.items():
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            if link.startswith(("https://", "http://")):
                continue
            rel, _, fragment = unquote(link).partition("#")
            dest = (page.parent / rel).resolve() if rel else page
            require(root in dest.parents and dest.exists(), f"broken link {page} -> {link}")
            if fragment:
                require(fragment in anchors(texts[dest]), f"missing section {page} -> {link}")
            count += 1
    authority(texts[root / "managed/rules/shared.md"])
    modes = re.findall(r"`(/[a-z]+)` · `(/[^`]+)`", texts[root / "managed/rules/shared.md"])
    require(len(modes) == 15 and len(set(sum(modes, ()))) == 30, "mode and modifier aliases")
    for suffix in ("", ".zh-TW"):
        guide = texts[root / f"docs/cookbook{suffix}.md"]
        needed = {"choose-a-mode", "recommended-combinations", "quick-reference", "full-workflow",
                  "switching-chats", "four-everyday-tasks", "advanced-examples",
                  "clarify-and-go-deeper", "common-mistakes"}
        require(needed <= anchors(guide), f"missing cookbook sections {suffix}")
        for alias in sum(modes, ()):
            require(f"`{alias}`" in guide, f"missing {alias} in cookbook {suffix}")
        for example in ("/discuss/clarify/deep", "/handoff/brief", "/do/resume/brief"):
            require(example in guide, f"missing {example} in cookbook {suffix}")
    for page, lengths in (("chatgpt", [4374, 1466, 1617, 768]), ("dot", [1474, 788])):
        blocks = re.findall(r"```text\n(.*?)\n```", texts[root / f"personalization/{page}.md"], re.S)
        require(list(map(len, blocks)) == lengths, f"review template lengths for {page}")
    rules = texts[root / "personalization/dot-rules.md"]
    require(len(re.findall(r"^```text$", rules, re.M)) == 18, "expected nine Dot rules in two languages")
    return count


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    total = scenarios(here)
    owners, guides = skills(here.parent / "managed")
    catalog(here.parent)
    links = documentation(here.parent)
    print(f"Structure OK: {total} cases, {owners} Skills, {guides} playbooks, "
          f"{links} local links, plugin metadata and account templates")
