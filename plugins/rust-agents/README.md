# Rust Agents for Codex

[![Version](https://img.shields.io/badge/version-0.1.0-CE422B)](./.codex-plugin/plugin.json)
[![License](https://img.shields.io/badge/license-MIT-green)](./.codex-plugin/plugin.json)
[![Plugin path](https://img.shields.io/badge/plugin-local%20marketplace-blue)](../../.agents/plugins/marketplace.json)

Rust-focused Codex plugin that packages portable skills for specification work, README authoring, release preparation, mdBook writing, and YAML workflows.

![Rust Agents logo](assets/rust-agents.svg)

## What it includes

The plugin ships these portable skills from `skills-portable/`:

| Skill | Purpose |
|-------|---------|
| `fast-yaml` | Validate, format, lint, and convert YAML |
| `mdbook-tech-writer` | Create and maintain mdBook documentation |
| `readme-generator` | Generate or improve project READMEs |
| `rust-release` | Prepare Rust releases and update changelogs |
| `sdd` | Run spec-driven development workflows |

> [!TIP]
> Keep the skills portable by updating the copies inside `skills-portable/` when you adapt or add plugin content.

## Install from the local marketplace

1. Clone `bug-ops/codex-plugins`.
2. Open the local marketplace file at `./.agents/plugins/marketplace.json` from the repository root.
3. Install the `rust-agents` entry, which resolves to `./plugins/rust-agents`.

> [!IMPORTANT]
> Version `0.1.0` is distributed as a local plugin entry. It is not published to a remote marketplace.

## Use the plugin

After installation, invoke the packaged skills in Codex with prompts such as:

```text
Create a spec and implementation plan for a Rust feature
Generate or improve a README for this Rust project
Prepare a Rust release and update the changelog
Validate this YAML file with fast-yaml
```

## Package layout

| Path | Purpose |
|------|---------|
| `.codex-plugin/plugin.json` | Plugin manifest and UI metadata |
| `assets/rust-agents.svg` | Plugin icon and logo |
| `skills-portable/` | Self-contained skill definitions and references |
| `CHANGELOG.md` | Plugin release notes |

## Scope for v0.1.0

The first Codex version intentionally excludes `rust-team` and `rust-agent-handoff` because those workflows depend on Claude-specific orchestration patterns and need direct Codex adaptation before they are shipped here.

## Contributing

Update the plugin manifest, the portable skill copies, and [CHANGELOG.md](CHANGELOG.md) together when you change shipped behavior or documentation.

## License

This plugin is licensed under MIT, as declared in [`.codex-plugin/plugin.json`](./.codex-plugin/plugin.json).
