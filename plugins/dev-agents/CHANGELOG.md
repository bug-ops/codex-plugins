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

- Assign model and reasoning defaults to the 15 project agents and route deep architecture and security work to the relevant specialist.
- Treat language profiles as defaults and use focused interim checks alongside required project verification.
- Route SDD and documentation work by requested artifact, with separate SDD templates and an optional existing-task loop.
- Document reuse of selected agents across projects and align optional directory listing metadata.

### Fixed

- Keep sensitive findings private and require external actions to stay within the requested scope.
- Preserve the audited checkout and give each cycle one journal owner.
- Route each continuous improvement workstream to its configured Dev Agents role and reuse its specialist protocol for fallback.
- Align role handoff lookup and separate completion status from review verdict.
- Read repository instructions directly during issue preflight and handle tracking parents and relation edits explicitly.
- Fix scaffold invocation, nested project discovery, path quoting, ignore handling and Rust test exit status.
- Correct format and conversion examples for fy 0.8.0.

### Added

- Add local validation for plugin metadata, skills, role references and documentation, plus isolated scaffold regression fixtures.
