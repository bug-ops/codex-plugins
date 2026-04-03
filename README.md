# Codex Plugins

A curated collection of plugins for Codex.

## Available plugins

### Rust Agents (`plugins/rust-agents`)

A Rust-focused Codex plugin built from the patterns and content originally developed in the `claude-plugins` repository.

Included portable skills:
- `fast-yaml`
- `mdbook-tech-writer`
- `readme-generator`
- `rust-release`
- `sdd`

## Marketplace

This repository includes a Codex marketplace file at `.agents/plugins/marketplace.json`.

Current entries:
- `rust-agents` -> `./plugins/rust-agents`

## Development notes

- This repository is dedicated to Codex plugins only.
- Claude-specific plugin metadata and marketplace files are intentionally not included here.
- Plugin documentation and changelogs live with each plugin package.
