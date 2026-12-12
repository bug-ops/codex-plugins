---
name: init-project
description: "Initialize a Rust, TypeScript, Python, Luau/Lua, or polyglot project for Dev Agents by scaffolding local work areas, a testing knowledge base, a Codex-discoverable verify skill, and gitignore entries."
---
# Initialize Project for Dev Agents

Scaffold local working directories, testing knowledge, project rule templates, and a Codex-discoverable `verify` skill. Works for Rust (`Cargo.toml`), TypeScript/JavaScript (`package.json`, `tsconfig.json`), Python (`pyproject.toml`, `setup.py`, `requirements.txt`, `Pipfile`), Luau/Lua (Rojo, Wally, pesde, rockspec), and polyglot repositories.

Use `--force` only when the user asks to regenerate an existing verify skill or project instructions. Knowledge-base files under `.local/testing/` (coverage status, regressions, process notes, playbooks) are never overwritten.

## Steps

**1. Pre-flight checks**

- Stack detection is the script's job: it stops with an error when no Rust, TypeScript, Python, or Luau/Lua marker exists at the root or one level down
- An existing `.local/` is fine: the script creates only what is missing (directories, knowledge-base files, `.gitignore` entries, and the verify skill under `.agents/skills/verify/`)

**2. Run scaffold script**

```bash
bash "scripts/scaffold.sh"
```

The script detects the stacks (`Detected stacks: ...` line), enumerates units — workspace crates for Rust; workspace packages for TypeScript from `pnpm-workspace.yaml` or the `workspaces` field, else the single package; uv workspace members for Python, else the single distribution; one unit per Luau/Lua root (Wally/pesde package, rockspec, or Rojo project) — and creates the local directories, knowledge-base files, `.gitignore` entry for `.local/`, and `.agents/skills/verify/SKILL.md` (only when absent; `--force` regenerates it). `coverage-status.md` gets one section per unit; the verify skill gets build, type-check, lint, test, and run commands per stack.

**3. Apply the stack profiles**

For every detected stack, Read `../stack/references/<profile>/init.md` (`rust`, `typescript`, `python`, `luau`) and `toolchain.md` next to it. Use them to review the generated files: correct the verify skill's run commands, unit names, package manager, and type checker where the scaffold guessed wrong, and add logical subsystems to `coverage-status.md`.

For every profile whose `init.md` has a `## Lint Baseline` section, audit the project against it and keep each gap as an unchecked item for the step 5 summary. Never edit manifests or lint configs.

**4. Apply project rules**

For each rule template in [references/rules/](references/rules/), review it and merge the applicable sections into the repository's `AGENTS.md`. Preserve existing project guidance and do not replace the file without the user's request.

| Template | Used by |
|----------|--------|---------|
| [branching.md](references/rules/branching.md) | `$solve-issue` |
| [commits-and-issues.md](references/rules/commits-and-issues.md) | `team-develop`, `code-reviewer`, `$solve-issue` |
| [continuous-improvement.md](references/rules/continuous-improvement.md) | `live-testing`, `researcher`, `arch-analyst`, `security-analyst`, `$continuous-improvement` |

Read each template before adding it to `AGENTS.md`. These are optional examples, not additional Codex configuration files. While merging:

- Fill the pre-PR check block in `branching.md` with the full check suite from each detected profile's `toolchain.md` — or, when the project's CI workflow or `package.json` scripts define the checks, with those exact commands.
- Keep the example blocks for detected stacks only; drop the others.

**5. Print summary**

Report what was created (including detected stacks and units), the Lint Baseline gaps as a checklist, and next steps:
0. Review `.agents/skills/verify/SKILL.md` and correct any guessed commands. Invoke `$verify` explicitly when you want to run it; Codex does not treat it as an automatic pre-commit hook.
1. Merge relevant branching, commit, issue, and testing conventions from the templates into `AGENTS.md`.
2. Confirm or customize the project's commit types and issue labels.
3. Add test configurations, subsystems, and reference projects to project instructions.
4. Run `$continuous-improvement` to start the first CI cycle
5. Use `$solve-issue <number>` to solve GitHub issues

## References

- [File Templates](references/templates.md) — knowledge base file formats and entry templates
- [Branching Rules](references/rules/branching.md) — branch naming convention template
- [Commits and Issues](references/rules/commits-and-issues.md) — Conventional Commits format and issue filing protocol
- [CI Rules](references/rules/continuous-improvement.md) — continuous improvement cycle template
- Stack profiles: `../stack/references/<profile>/init.md` — per-language scaffold facts
