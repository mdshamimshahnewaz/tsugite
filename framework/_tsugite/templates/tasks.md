# Tasks — <PREFIX>-<NN> · <spec name>

**Status:** Draft · **Approved by:** — · **Date:** —
**Mode:** gated / headless · **Implementation authorised:** No

> Ordered, checkable tasks. **Approving this list does not authorise implementation** —
> that needs a separate `IMPLEMENT` (or headless mode).
>
> This file is **self-contained**: each task carries a digest of the rules and decisions it
> needs, with their IDs, so implementation does not depend on reading ten other documents.
> A digest, not a copy — the IDs are there so the real rule can be opened if something
> looks wrong.

Marks: `[ ]` pending · `[~]` in progress · `[x]` done · `[!]` blocked, with the reason.
List order is execution order.

---

## US-1 · <slug>

- [ ] **T1 — <title>** *(depends on: none)*
  - **Implements:** `<PREFIX>-<NN>-AC1.1`
  - **Digest:** [the few genuinely new answers — which data, which interface, who may call
    it — and the rules that apply: `AR-n`, `UR-n`, `P-n`, `D-n`]
  - **Touches:** `<path>` *(new · `@impl <PREFIX>-<NN>-US1`)*
  - **Done when:** [concrete, checkable]

- [ ] **T2 — Tests for every criterion of US-1** *(depends on: T1)*
  - **Done when:** each AC has a test named `<PREFIX>_<NN>_AC1_<n>_…` that passes, or is
    deferred with a reason

## Close

- [ ] **T9 — Footprint and validation** *(depends on: everything above)*
  - Footprint filled **from what was actually written**
  - Deviations recorded
  - `tsugite check` clean
  - `validation.md` marked `Ready for approval`

---

## This approval also approves

**Values the agent proposed that the owner never stated** — a name, a wording, a format, a
default, a placeholder. Approving the tasks settles every row; `CHANGES REQUESTED: <what>`
on any of them instead. Leave the table empty when there is nothing — never let one ride
in unlisted.

| What | Proposed | Where it lands |
|---|---|---|
| — | — | — |

---

## Change log

Changes after approval need re-approval and pause implementation.

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
