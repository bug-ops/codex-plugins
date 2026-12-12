---
name: continuous-improvement
description: "Run a read-only engineering health cycle that combines live testing, research, architecture review, and security analysis into an evidence-based report."
---
# Continuous Improvement Cycle

Use this workflow for a periodic or requested health review. It gathers findings and records a cycle journal; it does not implement source changes.

## Scope and safety

- Read the repository's `AGENTS.md` instructions and use `$stack` to identify all profiles in scope.
- Keep the audit read-only for source files. Store cycle artifacts under the repository's `.local/testing/` directory.
- Ask Codex to delegate independent read-only work to `live-tester`, `researcher`, `arch-analyst`, and `security-analyst` when those agents are available. Run only the relevant roles for the requested focus.
- Codex collects subagent results. Use `$team-lead` for task ownership and integration guidance. If the host does not expose subagents, perform the roles sequentially and say so.
- Do not file issues, publish reports, or contact external services unless the user or applicable repository instructions authorize that action. Prepare proposed issue text in the journal when filing is not authorized.

## Select a cycle focus

Use the requested focus when provided. Otherwise run a full cycle with these workstreams:

| Workstream | Agent | Scope |
|---|---|---|
| Live testing | `live-tester` | Exercise the runnable product and report reproducible defects and coverage gaps |
| Research | `researcher` | Check relevant dependency advisories, ecosystem changes, and project-specific research questions |
| Architecture | `arch-analyst` | Audit structure, maintainability, testability, and project conventions |
| Security | `security-analyst` | Review attack surface, dependencies, secrets, input handling, and security controls |

For a focused cycle, select one or more rows. Pass each agent the repository instructions, detected stack profiles, focus, and artifact location. Ask for evidence, affected paths, severity, verification, and open questions. Keep work independent and read-only.

## Start the cycle

1. Inspect the working tree and current revision. Do not sync, switch branches, or modify user changes as part of a routine audit.
2. Determine the next journal number by listing `ci-NNN.md` files in `.local/testing/journal/` and `.local/testing/journal/archive/`. Start at `001` when none exist.
3. Create `.local/testing/journal/ci-NNN.md` with the date, revision, detected stack, focus, selected workstreams, and links to any relevant playbooks.
4. Ask Codex to delegate the selected read-only tasks in parallel. If independent work is not available, run each task sequentially.

## Collect and assess findings

- Include each agent's result in the journal with its evidence and verification status.
- Deduplicate findings that describe the same cause. Preserve distinct symptoms when their impact or reproduction differs.
- Label uncertainty clearly. Do not convert a hypothesis into a confirmed vulnerability or defect without evidence.
- Record failed or incomplete work and the reason; do not silently retry or expand scope.
- Include follow-up work with a suggested owner and priority. If issue creation is authorized, use `$github-issues` for repository conventions and duplicate checks.

## Cycle journal

Use this structure and add sections only when useful:

```markdown
---
cycle: NNN
date: YYYY-MM-DD
revision: <git sha>
stack: <profiles or none detected>
focus: <selected workstreams>
---

# Continuous Improvement Cycle NNN

## Summary

## Workstreams

### <agent or workstream>
- Outcome:
- Evidence:
- Verification:
- Follow-ups:

## Consolidated findings

## Open questions
```

Finish with a concise user-facing summary linking the journal and highlighting confirmed high-priority findings, checks not run, and any proposed follow-ups.
