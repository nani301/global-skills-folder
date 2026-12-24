"""Rank installed Codex skills using their names and frontmatter descriptions."""

import argparse
import re
from pathlib import Path


WORDS = re.compile(r"[a-z][a-z0-9]+", re.IGNORECASE)
STOP = {"a", "an", "and", "for", "in", "is", "of", "on", "or", "the", "to", "with", "this", "that", "my", "i", "me", "please", "use", "make", "help"}


def terms(value):
    return {word.lower() for word in WORDS.findall(value) if word.lower() not in STOP}


def metadata(path):
    with path.open(encoding="utf-8-sig", errors="replace") as skill:
        if skill.readline().strip() != "---":
            return None
        fields = {}
        active = None
        for line in skill:
            if line.strip() == "---":
                break
            match = re.match(r"^(name|description):\s*(.*)$", line)
            if match:
                active = match.group(1)
                fields[active] = match.group(2).strip(" \"'")
            elif active == "description" and line.startswith("  "):
                fields[active] += " " + line.strip()
            else:
                active = None
    return fields if fields.get("name") and fields.get("description") else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", help="Describe the actual task and its stack or domain")
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--limit", type=int, default=15)
    args = parser.parse_args()
    query = terms(args.task)
    home = Path.home()
    roots = [home / ".agents" / "skills", home / ".codex" / "skills"]
    project = args.project.resolve()
    roots.extend(parent / ".agents" / "skills" for parent in (project, *project.parents) if parent != home)
    found = {}
    scanned = 0
    for root in roots:
        if not root.is_dir():
            continue
        for path in root.rglob("SKILL.md"):
            scanned += 1
            info = metadata(path)
            if not info:
                continue
            name = info["name"]
            name_terms = terms(name.replace("-", " "))
            description_terms = terms(info["description"])
            score = 4 * len(query & name_terms) + len(query & description_terms)
            if score and (name not in found or score > found[name][0]):
                found[name] = (score, path, info["description"])
    print(f"Scanned {scanned} skill files across user and project locations.")
    for name, (score, path, description) in sorted(found.items(), key=lambda item: (-item[1][0], item[0]))[:args.limit]:
        print(f"{name} [{score}]\n  {path}\n  {description[:220]}")
    if not found:
        print("No keyword matches. Try a task description with its stack and relevant domain terms.")


if __name__ == "__main__":
    main()
