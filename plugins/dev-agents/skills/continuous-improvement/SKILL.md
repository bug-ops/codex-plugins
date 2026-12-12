---
name: continuous-improvement
description: "Run a read-only engineering health cycle that combines live testing, research, architecture review, and security analysis into an evidence-based report."
---
# Continuous Improvement Cycle

Use this workflow for a periodic or requested health review. It gathers findings and records a cycle journal; it does not implement source changes.

## Scope and safety

- Read the repository's `AGENTS.md` instructions and use `$stack` to identify all profiles in scope.
- Keep the audit read-only for source files. Use the agreed artifact directory. Default to `.local/testing/` in the current checkout.
- Use `$team-lead` for task ownership and integration guidance.
- The parent owns authorized external writes unless it assigns a specific action. Apply [issue management](references/issue-management.md#ownership-and-authorization) and its [security disclosure rule](references/issue-management.md#security-findings). Keep sensitive evidence out of shared journals.

## Select a cycle focus

Use the requested focus when provided. Otherwise run a full cycle with these workstreams:

| Workstream | Dev Agents role | Protocol | Scope |
|---|---|---|---|
| Live testing | `live-tester` | [Live testing](../live-testing/SKILL.md) | Exercise the runnable product and report reproducible defects and coverage gaps |
| Research | `researcher` | [Research protocol](../research-protocol/SKILL.md) | Check relevant dependency advisories, ecosystem changes, and project-specific research questions |
| Architecture | `arch-analyst` | [Architecture inspection](../arch-inspect/SKILL.md) | Audit structure, maintainability, testability, and project conventions |
| Security | `security-analyst` | [Security audit](../security-audit/SKILL.md) | Review attack surface, dependencies, secrets, input handling, and security controls |

For a focused cycle, select one or more rows. The listed role names match the Dev Agents definitions in the `codex-plugins` repository's `.codex/agents/`. To use them in another project, make the corresponding TOML definitions available through the trusted project's `.codex/agents/` or the user's `~/.codex/agents/`.

## Start the cycle

1. Record `git rev-parse HEAD` as `revision` and use `git status --porcelain` to identify local changes relevant to the audit, including staged and untracked changes. Preserve branch, HEAD, index, and user edits. Sync only when the user requests it.
2. Determine the next journal number by listing `ci-NNN.md` files in `journal/` and `journal/archive/` under the agreed artifact directory. Start at `001` when none exist.
3. Create `journal/ci-NNN.md` under the agreed artifact directory with the date, revision, local-change status, detected stack, focus, selected workstreams, and links to useful playbooks. As parent, you own this journal and any shared coverage or process notes. Workers return updates or write only to their assigned separate paths.
4. Start one subagent per selected workstream. Select the exact role from the table through Codex's agent type selector and use its configured model and reasoning settings. Run independent streams in parallel within the session's agent limit.
5. Give each agent its linked protocol, the project instructions, detected profiles, focus, revision, relevant local changes, and artifact directory. Identify the parent as journal owner. Keep the assignment read-only and request a `$agent-handoff` report with evidence, affected paths, severity, verification, and open questions.
6. If the named role or delegation is unavailable, run that stream in the parent session using its linked protocol. Record which streams ran in the parent and why. Wait for the delegated reports before consolidating the journal.

## Collect and assess findings

- Include each workstream result in the journal with its verification status and safe evidence. Keep private findings in the direct report to the authorized requester.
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
working_tree: <clean | dirty>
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
