---
name: team-debug
description: "Investigate a software defect with evidence, parallelize independent read-only hypotheses, and verify a focused fix across supported languages."
---
# Team Debug Workflow

Use this workflow for a reproducible or reported defect. Read `AGENTS.md`, inspect the current state, and use `$stack` to load the applicable language profile before changing source files.

## Investigation

1. Capture the exact symptom, expected behavior, reproduction steps, and environment from the request and repository evidence.
2. Reproduce the issue with the narrowest relevant command when possible. Record the command and observed result.
3. For a complex defect, ask Codex to delegate independent read-only investigations to suitable agents such as `debugger`, `security-analyst`, or `performance-engineer`. Each task must test a distinct hypothesis and return evidence with file and symbol references.
4. Compare the results and identify the smallest root cause supported by evidence. Treat unverified guesses as hypotheses, not findings.

## Fix and verify

- Assign implementation to one owner for the affected code. Keep other concurrent tasks read-only or limited to disjoint files.
- Add or update a regression check when the project instructions and task scope call for one.
- Run the relevant reproduction and the checks required by `AGENTS.md`, CI, and the stack profile.
- Review the final diff and report the cause, fix, reproduction or checks, and any remaining uncertainty.

Codex manages available subagents and collects their results. If subagents are unavailable in the current host, perform the investigation sequentially and state that limitation.
