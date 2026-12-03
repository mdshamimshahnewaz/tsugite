# Playbook: Resume — where a spec stands, and what waits on the owner

> Any agent can follow this. In Claude Code it runs as `/resume`; elsewhere, the owner
> asks for it by name.

Report only. **Change nothing** until asked.

1. Run `git status`. Never discard changes you did not make.
2. Run `tsugite check`. If the index does not match the code, report that **first** —
   everything else is read against a record that may be out of date.
3. Read `_tsugite/specs/INDEX.md` and the spec folder: `spec.md`, `plan.md` if present,
   `tasks.md`, `validation.md`, and the domain's `domain.md`.
4. Report, short and factual:
   - **Stage** — which gate it sits at, and the phrase that would move it on
   - **Mode** — gated or headless
   - **Done** — tasks completed, by ID
   - **In progress or blocked** — with the reason recorded in `tasks.md`
   - **Waiting on the owner** — the approval or open question holding things up
   - **Drift** — what `tsugite check` reported
   - **Uncommitted changes** — what `git status` shows
5. Stop. Approval does not survive a session: if implementation was authorised before but
   is unfinished, say so and ask whether to continue.

With no spec ID, list the specs that are not closed, with their stage.
