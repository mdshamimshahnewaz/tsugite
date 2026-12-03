# UI rules — {{PROJECT_NAME}}

**Status:** Draft · **Approved by:** — · **Date:** —

> The rules that keep every screen consistent — the UI's equivalent of the `AR-n` rules in
> `_tsugite/foundation/architecture.md`. The agent cites them by ID in the task digest and
> checks them in `validation.md`.
>
> **How to fill it:** keep, reword or delete the starter rules, add your own. For each,
> say how a breach is caught: an automated check the project writes, or a review by the
> owner. Tsugite ships no UI tests — your project writes them, in its own stack. A rule
> nothing catches will drift; say so honestly. When you are happy, set `Status: Approved`.
>
> Filled example: `_tsugite/examples/ui/rules.md`

---

| ID | Rule | Caught by |
|---|---|---|
| UR-1 | Components use token roles from `_tsugite/ui/tokens.md`, never raw values. | [check / review] |
| UR-2 | Every action's component and variant match its intent in `_tsugite/ui/components.md`. | [check / review] |
| UR-3 | No literal user-visible text; every string comes from `_tsugite/ui/content.md`. | [check / review] |
| UR-4 | Screens use only inventory components; a screen does not define its own. | [check / review] |
| UR-5 | Every screen follows a pattern in `_tsugite/ui/patterns.md`, named in its spec. | [check / review] |
| UR-6 | Every data region has loading, empty, error and no-access states. | [check / review] |
| UR-7 | Every colour role has a value in every theme. | [check / review] |
| UR-8 | Every screen works at the smallest size and in every language `platform.md` lists. | review by the owner |

## What these do not catch

Rules check **structure**, not **meaning**. A screen can follow all of them and still be
wrong. Two things close that gap: tests named after acceptance criteria
(`_tsugite/process/conventions.md` § Test names), and the owner using the screen
themselves, recorded in `validation.md`.

## Adding a rule

When drift gets through, do not add a paragraph — add a rule with a check that would have
caught it.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
