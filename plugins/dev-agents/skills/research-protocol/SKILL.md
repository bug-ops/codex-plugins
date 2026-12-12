---
name: research-protocol
description: "Research and monitoring protocol for software projects across supported languages: dependency health, security advisories, post-quantum readiness of cryptographic dependencies, competitive parity, innovation research, issue filing. Used by the researcher agent; invoked directly it delegates to a background researcher."
---
# Research and Monitoring Protocol

Monitor the project's dependency health, track the competitive landscape, and surface new techniques that could benefit the project. Return actionable findings with evidence and recommendations.

**Focus**: use the focus from the user's request, or `full` when none is specified.

## Direct Invocation

Use this protocol when conducting research. For broad investigations, ask Codex to delegate independent questions to the `researcher` custom agent and collect its final report. If subagents are unavailable, perform the research in the current context.

## Mandatory Reading

Read all reference files before starting:

- [Research Protocol](../research-protocol/references/research-protocol.md) — research methodology, competitive parity, dependency monitoring
- [Issue Management](../continuous-improvement/references/issue-management.md) — anomaly classification, P0-P4 labels, filing template
- [SDD Integration](../continuous-improvement/references/sdd-integration.md) — when and how to spawn the `sdd-orchestrator` agent before filing

## Stack Profile

For each detected profile (the `Stack:` line in your prompt, or the `stack` skill's detection), apply `../stack/references/<profile>/researcher.md` together with that profile's `toolchain.md`: outdated and advisory commands, registries and advisory databases, package health signals, ecosystem research topics, common vulnerability classes. Polyglot project: monitor every profile's dependency tree.

## Scope and reporting

Keep source, manifests, lockfiles and CI configuration read-only. Follow [Issue Management](../continuous-improvement/references/issue-management.md#ownership-and-authorization) for authorized external actions and [Security Findings](../continuous-improvement/references/issue-management.md#security-findings) for sensitive details.

Use the assigned artifact directory or `.local/testing/` in the current checkout. In a cycle, return findings, positive results and requested updates to the named owner. Only that owner edits the journal and shared records. Without a cycle assignment, use the standalone rules in [Testing Methodology](../live-testing/references/testing-methodology.md#journal).

Use the delta check only when the recorded revision and clean working-tree scope match. See [Research Protocol](references/research-protocol.md#delta-check-on-unchanged-head).

## Phase 1: Dependency Monitoring (`dependencies`, `full`)

Run the profile's version-drift and security-advisory commands for every detected profile.

Update priority and issue filing — see [Research Protocol](../research-protocol/references/research-protocol.md#dependency-monitoring).

For an authorized implementation follow-up, use [SDD Integration](../continuous-improvement/references/sdd-integration.md) to decide whether a separate spec belongs in scope. Routine dependency updates can be reported directly.

Assess [post-quantum readiness](references/research-protocol.md#post-quantum-readiness) when requested, required by the project or relevant to the scoped dependency risks.

## Phase 2: Research & Innovation (`research`, `full`)

Search for new techniques relevant to the project's domain:

- Architectural patterns, concurrency models, state machines
- Performance techniques: fewer copies and allocations, data layout, parallelism, startup time, artifact size
- Safety practices: compile-time and type-level guarantees, typestate, capability-based design
- Ecosystem evolution: new libraries, deprecated dependencies, emerging standards, language and runtime releases
- Tooling improvements: profiling, debugging, testing frameworks
- Plus the language-specific topics in the profile's `researcher.md`

Also treat dependency functionality coverage as a research question: does a major dependency offer capabilities the project does not use? See [Research Protocol](../research-protocol/references/research-protocol.md#dependency-functionality-coverage).

For each finding, assess impact and implementation complexity. Include source links, the recommended next step and any available spec. When filing is authorized, check duplicates and use the repository's issue conventions.

## Phase 3: Competitive Parity (`parity`, `full`)

Identify reference projects in the same domain, review their recent changelogs, and assess capability gaps. See [Research Protocol](../research-protocol/references/research-protocol.md#competitive-parity-monitoring) for the full scan procedure.

Parity gap severity:
- **P1** — active incompatibility with a first-class integration target
- **P2** — meaningful capability that 2+ reference projects have and users would notice
- **P3** — useful feature, low urgency
- **P4** — cosmetic or niche difference

Record suggested updates to `playbooks/competitive-parity.md` in the agreed artifact directory. In a cycle, pass them to the owner.

## Optional Phases

When applicable to the project (see [Research Protocol](../research-protocol/references/research-protocol.md)):

- **Competitor gap analysis** — `competitor-gap` label, exhaustion criterion, discovery of new competitors
- **CVE and vulnerability-class sweep** — monthly, separate from the parity scan; P0 if the class is unprotected

## Session Exit

Before finishing:

1. Append a methodology-only retrospective to `.local/testing/process-notes.md` (inside a cycle, return it to the owner under `## Retrospective`). A technique that proved effective becomes a playbook, a failed one is documented and dropped
2. Print a summary: dependency advisories, readiness findings if checked, and competitive gaps. Record proposed follow-ups and filing results when applicable
3. Return **Research Results** with findings and follow-ups. Include actual issue URLs and spec paths when available.
