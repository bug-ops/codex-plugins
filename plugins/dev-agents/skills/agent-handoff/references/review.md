# code-reviewer Output Schema

Summary: verdict + issue counts per severity + key finding. Example: `"Changes requested: 1 critical (SQL injection in src/auth.rs:42), 2 important, 3 suggestions, 1 nitpick"`

## Output Sections

**Review Verdict** (required when a verdict is possible) — `approved` or `changes_requested`. Use `changes_requested` for an unresolved blocking defect. Use the separate execution outcome for unfinished or blocked work. Deferred suggestions and nitpicks do not require issue URLs or block approval.

**Review Summary** (required): overall assessment, compressed.

**Issues** (if any): grouped Critical / Important / Suggestion / Nitpick — ALL findings of ALL severities, including unresolved findings consolidated from validator handoffs; low severity is never a reason to omit one. Include a GitHub issue URL for a deferred item when one already exists. Per issue: file:line — issue — fix. Each CRITICAL or IMPORTANT correctness finding about existing code also carries `evidence:` — a failing test or reproducer under a scratch path, or a command with its observed output; without it the finding is a Question for Authors.

**Questions for Authors** (if any): findings you could not back with executable evidence, as open questions.

**Declined Suggestions** (if any): one line per in-scope SUGGESTION the developer declined and the reviewer accepted — finding (file:line) — the developer's reason.

**Follow-ups** (if any) — source, priority and disposition. Mark items as proposed, deferred, duplicate, resolved or privately routed. Include issue links when available.

**Files Reviewed** (required): list only files with `needs_changes`; summarize approved files as a count.
