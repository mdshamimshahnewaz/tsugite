# One feature, first sentence to closed

A complete track **M** feature in **gated** mode: every message Rahima and Tanvir send,
every file that appears, and everything the checker prints. Then a bug reported a week
later, and one story taken out again six months later.

It is January 2027. Clinic Desk's foundation and UI files are approved, and two specs are
already closed: PTNT-01 (register a patient) and SCHD-01 (doctors' hours and free slots).
Next is the one the desk has been waiting for: booking.

> Track **M**: a mistake here stays inside appointments. It adds one interface of its own and
> uses one Schedules already exposes, but it changes nobody else's contract and adds no
> external system.

---

## 1. Rahima opens the feature

Rahima copies `_tsugite/templates/feature-prompt.md`, fills it in and sends it:

```
/spec appointments "book an appointment"

What:
  Desk staff pick a doctor and a day, see the free slots, and book a registered patient
  into one. They can also move an appointment to another free slot.
Why:
  The paper register lets two people give away the same slot. That has to stop.
Constraints:
  Free slots come from Schedules (D-4). Two desks booking the same slot at the same moment
  must never both succeed.
Out of scope:
  Cancelling. Patients booking themselves. Reminders.
Done when:
  Two of us try to book the same slot at the same time and exactly one of us gets it.
```

**Files written: none.**

---

## 2. The agent drafts — in the conversation only

> `appointments` is a new domain. `tsugite id appointments` suggests a prefix from the
> first four letters:
>
> ```
> APPO-01   (new domain — propose prefix APPO, then create _tsugite/specs/APPO-appointments/)
> ```
>
> `product.md` already pencils in **APPT**, which reads better, so I propose that: this
> spec is **APPT-01**, and a `domain.md` will be created with it.
>
> **Track M.** It consumes `SCHD.free_slots`, which already exists, and exposes two
> operations nobody else uses yet. A mistake stays inside appointments.
>
> **US-1 · book** — As desk staff, I want to book a registered patient into a doctor's free
> slot, so that the caller has a time before they hang up.
> **US-2 · reschedule** — As desk staff, I want to move an appointment to another free slot,
> so that a patient who cannot come keeps their place with the doctor.
>
> **AC-1.1** — Given a free slot, when desk staff book a registered patient into it, then the
> appointment appears on the doctor's day and the slot is no longer free.
> **AC-1.2** — Given a slot another desk booked a moment ago, when desk staff try to book it,
> then they are told it was just taken and nothing is created.
> **AC-1.3** — Given someone without permission to book, when they try, then it is refused.
> **AC-2.1** — Given a future appointment, when desk staff move it to another free slot, then
> the old slot is free again and the new one is taken.
> **AC-2.2** — Given the target slot was just taken, when desk staff move an appointment to
> it, then the appointment is unchanged and they are told why.
> **AC-2.3** — Given an appointment whose time has passed, when anyone tries to move it,
> then it is refused.
>
> **Screens** — the booking form uses the `form` pattern; moving opens a Dialog from the day
> board. Both reuse what `_tsugite/ui/` already has.
>
> **Exposes** `POST /api/v1/appointments` (book), `PUT /api/v1/appointments/{id}/slot`
> (move) — used only by the web app for now. **Consumes** `SCHD.free_slots v1`.
>
> **Open questions**
>
> **OQ-1 — Who may book?** The prompt says desk staff. Doctors sometimes book a follow-up
> themselves at the end of a visit, and the manager can do everything else. I won't guess a
> permission. Options: desk only / desk and doctors / everyone signed in. I'd recommend desk
> only for now — it keeps one place responsible — but it is your rule to set. AC-1.3 depends
> on the answer.
>
> **OQ-2 — The same patient twice in a day with the same doctor.** Refuse, or allow with a
> warning? It happens by mistake when a caller rings twice. I'd recommend refusing and
> showing the existing time.

**Files written: none.** If the draft were wrong there would be nothing to delete.

Note what the agent did not do: it did not decide who may book. A permission is a business
rule, and an unresolved one is raised, never filled in.

---

## 3. Rahima answers and approves

```
OQ-1: desk only. Doctors ask the desk, as they do now.
OQ-2: refuse, and show the time they already have.

SPEC APPROVED. START TASKS.
```

The answers sharpen two criteria: AC-1.3 becomes "a doctor or manager is refused", and a new
**AC-1.4** refuses the same patient with the same doctor on the same day.

---

## 4. The first files appear

```
_tsugite/specs/APPT-appointments/
├─ domain.md
└─ APPT-01-book-appointment/
   ├─ spec.md          Approved
   └─ tasks.md         Ready for approval
```

`spec.md` opens:

```markdown
# APPT-01 · Book an appointment

**Track:** M · **Status:** Approved · **Approved by:** Rahima · **Date:** 2027-01-18
**Constitution:** v1.0
```

`tasks.md` carries the digest — the few new answers that would have been a separate plan
on track L, with the IDs of the rules they rest on:

```markdown
## US-1 · book

- [ ] **T2 — Book endpoint** *(depends on: T1)*
  - **Implements:** `APPT-01-AC1.1`, `AC1.2`, `AC1.3`, `AC1.4`
  - **Digest:**
    - `POST /api/v1/appointments` · body `{ patient_id, doctor_id, starts_at }`
    - `auth.Require("desk")` — doctor and manager get 403 (AR-3, OQ-1)
    - Free slot checked through `schedules.Port.FreeSlots`, never the schedules tables
      (AR-1, AR-2, D-4)
    - Double-booking stopped by a unique constraint on (doctor_id, starts_at); the losing
      insert returns 409 `slot_taken` (AC-1.2, D-1)
    - Errors in the one shape (AR-6); patient name and phone never logged (P5)
  - **Touches:** `api/appointments/booking.go` *(new · `@impl APPT-01-US1`)*,
    `api/appointments/routes.go` *(new · `@impl APPT-01-US1`)*,
    `api/appointments/store.go` *(new · `@impl APPT-01-US1`)*,
    `api/migrations/0007_appointments.sql` *(new)*
  - **Done when:** AC-1.1 to AC-1.4 have passing Go tests
```

And it ends with the table Rahima is expected to read before approving:

```markdown
## This approval also approves

| What | Proposed | Where it lands |
|---|---|---|
| Message when a slot was just taken | "That slot was just taken. Pick another." (`appointments.slot_taken`) | `web/src/i18n/en.json`, `bn.json` |
| Message for a second booking the same day | "Already booked with this doctor at {time}." | `web/src/i18n/en.json`, `bn.json` |
| How far ahead the form shows slots | 14 days | `api/appointments/booking.go` |
```

---

## 5. The tasks are approved — and only the tasks

In this team, tasks are Tanvir's to approve (`_tsugite/foundation/team.md`), but the table
of proposed values is for Rahima too. Rahima changes one row first:

```
CHANGES REQUESTED: show 21 days ahead, not 14. Doctors go on leave for three weeks.
```

The agent updates the row and the task, records it in the change log, and marks the list
ready again. Tanvir reads the digest and approves:

```
TASKS APPROVED
```

The agent records it and **stops**. It writes no code. An agent that starts on
`TASKS APPROVED` is not following the process.

---

## 6. Tanvir authorises the work

```
IMPLEMENT
```

Its own message, always.

Every file carries its story. Go:

```go
// @impl APPT-01-US1   (book)
package appointments

func (h *Handler) Book(w http.ResponseWriter, r *http.Request) { ... }
```

TypeScript:

```tsx
// @impl APPT-01-US1   (book)
export function BookingForm({ doctorId, day }: BookingFormProps) { ... }
```

`store.go` serves both stories, so its file marker names both and the US-2 part is a block:

```go
// @impl APPT-01-US1, APPT-01-US2   (book, reschedule)
package appointments

func (s *Store) Insert(ctx context.Context, a Appointment) error { ... }

// @impl:start APPT-01-US2   (move)
func (s *Store) Move(ctx context.Context, id int64, startsAt time.Time) error { ... }
// @impl:end
```

`web/src/appointments/api.ts` is shared the same way. `routes.go` is different: US-1 created
it, and US-2 only adds one line to it — registering its route. That line is wiring, not
US-2's behaviour, so US-2 is **not** added to the file's marker; the footprint lists it as
`routes.go` (wiring) instead:

```go
// @impl APPT-01-US1
package appointments

func Routes(r chi.Router, h *Handler) {
	r.With(auth.Require("desk")).Post("/api/v1/appointments", h.Book)
	r.With(auth.Require("desk")).Put("/api/v1/appointments/{id}/slot", h.Move)
}
```

Without that rule, a routes file collects every story that ever passed through it, and
removing anything looks like editing everything.

The migration is SQL, so its marker is an SQL comment:

```sql
-- @impl APPT-01-US1
CREATE SCHEMA appointments;
```

Tests carry no marker. Their name is what ties them to a criterion — and through it, to the
story. Go's naming wants `Test` and a capital, so:

```go
func TestAPPT_01_AC1_2_SlotTakenMomentAgoIsRefused(t *testing.T) { ... }
func TestAPPT_01_AC1_3_DoctorAndManagerCannotBook(t *testing.T) { ... }
```

The web tests follow the project's lowercase habit. Case does not matter to the checker:

```tsx
it("appt_01_ac1_2 tells the desk the slot was just taken", async () => { ... });
```

---

## 7. The agent stops at validation

```
_tsugite/specs/APPT-appointments/APPT-01-book-appointment/
├─ spec.md          Approved
├─ tasks.md         Approved
└─ validation.md    Ready for approval
```

**Executed** — the commands, then the results, planned and run reported separately:

```
go test ./appointments/... -v      2027-01-21     laptop, PostgreSQL 17.4
npm test -- appointments           2027-01-21     laptop
```

| AC | Test | Result | Evidence |
|---|---|---|---|
| AC-1.1 | `TestAPPT_01_AC1_1_BookingTakesTheSlot`, `appt_01_ac1_1 …` | Passed | both pass |
| AC-1.2 | `TestAPPT_01_AC1_2_SlotTakenMomentAgoIsRefused` | Passed | 50 concurrent bookings of one slot: 1 created, 49 × 409 |
| AC-1.3 | `TestAPPT_01_AC1_3_DoctorAndManagerCannotBook` | Passed | 403 for both roles |
| AC-1.4 | `TestAPPT_01_AC1_4_SameDoctorSameDayIsRefused` | Passed | |
| AC-2.1 | `TestAPPT_01_AC2_1_MoveFreesTheOldSlot`, `appt_01_ac2_1 …` | Passed | |
| AC-2.2 | `TestAPPT_01_AC2_2_MoveToTakenSlotLeavesItUnchanged` | Passed | |
| AC-2.3 | `TestAPPT_01_AC2_3_PastAppointmentCannotMove` | Passed | |

**Rules**

| Rule | Result | Evidence |
|---|---|---|
| AR-1 | Passed | `TestArch_NoCrossSchemaSQL` |
| AR-2 | Passed | `TestArch_PortsOnly` — slots come from `schedules.Port` |
| AR-3 | Passed | AC-1.3 test |
| AR-6 | Passed | handler tests assert the error shape |
| UR-2, UR-3 | Passed | `npm run lint`, `intents.test.ts` |
| UR-8 | Not executed | for Rahima — see Seen by the owner |

**Footprint** — filled while the files were written:

| Story | Owns | Touches | Migrations | Contract |
|---|---|---|---|---|
| US-1 | `booking.go`, `routes.go`, `BookingForm.tsx`, `0007_appointments.sql` | `store.go`, `api.ts` | `0007_appointments.sql` | `POST /api/v1/appointments` |
| US-2 | `reschedule.go`, `RescheduleDialog.tsx` | `store.go` (block), `api.ts` (block), `routes.go` (wiring) | — | `PUT /api/v1/appointments/{id}/slot` |

The test files are not in it — their names already say which story they belong to.

**Deviations** — one change the tasks never mentioned:

| What changed | Why | Decision |
|---|---|---|
| `web/vite.config.ts` — dev server now proxies `/api` to the local Go service | the booking form could not reach the API from the dev server without it | for Rahima |

**Seen by the owner**

| What | Steps | Result |
|---|---|---|
| Two desks, one slot | Open the day board on two computers, both click the same free slot, both press Book | Not executed |
| Booking on a phone | On a phone at 360px, in Bengali, book a patient for tomorrow | Not executed |

Then the check:

```bash
$ python3 _tsugite/bin/tsugite.py check
3 domains · 3 specs · 6 stories · 16 markers
wrote _tsugite/specs/INDEX.md
no drift
```

---

## 8. Rahima closes it

Before approving, Rahima does the three things no tool can.

**Uses it.** Rahima and Nusrat, the clinic's part-time QA, sit at two desk computers and
press Book on the same 10:30 slot at the same moment. One gets the appointment; the other
sees "That slot was just taken. Pick another." Then a booking on a phone, in Bengali.
Rahima fills in the Result column: `Done — Rahima, 2027-01-22`.

**Decides the deviation.** The Vite proxy is how every developer will run the app, so it
stays — and since it is a lasting choice, it becomes **D-8** in `decisions.md`, CONFIRMED:
"In development, the Vite dev server proxies `/api` to the local Go service."

**The foundation** is already approved.

```
VALIDATION APPROVED
```

The agent closes the spec, runs the check, and the index shows both stories done — closed,
which says nothing about deployment; Clinic Desk deploys when Tanvir copies the binary over:

```bash
$ python3 _tsugite/bin/tsugite.py check
3 domains · 3 specs · 6 stories · 16 markers
wrote _tsugite/specs/INDEX.md
no drift
```

```
| APPT | domain | appointments | — | — | api/appointments/ | — |
| APPT-01 | spec | book-appointment | M | closed | — | — |
| APPT-01-US1 | story | book | — | done | booking.go, routes.go, store.go, +3 | 6 |
| APPT-01-US2 | story | reschedule | — | done | reschedule.go, store.go, RescheduleDialog.tsx, +1 | 4 |
```

And then it suggests — only suggests — what could come next:

> APPT-01 is closed. Each MVP module now has its first spec, but the MVP's "done when" is a
> full clinic day run from Clinic Desk, and there is no screen yet that shows a whole day.
> The `day-board` pattern in `_tsugite/ui/patterns.md` was written for exactly that. I'd
> suggest **APPT-02 · Today**: the day board for desk staff, and today's list for each
> doctor on a phone. Say the word and I'll draft it.

---

## 9. A week later: a bug

A receptionist rings Rahima: a patient with a 9:00 appointment with Dr. Karim could not be
booked with Dr. Ahmed at 17:00 the same day. "Already booked with this doctor at 9:00" — but
it isn't the same doctor.

```
BUG: a patient booked with one doctor can't be booked with a different doctor the same day.
```

> That breaks **AC-1.4** of APPT-01, which refuses a second booking with the *same* doctor
> on the same day. The check in `booking.go` compares patient and day but not the doctor.
>
> Here is a test named for that criterion. It fails today:
>
> ```
> --- FAIL: TestAPPT_01_AC1_4_OtherDoctorSameDayIsAllowed
>     booking_test.go:61: got 409 already_booked_same_day, want 201
> ```
>
> The existing AC-1.4 test passed because it only tried the same doctor twice — it never
> tried a different one. The fix is one condition: add `doctor_id` to the duplicate query.
> Shall I go ahead?

Tanvir approves fixes in this team (`_tsugite/foundation/team.md`), so Tanvir answers:

```
IMPLEMENT
```

> Fixed in `booking.go`; all APPT tests pass, the new one included. Added to
> `validation.md` § Fixes:
>
> | Date | Problem | Criterion | Test | Files | Approved by |
> |---|---|---|---|---|---|
> | 2027-01-29 | Same patient refused with a different doctor on the same day | AC-1.4 | `TestAPPT_01_AC1_4_OtherDoctorSameDayIsAllowed` | `booking.go` | Tanvir |

```bash
$ python3 _tsugite/bin/tsugite.py check
3 domains · 3 specs · 6 stories · 16 markers
wrote _tsugite/specs/INDEX.md
no drift
```

No marker changed — `booking.go` already belonged to US-1. US-1 now has seven tests in the
index instead of six.

---

## 10. Six months later

In July the clinic adopts a new flow: moving and cancelling become one step, in a new spec,
APPT-03. Rahima asks for the old reschedule story to go.

```
Remove APPT-01-US2. APPT-03 replaces it.
```

The agent runs the impact report first:

```bash
$ python3 _tsugite/bin/tsugite.py impact APPT-01-US2
Impact of removing APPT-01-US2  (reschedule)

DELETE — owned exclusively
  api/appointments/reschedule.go
  web/src/appointments/RescheduleDialog.tsx

EDIT — shared with other stories
  api/appointments/store.go   also: APPT-01-US1
  web/src/appointments/api.ts   also: APPT-01-US1

  marked blocks to remove:
    api/appointments/store.go:6
    web/src/appointments/api.ts:4

  wiring lines to remove (from the footprint, not marked in code):
    US-2: `routes.go` (wiring)

TESTS — named for its criteria
  api/appointments/reschedule_test.go  APPT_01_AC2_1
  api/appointments/reschedule_test.go  APPT_01_AC2_2
  api/appointments/reschedule_test.go  APPT_01_AC2_3
  web/src/appointments/RescheduleDialog.test.tsx  appt_01_ac2_1

DECIDE — these cannot be resolved automatically
  US-2 contract: `PUT /api/v1/appointments/{id}/slot`
  · a migration already applied cannot be deleted; removal needs a new forward one
  · a contract in the spec's Exposes table may still have consumers
  · data this story already wrote: delete, keep or archive?

Then: delete and edit as above, delete the tests, and mark the story's heading in spec.md
`— removed <date> · <reason>` (_tsugite/process/workflow.md § Removing something). The ID is retired.
```

Nothing was read but the markers and the footprint. Nobody opened the codebase.

> The wiring line is the route registration in `routes.go`. It carries no marker, so the
> report took it from the footprint — which is why the footprint had to be filled while the
> code was written.
>
> Before I change anything, two things only you can decide:
>
> - **The contract.** `PUT /api/v1/appointments/{id}/slot` is used only by our web app — I
>   checked the Exposes tables of every domain — so it can go. APPT-03 has its own endpoint.
> - **The data.** Moved appointments wrote nothing of their own; the moves just changed
>   `starts_at`. There is nothing to keep or archive.
>
> No migration belongs to US-2. Shall I go ahead?

**Rahima:** Go ahead.

The agent deletes the two files, cuts the two blocks, drops US-2 from the file markers of
the shared files, removes the route line, and deletes the two test files. In `spec.md` the
story's heading stays, marked, and its criteria go; the change log records why:

```markdown
### US-2 · reschedule — removed 2027-07-14 · replaced by APPT-03, which moves and cancels in one step
```

```bash
$ python3 _tsugite/bin/tsugite.py check
3 domains · 3 specs · 5 stories · 12 markers
wrote _tsugite/specs/INDEX.md
no drift
```

The tombstone is in the index — written by the checker, from the spec, not by hand:

```
| APPT-01-US2 | story | reschedule | — | removed 2027-07-14 · replaced by APPT-03, which moves and cancels in one step | — | — |
```

US-2 is retired. If APPT-01 ever gets another story, it is US-3, and anyone who wonders
about the gap reads the line above.

---

## What to take from this

1. **Nothing was written before it was approved.** The spec lived in the conversation until
   `SPEC APPROVED`.
2. **The agent raised the permission instead of guessing it.** OQ-1 is the single habit
   the rest depends on.
3. **`IMPLEMENT` was its own message,** and in between Rahima still caught a wrong default
   (14 days) for the price of one line.
4. **The bug went back to its criterion.** The fix came with a test named for AC-1.4, so
   the criterion is now proved the way it was always meant to be.
5. **The footprint was filled during the work,** which is the only reason step 10 took one
   command — and why the one unmarked wiring line was not forgotten.
6. **The deviation was decided, not absorbed.** A one-line config change is invisible in six
   months unless somebody writes it down.
