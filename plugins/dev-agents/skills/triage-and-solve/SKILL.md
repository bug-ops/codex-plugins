---
name: triage-and-solve
description: "Triage open GitHub issues by priority and dependencies, group compatible work into a reviewable PR, then use solve-issue to implement the selected group."
---
# Triage and Solve

Triage open GitHub issues by priority and relations, group dependent and compatible ones into a single PR whose diff stays reviewable, then solve the highest-priority group via `$solve-issue`.

## Steps

**1. Fetch unassigned open issues**

use the `$github-issues` skill first: it defines the relation fields used below and the fallback for a `gh` that lacks them.

Run: `gh issue list --state open --limit 100 --search "no:assignee" --json number,title,body,labels,milestone,assignees,issueType,parent,subIssues,blockedBy,blocking`

Only unassigned issues are eligible for triage. The `no:assignee` search filter excludes assigned issues at the source; as a safety check, skip any result where `assignees` is non-empty.

**2. Sort by priority**

Assign each issue its own priority score in two tiers; step 3 refines it into the effective score used for selection.

**Tier 1 — explicit `P0`-`P4` labels (authoritative).** Check whether the project uses P-labels: any fetched issue carrying a `P0`-`P4` label means it does. When present, the P-label is the primary metric — score equals the P-number:

| Label | Score |
|-------|-------|
| `P0` | 0 |
| `P1` | 1 |
| `P2` | 2 |
| `P3` | 3 |
| `P4` | 4 |

Every issue with a P-label outranks every issue without one. Within the same P-level, break ties with the Tier 2 table (e.g., a `P1` + `bug` issue goes before a `P1` + `enhancement` issue).

**Tier 2 — category labels (fallback).** For issues without a P-label, and for projects that do not use P-labels at all:

| Label | Score |
|-------|-------|
| `critical` | 5 |
| `high` | 6 |
| `bug` / `fix` | 7 |
| `enhancement` | 8 |
| no priority label | 9 |
| `research` | 10 |

If an issue has multiple labels, use the lowest (highest priority) score within its tier — with one exception: `research` overrides other category labels. An issue type counts as its category label when the label is missing: `Bug` as `bug`, `Feature` as `enhancement`.

**Research goes to the tail.** `research` issues are real work and must stay in the queue — never drop them — but they always sort to the end, after unlabeled issues. The only thing that moves a research issue up is an explicit P-label (Tier 1 wins: the project stated its priority).

**3. Load issue relations**

The step 1 result already carries each issue's GitHub relations, and these are authoritative: `blockedBy`, `blocking`, and `subIssues` as `{nodes: [{number, state, title, url}], totalCount}`, `parent` as an issue or null. Identify issues by URL or repository-qualified number. If the returned nodes do not cover the relation count, fetch the remaining pages before using the list as complete. Keep unresolved dependencies or closure decisions explicit when the full data is unavailable.

Then fetch full details including comments with `gh issue view <issue-url> --json number,title,body,labels,comments`. Read the body and comments for evidence, scope changes, overlap, and stated dependencies. Collect references such as "depends on #N" or "part of #N" that lack a corresponding relation. Propose missing relations in step 7.

Build the dependency graph and classify every blocker:

| Blocker state | Effect on the blocked issue |
|---------------|-----------------------------|
| closed | satisfied — ignore the edge |
| open, unassigned, in this repository | prerequisite — must land in the same group or an earlier one |
| open, assigned, or in another repository | external — the blocked issue and everything depending on it sit out this pass |

A blocker that is in the step 1 list is open and unassigned. For any other open blocker, its `url` names the repository, and `gh issue view <url> --json state,assignees` tells whether it is assigned: the list may be cut by its limit or a label filter.

A dependency cycle is a triage defect: report it and leave its issues out of selection.

**Effective score.** Priority propagates along relations, iterated until stable:
- A blocker takes the best (lowest) score among itself and the issues it blocks, transitively — a `P0` blocked by a `P3` makes the `P3` next
- Each open sub-issue takes the better of its own and its parent's score. Triage tracking-only parents through their children and keep independent parent work eligible for selection. Apply the [tracking-parent criteria](../solve-issue/SKILL.md#tracking-parents) when preparing closure references.

**4. Detect project subsystems**

Discover subsystems dynamically from the project structure:

1. Rust: read `Cargo.toml` at the workspace root and take the `[workspace] members` list — each member is a subsystem
2. TypeScript: take the workspace packages from `pnpm-workspace.yaml` or the `workspaces` field of `package.json` — each package is a subsystem
3. Python: take the uv workspace members from `[tool.uv.workspace]` in the root `pyproject.toml` — each member is a subsystem; in a single distribution, the top-level packages under `src/` (or the import packages at the root) are
4. Luau/Lua: each Rojo project file (`*.project.json`) or Wally/pesde package is a subsystem; inside one Roblox place, the top-level `src/` folders (`server`, `client`, `shared`) are
5. Polyglot repos: combine the lists
6. If none yields members, treat the project as a single unit (skip subsystem grouping)

This provides the subsystem list for grouping without hardcoding project-specific names.

**5. Estimate change volume**

Group size is bounded by how much the PR changes the current codebase, not by an issue count: the diff must stay small enough to review in one sitting and verify with one test pass.

For each candidate, locate the code it changes in the working tree — Grep/Glob for the paths, symbols, error messages, and config keys named in the body and comments — and estimate:
- Files touched, including tests and docs that must follow
- Changed lines, production and test code
- Ripple: call sites of every signature, type, or config key the fix changes (Grep or LSP references)
- Subsystems touched

