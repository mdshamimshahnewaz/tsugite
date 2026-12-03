# Constitution — Clinic Desk

**Version:** 1.0 · **Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-10

> Example — a filled copy of `_tsugite/foundation/constitution.md` for the fictional Clinic Desk project.

---

## Mission

Clinic Desk lets a small clinic's front desk book, find and move appointments in seconds,
so patients are not left on hold and no slot is ever given to two people. It serves the
desk first, the doctors second, and the manager third.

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

Deny by default. Authorisation is decided in the API, never in the browser. Secrets live
only in the environment. Errors reveal nothing internal. Patient phone numbers and names
never appear in logs.

**Test:** does every operation say who may perform it, and is every refusal case tested?

### P6 · Minimal footprint

No new dependency, tool or infrastructure without approval. No feature nobody asked for.
Nothing added "while we're here".

**Test:** was every dependency in this change approved, by name and version?

### P7 · One source of truth per fact

Each kind of knowledge has one home (`_tsugite/process/workflow.md` § Memory). Nothing is
recorded in two places, because two places eventually disagree.

**Test:** if this fact changed, how many files would you edit? More than one is a defect.

### P8 · The desk never waits on the system

Anything the desk does while a caller is on the line — find a patient, see free slots,
book — answers in under a second on the clinic's own network.

**Test:** is there a measured response time for this operation, and is it under a second?

---

## Quality bar

Every acceptance criterion has an automated test unless it is about how a screen looks.
Every screen is used by Rahima on a phone at 360px and in Bengali before its spec closes.

## Out of scope

Medical records of any kind. Online payment. Anything that needs the internet to keep the
desk working — the clinic's connection drops most afternoons.

## Languages

Documents are written in English. Conversation with the owner in English or Bengali.

---

## Amendments

A principle changes only by amendment: proposed in conversation, approved by the owner,
applied with a version bump and a row below. Specs approved under an older version stay
valid until a change touches them.

| Version | Date | Change | Approved by |
|---|---|---|---|
| 0.1 | 2026-12-08 | Starter | — |
| 1.0 | 2026-12-10 | Mission written; P5 adds "no patient data in logs"; P8 added | Rahima |
