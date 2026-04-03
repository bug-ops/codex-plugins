# Rust Agents for Codex

Rust-focused Codex plugin package with portable skills for common Rust development workflows.

## Included skills

- `fast-yaml`
- `mdbook-tech-writer`
- `readme-generator`
- `rust-release`
- `sdd`

These skills are copied into `skills-portable/` so the plugin stays self-contained.

## Excluded from the first Codex version

- `rust-team`
- `rust-agent-handoff`

They were intentionally left out because they depend on Claude-specific orchestration concepts and should be adapted explicitly for Codex later instead of being shipped as-is.

## Files

- Codex manifest: `.codex-plugin/plugin.json`
- Marketplace path: `.agents/plugins/marketplace.json` at repository root
- Plugin changelog: `CHANGELOG.md`
