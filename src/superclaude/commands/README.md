# SuperClaude Commands

This directory contains slash commands that are installed to `~/.claude/commands/sc/` when users run `superclaude install`.

## Available Commands

- **pm.md** - Project management with confidence checking
- **research.md** - Deep web research with parallel search
- **index-repo.md** - Repository indexing for context optimization
- **analyze.md** - Code analysis and quality assessment
- **implement.md** - Feature implementation with validation
- **test.md** - Test execution and coverage analysis
- And 25+ more...

## Installation

```bash
superclaude install        # Install all commands
superclaude install --force  # Reinstall/update all commands
```

Commands are installed to `~/.claude/commands/sc/` and available as `/sc:*` in Claude Code.

## Development

This is the **canonical source** for all commands. When updating:

1. Edit files directly in this directory
2. Run `superclaude install --force` to update your local installation
3. Commit changes to the repository
