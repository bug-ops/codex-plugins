# Task Loop

Use this workflow to implement a committed `tasks.md` one task at a time. The task list must follow the format defined by `$sdd`. Keep tasks in dependency order and preserve their IDs.

## Progress record

Keep `{spec root}/progress.json` as the parent-owned record:

```json
{"spec":"specs/{slug}","tasks":[{"id":"T001","status":"pending"}]}
```

Each task status is `pending`, `in_progress`, `done`, or `blocked`. Record evidence for completion in the handoff or spec notes; do not invent commit SHAs when no commit was requested.

## Start

1. Read `tasks.md`, `AGENTS.md`, and the applicable stack profile. Create `progress.json` only when it is absent.
2. If the spec has unresolved `[NEEDS CLARIFICATION]` markers that affect implementation, ask the user about those decisions before proceeding.
3. Ask for a validation group size only when it changes the user's requested scope or resource use. Otherwise use groups of three tasks.
4. On resume, compare `progress.json` with the task files and working tree. Never discard in-progress changes; inspect them and ask before any reset or cleanup that could remove user work.

## Iterate through tasks in dependency order

1. Review the task's acceptance criteria and affected components. Check the existing verification baseline when practical.
2. Mark the task `in_progress` in `progress.json`.
3. If a separate acceptance-test task is useful, ask Codex to delegate it to `testing-engineer` with clearly listed test-file ownership. Otherwise implement the task directly.
4. Assign one `developer` agent as the owner of the task's source files when delegation helps; keep the task sequential and provide the spec, repository instructions, protected files, and prior handoff context.
5. Integrate the result, run the task's acceptance checks and the applicable project checks, and resolve failures before moving on. Retry with the same owner when useful; mark `blocked` with evidence when progress requires a user decision.
6. Mark the task `done` and record the verification result. Keep commits separate only when the user or repository instructions request commits.

## Validate each group

After each group, review the integrated diff and run the required checks. For a large or high-risk group, ask Codex to delegate independent read-only reviews to `critic`, `performance-engineer`, `security-maintenance`, or `code-reviewer`. Give each reviewer a bounded scope and collect its evidence before making follow-up changes.

## Finish

After the last group, synchronize the spec and implementation notes, run the final checks against the complete diff, and report completed task IDs, verification, and blocked items. Push or open a pull request only when the user or repository instructions request it.
