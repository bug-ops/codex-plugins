# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Added `agents/` directory with copied Rust specialist and orchestration agent instructions
- Added `rust-agent-handoff` as the retained workflow skill for staged work and subagent handoffs

### Changed
- Expanded the repository root README with marketplace usage and repository structure
- Rewrote the `rust-agents` plugin README to document the agents-based layout and retained workflow skills

## [0.1.0] - 2026-04-03

### Added
- Initial Codex plugin package for Rust workflows under `plugins/rust-agents`
- Codex manifest in `.codex-plugin/plugin.json`
- Separate Codex marketplace entry in `.agents/plugins/marketplace.json`
- Portable copied skills: `fast-yaml`, `mdbook-tech-writer`, `readme-generator`, `rust-release`, and `sdd`
