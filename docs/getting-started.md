# Getting Started

## Prerequisites

- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) installed
- Python 3.10+ (for hooks and scripts)
- Git

## Step 1: Make It Yours

Fork/clone this repo, then customize:

1. **Edit `CLAUDE.md`** — Add your project conventions
2. **Rename `agents/example-engineer.md`** — Make it your domain
3. **Rename `skills/example-skill/`** — Make it your workflow

## Step 2: Install Into Claude Code

### Option A: Symlink (recommended for development)

```bash
# From this repo's root:
./install.sh
```

This creates symlinks so edits here are immediately reflected in Claude Code.

### Option B: Copy (for distribution)

```bash
cp -r agents/* ~/.claude/agents/
cp -r skills/* ~/.claude/skills/
cp .claude/settings.json /path/to/your/project/.claude/settings.json
```

## Step 3: Verify

```bash
cd /path/to/any/project
claude

# In the session, test:
# "use the example engineer to help me with..."
# Or invoke the skill: /example-skill
```

## Step 4: Iterate

The development loop:

1. Edit an agent/skill/hook in this repo
2. Test in a Claude Code session
3. Refine based on what works
4. Commit when it's solid

## What to Build First

Start with ONE of these (don't try to build everything at once):

### Path A: Domain Agent
If you work primarily in one language/framework:
1. Copy `agents/example-engineer.md`
2. Fill in your domain knowledge
3. Add your common patterns and anti-patterns
4. Test it on real tasks

### Path B: Workflow Skill
If you have a repetitive process you follow:
1. Copy `skills/example-skill/`
2. Define 3-4 phases of your workflow
3. Add gates (what must be true before proceeding?)
4. Test it on a real task

### Path C: Automation Hook
If you want Claude to automatically react to something:
1. Copy `hooks/post-tool-use.py`
2. Detect the pattern you care about
3. Print a helpful suggestion
4. Register in `.claude/settings.json`

## Common Pitfalls

| Pitfall | Solution |
|---------|----------|
| Agent is too broad | Narrow to specific sub-domain |
| Skill has too many phases | Start with 3, add more only when needed |
| Hook is too slow | Keep under 3s, fail silently |
| Too much context loaded | Use reference files, load on demand |
| Trying to build everything at once | Pick ONE path above, ship it, iterate |