Map the estimate to a size class:

| Class | Points | Typical shape |
|-------|--------|---------------|
| S | 1 | up to ~50 lines in 1–2 files of one module |
| M | 2 | up to ~200 lines in a few files of one subsystem |
| L | 4 | up to ~500 lines, or an interface change rippling through its call sites |
| XL | — | beyond L, or 3+ subsystems — always a group of its own; propose splitting it into sub-issues |

Raise the class by one when the change rewrites most of an existing module: reviewing it means re-reading the whole module. An issue whose scope cannot be located in the code is at least M.

**Review budget per group: 4 points across at most two cohesive subsystems.** Estimate the group by the union of its changes — issues editing the same files share review effort, so overlapping issues cost less together than apart.

**6. Select the highest-priority group**

1. **Leader** — the issue with the lowest effective score that is not blocked by an external blocker or a cycle
2. **Prerequisite closure** — add every open in-repo blocker of the leader, transitively. If the closure exceeds the budget, cut it in topological order: this group takes the deepest prerequisites (those with no open blockers) up to the budget, and the rest of the chain goes to the following groups. A leader is never shipped without its prerequisites
3. **Fill** — while the budget allows, add in effective-score order: issues whose every open blocker is already in the group (do not split a chain that fits), open sibling sub-issues of the same parent, then issues sharing the group's files or subsystem, then the next issues by effective score that share no file with the group — each becomes its own track (item 5, Tracks, below)
4. **Order** — the group is solved in topological order (blockers first), ties by effective score
5. **Tracks** — split the group into tracks that parallel developers implement in the same session. Issues go into one track when a relation links them (blocked-by or blocking) or their estimated file sets intersect; repeat until no two tracks share an issue link or a file. Each track keeps the group order. Files every track must touch are not a reason to merge tracks: the team lead edits the changelog and version manifests after the tracks finish, and dependency manifests and lockfiles belong to one named track (the one whose issues need the dependency, or the first track when several do). A group whose issues all chain together is one track

Parallel tracks speed up implementation, not review: the budget covers the whole PR.

Append a parent for tracking closure only when the final selected group meets the [tracking-parent criteria](../solve-issue/SKILL.md#tracking-parents). List it after its selected children and keep it out of the implementation estimate. Report why closure is deferred when the child list is incomplete, some open children remain outside the group, or independent parent work remains.

Print a summary table:

```
Group candidates (sorted by effective score):
  P0      #42 agent loop drops tool results   M   blocked by #57             [LEAD]
  P3->P0  #57 split ToolResult enum            S   blocks #42                 [PREREQUISITE]
  P2      #38 memory compaction edge case      M   blocked by #91 (assigned)  [WAITING]
  P2      #64 reject empty --config path       S                              [FILL]
  8       #55 enhance skill matching           M                              [next group]
  10      #61 research runtime alternatives    S                              [tail of queue]

Selected group (solve order): #57, #42, #64 — S + M + S = 4 points, subsystems: core, cli
Rationale: #57 blocks the P0 #42 and both edit core/src/tools.rs; #64 fits the remaining budget and shares no file with them
Tracks: [#57, #42] core/src/tools.rs, core/src/agent.rs | [#64] cli/src/args.rs
Missing relations to create: #42 blocked by #57 (stated in a comment only)
Remaining chain: none
```

When a mandatory prerequisite pushes the group over budget, say so and show where the chain was cut under `Remaining chain`.

**7. Confirm before proceeding**

Display the selected group, solve order, tracks, estimate, and missing relations. Ask the user to choose before implementing or editing GitHub relations unless the user already authorized the corresponding action for this scope. Offer the recommended option first and make the side effects explicit.

| Choice | Action |
|--------|--------|
| Solve the group | Start implementation with GitHub relations unchanged. |
| Solve and create the listed relations | Create the approved relations and start implementation. Offer this choice only when relations are missing. |
| Solve only the prerequisites | Start implementation for the prerequisite chain with relations unchanged. Offer this choice when the group has fill issues and a prerequisite chain. |
| Next group | Repeat selection with this group excluded. |
| Cancel | End triage without changing GitHub or starting implementation. |

If the user names different issue numbers, preserve dependency order, rebuild the tracks, and report any dropped prerequisite or budget overrun. Only write the GitHub relations the user approved for the resulting scope. If a choice is still required and the session cannot receive a response, report the pending choice.

For approved relation writes, reread the live relations and create only those still missing. Use issue URLs for cross-repository targets. Record any partial failure and recheck before retrying.

```bash
gh issue edit <blocked> --add-blocked-by <blocker>
gh issue edit <parent> --add-sub-issue <child>
```

**8. Run solve-issue**

Use `$solve-issue` with the approved group. Commas separate issues within a track in solve order and semicolons separate tracks. List tracking parents after their selected children. Pass the selected scope and the user's authorization to the workflow.

Example: for tracks [#57, #42] and [#64], run `$solve-issue 57,42;64`

## Notes

- Issues with `wontfix` or `duplicate` labels are skipped entirely
- `research` issues are never skipped — they stay in the queue, just at the tail; once no higher-priority work remains, they get solved like any other issue
- If all issues have equal priority, prefer the one with the most recent activity
- GitHub relations are authoritative; text references are best-effort and become real relations once confirmed
- Volume estimates are approximate — when in doubt, take the smaller group, but never by dropping a prerequisite of an issue in it; an oversized chain is cut only in topological order
