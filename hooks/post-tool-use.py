#!/usr/bin/env python3
"""
Post-tool-use hook — runs after Claude uses any tool.

Receives JSON on stdin with:
  - tool: name of the tool used (e.g., "Bash", "Edit", "Read")
  - input: the tool's input parameters
  - result: the tool's output/result

Use this to:
- Detect errors and suggest fixes
- Learn from patterns
- Provide contextual reminders

Register in .claude/settings.json under "PostToolUse".
Output is shown to Claude as additional context.
"""
import json
import sys


def main():
    try:
        data = json.loads(sys.stdin.read())
    except (json.JSONDecodeError, EOFError):
        return

    tool = data.get("tool", "")
    result = data.get("result", "")
    tool_input = data.get("input", {})

    # Example: Detect test failures and suggest next steps
    if tool == "Bash":
        command = tool_input.get("command", "")
        if "test" in command and "FAIL" in result:
            print("[hook] Tests failed. Read the error output carefully before retrying.")

    # Example: Remind about formatting after editing files
    if tool == "Edit":
        filepath = tool_input.get("file_path", "")
        if filepath.endswith(".py"):
            print("[hook] Consider running ruff format on edited Python files.")


if __name__ == "__main__":
    main()
