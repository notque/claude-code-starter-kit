# How Hooks Work

Hooks are Python scripts that Claude Code runs at specific lifecycle events. They communicate via stdin/stdout.

## Lifecycle

```
Session Start ─── SessionStart hooks fire (once)
       │
       ▼
User types prompt ─── UserPromptSubmit hooks fire
       │
       ▼
Claude uses tools ─── PostToolUse hooks fire (per tool)
       │
       ▼
Context gets large ─── PreCompact hooks fire
       │
       ▼
Session ends ─── Stop hooks fire
```

## Hook Input (stdin)

For `PostToolUse`, hooks receive JSON on stdin:

```json
{
  "tool": "Bash",
  "input": {
    "command": "go test ./..."
  },
  "result": "PASS\nok  mypackage  0.42s"
}
```

For `UserPromptSubmit`:

```json
{
  "prompt": "fix the login bug"
}
```

For `SessionStart`: no stdin (or empty).

## Hook Output (stdout)

Whatever your hook prints to stdout gets injected into Claude's context as a system reminder. This is how hooks communicate with Claude.

```python
# This text appears in Claude's context:
print("[my-hook] Remember to run tests after editing Go files")
```

**Important**: Keep output short. Every character costs tokens in Claude's context window.

## Hook Configuration (.claude/settings.json)

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 hooks/my-hook.py",
            "description": "What this hook does",
            "timeout": 3000,
            "once": true
          }
        ]
      }
    ]
  }
}
```

### Key Fields

| Field | Required | Description |
|-------|----------|-------------|
| `type` | Yes | Always `"command"` |
| `command` | Yes | Shell command to run |
| `description` | No | Human-readable purpose |
| `timeout` | No | Max runtime in ms (default: 10000) |
| `once` | No | If true, only fires once per session |

## Tips

1. **Keep hooks fast** — Timeout at 3 seconds max. Slow hooks block Claude.
2. **Fail silently** — Wrap in try/except. A crashing hook shouldn't break the session.
3. **Print sparingly** — Only output when you have something useful to say.
4. **Use `once: true`** for SessionStart hooks — they don't need to re-run.

## Example: Error Detection Hook

```python
#!/usr/bin/env python3
import json, sys

def main():
    try:
        data = json.loads(sys.stdin.read())
    except:
        return

    tool = data.get("tool", "")
    result = data.get("result", "")

    # Detect common errors and suggest fixes
    if "ModuleNotFoundError" in result:
        module = result.split("ModuleNotFoundError: No module named '")[1].split("'")[0]
        print(f"[auto-fix] Missing module '{module}'. Try: pip install {module}")

if __name__ == "__main__":
    main()
```
