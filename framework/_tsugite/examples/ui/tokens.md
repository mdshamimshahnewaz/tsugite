# Design tokens — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-12

> Example — a filled copy of `_tsugite/ui/tokens.md` for the fictional Clinic Desk project.

---

## How tokens are layered

```
raw value   →   role   →   used by components
#0F766E         primary     the main action
```

Components only ever use a **role**. A brand change edits the values behind the roles;
no component changes.

## Colour roles

| Role | Used for | Light | Dark |
|---|---|---|---|
| background | the page behind everything | #F6F7F9 | #0F1419 |
| surface | cards, panels, dialogs | #FFFFFF | #1A2027 |
| text | body text | #1B2430 | #E6EAEF |
| text-muted | secondary text | #5B6675 | #9AA5B3 |
| primary | the one main action in a region | #0F766E | #2DD4BF |
| danger | destructive actions, errors | #B42318 | #F97066 |
| success | confirmation | #067647 | #47CD89 |
| warning | caution | #B54708 | #FDB022 |
| border | dividers, outlines | #D9DEE5 | #2C343E |

Every role has a value in every theme `_tsugite/ui/platform.md` lists.

## Spacing

One scale. No other spacing value appears anywhere.

| Step | Value | Typical use |
|---|---|---|
| 1 | 4px | icon to its label |
| 2 | 8px | inside a control |
| 3 | 12px | between related fields |
| 4 | 16px | between fields; card padding |
| 6 | 24px | between sections |
| 8 | 32px | page margin on desktop |

## Type

| Role | Size | Weight | Used for |
|---|---|---|---|
| page-title | 24px | 600 | one per screen |
| section-title | 18px | 600 | section headings |
| body | 15px | 400 | everything else |
| small | 13px | 400 | hints, table metadata |

Font per language: English uses Inter; Bengali uses Noto Sans Bengali. Both are bundled
with the app, so nothing depends on fonts installed on the desk computers.

## Shape

| Role | Value | Used for |
|---|---|---|
| control-radius | 6px | buttons, inputs |
| surface-radius | 10px | cards, dialogs |

## Density

One density. Controls are 40px high (44px on phone, so they can be tapped), table rows are
44px, fields sit 16px apart.

## Motion

Dialogs and toasts fade in over 150ms. Nothing else moves. When the device asks for reduced
motion, nothing moves at all.

## Numbers and dates

One formatter, used everywhere. Screens never format a number or a date themselves.

| What | Format |
|---|---|
| Currency | `৳1,250` — taka sign before, no decimals |
| Numbers | Western grouping, Western digits in both languages |
| Date | `14 Jan 2027` (English) · `১৪ জানু ২০২৭` (Bengali) |
| Date and time | `14 Jan 2027, 10:15 am` |
| Relative time | "in 20 minutes" or "2 hours ago" within the clinic day; the date after that |

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| 2026-12-12 | First version, from UI setup | — | Rahima |
