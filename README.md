# Codex plugins

[![License](https://img.shields.io/badge/license-MIT-green)](plugins/dev-agents/.codex-plugin/plugin.json)
[![Repository](https://img.shields.io/badge/repository-bug--ops%2Fcodex--plugins-blue)](https://github.com/bug-ops/codex-plugins)

Codex plugin monorepo for reusable developer workflows and project-scoped custom agents.

## Available plugins

| Plugin | Path | Purpose |
|--------|------|---------|
| `dev-agents` | `plugins/dev-agents` | Language-neutral engineering roles and workflow skills with extensible stack profiles |

See [the Dev Agents plugin README](plugins/dev-agents/README.md) for installation, skills, agents, and profile details.

## Repository layout

| Path | Purpose |
|------|---------|
| `.agents/plugins/marketplace.json` | Local marketplace definition for Codex |
| `plugins/dev-agents/.codex-plugin/plugin.json` | Plugin manifest consumed by Codex |
| `.codex/agents/` | Native repository-scoped Codex custom agents |
| `plugins/dev-agents/skills/` | Skills shipped with the plugin |

## Use the local marketplace

1. Clone the repository.
2. Open Codex on the repository root.
3. Trust the project when prompted.
4. Install `dev-agents` from the `bug-ops Codex` marketplace entry.

> [!NOTE]
> The marketplace currently exposes a local source path for development and testing workflows.

Installing `dev-agents` provides its skills. The custom agents are project-scoped definitions discovered from `.codex/agents/` when Codex opens this repository; they are not installed by the plugin alone.

## Extending language support

General roles and workflow skills are language-neutral. Stack-specific references live under `plugins/dev-agents/skills/stack/references/`; add a profile there and update the `stack` skill's detection and role map to extend support.

## Development

Plugin-specific documentation and release notes live with each package. Update the package manifest, skill copies, relevant custom agents, and changelog together when behavior changes.

## License

This repository is licensed under MIT, as declared by the shipped plugin manifest.
