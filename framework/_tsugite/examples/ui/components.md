# Components — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-12

> Example — a filled copy of `_tsugite/ui/components.md` for the fictional Clinic Desk project.

---

## Inventory

| Component | Variants | Where in code | Notes |
|---|---|---|---|
| Button | primary, secondary, ghost, danger · sizes `md`, `icon` | `web/src/components/ui/Button.tsx` | `icon` size needs an accessible name |
| TextField | — | `web/src/components/ui/TextField.tsx` | label above, message below |
| SearchField | — | `web/src/components/ui/SearchField.tsx` | debounced 300ms |
| Select | — | `web/src/components/ui/Select.tsx` | searchable past 10 options |
| RadioGroup | — | `web/src/components/ui/RadioGroup.tsx` | |
| Switch | — | `web/src/components/ui/Switch.tsx` | |
| DateField | single, range | `web/src/components/ui/DateField.tsx` | |
| Table | standard, compact | `web/src/components/ui/Table.tsx` | becomes a card list below 640px |
| Dialog | — | `web/src/components/ui/Dialog.tsx` | |
| ConfirmDialog | — | `web/src/components/ui/ConfirmDialog.tsx` | confirm button is `danger` |
| Toast | success, error | `web/src/components/ui/Toast.tsx` | |
| Skeleton | row, block | `web/src/components/ui/Skeleton.tsx` | |
| EmptyState | default, filtered, no-access, error | `web/src/components/ui/EmptyState.tsx` | |
| Badge | neutral, success, warning, danger | `web/src/components/ui/Badge.tsx` | |

A screen uses these and nothing else. A new shared component needs the owner's approval in
the spec or plan that needs it.

## Actions

| Intent | Text key | Component | Variant | Icon | Placement |
|---|---|---|---|---|---|
| Submit a form | `action.save` | Button | primary | — | form footer, right |
| Create something new | `action.create` | Button | primary | `plus` | page header, right |
| Cancel, go back | `action.cancel` | Button | ghost | — | left of the primary |
| Delete, remove | `action.delete` | Button | danger | `trash-2` | always with a confirmation |
| Secondary action | `action.*` | Button | secondary | — | beside the primary |
| Edit a row | `action.edit` | Button | ghost, `icon` | `pencil` | last column |
| Book an appointment | `action.book` | Button | primary | `calendar-plus` | form footer, right; row action on a free slot |

**One primary action per region.** If two actions both want to be primary, one of them is
not.

## Choosing and entering

| Intent | Component | Rule |
|---|---|---|
| One of a few options | RadioGroup | up to 3 options, all visible |
| One of many options | Select | 4 or more; searchable past 10 |
| On / off | Switch | applies immediately, with a toast; no Save |
| Several from a list | Checkbox list inside a Dialog | |
| Free text | TextField | |
| A date / a range | DateField | a range is one control, never two |
| A number with a unit | TextField with a suffix | the unit is always shown |
| Search within a screen | SearchField | updates the URL so a search survives refresh |

## Feedback

| Intent | Component | Rule |
|---|---|---|
| Action succeeded | Toast, success | short, disappears after 4 seconds |
| Action failed | Toast, error | says what to do next |
| Confirm something destructive | ConfirmDialog | names the thing being removed |
| Loading | Skeleton | the shape of what is coming; never a spinner over the page |
| Nothing to show | EmptyState, default or filtered | text from `_tsugite/ui/content.md` |
| No permission | EmptyState, no-access | never a blank screen, never "not found" |

## Icons

One icon per intent, everywhere.

| Intent | Icon |
|---|---|
| edit | `pencil` |
| delete | `trash-2` |
| create | `plus` |
| book | `calendar-plus` |
| search | `search` |
| filter | `filter` |
| close | `x` |
| more actions | `ellipsis-vertical` |

Icons never appear without a text label or an accessible name.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| 2026-12-12 | First version, from UI setup | — | Rahima |
