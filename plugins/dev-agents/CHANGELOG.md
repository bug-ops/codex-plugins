# Changelog

All notable changes to this plugin are documented here.

## [Unreleased]

### Changed

- Rename the Codex package from `rust-agents` to `dev-agents` and broaden its purpose to language-neutral engineering workflows.
- Replace Rust-only project agents with 15 Codex-native, project-scoped roles adapted from the portable Dev Agents role set.
- Expand the package to 22 workflow skills and retain Rust-specific guidance as an optional profile skill.
- Add extensible stack profiles for Rust, TypeScript/JavaScript, Python, and Luau/Lua.
- Adapt team orchestration, agent handoffs, and LSP guidance to Codex subagents, skills, and configured MCP tools.
- Remove the legacy `rust-agent-handoff` and `rust-release` skills in favor of the generic `agent-handoff` and `release` skills.
