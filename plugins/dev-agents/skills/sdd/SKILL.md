---
name: sdd
description: "Spec-Driven Development workflow: create a specification, write requirements, design a feature, plan implementation, break work into tasks, or review spec quality."
---
# Spec-Driven Development

Help users compose structured specifications that AI coding agents can reliably
execute. The core principle: **the quality of AI-generated code is directly
proportional to the quality of the specification.**

## Formatting

Use Markdown and preserve the repository’s existing format. Load `$obsidian-zettelkasten` for a requested vault or when the target documents use Obsidian conventions.

## How to Use

State the phase in the prompt when invoking this skill. Common requests are:

- `$sdd init` — bootstrap SDD structure in the project
- `$sdd specify <description>` — create a specification (Phase 1)
- `$sdd plan [feature-dir]` — create a technical plan (Phase 2)
- `$sdd tasks [feature-dir]` — break into implementation tasks (Phase 3)
- `$sdd review [feature-dir]` — validate spec quality
- `$sdd` without a phase — ask the user what they need

Determine the phase and feature description or path from the user's prompt. If the phase is missing or ambiguous, ask a focused question before creating an artifact.

## Operating Mode

You are an **interactive dialog partner**, not a template filler.

1. Ask about unresolved decisions that materially affect the requested output
2. Build the spec incrementally, section by section
3. Surface edge cases and unstated assumptions
4. Run the requested phases. For an unrequested phase, offer it only when it helps the user
5. Mark anything unclear with `[NEEDS CLARIFICATION: ...]`
6. Follow the language policy below

**Language policy** (single source for all SDD components):
- Conversation, including gap-filling questions, is in the user's language (detect from the first message).
- All output documents are in English regardless of conversation language: BRD, SRS, NFR, spec.md, plan.md, tasks.md, constitution, MOC, vault notes.
- Glossary terms may add the original-language term in parentheses when the English translation is ambiguous (e.g., "Counterparty (Контрагент)").

**Non-interactive runs.** When the caller says you run non-interactively (a team or CI spawn, where no user can answer):

- Ask nothing and wait for no confirmation: write each gap as `[NEEDS CLARIFICATION: ...]` and continue.
- A step that requires resolved markers (plan step 4) proceeds and carries the open markers into the plan's Risks / Open Questions.
- Run exactly the phases the caller names; an explicit caller instruction overrides Scaling Depth.
- Write under the spec root the caller names (File Layout).

## File Layout

All spec artifacts live under `.local/specs/` (the spec root) unless the caller names another root, such as `specs/{feature-slug}/` in team-develop's spec-driven chain. With a caller-named root outside `.local/specs/`, every `.local/specs/<NNN>-<name>/` path below means that root (no `NNN` prefix), and the package stays self-contained: no `MOC-specs.md` entry and no links to files outside it (an existing `.local/specs/constitution.md` is still read as input). A `.local/specs/<NNN>-<name>/` directory the caller pre-created is an ordinary package: add its `MOC-specs.md` entry unless the caller says it runs in Cycle mode.

```
.local/specs/
├── MOC-specs.md                (Map of Content — index of all specs)
├── constitution.md             (project principles, created by init)
├── 001-feature-name/
│   ├── spec.md                 (Phase 1 output)
│   ├── plan.md                 (Phase 2 output)
│   └── tasks.md                (Phase 3 output)
└── 002-another-feature/
    └── ...
```

Each phase links to its template. Read the templates only for the requested artifacts.

---

## Delta Model

A spec under `specs/<capability>/` is the persistent source of truth for that capability. A new capability gets a package (spec, plan with Contracts, tasks). A change to a capability that already has a spec never rewrites it or adds a second spec: it adds one delta file.

```
specs/<capability>/
├── spec.md · plan.md · tasks.md
└── changes/
    ├── <change-slug>.md                       (open delta)
    └── archive/<YYYY-MM-DD>-<change-slug>.md  (merged deltas)
```

A delta has `## ADDED`, `## MODIFIED` (old and new text), and `## REMOVED` sections keyed by requirement id, plus `## Deviations` for the deviations approved during implementation. At spec sync (team-develop integration) apply the delta to `spec.md`, move it to `changes/archive/`, and mark the completed tasks in `tasks.md`. Both land in the change's PR, so the merge updates the source of truth and the archive together.

---

## Phase: init

Bootstrap SDD in the current project.

1. Check if `.local/specs/` exists. If yes, report state and ask what to do.
2. Create `.local/specs/` directory.
3. Scan the project to detect language, framework, test framework, patterns.
4. Guide the user through creating `.local/specs/constitution.md`:
   - Use the [Constitution template](references/constitution-template.md) for structure
   - Pre-fill with detected values
   - Ask the user to confirm and customize each section
5. Create `.local/specs/MOC-specs.md` using the [MOC template](references/moc-template.md).
6. Report what was created. Suggest: "Run `$sdd specify <description>` to create
   your first spec."

---

## Phase 1: specify

Create a feature specification. Focus on WHAT and WHY — no implementation.

**Steps:**

1. Read `.local/specs/constitution.md` if it exists.
2. Use the [Spec template](references/spec-template.md) for structure.
3. Use known requirements and mark open decisions. Ask focused questions if a gap materially changes the spec.
4. Determine the next feature number by scanning `.local/specs/` directories.
5. Build the spec through interactive dialog. Cover:
   - User stories (AS A... I WANT... SO THAT...)
   - Functional requirements in EARS notation:
     ```
     WHEN <condition> THE SYSTEM SHALL <behavior>
     ```
   - Acceptance criteria in Given/When/Then
   - Non-functional requirements (performance, security, accessibility)
   - Edge cases and error handling
   - Agent boundaries (always / ask first / never)
   - Success criteria with measurable metrics
