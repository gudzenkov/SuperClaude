# SuperClaude Agents

This directory contains agent definition files for specialized AI personas.

## Available Agents

- **pm-agent.md** - Project management with confidence-first approach
- **deep-research.md** - Autonomous web research agent
- **system-architect.md** - System design and architecture
- **security-engineer.md** - Security analysis and hardening
- **python-expert.md** - Python development specialist
- And 15+ more...

## Installation

```bash
superclaude install-agents        # Install all agents
superclaude install-agents --force  # Reinstall/update all agents
```

Agents are installed to `~/.claude/agents/` and available as `@agent-*` in Claude Code.

## Development

This is the **canonical source** for all agents. When updating:

1. Edit files directly in this directory
2. Run `superclaude install-agents --force` to update your local installation
3. Commit changes to the repository
