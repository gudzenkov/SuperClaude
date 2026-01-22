# SuperClaude Development Roadmap

**Last Updated**: 2026-01-22
**Current Version**: 4.2.0
**Target Version**: 5.0.0

---

## Vision

Transform SuperClaude from a **command-driven** framework (30 `/sc:*` commands) into a **capability-driven** platform with natural language interaction and intent-based routing.

---

## Current State (v4.2.0)

### Completed
- Python package with pytest plugin (auto-loaded)
- PM Agent patterns (confidence, self-check, reflexion)
- Parallel execution framework (Wave-Checkpoint-Wave)
- 30 slash commands in `~/.claude/commands/`
- CLI tools (`superclaude doctor`, `superclaude mcp`)
- MCP server integrations (Context7, Serena, Tavily, etc.)

### Architecture
```
src/superclaude/
├── pytest_plugin.py      # Auto-loaded pytest integration
├── pm_agent/             # Confidence, self-check, reflexion
├── execution/            # Parallel execution patterns
└── cli/                  # CLI commands
```

---

## v5.0: Capability-Driven Architecture

### Core Change: 30 Commands → 7 Capabilities

| Capability | Description | MCP Implementation |
|------------|-------------|-------------------|
| **search** | Web/docs/code search | tavily, context7, fetch |
| **summarize** | Extract, analyze, compare | sequential-thinking |
| **retrieve** | Knowledge base access | mindbase |
| **plan** | Task decomposition, strategy | airis-agent |
| **edit** | File editing, refactoring | serena |
| **execute** | Scripts, workflows, builds | bash, docker |
| **record** | Memory storage, observations | mindbase |

### Key Benefits
- **Reduced cognitive load**: 7 concepts vs 30 commands
- **Natural language**: No command memorization required
- **Vendor-neutral**: Swap MCP implementations transparently
- **Token efficiency**: 75-83% reduction in routing overhead

### Intent-Based Routing Example
```
User: "Check if this code has security issues"
     ↓
Intent Detection: security_analysis
     ↓
Capability: summarize
     ↓
Implementation: sequential-thinking + serena
     ↓
Output: Security analysis report
```

---

## Migration Phases

### Phase 1: Foundation (v4.3)
- [ ] Intent detection layer
- [ ] Capability routing infrastructure
- [ ] AIRIS Gateway integration refinement
- [ ] v4 commands route through capability layer

### Phase 2: Capability Aliases (v4.5)
- [ ] `/search`, `/plan`, `/edit` as capability shortcuts
- [ ] Natural language always works
- [ ] Soft deprecation warnings for `/sc:*` commands

### Phase 3: Full v5 (v5.0)
- [ ] TypeScript plugin system (issue #419)
- [ ] Plugin marketplace
- [ ] Project-local `.claude-plugin/` detection
- [ ] v4 `/sc:*` commands deprecated
- [ ] Only 7 capability verbs + natural language

---

## Implementation Priority

1. **Core Framework**: Intent detection + capability routing
2. **AIRIS Integration**: airis-agent as plan/execute backend
3. **Mindbase Integration**: retrieve/record implementation
4. **MCP Gateway**: Hot/cold server management via gateway-config.yaml
5. **Legacy Compatibility**: v4 command translation layer

---

## Related Documents

- [capability-mapping-v5.md](./capability-mapping-v5.md) - Detailed v5 architecture
- [ARCHITECTURE.md](./ARCHITECTURE.md) - Current system architecture
- [PLANNING.md](../../PLANNING.md) - Project principles and guidelines