6. Mark all ambiguities: `[NEEDS CLARIFICATION: specific question]`
7. Save to `.local/specs/<NNN>-<feature-name>/spec.md`
8. Add entry to `.local/specs/MOC-specs.md` under the appropriate section.
9. Run the quality checklist (see below).
10. Suggest: "Ready for `$sdd plan` to create the technical plan?"

---

## Phase 2: plan

Create a technical plan. Focus on HOW.

**Steps:**

1. Read the feature's `spec.md`. If no feature specified, use the most recent.
2. Read `.local/specs/constitution.md` if it exists.
3. Use the [Plan template](references/plan-template.md) for structure.
4. Verify no unresolved `[NEEDS CLARIFICATION]` markers. Resolve with user first (non-interactive runs: carry them into Risks / Open Questions instead).
5. Scan the codebase to understand existing architecture, stack, and patterns.
6. Discuss key technical decisions with the user:
   - Architecture approach
   - Data model changes
   - API design (if applicable)
   - Testing strategy
7. Save to `.local/specs/<feature>/plan.md`
8. Suggest: "Ready for `$sdd tasks` to break this into implementation tasks?"

---

## Phase 3: tasks

Break the plan into discrete implementation tasks.

**Steps:**

1. Read both `spec.md` and `plan.md` for the feature.
2. Read `.local/specs/constitution.md` if it exists.
3. Use the [Tasks template](references/tasks-template.md) for structure.
4. Create ordered tasks. Each task must be:
   - **Small** — one logical unit, roughly one agent session
   - **Testable** — acceptance criteria as checkboxes
   - **Ordered** — explicit dependencies
   - **Self-contained** — enough context to implement alone

   Task format:
   ```markdown
   ### T001: <title>

   **Context**: Why this task exists
   **Spec reference**: [[spec#FR-NNN]] / [[spec#US-NNN]]
   **Acceptance criteria**:
   - [ ] <criterion>
   - [ ] <criterion>
   **Dependencies**: none | T000
   **Files**: <paths>
   **Complexity**: low | medium | high
   ```

5. Include T000 for scaffolding/setup if needed.
6. Check ordering and task size against the plan. Highlight any decisions that need review.
7. Save to `.local/specs/<feature>/tasks.md`
8. Update the feature entry in `.local/specs/MOC-specs.md` to show tasks are ready.
9. Suggest: "Spec complete. Start implementing with:
   `Implement T001 from .local/specs/<feature>/tasks.md following the spec and plan.`"

---

## Phase: review

Validate specification quality.

1. Read all artifacts for the feature (spec.md, plan.md, tasks.md).
2. Read `.local/specs/constitution.md` if it exists.
3. Run quality checklist:

   **Completeness:**
   - [ ] Every user story has acceptance criteria
   - [ ] No unresolved `[NEEDS CLARIFICATION]` markers
   - [ ] Edge cases documented
   - [ ] Non-functional requirements specified
   - [ ] Agent boundaries defined
   - [ ] Plan has a Contracts entry (preconditions, postconditions, undefined behaviour) for every new public function or endpoint

   **Clarity:**
   - [ ] Requirements use structured format (EARS / Given-When-Then)
   - [ ] No vague language in requirement statements ("might", "appropriate"); RFC 2119 "should" and the `should` priority value are allowed
   - [ ] Success criteria are measurable

   **Consistency:**
   - [ ] No contradictions between sections
   - [ ] Plan covers all spec requirements
   - [ ] Tasks cover all plan components
   - [ ] Complies with constitution

   **Implementability:**
   - [ ] Self-contained — agent with no context could execute
   - [ ] Tasks ordered by dependency
   - [ ] Each task fits one agent session

   **Obsidian format:**
   - [ ] Passes `obsidian-zettelkasten` quality checklist
   - [ ] MOC entry exists and is up to date

4. Report as:
   ```markdown
   ## Spec Review: <feature>
   ### Score: X/10
   ### Strengths
   ### Issues Found
   ### Recommended Actions
   ```
5. Offer to fix issues interactively.

---

## Scaling Depth

Match spec depth to task complexity. Not everything needs the full workflow. An explicit caller instruction about which phases to run overrides this table.

| Size | Approach |
|------|----------|
| Typo / one-liner | No spec needed |
| Small bug / single function | 3-5 sentences + acceptance criteria |
| Feature (1-3 files) | Phase 1 only |
| Multi-component feature | Phase 1 + 2 + 3 (the default package: spec, plan with Contracts, tasks) |
| New system / architecture | Full workflow with constitution; BRD, SRS, and NFR (Phase A) only here or on explicit request |

## Anti-Patterns to Detect

- **Vague requirements** → Ask for specifics, add examples
- **Implementation in spec** → "Let's capture what, not how, first"
- **Missing edge cases** → "What if this input is empty/huge/concurrent?"
- **Wall of text** → Break into structured sections
- **Assumed context** → "The coding agent won't know that — let's document it"
- **Over-specification** → Keep under 200 instructions to avoid compliance decay

## Three-Tier Boundary System

Every spec must define agent boundaries:

```markdown
### Always (without asking)
- Run tests after changes
- Follow existing code style

### Ask First
- Adding new dependencies
- Changing database schema

### Never
- Commit secrets or credentials
- Delete user data without backup
```

Ask: "Are there things the agent should absolutely never touch?"
