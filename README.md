# Codex plugins

[![License](https://img.shields.io/badge/license-MIT-green)](plugins/rust-agents/.codex-plugin/plugin.json)
[![Repository](https://img.shields.io/badge/repository-bug--ops%2Fcodex--plugins-blue)](https://github.com/bug-ops/codex-plugins)

Codex plugin monorepo for portable developer workflows, starting with a Rust-focused plugin bundle.

## Available plugins

The repository currently ships one installable plugin:

| Plugin | Path | Purpose |
|--------|------|---------|
| `rust-agents` | `plugins/rust-agents` | Portable Rust workflows plus Rust specialist agents for architecture, implementation, review, debugging, and orchestration |

See [the Rust Agents plugin README](plugins/rust-agents/README.md) for installation and usage details.

## Repository layout

| Path | Purpose |
|------|---------|
| `.agents/plugins/marketplace.json` | Local marketplace definition for Codex |
| `plugins/rust-agents/.codex-plugin/plugin.json` | Plugin manifest consumed by Codex |
| `plugins/rust-agents/agents/` | Rust specialist agent instructions shipped with the plugin |
| `plugins/rust-agents/skills-portable/` | Self-contained skill bundle shipped with the plugin |

## Use the local marketplace

1. Clone the repository.
2. Open Codex on the repository root.
3. Trust the project when prompted.
4. Install `rust-agents` from the `bug-ops Codex` marketplace entry.

> [!NOTE]
> The marketplace currently exposes a local source path, so installation is intended for local development and testing workflows.

## Development

This repository only contains Codex plugin assets and supporting metadata. Plugin-specific documentation and release notes live with each plugin package.

## License

This repository is licensed under MIT, as declared by the shipped plugin manifest.
