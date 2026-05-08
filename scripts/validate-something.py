#!/usr/bin/env python3
"""
Example validation script.

Scripts handle deterministic operations — things that should ALWAYS
produce the same output given the same input. No LLM judgment needed.

Common uses:
- Validate file structure / frontmatter
- Check naming conventions
- Run linters or formatters
- Count/aggregate metrics

Call from hooks, skills, or agent prompts:
    python3 scripts/validate-something.py --path agents/

Exit codes:
    0 = all checks pass
    1 = validation errors found
"""
import argparse
import os
import sys
from pathlib import Path


def validate_agent_frontmatter(filepath: str) -> list[str]:
    """Check that an agent file has required YAML frontmatter fields."""
    errors = []
    required_fields = ["name", "description"]

    try:
        with open(filepath) as f:
            content = f.read()
    except FileNotFoundError:
        return [f"File not found: {filepath}"]

    if not content.startswith("---"):
        return [f"{filepath}: Missing YAML frontmatter (must start with ---)"]

    # Extract frontmatter
    parts = content.split("---", 2)
    if len(parts) < 3:
        return [f"{filepath}: Malformed frontmatter (no closing ---)"]

    frontmatter = parts[1]
    for field in required_fields:
        if f"{field}:" not in frontmatter:
            errors.append(f"{filepath}: Missing required field '{field}'")

    return errors


def main():
    parser = argparse.ArgumentParser(description="Validate toolkit components")
    parser.add_argument("--path", default="agents/", help="Directory to validate")
    parser.add_argument("--type", choices=["agents", "skills"], default="agents")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.exists():
        print(f"Path does not exist: {path}")
        sys.exit(1)

    all_errors = []

    if args.type == "agents":
        for md_file in path.glob("*.md"):
            errors = validate_agent_frontmatter(str(md_file))
            all_errors.extend(errors)

    if all_errors:
        print(f"FAIL: {len(all_errors)} validation error(s):")
        for error in all_errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print(f"PASS: All files in {path} are valid")
        sys.exit(0)


if __name__ == "__main__":
    main()
