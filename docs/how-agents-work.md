# How Agents Work

Agents are markdown files with YAML frontmatter that define a domain expert persona for Claude Code.

## File Structure

```
agents/
└── your-domain-engineer.md
```

## Anatomy of an Agent

```markdown
---
name: your-domain-engineer          # Unique identifier
description: "What this agent does" # Shown in routing/selection
routing:
  triggers:                         # Keywords that activate this agent
    - keyword1
    - keyword2
  pairs_with:                       # Skills this agent works well with
    - skill-name
  complexity: Simple                # Simple | Medium | Complex
  category: domain                  # domain | devops | meta | language
allowed-tools:                      # Tools this agent can use
  - Read
  - Write
  - Bash
  - Edit
---

# Agent Title

Instructions that Claude follows when this agent is active.

## Key Principles
...

## Common Patterns
...
```

## How Agents Get Activated

There are several ways an agent gets loaded:

1. **Manual**: Using the `Task` tool with `subagent_type: "your-domain-engineer"`
2. **Routing**: A router skill matches trigger keywords and dispatches to the agent
3. **Direct reference**: User says "use the Go engineer" or similar

## Key Concepts

### Triggers

Keywords in the user's request that suggest this agent should handle it:
```yaml
triggers:
  - python
  - pytest
  - pip
  - ".py files"
```

### pairs_with

Skills that complement this agent's expertise:
```yaml
pairs_with:
  - test-driven-development
  - code-review
```

### allowed-tools

Controls which Claude Code tools the agent can access:
```yaml
allowed-tools:
  - Read        # Read files
  - Write       # Create new files
  - Edit        # Modify existing files
  - Bash        # Run shell commands
  - Grep        # Search file contents
  - Glob        # Find files by pattern
  - Task        # Spawn sub-agents
```

## Tips

1. **Be specific** — "Python web API engineer" is better than "Python engineer"
2. **Include examples** — Show the patterns you want Claude to follow
3. **Add a checklist** — What must be true before the agent declares "done"?
4. **Reference files** — Point to reference docs for deep knowledge
5. **Keep it focused** — One agent, one domain. Don't mix concerns.

## Agent vs. Skill

| Aspect | Agent | Skill |
|--------|-------|-------|
| Contains | Domain knowledge | Process methodology |
| Answers | "How does this domain work?" | "What steps should I follow?" |
| Example | "Go engineer" | "Test-driven development" |
| Loaded | When domain matches | When process matches |
| Reusable across | Skills | Agents |

An agent can USE a skill. A skill can be PAIRED WITH an agent. They're complementary.
