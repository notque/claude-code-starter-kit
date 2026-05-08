# My Toolkit

## How This Works

This project uses **agents**, **skills**, **hooks**, and **scripts** to extend Claude Code.

- **Agents** = domain experts (loaded when their triggers match)
- **Skills** = reusable workflows (invoked as slash commands or by agents)
- **Hooks** = event-driven automation (fire on Claude Code lifecycle events)
- **Scripts** = deterministic operations (called by hooks/skills for mechanical work)

---

## Project Conventions

- Run `ruff check .` before pushing
- Create feature branches for changes (don't commit to main)
- Keep hooks fast (< 3 second timeout)

---

## Adding Components

| To add a... | Create... | Then... |
|-------------|-----------|---------|
| Agent | `agents/name.md` | Symlink or copy to `~/.claude/agents/` |
| Skill | `skills/name/SKILL.md` | Symlink or copy to `~/.claude/skills/` |
| Hook | `hooks/name.py` | Register in `.claude/settings.json` |
| Script | `scripts/name.py` | Call from hooks or skills |
