# <PREFIX>-<NN> · <spec name>

**Track:** S / M / L · **Status:** Draft · **Approved by:** — · **Date:** —
**Constitution:** v<version it was approved under>

> WHAT is being built and WHY. No technical solution — data structures, interface shapes
> and file names belong in `plan.md` (track L) or the task digest (S and M).
>
> Drafted in conversation first; written only after `SPEC APPROVED`. Amendments edit this
> body **in place** and are recorded in the Change log.

---

## Summary

One paragraph. What is this, and who is it for?

## Stories

Each story gets a frozen slug (`_tsugite/process/conventions.md` § Story slugs). Priority
`P0` must have, `P1`, `P2`.

### US-1 · <slug> — `P0`
As a [role], I want [capability], so that [benefit].

## Acceptance criteria

Concrete and testable, per story. Include the refusal cases — who is **not** allowed.
Every criterion gets a test named after it (`_tsugite/process/conventions.md` § Test names).

### US-1
- **AC-1.1** — Given …, when …, then …
- **AC-1.2** — Given someone without permission, when …, then it is refused.

## Operations

What someone must be able to do or read, in plain words. How it is served is decided later.

| Operation | Who may | Story |
|---|---|---|
| [e.g. see a customer's appointments] | [role — OPEN if unknown; never invent] | US-1 |

## Screens

"None" if this spec has no screens. Describe what the user sees, not components.

| Screen | Pattern | Who sees it | What it shows and does | Story |
|---|---|---|---|---|
| [name] | [a pattern from `_tsugite/ui/patterns.md`] | [role] | [...] | US-1 |

## Data

- What this spec creates, reads or changes, and which domain owns it: [...]
- Sensitivity (personal, financial, security-relevant): [...]
- Retention: [...] or OPEN

## Exposes and consumes

How the project answers *"what breaks if I change this?"* years from now. Fill it even when
the answer is "nothing".

**Exposes** — what anything outside this domain can see or call:

| What | Kind | Version | Who may use it |
|---|---|---|---|
| — | — | — | — |

**Consumes** — what this spec depends on from elsewhere:

| What | From | Version |
|---|---|---|
| — | — | — |

## Non-functional

- Performance: [...]
- Security and permissions: [...]
- Audit — events to record: [...]
- Accessibility and language: [...]

## Edge cases and errors

Invalid input, empty states, refused access, an external system down, two people editing
at once.

## Out of scope

What this spec deliberately does not do, and where it goes instead.

## Open questions

Each is resolved or explicitly DEFERRED by the owner before this spec is approved. Give
options and a recommendation. Never guess.

- **OQ-1** — [question] · Options: [a / b] · Recommend: [a], because [...]

## Change log

Changes after approval need approval first (`_tsugite/process/workflow.md` § Changing
something already approved).

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
