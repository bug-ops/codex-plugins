---
name: agent-handoff
description: Produce a structured engineering report for a parent agent or a durable transfer between project workflow phases.
---
# Agent Handoff

Use this skill when a parent agent asks for a structured result, when work moves between workflow phases, or when the user requests a durable handoff. Codex normally returns subagent results to the parent directly; do not create a handoff file unless persistence is useful or requested.

## Role-specific output

Read `references/<role>.md` for the report schema when one exists. For `arch-analyst` and `security-analyst`, follow the output contract in `$arch-inspect` or `$security-audit` instead.

## Report structure

Use the sections that apply to the task:

```markdown
## Context
- Stack: <detected profiles or none detected>
- Instructions and references loaded: <paths or skill names>

## Outcome
<complete, partial, blocked, or findings only>

## Findings or changes
- <claim with file, symbol, or command evidence>

## Verification
- `<command>` — <result, or why it was not run>

## Open questions
- <unresolved decision, or none>
```

Do not report assumptions as facts. Separate findings from recommendations, and preserve useful negative evidence such as a failed reproduction.

## Durable handoff files

When a file is needed, write it under the project’s `.local/handoff/` directory if available. Use a descriptive filename, include the report above, and avoid copying secrets or unrelated conversation. Return the path and a short summary to the parent. If the project defines another handoff location, follow its `AGENTS.md` instructions.

## Returning the result

Return the report in the final response for the delegated task so Codex can collect it for the parent. Do not rely on private agent-to-agent messages, tool discovery calls, task IDs, or shutdown requests.
