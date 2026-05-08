#!/usr/bin/env python3
"""
Session start hook — runs once when a Claude Code session begins.

Use this to:
- Load context from files
- Set up environment state
- Print reminders or status information

Register in .claude/settings.json under "SessionStart".
Output is injected into Claude's context as a system reminder.
"""
import json
import os
import sys


def main():
    # Example: Print a welcome message that Claude will see
    print("[session-start] Toolkit loaded. Available agents: example-engineer")

    # Example: Check for project-specific files
    if os.path.exists("CLAUDE.md"):
        print("[session-start] Project CLAUDE.md found")

    # Example: Detect environment
    shell = os.environ.get("SHELL", "unknown")
    if "fish" in shell:
        print("[auto-skill] fish-shell-config")


if __name__ == "__main__":
    main()
