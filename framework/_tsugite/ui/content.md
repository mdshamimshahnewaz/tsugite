# Content — {{PROJECT_NAME}}

**Status:** Draft · **Approved by:** — · **Date:** —

> What the product says, and how. Most "typos" are the same thing called two names —
> Delete here, Remove there. The fix is not proofreading; it is **one place where each
> string lives**.
>
> **How to fill it:** choose how text reaches screens, set the voice, fill the standard
> strings. Domain words come from `_tsugite/foundation/glossary.md` — they are not
> repeated here. When you are happy, set `Status: Approved`.
>
> Filled example: `_tsugite/examples/ui/content.md`

---

## How text reaches a screen

[e.g. "Every user-visible string comes from a translation key; screens contain no literal
text." Say where the strings are stored in code.]

Key naming: [scheme, e.g. `<area>.<thing>`: `action.save`, `empty.default`]

A key is never renamed once shipped — the same reasoning as an ID.

## Voice

| Rule | Yes | No |
|---|---|---|
| [e.g. sentence case] | [...] | [...] |
| [e.g. address the user as "you"] | [...] | [...] |
| [e.g. say what to do next] | [...] | [...] |
| [e.g. no blame] | [...] | [...] |

**One verb per action, forever.** Decide here; treat the other word as a bug.

| Action | We say | We never say |
|---|---|---|
| [remove a record] | [...] | [...] |

## Standard strings

Every screen uses these rather than inventing a variation.

| Key | [language 1] | [language 2] |
|---|---|---|
| [empty.default] | [...] | [...] |
| [empty.filtered] | [...] | [...] |
| [error.network] | [...] | [...] |
| [error.forbidden] | [...] | [...] |
| [confirm.delete] | [...] | [...] |

An empty list and a list filtered to nothing get **different** messages: one needs a
create action, the other needs the filter cleared.

## Languages

[Rules for each language in `_tsugite/ui/platform.md`: what happens when a string is
missing, who translates, whether layout is checked in every language.]

## Adding a string

Add the key here first, then use it.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
