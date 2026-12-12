---
name: stack
description: "Detect the languages and toolchains in scope, load the matching extensible profile, and use configured LSP tools when available."
---
# Stack Detection and Profile Loading

Use this skill before code exploration or edits when language-specific tooling, conventions, or APIs matter. Profiles provide optional ecosystem guidance; the base workflow remains language-neutral.

## Detect profiles

Inspect the repository root and the files in scope. Use manifests, lockfiles, project configuration, and file extensions as evidence. Current profiles are `rust`, `typescript`, `python`, and `luau` under `references/`.

- Load each profile represented in the task. A polyglot task may need more than one profile.
- Prefer the nearest manifest for toolchain commands and project-level conventions.
- If no profile matches, follow `AGENTS.md` and the repository’s own scripts. Do not invent ecosystem commands; report `Stack: none detected`.
- A profile is advisory. Project instructions and CI define the required commands, timing, exclusions, features, and environment. Use focused checks for interim work. The parent runs required checks at their required stages and reports unavailable checks. Reuse evidence only when the relevant files, configuration, and environment still match and project rules allow it.

## Load the profile

When the task calls for language-specific tooling or analysis, read the applicable sections of `references/<profile>/toolchain.md` and the role reference when present. The role map is:

| Role or workflow | Reference |
|---|---|
| architect | `architect.md` |
| developer | `developer.md` |
| testing engineer | `testing.md` |
| performance engineer | `performance.md` |
| security maintenance | `security.md` |
| code reviewer | `reviewer.md` |
| CI/CD and DevOps | `cicd.md` |
| debugger | `debugger.md` |
| critic | `critic.md` |
| live tester | `live-tester.md` |
| researcher | `researcher.md` |
| architecture analyst | `arch-inspect.md` |
| security analyst | `security-audit.md` |
| release | `release.md` |
| project initialization | `init.md` |

Use the matching knowledge skill when the profile names one and it is available in the current session. If it is not available, say so and continue with the profile references.

## LSP tools

Codex can use LSP capabilities only when the host exposes a configured language-server integration, such as an MCP server. Check the tools available in the current session and use them for symbol-aware navigation, references, diagnostics, rename, or formatting when relevant.

Do not assume that an LSP adapter, language server, route, or project configuration file is installed or started. This plugin does not bundle an LSP-to-MCP bridge or language servers. If no LSP tools are exposed, continue with repository search and the profile’s compiler, formatter, linter, and test commands; report the missing capability when it affects confidence.

Subagents inherit the parent session’s tools and MCP connections. Configure any LSP server in the parent Codex environment; a project agent definition cannot add it.

## Add a language profile

To extend this skill, add `references/<language>/toolchain.md` and the role files that apply. Update the profile list and role map above. Keep the general workflow independent of any one language, and document detection markers and commands from authoritative project or language documentation.

When editing files for an added profile, follow its own instructions. Do not make the general skills depend on a profile-specific command or API.
