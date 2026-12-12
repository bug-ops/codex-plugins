---
name: team-develop
description: "Plan, implement, and verify a software change with Codex agents, using language-aware profiles and controlled delegation for complex work."
---
# Team Development Workflow

Use this workflow for implementation tasks that benefit from explicit planning or delegation. The user’s request and repository instructions define the authorization and constraints. Do not add approval gates for work the user already requested.

## 1. Understand the task

- Read the applicable `AGENTS.md` files and inspect the current repository state.
- Use `$stack` to detect every language in scope and read the matching toolchain and role references.
- Classify the work as a feature, bug fix, refactor, dependency change, security change, performance change, documentation task, or CI change.
- Ask a concise question only when a missing decision blocks safe or correct implementation. Otherwise state a reasonable assumption and proceed.

## 2. Plan and delegate

- For a small, well-scoped change, implement directly and keep the plan brief.
- For complex changes, ask Codex to delegate independent, read-only exploration or review to named project agents in `.codex/agents/`.
- Turn the agreed scope into tasks with clear ownership and outcomes. Parallelize investigation; assign write work to non-overlapping files or execute it sequentially.
- Keep the parent responsible for shared interfaces, integrating changes, resolving conflicts, and the final verification.
- Follow [Task Loop](references/task-loop.md) for implementation from an existing ordered task list.
- Collect results in the current session. Use `$agent-handoff` for a structured report or when the project or caller requires a durable handoff. Keep execution status separate from any review verdict.

## 3. Implement

- Follow the project instructions, conventions, and detected stack profiles.
- Reuse existing code and dependencies before adding new abstractions or packages.
- Make the smallest complete change that meets the request.
- Keep unrelated work out of the patch. Update user-facing documentation and `CHANGELOG.md` when the repository requires it.

## 4. Verify

- Run the checks required by `AGENTS.md` and CI at the specified stages. Use the relevant profile as a default. Delegate focused checks and verify the integrated change in the parent.
- For each check, report whether it passed, failed, or was not run. Include the reason when a check could not run.
- Review the integrated diff for accidental changes, stale references, and missing documentation.

## 5. Report

Summarize the change, the files or components affected, verification performed, and any remaining limitation. Do not claim a delegated result or check was verified unless the parent inspected its evidence.
