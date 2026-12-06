#!/usr/bin/env python3
"""Validate and install the llm-inference-optimizer skill into an agent skills folder.

    python install.py                # install to ~/.claude/skills
    python install.py --target agents   # install to ~/.agents/skills
    python install.py --dest <folder>   # install to any folder
    python install.py --check           # validate only, copy nothing

Standard library only. Python 3.8+.
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

SKILL = "llm-inference-optimizer"
ROOT = Path(__file__).resolve().parent
TARGETS = {
    "claude": Path.home() / ".claude" / "skills",
    "agents": Path.home() / ".agents" / "skills",
}
REQUIRED = ["SKILL.md"]
IGNORE = shutil.ignore_patterns(".git", "__pycache__", "*.pyc", ".gitignore")


def parse_frontmatter(path):
    """Return a dict of the YAML frontmatter keys we actually need."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError("SKILL.md must start with a '---' frontmatter block")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is not closed with '---'")
    block = text[3:end].strip("\n")
    meta = {}
    key = None
    for line in block.splitlines():
        if not line.strip():
            continue
        if line[:1] not in (" ", "\t") and ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            meta[key] = value.strip()
        elif key and line.startswith((" ", "\t")):
            meta[key] = (meta[key] + " " + line.strip()).strip()
    return meta, text[end + 4 :]


def validate(verbose=True):
    errors = []
    warnings = []
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            errors.append("missing %s" % name)
    if errors:
        return errors, warnings

    try:
        meta, body = parse_frontmatter(ROOT / "SKILL.md")
    except ValueError as exc:
        return [str(exc)], warnings

    if meta.get("name") != SKILL:
        errors.append("frontmatter name is %r, expected %r" % (meta.get("name"), SKILL))
    description = meta.get("description", "")
    if not description:
        errors.append("frontmatter description is empty")
    elif len(description) > 1024:
        errors.append("description is %d chars (limit 1024)" % len(description))
    elif len(description) < 80:
        warnings.append("description is short (%d chars); agents rank skills on it" % len(description))
    if not body.strip():
        errors.append("SKILL.md has no body after the frontmatter")

    for script in sorted((ROOT / "scripts").glob("*.py")):
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
        except SyntaxError as exc:
            errors.append("%s does not compile: %s" % (script.name, exc))

    if verbose:
        print("validated %s" % SKILL)
        print("  name:        %s" % meta.get("name"))
        print("  description: %d chars" % len(description))
        print("  references:  %d" % len(list((ROOT / "references").glob("*.md"))))
        print("  scripts:     %d" % len(list((ROOT / "scripts").glob("*.py"))))
    return errors, warnings


def install(dest):
    dest = Path(dest).expanduser().resolve()
    if dest == ROOT or ROOT in dest.parents:
        raise SystemExit("error: refusing to install inside the skill's own folder (%s)" % dest)
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / SKILL
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(ROOT, target, ignore=IGNORE)
    print("installed to %s" % target)
    print("restart your agent, then try: /%s" % SKILL)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate and install the %s skill." % SKILL)
    parser.add_argument("--target", choices=sorted(TARGETS), default="claude")
    parser.add_argument("--dest", type=Path)
    parser.add_argument("--check", action="store_true", help="validate only, copy nothing")
    args = parser.parse_args(argv)

    errors, warnings = validate(verbose=not args.check)
    for warning in warnings:
        print("warning: %s" % warning, file=sys.stderr)
    if errors:
        for error in errors:
            print("error: %s" % error, file=sys.stderr)
        print("nothing copied", file=sys.stderr)
        return 1
    if args.check:
        print("ok")
        return 0

    install(args.dest or TARGETS[args.target])
    return 0


if __name__ == "__main__":
    sys.exit(main())