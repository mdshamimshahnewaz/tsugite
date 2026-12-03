# Product — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-09

> Example — a filled copy of `_tsugite/foundation/product.md` for the fictional Clinic Desk project.

---

## The idea

A four-doctor clinic runs its front desk on a paper register and a shared phone. Patients
wait on hold while the receptionist flips pages to find a free slot, and twice a week two
patients turn up for the same one. Clinic Desk puts patients, doctors' hours and
appointments in one place the whole desk can see at once.

## Who uses it

| Who | What they need from it |
|---|---|
| Desk staff | Find a patient and a free slot while the caller is still on the line |
| Doctors | See today's list on a phone between patients |
| Clinic manager | Set doctors' hours, and later see how full the week was |

## Modules

| Module | What it does | Likely prefix | Phase |
|---|---|---|---|
| Patients | Register a patient once, find them again by name or phone | PTNT | MVP |
| Schedules | Each doctor's weekly hours, leave days, and the free slots that follow | SCHD | MVP |
| Appointments | Book, move and cancel a patient into a doctor's slot | APPT | MVP |
| Reminders | SMS the day before an appointment | NOTF | v1 |
| Billing | Consultation fee at the desk, a printed receipt | BILL | v1 |
| Reports | No-shows, busiest hours, doctor utilisation | RPRT | later |

## Phases

### MVP

The desk stops using the paper register for appointments.

- Modules: Patients, Schedules, Appointments
- Done when: a full clinic day is run from Clinic Desk with the register kept only as a
  backup, and no slot is booked twice.

### v1

- Modules: Reminders, Billing
- Done when: no-shows drop because patients get a reminder, and the desk issues receipts
  from the same screen it books on.

### Later

Reports for the manager. Patients booking themselves from a link. A second branch.

## Not this product

Not a medical record. Clinic Desk never stores diagnoses, prescriptions or test results —
those stay in the doctors' own system. Not a payment gateway either; billing records what
was paid at the desk.

## Open questions

| # | Question | Who decides |
|---|---|---|
| 1 | Should patients ever book themselves? It changes who may create an appointment. | Rahima, after the MVP has run for a month |
| 2 | Which SMS provider? Cost per message decides whether reminders are worth it. | Rahima, when Reminders starts |

## Change log

| Date | Change | Why |
|---|---|---|
| 2026-12-09 | First version, from kickoff | — |
