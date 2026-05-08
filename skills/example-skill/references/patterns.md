# Example Patterns Reference

This file is loaded by the example-skill when deeper context is needed. Reference files keep detailed content OUT of the main skill definition, reducing token cost when the detail isn't needed.

## Why Reference Files?

Context is expensive. A skill's SKILL.md should be concise — just enough to guide the workflow. Deep examples, lookup tables, and extended explanations go in reference files that get loaded on demand.

## Pattern Library

### Pattern A: [Name]

**When to use**: [Situation description]

**Implementation**:
```
[Code or pseudocode example]
```

**Key considerations**:
- Point 1
- Point 2

---

### Pattern B: [Name]

**When to use**: [Situation description]

**Implementation**:
```
[Code or pseudocode example]
```

---

## Lookup Tables

| Scenario | Recommended Approach | Notes |
|----------|---------------------|-------|
| Simple case | Direct implementation | No abstraction needed |
| Repeated pattern | Extract to function | DRY principle |
| Complex logic | Break into phases | Each phase testable |

## Adding New Patterns

When you discover a reusable pattern:

1. Add it to this file with "When to use" and "Implementation" sections
2. Update the skill's SKILL.md if the pattern changes the workflow
3. Keep examples concrete — abstract descriptions are less useful than working code
