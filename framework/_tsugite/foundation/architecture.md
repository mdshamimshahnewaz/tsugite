# Architecture — {{PROJECT_NAME}}

**Status:** Draft · **Approved by:** — · **Date:** —

> How this system is built, and the rules that keep it that way. The agent reads this
> before every plan and every task, and cites the `AR-n` rules by ID in the task digest.
>
> **How to fill it:** describe the shape in words and one diagram; name the parts and what
> each owns; then write the rules. Each rule gets an ID, one sentence, and how a breach is
> caught — a test, a lint rule, or a review. A rule nothing catches will be broken; say so
> honestly if that is the case. When you are happy, set `Status: Approved`.
>
> What is *installed* goes in `_tsugite/foundation/tech-stack.md`, not here. Why a choice
> was made goes in `_tsugite/foundation/decisions.md`.
>
> Filled example: `_tsugite/examples/foundation/architecture.md`

---

## Shape

[One paragraph and one diagram. What runs where, and how the parts talk to each other.]

```
[ part ]  →  [ part ]  →  [ part ]
```

## Parts

| Part | Owns | Talks to | Never does |
|---|---|---|---|
| [name] | [its data, its decisions] | [which parts, how] | [the tempting shortcut that is forbidden] |

## Modules and boundaries

A module is a domain (`_tsugite/specs/<PREFIX>-<domain>/`). Say how modules are separated
and how one may use another.

[e.g. "Each module owns its data. Another module reaches it only through the interface the
owning module lists in its domain.md Exposes table."]

## Rules

| ID | Rule | Caught by |
|---|---|---|
| AR-1 | [one sentence] | [test name / lint rule / review] |

## Errors, security and configuration

[Where authorisation is decided. The one shape errors take. How configuration and secrets
reach the code.]

## Testing

[What kinds of tests exist, where they live, and which kind each acceptance criterion
usually gets.]

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
