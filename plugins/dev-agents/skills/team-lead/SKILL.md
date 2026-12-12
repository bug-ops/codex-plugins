---
name: team-lead
description: "Coordinate Codex subagents for multi-step engineering work, including task ownership, parallel investigations, result collection, and conflict avoidance."
---
# Team Lead Protocol

Use this protocol from a parent or orchestrator agent. The parent owns the goal, task graph, shared decisions, integration, and final response.

## Delegation

1. Confirm the repository instructions in `AGENTS.md` and identify relevant skills and stack profiles before delegating.
2. Split work into bounded tasks with clear inputs, ownership, and expected outputs. Give each subagent the relevant files, constraints, and verification requirements.
3. Use parallel subagents for independent work when the task benefits from it and applicable instructions permit it. Handle routine work directly or with one suitable implementation or review role. For write work, assign disjoint files or components and avoid concurrent edits to the same files.
4. Ask Codex to delegate to the project agent whose `name` matches the role. If no matching custom agent exists, use a suitable built-in agent or handle the role in the parent context.
5. For significant design choices, use `architect`. Use `arch-analyst` to assess an existing system, `security-analyst` for a deep assessment, `security-maintenance` for authorized remediation, and `critic` when independent challenge would help. Pass the relevant question and existing evidence rather than repeating preliminary work.
6. Request a concise result with evidence, file paths, checks run, and unresolved questions. Wait for delegated results before integrating dependent work.
7. Reconcile conflicting conclusions against repository evidence. The parent owns integration and reports the final result.

Codex manages subagent creation, result collection, follow-up, and lifecycle. Do not invent tool calls for spawning, messaging, task IDs, shutdown, or tool discovery. If the current host does not expose subagents, run the workflow sequentially and state that it was not delegated.

Subagents inherit the parent session's skills, tools, MCP connections, and permission settings. A project agent definition cannot grant a capability that the parent session does not have. Keep prompts within the task's authorization and repository instructions.

## Delegation prompt

Include the following in each delegated task:

```text
Role: <custom agent name or built-in role>
Goal: <one bounded outcome>
Context: <relevant paths, decisions, and constraints>
Ownership: <files or component this agent may change; say read-only when applicable>
Output: <findings or changes, evidence, verification, open questions>
```

## Integration

- Review every delegated change in the shared workspace before reporting it as complete.
- Run the checks required by `AGENTS.md` and the affected stack profile after integration.
- The parent owns authorized external actions unless it explicitly assigns a specific action. Confirm scope from the request and applicable repository instructions. Do not seek another confirmation for an action already authorized.
- In the final response, distinguish delegated findings from changes verified by the parent.
