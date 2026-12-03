# Components — {{PROJECT_NAME}}

**Status:** Draft · **Approved by:** — · **Date:** —

> The components screens are built from, and — the part that matters — **which one to use
> for which intent**. An inventory says a button has variants; it does not say which
> variant a Save button gets. Left open, that becomes a fresh judgement on every screen,
> and judgement does not repeat. This file removes the judgement: the agent looks up, it
> does not decide.
>
> **How to fill it:** list your components with the names your code uses. Then fill the
> intent tables. An intent not listed here is a gap to raise with the owner, never a
> licence to improvise. When you are happy, set `Status: Approved`.
>
> Filled example: `_tsugite/examples/ui/components.md`

---

## Inventory

| Component | Variants | Where in code | Notes |
|---|---|---|---|
| [name] | [variants] | [path] | [...] |

A screen uses these and nothing else. A new shared component needs the owner's approval in
the spec or plan that needs it.

## Actions

| Intent | Text key | Component | Variant | Icon | Placement |
|---|---|---|---|---|---|
| Submit a form | [key] | [component] | [variant] | [icon or —] | [where] |
| Create something new | [key] | [...] | [...] | [...] | [...] |
| Cancel, go back | [key] | [...] | [...] | [...] | [...] |
| Delete, remove | [key] | [...] | [...] | [...] | always with a confirmation |
| Secondary action | [key] | [...] | [...] | [...] | [...] |

**One primary action per region.** If two actions both want to be primary, one of them is
not.

## Choosing and entering

| Intent | Component | Rule |
|---|---|---|
| One of a few options | [...] | [e.g. all options visible] |
| One of many options | [...] | [e.g. searchable past N] |
| On / off | [...] | [applies immediately, or needs Save?] |
| Several from a list | [...] | [...] |
| Free text | [...] | [...] |
| A date / a range | [...] | [...] |
| A number with a unit | [...] | [the unit is always shown] |
| Search within a screen | [...] | [...] |

## Feedback

| Intent | Component | Rule |
|---|---|---|
| Action succeeded | [...] | [...] |
| Action failed | [...] | [says what to do next] |
| Confirm something destructive | [...] | [names the thing being removed] |
| Loading | [...] | [...] |
| Nothing to show | [...] | [text from `_tsugite/ui/content.md`] |
| No permission | [...] | [never a blank screen] |

## Icons

One icon per intent, everywhere.

| Intent | Icon |
|---|---|
| [edit] | [...] |

Icons never appear without a text label or an accessible name.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
