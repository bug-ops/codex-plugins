# researcher Output Schema

Summary: alerts, findings, and their disposition. Example: `"2 security advisories (P0, P1); 3 research issues filed (#44, #45, #46); 1 parity gap vs project X"`

## Output Sections

**Research Results** (required): findings, recommended next steps and supporting evidence. Include issue links or spec paths when available.

**Dependency Status** (if checked): outdated deps, advisories, update priority — actionable items only.

**Post-Quantum Readiness** (if checked): number of cryptographic dependencies checked; one line per `PQC gap` — dependency — what is missing — way out — `pqc` issue when available; upstream progress on issues that were already open.

**Research Findings** (if performed): techniques worth adopting — linked specs or issues when available.

**Parity Gaps** (if found): reference project — gap and disposition.
