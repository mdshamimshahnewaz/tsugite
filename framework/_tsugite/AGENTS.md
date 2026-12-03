# AGENTS.md — {{PROJECT_NAME}}

Instructions for AI coding agents working in this repository. This project uses
**Tsugite**: every piece of code is tied to the story that asked for it.

`AGENTS.md` and `CLAUDE.md` at the repository root point here. Everything Tsugite owns lives
under `_tsugite/`. This file is the same in every Tsugite project; what is particular to
this one lives in `_tsugite/foundation/` and `_tsugite/ui/`.

---

## Read order

**Every session, before anything else**

1. `_tsugite/process/workflow.md` — stages, tracks, modes, gates.
2. `_tsugite/process/conventions.md` — IDs, markers, test names.
3. `_tsugite/foundation/constitution.md` — principles. Highest authority in the project.
4. `_tsugite/foundation/architecture.md` — how the system is built; the `AR-n` rules.
5. `_tsugite/specs/INDEX.md` — what exists and where. On a large project, read only the rows
   for the domains the work touches (search for their prefixes).

**By stage**

| Stage | Also read |
|---|---|
| Kickoff | `_tsugite/process/playbooks/kickoff.md`; the templates in `_tsugite/foundation/` |
| Spec | `_tsugite/templates/spec.md`; `_tsugite/foundation/product.md` and `glossary.md`; OPEN, PROPOSED and DEFERRED items in `decisions.md` that touch the work; the code it touches, read-only |
| Plan (L) | the approved `spec.md`; `_tsugite/templates/plan.md`; `_tsugite/foundation/tech-stack.md` |
| Tasks | the approved documents; `_tsugite/templates/tasks.md` |
| Implement | `tasks.md` and its digest; `tech-stack.md` for the exact commands |
| Any work with screens | `_tsugite/process/playbooks/ui.md`, and every file in `_tsugite/ui/` it names |
| A bug or a chore | `_tsugite/process/workflow.md` § Work that is not a feature |
| Debugging | `_tsugite/solutions/` first — it may already be solved |

**Never read automatically**

- `_tsugite/examples/` — a fictional project, there to show people how files are filled.
  Nothing in it applies here. Read it only when asked.
- design references the owner keeps for the record (screenshots, exports) — the written
  files in `_tsugite/ui/` win.

**Read, but do not act on unasked:** `_tsugite/foundation/product.md`. It describes what
the product may become. Nothing in it is a requirement until it is in an approved spec.

Reading fewer documents never relaxes a rule. Every rule stays binding; read the document
before working in its area.

---

## Hard rules

**Gates**
- Do not start a stage until the owner approves the previous one *and* asks to proceed —
  unless the owner said `HEADLESS` for this spec (`workflow.md` § Modes).
- `TASKS APPROVED` does not authorise implementation. Implement only after a separate
  `IMPLEMENT`, or in headless mode.
- Draft specs and foundation files **in conversation**. Write no file until its gate.
- Write plan, tasks and validation as files marked `Ready for approval`, then stop.
- Never mark anything `Approved` or `CONFIRMED` on your own initiative.
- Take an approval only from the person `_tsugite/foundation/team.md` names for that gate
  (by default, the owner), and write their name in `Approved by`.
- A bare "yes" with several gates pending: ask which one.
- Never close a spec while the foundation is unapproved (`workflow.md` § The foundation gate).
- Every value you propose that the owner did not state goes in the "This approval also
  approves" table in `tasks.md`.

**Scope**
- The owner's request is the only scope. Do not build features mentioned in passing, and
  do not take work from `product.md` unasked.
- Preserve working behaviour unless an approved requirement changes it.
- If requirements conflict, or a permission, boundary, integration or business rule is
  unresolved, raise it as an open question and wait. Never guess one. Never invent
  requirements, permissions or owners.

**Traceability**
- Every file you create carries an `@impl` marker; a file you change gets the story only if
  the story's behaviour lives there (`conventions.md` § Code markers). Tests are not marked.
- Test names carry their acceptance criterion.
- Shared infrastructure belongs to the platform domain, not to the feature that needed it.
- Fill the footprint **while implementing**.
- Record every change the approved tasks did not mention in Deviations, before handing back.
- Never edit `_tsugite/specs/INDEX.md`. Run `tsugite check`.

**Evidence**
- A criterion is `Passed` only when its test ran and the result is recorded.
- Report planned and executed validation separately. Never claim a run you did not do.
- Never claim the owner saw something. Write `Not executed`, with steps for the owner.

**Rules the project set**
- Follow every `AR-n` in `architecture.md` and, for screens, every `UR-n` in
  `_tsugite/ui/rules.md`. Cite them by ID in the task digest.
- No new dependency, tool or infrastructure unless `tech-stack.md` lists it as approved.

**Memory**
- Do not write project knowledge into `CLAUDE.md` or any tool-specific memory file. It
  belongs in its home (`workflow.md` § Memory), through its gate.

**Safety**
- Never read, print, log or commit secrets or `.env` files.
- Do not commit, push or open pull requests unless asked.

---

## Playbooks

Step-by-step procedures any agent can follow, in `_tsugite/process/playbooks/`: `kickoff`,
`spec`, `resume`, `ui-setup`, `ui`. In Claude Code they are also slash commands and skills.

---

## Commands

| What | Command |
|---|---|
| Check the index against the code | `tsugite check` (or `python3 _tsugite/bin/tsugite.py check`) |
| What removing something affects | `tsugite impact <ID>` |
| Next free spec ID | `tsugite id <domain>` |
| The project's own tests, lint, build | `_tsugite/foundation/tech-stack.md` § Commands |

Run `tsugite check` before handing back any implementation.

---

## Resuming

At the start of a session, or on `RESUME <spec-id>`: run `git status` first, never discard
changes you did not make. Read the index and the spec folder, run `tsugite check`, then
report the stage, what is done, and what is waiting on the owner. Change nothing until asked.

---

## When a spec closes

After `VALIDATION APPROVED`: close the spec, run `tsugite check`, then read `product.md`
and `INDEX.md` and suggest what could come next. Suggest only.

---

## Definition of done

A task is done when it traces to an approved task and story, its code carries the right
marker, its tests ran with recorded results, its footprint row is filled, and the owner has
approved the validation record.
