# Constitution — {{PROJECT_NAME}}

**Version:** 0.1 · **Status:** Draft · **Approved by:** — · **Date:** —

> The principles this project will not bend. Everything else — the architecture, every
> spec — is subordinate to it. Where a feature conflicts with a principle, the work stops
> and the conflict is raised; it is not worked around.
>
> **How to fill it:** write the mission. Then read each starter principle and keep it,
> reword it or delete it. Add your own. Every principle needs a **Test** — the question
> that decides whether something complies; a principle without one is a slogan an agent
> cannot apply. When you are happy, set `Status: Approved`. No spec can close before that.
>
> Filled example: `_tsugite/examples/foundation/constitution.md`

---

## Mission

[One paragraph. What this project is for and who it serves. Written once, changed rarely.]

---

## Principles

### P1 · Spec before code, with gates

Work follows the stages and gates in `_tsugite/process/workflow.md`, at the ceremony its
track calls for. Implementation needs its own explicit instruction.

**Test:** can every change be traced to an approved task, and every task to an approved
story — or to a recorded small change?

### P2 · Every piece of code is tied to a story

Code carries an `@impl` marker naming its story. Tests carry their acceptance criterion.
The footprint is recorded while the work is done.

**Test:** for any story, can you list its files, tests and contracts without reading the
code? For any file, can you say which story it serves?

### P3 · Nothing unresolved is guessed

Decisions carry a status. An unresolved permission, boundary, integration or business rule
is raised as an open question, never quietly decided. Requirements and owners are never
invented.

**Test:** does any approved document depend on an open question without saying so?

### P4 · Evidence, not assertion

A criterion is `Passed` only when its check ran and the result was recorded. Planned and
executed validation are reported separately.

**Test:** for every `Passed`, is there a named test and a recorded result?

### P5 · Security is not a later feature

Deny by default. Authorisation is decided where the client cannot change it. Secrets live
only in the environment — never in code, logs, responses or documents. Errors reveal
nothing internal.

**Test:** does every operation say who may perform it, and is every refusal case tested?

### P6 · Minimal footprint

No new dependency, tool or infrastructure without approval. No feature nobody asked for.
Nothing added "while we're here".

**Test:** was every dependency in this change approved, by name and version?

### P7 · One source of truth per fact

Each kind of knowledge has one home (`_tsugite/process/workflow.md` § Memory). Nothing is
recorded in two places, because two places eventually disagree.

**Test:** if this fact changed, how many files would you edit? More than one is a defect.

---

## Quality bar

[What "good enough to ship" means here. For example: "every acceptance criterion has an
automated test where feasible", or "every screen is checked by the owner on the smallest
supported device".]

## Out of scope

[What this project deliberately does not do.]

## Languages

Documents are written in [language]. Conversation with the owner in [language].

---

## Amendments

A principle changes only by amendment: proposed in conversation, approved by the owner,
applied with a version bump and a row below. Specs approved under an older version stay
valid until a change touches them.

| Version | Date | Change | Approved by |
|---|---|---|---|
| 0.1 | — | Starter | — |
