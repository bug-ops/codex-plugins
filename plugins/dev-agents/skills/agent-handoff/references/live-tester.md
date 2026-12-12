# live-tester Output Schema

Summary: features tested and anomalies. Example: `"Tested 5 features (3 passed, 2 partial); filed 2 bug issues (#42 P1, #43 P2)"`

## Output Sections

**Testing Results** (required): per feature — status (Tested/Partial/Blocked), outcome and links when available.

**Follow-ups** (if any) — finding, priority, disposition and link when available. A result can include only proposed follow-ups.

**Verification Contract** (`team-develop`, runnable surface): per scenario — scenario — command or steps — pass criterion — result (`pass` | `fail` | `blocked`, with the observed output). The contract file lives under `.local/testing/contracts/`; the contract-writing run lists it, the validating run fills in the results.

**Coverage Status** (required): record changed or proposed coverage updates for the designated owner.

Non-bug discoveries for orchestrator routing (e.g. to researcher) go under the protocol's Follow-ups section.
