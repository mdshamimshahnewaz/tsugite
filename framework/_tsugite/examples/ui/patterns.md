# Screen patterns — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-12

> Example — a filled copy of `_tsugite/ui/patterns.md` for the fictional Clinic Desk project.

---

## The shell

The frame around every screen: navigation, header, where the user is told where they are.

```
┌────────────┬──────────────────────────────────────────┐
│ Clinic Desk│  Patients › Rina Akter        [account ▾] │
│            ├──────────────────────────────────────────┤
│ Today      │                                          │
│ Patients   │  screen content                          │
│ Schedules  │                                          │
│            │                                          │
└────────────┴──────────────────────────────────────────┘
```

| Decision | This project |
|---|---|
| Navigation | Left sidebar, one level, one entry per module |
| Where the user is | Breadcrumb in the top bar |
| Account and settings | Account menu, top right |
| Theme and language switch | Inside the account menu |
| Small screens | Below 640px the sidebar becomes a menu button in the top bar |

The shell owns navigation and the frame. Page titles, page actions and filters belong to
the screen's pattern.

## Navigation entries

| Order | Text key | Goes to | Who sees it | Module |
|---|---|---|---|---|
| 1 | `nav.today` | `/` | desk, doctor, manager | APPT |
| 2 | `nav.patients` | `/patients` | desk, manager | PTNT |
| 3 | `nav.schedules` | `/schedules` | manager | SCHD |

An entry the user cannot use is hidden, not shown disabled.

## Patterns

One section per kind of screen. Most products need four or five.

### list

Records to scan, search and act on. The most common screen.

```
┌──────────────────────────────────────────┐
│ Title                          [+ New]   │
│ [search            ] [filter ▾]          │
│ ┌──────────────────────────────────────┐ │
│ │ Col        Col        Col       ⋮    │ │
│ └──────────────────────────────────────┘ │
│ 1–25 of 312                    ‹ 1 2 › │
└──────────────────────────────────────────┘
```

- The create action sits in the header, right. Row actions sit in the last column.
- Search and filter state live in the URL.
- Below 640px rows become cards: the first column is the card title.
- States: loading → Skeleton rows · empty → EmptyState default · nothing matches →
  EmptyState filtered · error → EmptyState error · no access → EmptyState no-access

### form

Create or edit one thing.

- Label above every field; the required mark is on the label.
- One column, in the order the spec lists the fields.
- Save and Cancel in the footer, right; Save is disabled while saving.
- Server errors appear under their field; anything that belongs to no field goes to a toast.
- States: loading → Skeleton block · error → EmptyState error · no access → EmptyState no-access

### detail

One record, read-mostly.

- Back link, top left, to the list it came from.
- Main fields left, status and metadata right; stacked below 640px.
- Destructive actions live under the ⋮ menu, never beside the primary action.
- States: as form.

### day-board

One clinic day: doctors as columns, slots as rows.

- The date picker sits in the header; today is the default.
- A free slot shows `action.book` on hover or tap; a taken slot shows the patient's name.
- Below 640px only one doctor's column is shown, with a doctor picker above it.
- States: loading → Skeleton block · empty (doctor not working) → EmptyState default ·
  error → EmptyState error · no access → EmptyState no-access

## States every data region needs

Loading, empty, error and no access — each region separately, so one slow source does not
blank the screen. Which component shows each state is in `_tsugite/ui/components.md`; the
words are in `_tsugite/ui/content.md`.

## Adding a pattern

Say which existing pattern the new screen is *not*, and why that one cannot stretch. A new
pattern needs the owner's approval in the spec or plan that needs it.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| 2026-12-12 | First version, from UI setup | — | Rahima |
