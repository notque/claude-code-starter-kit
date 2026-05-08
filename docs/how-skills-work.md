# How Skills Work

Skills are reusable workflows — structured methodologies that guide Claude through multi-step processes.

## File Structure

```
skills/
└── your-skill/
    ├── SKILL.md              # The skill definition (required)
    └── references/           # Deep context loaded on demand (optional)
        ├── patterns.md
        └── examples.md
```

## Anatomy of a Skill

```markdown
---
name: your-skill
description: "What workflow this provides"
allowed-tools:
  - Read
  - Write
  - Bash
routing:
  triggers:
    - trigger phrase 1
    - trigger phrase 2
  force_route: false          # true = MUST use this skill when trigger matches
---

# Skill Name

## When to Use
...

## Phases

### Phase 1: NAME
**Goal**: ...
**Gate**: [condition to proceed]

### Phase 2: NAME
**Goal**: ...
**Gate**: [condition to proceed]
```

## Key Concepts

### Phases and Gates

Skills break work into phases. Each phase has a **gate** — a condition that must be met before proceeding. This prevents Claude from rushing ahead.

```markdown
### Phase 1: UNDERSTAND
**Goal**: Know what we're working with
1. Read the relevant files
2. Identify the current behavior
3. Determine what "done" looks like

**Gate**: Can describe the end state in one sentence.
```

### Reference Files

Heavy content (examples, lookup tables, deep patterns) goes in `references/` so it's only loaded when needed:

```markdown
## Reference Files

| Signal | File |
|--------|------|
| Need API patterns | `references/api-patterns.md` |
| Error handling | `references/error-handling.md` |
```

### force_route

When `force_route: true`, the routing system MUST use this skill whenever its triggers match. Use sparingly — only for critical workflows.

### Slash Commands

Skills registered in `~/.claude/skills/` become available as slash commands:
```
/your-skill          # Invoke the skill directly
```

## Tips

1. **3-5 phases max** — More phases = more complexity. Keep it manageable.
2. **Gates are binary** — "Can I proceed? Yes or no." No ambiguity.
3. **References are lazy** — Don't load everything upfront. Link to it.
4. **Anti-patterns table** — Show what NOT to do. Prevents common mistakes.
5. **Keep SKILL.md under 200 lines** — If longer, move content to references.

## Skill vs. Pipeline

| Aspect | Skill | Pipeline |
|--------|-------|----------|
| Phases | 3-5 | 5-10+ |
| Scope | Single task | Multi-task orchestration |
| Sub-agents | Optional | Required |
| Artifacts | Optional | Required per phase |
| Example | "Code review" | "Research → Write → Validate → Publish" |

A pipeline is just a skill with more phases, mandatory artifacts, and parallel agent dispatch. Start with skills — graduate to pipelines when needed.
