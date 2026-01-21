"""
Agent Installation

Installs SuperClaude agents to ~/.claude/agents/ directory.
"""

import shutil
from pathlib import Path
from typing import List, Tuple


def install_agents(target_path: Path = None, force: bool = False) -> Tuple[bool, str]:
    """
    Install all SuperClaude agents to Claude Code

    Args:
        target_path: Target installation directory (default: ~/.claude/agents)
        force: Force reinstall if agents exist

    Returns:
        Tuple of (success: bool, message: str)
    """
    # Default to ~/.claude/agents
    if target_path is None:
        target_path = Path.home() / ".claude" / "agents"

    # Get agent source directory
    agent_source = _get_agents_source()

    if not agent_source or not agent_source.exists():
        return False, f"Agent source directory not found: {agent_source}"

    # Create target directory
    target_path.mkdir(parents=True, exist_ok=True)

    # Get all agent files
    agent_files = list(agent_source.glob("*.md"))

    if not agent_files:
        return False, f"No agent files found in {agent_source}"

    installed_agents = []
    skipped_agents = []
    failed_agents = []

    for agent_file in agent_files:
        # Skip README files
        if agent_file.stem.upper() == "README":
            continue

        target_file = target_path / agent_file.name
        agent_name = agent_file.stem

        # Check if already exists
        if target_file.exists() and not force:
            skipped_agents.append(agent_name)
            continue

        # Copy agent file
        try:
            shutil.copy2(agent_file, target_file)
            installed_agents.append(agent_name)
        except Exception as e:
            failed_agents.append(f"{agent_name}: {e}")

    # Build result message
    messages = []

    if installed_agents:
        messages.append(f"✅ Installed {len(installed_agents)} agents:")
        for agent in sorted(installed_agents):
            messages.append(f"   - @agent-{agent}")

    if skipped_agents:
        messages.append(
            f"\n⚠️  Skipped {len(skipped_agents)} existing agents (use --force to reinstall):"
        )
        for agent in sorted(skipped_agents):
            messages.append(f"   - @agent-{agent}")

    if failed_agents:
        messages.append(f"\n❌ Failed to install {len(failed_agents)} agents:")
        for fail in failed_agents:
            messages.append(f"   - {fail}")

    if not installed_agents and not skipped_agents:
        return False, "No agents were installed"

    messages.append(f"\n📁 Installation directory: {target_path}")
    messages.append("\n💡 Tip: Restart Claude Code to use the new agents")
    messages.append("💡 Usage: @agent-<name> or auto-activation via keywords")

    success = len(failed_agents) == 0
    return success, "\n".join(messages)


def _get_agents_source() -> Path:
    """
    Get source directory for agents

    Agents are stored in:
        1. package_root/agents/ (installed package)
        2. plugins/superclaude/agents/ (source checkout)

    Returns:
        Path to agents source directory
    """
    # Get package root (superclaude/ when installed, src/superclaude/ in dev)
    package_root = Path(__file__).resolve().parent.parent

    # Priority 1: Try agents/ in package (for installed package via pipx/pip)
    # This will be site-packages/superclaude/agents/
    package_agents_dir = package_root / "agents"
    if package_agents_dir.exists():
        return package_agents_dir

    # Priority 2: Try plugins/superclaude/agents/ in project root (for source checkout)
    # package_root = src/superclaude/
    # repo_root = src/superclaude/../../ = project root
    repo_root = package_root.parent.parent
    plugins_agents_dir = repo_root / "plugins" / "superclaude" / "agents"

    if plugins_agents_dir.exists():
        return plugins_agents_dir

    # If neither exists, return package location (will fail with clear error)
    return package_agents_dir


def list_available_agents() -> List[str]:
    """
    List all available agents

    Returns:
        List of agent names
    """
    agent_source = _get_agents_source()

    if not agent_source.exists():
        return []

    agents = []
    for file in agent_source.glob("*.md"):
        if file.stem.upper() != "README":
            agents.append(file.stem)

    return sorted(agents)


def list_installed_agents() -> List[str]:
    """
    List installed agents in ~/.claude/agents/

    Returns:
        List of installed agent names
    """
    agents_dir = Path.home() / ".claude" / "agents"

    if not agents_dir.exists():
        return []

    installed = []
    for file in agents_dir.glob("*.md"):
        if file.stem.upper() != "README":
            installed.append(file.stem)

    return sorted(installed)
