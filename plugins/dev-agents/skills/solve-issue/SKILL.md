---
name: solve-issue
description: "Implement one GitHub issue or an ordered group, using project worktree rules and team-develop. Use for a specified issue or a group selected by triage-and-solve."
---
# Solve GitHub Issue

Solve one GitHub issue, or a group of issues in a single PR, end-to-end using the team-develop agent workflow.

## Preflight

Read the issue specification from the user's request or the calling workflow. In the `$triage-and-solve` format, commas separate issues within a track in solve order and semicolons separate tracks. A single number is one track. Trim whitespace and a leading `#` from issue numbers. Deduplicate issues across tracks, preserving the first occurrence, then drop empty tracks. Resolve bare numbers in the target repository and retain the repository identity for any issue URLs. If the issue specification or repository is ambiguous, resolve it from the request and repository context before continuing.

Identify the repository root and current branch with Git. Read applicable `AGENTS.md` files and any repository guidance they reference for branching, worktrees, commits, and checks. Missing optional guidance is normal. Establish which local and GitHub actions are in scope before making changes.

## Steps

**1. Read and classify issues**

Use the `$github-issues` skill for issue types, relations, statuses, artifacts, and CLI fallbacks. In track order, read each issue by URL or by number in the resolved repository.

```bash
gh issue view <issue> --json number,url,title,body,labels,milestone,state,comments,issueType,subIssues
```

Drop closed issues and report which ones were dropped. Drop any tracks that become empty.

Parse per issue:
- `number`, `title`, `body`, `comments` → passed to team-develop (a spec too large for the issue body sits in the first comment, so the comment bodies travel with the issue); document artifacts of the issue (github-issues, Evidence) travel with it the same way
- `labels`, `issueType` → a `bug`/`fix` label or the `Bug` issue type chooses the branch prefix (`fix/` vs `feat/`)
- `milestone` → extract milestone number N for `feat/mN/` branch names (if present)

### Tracking parents

An issue is tracking-only when its description and comments establish that it tracks open child work and has no independent implementation left. Leaf issues, issues with only closed children, and parents with independent work remain implementation candidates. Include a tracking-only issue in the PR's closure references when all three conditions hold:

1. Its complete child list contains at least one open issue. If the relation count exceeds the returned nodes or completeness is otherwise uncertain, fetch all pages before classifying it. If you cannot verify completeness, leave tracking closure unconfirmed and report what is missing.
2. Every open child is in the final selected group. Compare issue URLs or repository-qualified numbers so issues with the same number in different repositories remain distinct.
3. The parent has no independent implementation left, as established by its description and comments.

For a tracking-only issue whose open children are partly selected or unverified, solve the selected children and leave the parent open. Generate closure references from the final classification and the work the PR actually completes. Before choosing a branch, report and stop if the classified group has no implementation items.

**2. Determine branch name**

Branch naming convention:
- Bug/fix label or `Bug` issue type → `fix/<short-slug>` (max 30 chars)
- Feature / no label with milestone → `feat/m{N}/<feature-slug>` where N comes from the milestone number
- Feature / no label without milestone → `feat/issue-{number}/<feature-slug>`

Slug derivation: take the issue `title`, lowercase it, replace non-alphanumeric runs with `-`, trim leading/trailing dashes, truncate to 30 chars.

Derive the default name from the first implementation issue in the first nonempty implementation track. Use `fix/` when every implementation issue is a bug by label or type, and `feat/m{N}/` when every implementation issue shares milestone N. Follow applicable repository conventions when provided.

**3. Prepare the implementation workspace**

Check the host's worktree capabilities and the repository's requirements before running setup. If the repository requires `EnterWorktree`, use that exact tool. If the repository permits another host-managed worktree operation, use its documented inputs and result. Never use `git worktree add` directly. If the required operation is unavailable, report the blocked step, preserve the checkout, and continue independent read-only analysis.

Resolve the requested or repository-defined base. The default is the up-to-date remote default branch. For an `origin` remote, fetch it and resolve `refs/remotes/origin/HEAD`. If the symbolic ref is unset, check the remote's reported default branch. Pass the verified base and branch name where the host operation supports them.

Wait for creation to succeed if it is asynchronous. Use the returned workspace root and verify the repository identity, branch, and starting revision there before editing. When the host leaves the current directory unchanged, run commands explicitly in the verified root. Treat unsuccessful or unverifiable setup as blocked. Where repository rules permit it and the user requested work in the current checkout, verify that checkout and base before using it.

**4. Record work started when authorized**

Update GitHub only after preflight succeeds and implementation is starting. When assignment is in scope, use `gh issue edit <issue-url> --add-assignee @me` for the implementation issues being started. Where changing planning status is also in scope, use the status operation in `$github-issues` when the repository supports it. Leave tracking-only issues, failed preflights, and read-only runs untouched.

**5. Run team-develop workflow**

Invoke the team-develop skill to orchestrate development directly (you are the team lead).

Single issue:

```
Use `$team-develop` and include the issue title, body, relevant comments, repository instructions, and the requested outcome. If a pull request is part of the task, include its required closing reference and target branch.
```

Group — one section per track, one subsection per implemented issue, in solve order:

```
Use `$team-develop` with one section per independent track and one subsection per issue, in dependency order. Include each issue's title, body, relevant comments, and acceptance criteria. Assign write ownership by non-overlapping component. Include tracking parent issues and pull-request closing references when a pull request is requested.
```

Omit the tracking-parents line when there are none. With a single track, drop the track headings and the parallel-developers sentence.

## Notes

- Follow repository branching and worktree instructions in `AGENTS.md` or other project documentation.
- Do not create branches, worktrees, commits, or pull requests unless the task or repository instructions authorize those actions.
- After team-develop completes, follow any PR checklist defined in the project rules
- `Closes #1, #2` on one line auto-closes only the first issue — each closing keyword goes on its own line
