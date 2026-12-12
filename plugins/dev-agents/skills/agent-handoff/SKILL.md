---
name: agent-handoff
description: Produce a structured engineering report for a parent agent or a durable transfer between project workflow phases.
---
# Agent Handoff

Use this skill when a parent agent asks for a structured result, when work moves between workflow phases, or when the user requests a durable handoff. Codex normally returns subagent results to the parent directly; do not create a handoff file unless persistence is useful or requested.

## Role-specific output

Use the role's configured name. Read `references/<role>.md` unless the table gives an exception. Use the general report structure when no role-specific report exists.

| Role | Report |
| --- | --- |
| `cicd-devops` | [CI/CD](references/cicd.md) |
| `code-reviewer` | [Code review](references/review.md) |
| `debugger` | [Debugging](references/debug.md) |
| `performance-engineer` | [Performance](references/performance.md) |
| `security-maintenance` | [Security maintenance](references/security.md) |
| `testing-engineer` | [Testing](references/testing.md) |
| `arch-analyst` | [Architecture audit](../arch-inspect/SKILL.md#handoff-output) |
| `security-analyst` | [Security audit](../security-audit/SKILL.md#handoff-output) |

## Report structure

Use the sections that apply to the task:

```markdown
## Context
- Stack: <detected profiles or none detected>
- Instructions and references loaded: <paths or skill names>

## Outcome
<completed | partial | blocked | no_change_needed | needs_discussion>

## Findings or changes
- <claim with file, symbol, or command evidence>

## Verification
- `<command>` — <result, or why it was not run>

## Follow-ups
- <proposed action and evidence, plus issue URL if available>

## Open questions
- <unresolved decision, or none>
```

Use `completed` when the assigned work was done, `partial` for useful results with work outstanding, `blocked` for a concrete obstacle, `no_change_needed` when evidence shows the existing behavior meets the goal, and `needs_discussion` when the caller must resolve an ambiguity. State what remains for partial or blocked outcomes. A review verdict describes the work reviewed and is separate from execution status. A completed review can request changes. Report structured metadata only when a project documents the fields and their consumer.

Do not report assumptions as facts. Separate findings from recommendations, and preserve useful negative evidence such as a failed reproduction.

## Durable handoff files

Write a durable Markdown report when the user requests it, the project requires it, or a later session needs the result. Follow the location in `AGENTS.md` when defined. Otherwise use `.local/handoff/` in the current project. On resume, use the path supplied by the caller and update the existing report if you own it. Use a descriptive filename, keep sensitive details out of shared files, and return the path with the result. Ordinary delegated tasks return the report directly.

## Returning the result

Return the report in the final response for the delegated task so Codex can collect it for the parent. Do not rely on private agent-to-agent messages, tool discovery calls, task IDs, or shutdown requests.
