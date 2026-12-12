# Dev Agents for Codex

[![Version](https://img.shields.io/badge/version-0.1.0-4056A1)](./.codex-plugin/plugin.json)
[![License](https://img.shields.io/badge/license-MIT-green)](./.codex-plugin/plugin.json)
[![Plugin path](https://img.shields.io/badge/plugin-local%20marketplace-blue)](../../.agents/plugins/marketplace.json)

Dev Agents packages reusable software engineering workflows for Codex. Its skills cover planning, implementation, debugging, review, security, research, documentation, issue work, release preparation, and structured handoffs. The role instructions are language-neutral; stack-specific details live in extensible profiles.

![Dev Agents logo](assets/dev-agents.svg)

## Install from the local marketplace

1. Clone `bug-ops/codex-plugins`.
2. Open Codex on the repository root.
3. Trust the project when prompted.
4. Install `dev-agents` from the `bug-ops Codex` marketplace.

The marketplace entry distributes the skills in `skills/`. Project-scoped custom agents live in the repository root's `.codex/agents/`; open this repository as the Codex project to load them. Installing the plugin alone does not install those repository agents.

## Skills

| Area | Skills |
|------|--------|
| Team workflows | `team-develop`, `team-debug`, `team-lead`, `agent-handoff` |
| Engineering quality | `arch-inspect`, `security-audit`, `live-testing`, `continuous-improvement` |
| Planning and issue work | `sdd`, `spec-from-stream`, `solve-issue`, `triage-and-solve`, `github-issues`, `research-protocol` |
| Project and release work | `init-project`, `release`, `readme-generator`, `mdbook-tech-writer`, `obsidian-zettelkasten` |
| Tooling and profiles | `stack`, `fast-yaml`, `rust-modern-apis` |

Invoke a skill in Codex with `$skill-name`, or describe the task and let Codex select a matching skill.

## Project-scoped agents

The repository defines these native Codex custom agents in `.codex/agents/`:

`architect`, `developer`, `testing-engineer`, `performance-engineer`, `security-maintenance`, `code-reviewer`, `cicd-devops`, `debugger`, `critic`, `sdd-orchestrator`, `live-tester`, `tech-writer`, `researcher`, `arch-analyst`, and `security-analyst`.

Codex manages subagent creation and result collection. The shared team skills describe bounded delegation, ownership, result integration, and fallback behavior when the host does not expose subagents.

## Language profiles and LSP

The `stack` skill currently includes Rust, TypeScript/JavaScript, Python, and Luau/Lua profiles. Add a `references/<language>/` profile with its toolchain and relevant role references to extend it. General agent instructions do not depend on a particular profile.

The plugin does not bundle an LSP bridge or language servers. LSP operations are used when the parent Codex session exposes a configured integration, such as an MCP server. Otherwise, the workflow falls back to repository search and the profile's compiler, formatter, linter, and test commands.

## Package layout

| Path | Purpose |
|------|---------|
| `.codex-plugin/plugin.json` | Plugin manifest and interface metadata |
| `assets/dev-agents.svg` | Plugin icon and logo |
| `skills/` | Skill instructions, references, and scripts |
| `CHANGELOG.md` | Plugin release notes |

## Contributing

Keep role instructions language-neutral, put ecosystem details in stack profiles, update the packaged skill copies, and record shipped changes in `CHANGELOG.md`.

## License

This plugin is licensed under MIT, as declared in [`.codex-plugin/plugin.json`](./.codex-plugin/plugin.json).
