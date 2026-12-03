# Content — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-12

> Example — a filled copy of `_tsugite/ui/content.md` for the fictional Clinic Desk project.

---

## How text reaches a screen

Every user-visible string comes from a translation key; screens contain no literal text.
Strings live in `web/src/i18n/en.json` and `web/src/i18n/bn.json`, one entry per key in each.

Key naming: `<area>.<thing>` — `action.save`, `empty.default`, `patients.title`.

A key is never renamed once shipped — the same reasoning as an ID.

## Voice

| Rule | Yes | No |
|---|---|---|
| Sentence case | `Book appointment` | `Book Appointment` |
| Address the user as "you" | `You can't book for this doctor` | `User is not authorised` |
| Say what to do next | `That slot was just taken. Pick another.` | `Error 409` |
| No blame | `Check the highlighted fields` | `You entered invalid data` |
| No exclamation marks | `Booked` | `Booked!` |

**One verb per action, forever.** Decide here; treat the other word as a bug.

| Action | We say | We never say |
|---|---|---|
| remove a record | Delete | Remove, erase |
| end an appointment in advance | Cancel | Delete |
| put a patient in a slot | Book | Schedule, reserve |

## Standard strings

Every screen uses these rather than inventing a variation.

| Key | English | Bengali |
|---|---|---|
| empty.default | Nothing here yet. | এখানে এখনো কিছু নেই। |
| empty.filtered | Nothing matches this search. | এই খোঁজে কিছু মেলেনি। |
| error.network | Couldn't reach the clinic server. Check the connection and try again. | ক্লিনিকের সার্ভারে পৌঁছানো যায়নি। সংযোগ দেখে আবার চেষ্টা করুন। |
| error.forbidden | You don't have access to this. | এটি দেখার অনুমতি আপনার নেই। |
| confirm.delete | Delete {name}? This can't be undone. | {name} মুছে ফেলবেন? এটি আর ফেরানো যাবে না। |

An empty list and a list filtered to nothing get **different** messages: one needs a
create action, the other needs the filter cleared.

## Languages

A key missing in Bengali shows the English text with a dotted underline in development, so
gaps are seen during work. Rahima reviews every new Bengali string before a spec closes.
Every screen is checked in both languages at 360px; Bengali runs longer, and a layout that
only fits English is broken.

## Adding a string

Add the key here first, then use it.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| 2026-12-12 | First version, from UI setup; Bengali no-access message reworded | — | Rahima |
