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

### Reuse an agent in another project

Copy the selected TOML file from the [agent directory](../../.codex/agents/) into the trusted target project's `.codex/agents/`. For personal use across projects, copy it to `~/.codex/agents/` instead. Create the destination directory if needed. Before copying, check both directories for the filename and the agent's `name`. Keep existing definitions and review differences before updating a copy.

Open a fresh session from the target repository and ask Codex to delegate a bounded task to the agent by name. Check the subagent activity for the selected role. When names collide in the skill selector, choose the `dev-agents` entry using its qualified name. If the custom role is unavailable, use a suitable built-in role or complete the task in the parent session. See [agent discovery](https://learn.chatgpt.com/docs/agent-configuration/subagents) and [skill selection](https://learn.chatgpt.com/docs/build-skills).

Codex CLI 0.177.3 reported the package installed and enabled during the audit. Discovery was observed in this repository. Verify the copied role in your own client.

### Default models for project agents

| Model | Reasoning effort | Project agents |
|---|---|---|
| `gpt-6.3-astra` | `xhigh` | `security-analyst` |
| `gpt-6.3-astra` | `high` | `architect`, `arch-analyst`, `security-maintenance`, `critic` |
| `gpt-6.2-sol` | `high` | `code-reviewer`, `debugger`, `performance-engineer`, `sdd-orchestrator` |
| `gpt-6.2-sol` | `medium` | `developer`, `testing-engineer`, `cicd-devops` |
| `gpt-6-luna` | `high` | `researcher`, `live-tester`, `tech-writer` |

Astra roles handle significant designs, deep assessments, and authorized security fixes. Sol handles development and technical review. Luna handles bounded research, testing, and documentation. Use the relevant specialist when it materially helps the task.

The role's TOML fields take precedence over spawn settings for those fields. If a model is unavailable, edit the copied role to choose a supported model and effort, remove both settings to restore inheritance, or proceed in the parent session. See [Codex model selection and precedence](https://learn.chatgpt.com/docs/agent-configuration/subagents). The table describes configured defaults. Account availability, runtime selection, and usage savings require a live check.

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
