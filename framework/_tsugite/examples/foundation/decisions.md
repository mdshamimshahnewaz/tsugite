# Decisions — Clinic Desk

> Example — a filled copy of `_tsugite/foundation/decisions.md` for the fictional Clinic Desk project.

---

## CONFIRMED

| ID | Decision | Date | Source |
|---|---|---|---|
| D-1 | PostgreSQL, not SQLite. Three desk computers and the doctors' phones write at the same time, and double-booking must be stopped by the database, not by luck. | 2026-12-10 | kickoff |
| D-2 | Staff sign in with username and password and an HTTP-only session cookie. Rejected: one-time codes by SMS (every sign-in would cost money and fail when the connection drops); Google sign-in (two of the desk staff have no Google account). | 2026-12-10 | kickoff |
| D-3 | One Go service with a package per module, not separate services. Four doctors and one server do not need network calls between modules. Revisit only with a second branch. | 2026-12-10 | kickoff |
| D-4 | Free slots belong to Schedules (SCHD), because Schedules owns doctors' hours. Appointments consumes `SCHD.free_slots`; it does not compute slots itself. | 2026-12-10 | kickoff |
| D-7 | The clinic's own components, not a third-party component library. The screens are few and plain, and a library would be the largest dependency in the web app. | 2026-12-12 | `/ui-setup` |

## PROPOSED — waiting for the owner

| ID | Decision | Date | Source |
|---|---|---|---|

## OPEN — needs an owner decision

An agent must not depend on one of these without saying so.

| ID | Question | Options | Raised |
|---|---|---|---|
| D-5 | May patients book themselves from a link? | No / later, with a separate patient sign-in | 2026-12-09, product.md |

## DEFERRED

| ID | Item | Why deferred | Revisit when |
|---|---|---|---|
| D-6 | Which SMS provider for reminders | Nothing needs SMS until Reminders (NOTF) starts | NOTF-01 is specified |
