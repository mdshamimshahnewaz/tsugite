# Plan — <PREFIX>-<NN> · <spec name>

**Status:** Draft · **Approved by:** — · **Date:** —

> **Track L only.** On S and M the few new answers go into the task digest instead. If you
> are reaching for this file on an M, ask whether the work is really an L: a new domain, an
> external system, or a contract others will call.
>
> HOW the approved spec will be built. Every choice traces to a spec item and stays inside
> `_tsugite/foundation/architecture.md`. Sections that do not apply: write "None" — do not
> delete the heading.

---

## Covers

Source: `spec.md` · Stories: [US-1, US-2 …]

## Design

Where this fits: which domain owns it, which parts of the architecture it touches, which
`AR-n` rules apply. A plan that needs to bend a rule stops and raises it.

## Data

What is stored, its shape, which domain owns it. Other domains that need it, and the
interface they use. Migrations this creates — they go in the footprint, and cannot be undone
by deleting them.

## Interfaces

One block per operation another part of the system — or another system — calls. These are
the spec's Exposes entries made concrete.

```
<operation name>
  Purpose : [...]   (AC-x.x)
  Caller  : [who may call it]
  Input   : [fields, validation]
  Output  : [fields]
  Errors  : [each failure, and when it happens]
```

## Security

Who may do each operation and where that is decided. Where invariants are enforced. What
must never appear in logs, responses or documents. What is audited.

## External systems

For each: how it is reached, what happens when it is unavailable, how it is configured.
"None" if none.

## Screens

"None" if no screens. For each: its pattern, the components it uses, its states, and any
new shared component, pattern or string — **each of those needs the owner's approval
here**. Rules: `_tsugite/ui/`.

## Choices and trade-offs

| Choice | Options | Chosen | Status | Why |
|---|---|---|---|---|
| P-1 [...] | [...] | [...] | PROPOSED | [...] |

A rejection whose reason will outlive this spec becomes a `D-n` in
`_tsugite/foundation/decisions.md`. New dependencies, with exact versions, or "None":

## Traceability

| Spec item | Plan section |
|---|---|
| AC-1.1 | Data, Interfaces |

## Testing

Which kind of test proves each criterion, named per `_tsugite/process/conventions.md`
§ Test names. What can only be checked by hand, and why.

## Risks

| Risk | Mitigation |
|---|---|
| — | — |

## Constitution check

Every principle currently in `_tsugite/foundation/constitution.md` — not a fixed list.

| Principle | Complies? | Notes |
|---|---|---|
| P1 | | |

## Change log

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
