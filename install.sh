#!/bin/bash
# Install Claude Code Starter Kit components via symlinks.
# Run from the repo root: ./install.sh

set -e

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
CLAUDE_DIR="$HOME/.claude"

echo "Installing Claude Code Starter Kit..."
echo "  Source: $REPO_DIR"
echo "  Target: $CLAUDE_DIR"
echo ""

# Create ~/.claude if it doesn't exist
mkdir -p "$CLAUDE_DIR/agents" "$CLAUDE_DIR/skills"

# Symlink agents
for agent in "$REPO_DIR"/agents/*.md; do
    if [ -f "$agent" ]; then
        name=$(basename "$agent")
        ln -sf "$agent" "$CLAUDE_DIR/agents/$name"
        echo "  ✓ Agent: $name"
    fi
done

# Symlink skills (as directories)
for skill_dir in "$REPO_DIR"/skills/*/; do
    if [ -d "$skill_dir" ]; then
        name=$(basename "$skill_dir")
        ln -sf "$skill_dir" "$CLAUDE_DIR/skills/$name"
        echo "  ✓ Skill: $name"
    fi
done

echo ""
echo "Done! Components are now available in Claude Code."
echo ""
echo "To configure hooks, copy .claude/settings.json to your project:"
echo "  cp $REPO_DIR/.claude/settings.json /path/to/project/.claude/settings.json"
echo ""
echo "Note: Hooks run relative to the project directory, so adjust paths"
echo "in settings.json if your hooks live in this repo:"
echo "  \"command\": \"python3 $REPO_DIR/hooks/session-start.py\""
