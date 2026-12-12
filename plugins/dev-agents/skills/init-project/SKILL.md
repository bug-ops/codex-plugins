---
name: init-project
description: "Initialize a Rust, TypeScript, Python, Luau/Lua, or polyglot project for Dev Agents by scaffolding local work areas, a testing knowledge base, a Codex-discoverable verify skill, and gitignore entries."
---
# Initialize Project for Dev Agents

Scaffold local working directories, testing knowledge, project rule templates, and a Codex-discoverable `verify` skill. Works for Rust (`Cargo.toml`), TypeScript/JavaScript (`package.json`, `tsconfig.json`), Python (`pyproject.toml`, `setup.py`, `requirements.txt`, `Pipfile`), Luau/Lua (Rojo, Wally, pesde, rockspec), and polyglot repositories.

Use `--force` only when the user asks to regenerate the existing verify skill. Knowledge-base files under `.local/testing/` (coverage status, regressions, process notes, playbooks) are never overwritten.

## Steps

**1. Pre-flight checks**

- Stack detection is the script's job: it stops with an error when no Rust, TypeScript, Python, or Luau/Lua marker exists at the root or one level down
- An existing `.local/` is fine: the script creates only what is missing (directories, knowledge-base files, `.gitignore` entries, and the verify skill under `.agents/skills/verify/`)

**2. Run scaffold script**

Keep the target project root as the working directory. Resolve [the script](scripts/scaffold.sh) relative to this skill file, then pass its absolute path to Bash.

```bash
bash "/absolute/path/to/init-project/scripts/scaffold.sh"
```

The script detects the stacks (`Detected stacks: ...` line), enumerates units — workspace crates for Rust; workspace packages for TypeScript from `pnpm-workspace.yaml` or the `workspaces` field, else the single package; uv workspace members for Python, else the single distribution; one unit per Luau/Lua root (Wally/pesde package, rockspec, or Rojo project) — and creates the local directories, knowledge-base files, `.gitignore` entry for `.local/`, and `.agents/skills/verify/SKILL.md` (only when absent; `--force` regenerates it). `coverage-status.md` gets one section per unit; the verify skill gets build, type-check, lint, test, and run commands per stack.

**3. Apply the stack profiles**

For every detected stack, read `../stack/references/<profile>/init.md` (`rust`, `typescript`, `python`, `luau`) and `toolchain.md` next to it. Review the generated unit names, commands, package manager and type checker. Replace defaults with exact project or CI commands where defined. Add logical subsystems to `coverage-status.md`.

For every profile whose `init.md` has a `## Lint Baseline` section, audit the project against it and keep each gap as an unchecked item for the step 5 summary. Never edit manifests or lint configs.

**4. Apply project rules**

The script does not edit `AGENTS.md`. Review the rule templates in [references/rules/](references/rules/) and merge applicable sections as part of initialization. Preserve existing project guidance.

| Template | Used by |
|----------|--------|---------|
| [branching.md](references/rules/branching.md) | `$solve-issue` |
| [commits-and-issues.md](references/rules/commits-and-issues.md) | `team-develop`, `code-reviewer`, `$solve-issue` |
| [continuous-improvement.md](references/rules/continuous-improvement.md) | `live-testing`, `researcher`, `arch-analyst`, `security-analyst`, `$continuous-improvement` |

Read each template before adding it to `AGENTS.md`. These are optional examples, not additional Codex configuration files. While merging:

- Fill the pre-PR check block in `branching.md` with the full check suite from each detected profile's `toolchain.md` — or, when the project's CI workflow or `package.json` scripts define the checks, with those exact commands.
- Keep the example blocks for detected stacks only; drop the others.

**5. Print summary**

Report created artifacts, detected stacks and units, project guidance merged or still pending, and any Lint Baseline gaps as a checklist. The generated `$verify` is a project-local skill invoked explicitly. It does not run as a pre-commit hook.

## References

- [File Templates](references/templates.md) — knowledge base file formats and entry templates
- [Branching Rules](references/rules/branching.md) — branch naming convention template
- [Commits and Issues](references/rules/commits-and-issues.md) — Conventional Commits format and issue filing protocol
- [CI Rules](references/rules/continuous-improvement.md) — continuous improvement cycle template
- Stack profiles: `../stack/references/<profile>/init.md` — per-language scaffold facts
