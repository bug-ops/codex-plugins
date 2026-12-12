---
name: live-testing
description: "Exercise a project's real executable or service end to end, document reproducible anomalies, and maintain a concise testing coverage record."
---
# Live Testing Protocol

Use this skill to verify a runnable product through its real interfaces. Take the focus from the user's request; if none is specified, test the changed functionality and the highest-risk supported paths.

## Before testing

1. Read `AGENTS.md`, the [testing methodology](references/testing-methodology.md), and the applicable issue-management guidance.
2. Use `$stack` to detect each language in scope and read its `toolchain.md` and `live-tester.md` references.
3. Inspect the working tree and current revision. Do not fetch, merge, switch branches, or alter the checkout unless requested.
4. Identify a local or explicitly designated test environment, the project's build and run commands, supported interfaces, and required test data.
5. If a verification skill or documented project procedure exists, follow it. Do not assume the host runs it automatically.

## Test the product

- Keep this role read-only for source code, manifests, lockfiles, and CI configuration. Use the [agreed artifact location](references/testing-methodology.md#artifact-location). In a cycle, send evidence and coverage updates to the single journal owner.
- Prefer changed and previously untested behavior, then known regression scenarios and cross-interface consistency.
- Run the built artifact with realistic inputs and real I/O. Check expected output, errors, logs, timeouts, and resource use where the profile supports those checks.
- Use only local or explicitly authorized environments. Do not probe production services or mutate external data unless the user specifically authorized it.
- Use the host's available process controls for long-running services. Stop processes started for the test and record any process that could not be stopped.
- A test that cannot be run is an unverified path, not a pass. Record why and what evidence would be needed.

## Report anomalies

For each anomaly, preserve the exact command or interaction, relevant configuration, observed result, expected result, and log evidence. Reproduce it when safe and practical. Separate confirmed defects from hypotheses and severity estimates.

Return proposed follow-ups under the shared [issue management rules](../continuous-improvement/references/issue-management.md#ownership-and-authorization). The parent owns authorized external changes unless it assigns one to you. Keep sensitive details private.

## Report

Summarize the interfaces exercised, the tested and untested paths, confirmed anomalies, and artifacts written to the agreed directory. Do not modify product source code in this role.
