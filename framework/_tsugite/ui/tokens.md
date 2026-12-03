# Design tokens — {{PROJECT_NAME}}

**Status:** Draft · **Approved by:** — · **Date:** —

> Every visual value in the product, by the role it plays. Components use roles, never raw
> values — that single rule is what lets the brand change without touching a component.
>
> **How to fill it:** give each role a name and a value. Names are yours; use whatever your
> UI technology calls them. Values are written once, here. Where they live in code is in
> `_tsugite/ui/platform.md`. When you are happy, set `Status: Approved`.
>
> Filled example: `_tsugite/examples/ui/tokens.md`

---

## How tokens are layered

```
raw value   →   role   →   used by components
#2563EB         primary     the main action
```

Components only ever use a **role**. A brand change edits the values behind the roles;
no component changes.

## Colour roles

| Role | Used for | Light | Dark |
|---|---|---|---|
| [background] | [the page behind everything] | [value] | [value] |
| [surface] | [cards, panels, dialogs] | [value] | [value] |
| [text] | [body text] | [value] | [value] |
| [text-muted] | [secondary text] | [value] | [value] |
| [primary] | [the one main action in a region] | [value] | [value] |
| [danger] | [destructive actions, errors] | [value] | [value] |
| [success] | [confirmation] | [value] | [value] |
| [warning] | [caution] | [value] | [value] |
| [border] | [dividers, outlines] | [value] | [value] |

Every role has a value in every theme `_tsugite/ui/platform.md` lists.

## Spacing

One scale. No other spacing value appears anywhere.

| Step | Value | Typical use |
|---|---|---|
| [1] | [value] | [...] |

## Type

| Role | Size | Weight | Used for |
|---|---|---|---|
| [page-title] | [...] | [...] | [...] |
| [body] | [...] | [...] | [...] |

Font per language: [which font fills each language in `platform.md`. Every language gets
one; none is left to fall back by accident.]

## Shape

| Role | Value | Used for |
|---|---|---|
| [control-radius] | [...] | [buttons, inputs] |
| [surface-radius] | [...] | [cards, dialogs] |

## Density

[One density, or several the user can choose. For each: control height, row height,
spacing between fields.]

## Motion

[Durations and easing by role, or "none". Whether reduced-motion settings are respected.]

## Numbers and dates

One formatter, used everywhere. Screens never format a number or a date themselves.

| What | Format |
|---|---|
| Currency | [e.g. symbol, placement, decimals] |
| Numbers | [grouping, digit set] |
| Date | [one format] |
| Date and time | [...] |
| Relative time | [e.g. "2 hours ago" under a day, absolute after] |

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
