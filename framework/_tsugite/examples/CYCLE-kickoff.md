# Kickoff — from an idea to the first spec

Rahima manages a clinic with four doctors and wants the front desk off its paper
register. Tanvir, a developer in the family, has offered to build it. Neither has decided
anything yet. This is the whole kickoff session, in Claude Code, two evenings in December
2026. Tsugite was installed into an empty repository first.

Long answers are shortened where marked; nothing that matters is left out.

---

## 1. The idea, before any technology

**Rahima:**

```
/kickoff "an appointment desk for my clinic"
```

> Before anything about how to build it, I'd like to understand the desk as it is today.
> Three questions to start:
>
> 1. Who works the desk, and how many of them at the same time?
> 2. Walk me through what happens when a patient phones for an appointment.
> 3. What goes wrong most often?

**Rahima:** Two or three people at the desk in the morning, one in the evening. A patient
calls, the receptionist opens the register to that doctor's page, finds a gap, writes the
name in pencil. What goes wrong: the register is in one place, so two people on two phones
both give away the 10:30 slot. It happens about twice a week. Also the doctors keep asking
the desk who is next.

> That helps. So the real problem is three people sharing one physical book, and the doctors
> being cut off from it. A few more, then I'll write something back for you to correct:
>
> 4. Do the doctors want to see their list somewhere other than the desk — on a phone, say?
> 5. Should patients ever book themselves, or does every booking go through the desk?
> 6. Does anything else happen at the desk that is tied to an appointment — payment,
>    medical notes, reminders?

**Rahima:** Yes, the doctors would look on their phones between patients. Patients booking
themselves — maybe one day, not now. Fees are paid at the desk and a printed receipt would
be nice. Medical notes, no: the doctors have their own system and I don't want to touch it.
Reminders would be lovely; we get a lot of no-shows. And the internet drops most
afternoons, so whatever we build can't depend on it.

> Here is what I heard. Tell me where it's wrong.
>
> The desk needs one shared, live view of every doctor's free and taken slots, so two
> people can never give away the same one. Doctors need today's list on a phone. Fees and
> reminders matter but come second. Medical records are out entirely. And it has to keep
> working with no internet, which means it runs on something inside the clinic.

**Rahima:** That's it.

---

## 2. The product overview

> Here is a draft of `_tsugite/foundation/product.md`. Everything in it is tentative —
> it is a map, not a promise, and nothing gets built from it until there is a spec.
>
> **The idea.** A four-doctor clinic runs its front desk on a paper register… *(as in
> `_tsugite/examples/foundation/product.md`)*
>
> **Modules**
>
> | Module | What it does | Likely prefix | Phase |
> |---|---|---|---|
> | Patients | Register once, find again by name or phone | PTNT | MVP |
> | Schedules | Doctors' weekly hours, leave, and the free slots that follow | SCHD | MVP |
> | Appointments | Book, move and cancel | APPT | MVP |
> | Reminders | SMS the day before | NOTF | v1 |
> | Billing | Fee at the desk, printed receipt | BILL | v1 |
> | Reports | No-shows, busy hours | RPRT | later |
>
> **MVP — done when** a full clinic day runs from Clinic Desk with the register kept only
> as a backup, and no slot is booked twice.
>
> **Open questions:** whether patients ever book themselves; which SMS provider.
>
> My recommendation for the MVP is those first three modules and nothing else. They are the
> smallest set that removes the double-booking, which is the problem you came with.

**Rahima:** Could reminders go in the MVP? The no-shows really hurt.

> They could, but I'd keep them in v1, for two reasons. Reminders need an SMS provider, and
> we don't know yet what it costs per message — that's an open question you'd have to
> answer first. And the MVP's "done when" doesn't need them: you can run a full day without
> reminders, you can't run one without booking. Once the desk is off paper, reminders are a
> small, separate piece of work. Your call.

**Rahima:** Fine, v1.

```
PRODUCT APPROVED
```

> Written: `_tsugite/foundation/product.md`, `Status: Approved`. Next, the foundation —
> I'll take it one file at a time and ask before choosing anything.

---

## 3. The foundation, one file at a time

### Tech stack

> Some questions before I propose anything:
>
> 1. Tanvir — which languages is Tanvir comfortable maintaining for years?
> 2. Where would it run? You said it must work without internet, so I'm assuming a machine
>    in the clinic. Is there one?
> 3. Any limits on that machine — operating system, can it run containers?

**Rahima:** Tanvir writes Go at work and knows some React. There's a small Ubuntu server in
the back office that runs the printer. Tanvir says no containers on it — too much to manage.

> Then I'd propose a Go service and a React web app, both on that server, opened in the
> browser on the desk computers and the doctors' phones. That plays to what Tanvir knows,
> and a browser app needs nothing installed on the desk machines.
>
> One real choice to make: **the database.**
>
> - **SQLite** — a single file, nothing to run. But it handles one writer at a time, and you
>   have three desks and four phones writing at once.
> - **PostgreSQL** — a service to keep running, but many writers at once, and it can refuse
>   a second booking of the same slot with a constraint, so double-booking is stopped by the
>   database itself rather than by careful code.
>
> I recommend PostgreSQL. Double-booking is the problem you came here to fix; I'd rather the
> database guaranteed it than our code.

**Rahima:** PostgreSQL.

> And **how staff sign in** — this decides a lot later, so I won't guess it:
>
> - **Username and password**, with a session cookie. Works offline, costs nothing.
> - **A one-time code by SMS.** No passwords to forget, but every sign-in costs money and
>   fails when the connection drops.
> - **Google sign-in.** Easy if everyone has an account.
>
> I'd recommend username and password, mainly because of the afternoon outages.

**Rahima:** Two of the desk staff don't even have Google. Password.

> Drafted `tech-stack.md` with the exact versions Tanvir will install, the commands, and a
> First run of five steps — copying `.env`, creating the database, migrating, installing
> the web packages, seeding demo data. *(Full file: `_tsugite/examples/foundation/tech-stack.md`.)*
> Tanvir should check every command runs before you approve it: I run them without asking.

### Architecture

> One service, one web app, one PostgreSQL database with a schema per module. Each module
> owns its tables outright and lets others in only through a small interface.
>
> One boundary I need you to decide, because it shapes the next two modules: **who owns the
> free slots?**
>
> - **Schedules owns them.** Schedules already knows each doctor's hours and leave days, so
>   it works out what is free. Appointments asks Schedules for free slots and books into one.
> - **Appointments owns them.** Appointments would read the doctors' hours and work out the
>   slots itself.
>
> I recommend Schedules. Free slots follow from hours; if Appointments computed them, the
> rules about hours would live in two modules, and the day a doctor's hours change, one of
> them would be wrong.

**Rahima:** Schedules, then.

> One more piece that belongs to no feature: the server itself, sign-in, logging,
> configuration, the migration runner. I'd give it a **platform domain** of its own, prefix
> **CORE**, with its own specs. Otherwise sign-in ends up "belonging" to whichever feature
> needed it first, and removing that feature one day would mean editing the plumbing.

**Rahima:** Makes sense. CORE.

> Drafted `architecture.md`: the shape, what each part owns and must never do, the CORE
> platform domain, and six rules,
> each with what catches it. Two are caught by tests Tanvir will write in
> `api/internal/archtest`; one, about time zones, only by review — I've written that down
> rather than pretend a test exists. *(Full file: `_tsugite/examples/foundation/architecture.md`.)*

### Constitution

> I've kept the seven starter principles. Two suggestions:
>
> - In **P5**, add that patient names and phone numbers never appear in logs. It's the kind
>   of thing that leaks quietly.
> - A new **P8 · The desk never waits on the system**: anything done while a caller is on
>   the line answers in under a second. You described the desk under pressure; this makes
>   that a rule we can test.
>
> And the mission, in your words from earlier: *"lets a small clinic's front desk book, find
> and move appointments in seconds, so patients are not left on hold and no slot is ever
> given to two people."*

**Rahima:** Yes to both. Keep the mission.

### Glossary

> You've used "appointment" and "visit" — are they the same thing?

**Rahima:** No. An appointment is the booking. A visit is when they actually come. If they
don't come, it's a no-show.

> Then I'll keep those apart everywhere, and "cancel" (before the time) apart from
> "delete". *(Full file: `_tsugite/examples/foundation/glossary.md`.)*

### Decisions

> Everything you chose tonight, with the options you rejected so nobody re-argues them in a
> year: D-1 PostgreSQL over SQLite, D-2 password sign-in over SMS and Google, D-3 one service
> rather than several, D-4 free slots belong to Schedules. D-5 is open — patients booking
> themselves — and D-6 is deferred: the SMS provider, to revisit when Reminders starts.
> Nothing is left under PROPOSED.

### Team

> Last one, and only because more than one person will approve things. Who should approve
> what? My suggestion, from what you've told me:
>
> - **Rahima** approves the product, the foundation, the UI rules, every spec and every
>   validation — the decisions about what the clinic gets.
> - **Tanvir** approves plans and tasks, and says `IMPLEMENT` — the decisions about how it is
>   built.
> - **Nusrat**, who does QA two days a week, runs the "Seen by the owner" checks with Rahima
>   before a validation is approved.
>
> And since you'll work through pull requests, the review on the pull request is the record
> of each approval.

**Rahima:** Yes. Tanvir reviews code, I review specs.

> Drafted `team.md` that way. *(Full file: `_tsugite/examples/foundation/team.md`.)*

**Rahima:**

```
FOUNDATION APPROVED
```

> Written, each with `Status: Approved`:
>
> - `_tsugite/foundation/tech-stack.md`
> - `_tsugite/foundation/architecture.md`
> - `_tsugite/foundation/constitution.md`
> - `_tsugite/foundation/glossary.md`
> - `_tsugite/foundation/decisions.md`
>
> And `_tsugite/foundation/team.md`, which is a reference and carries no status.

---

## 4. Screens are next

> Clinic Desk has screens, so the next step is `/ui-setup`. It settles where the screens
> run, the components, the layouts and the wording, so every screen is built the same way.
> You mentioned screenshots of the old program and a pharmacy app you like — bring those.

---

## 5. Where it stands

```bash
$ python3 _tsugite/bin/tsugite.py check
0 domains · 0 specs · 0 stories · 0 markers
wrote _tsugite/specs/INDEX.md
note: foundation not approved yet (6 item(s)) — no spec can close until it is
no drift
```

> The six open items are the six files in `_tsugite/ui/`, still drafts. Specs can be written
> and built meanwhile; none can close until the UI setup is approved.
>
> When you want to start, I'd suggest **Patients** first — appointments need a patient to
> book, so everything else in the MVP depends on it. Here is a feature prompt you can edit
> and send:
>
> ```
> /spec patients "register a patient"
>
> What:
>   Desk staff register a new patient with name, phone and year of birth, and find them
>   again later by part of the name or the phone number.
> Why:
>   Every appointment needs a patient, and today the same patient is written down three
>   different ways.
> Constraints:
>   Phone numbers are unique per patient. No medical information is stored.
> Out of scope:
>   Patients registering themselves. Merging duplicates already on paper.
> Done when:
>   A receptionist registers a caller and finds them again by their last four phone digits.
> ```
>
> I won't start it until you send it.

**Rahima:** UI setup first. Tomorrow.

*(The UI setup is in `_tsugite/examples/CYCLE-ui.md`.)*

---

## What to take from this

1. **The agent asked about the desk before it said a word about technology.** The product
   overview came out of how the clinic works, not out of a stack.
2. **Every real choice came with options, a recommendation and a reason** — the database,
   sign-in, who owns free slots. Rahima decided each; none was taken quietly.
3. **Nothing was written before its gate.** `PRODUCT APPROVED` wrote one file;
   `FOUNDATION APPROVED` wrote six.
4. **The product overview stayed a map.** When it was over, the agent suggested a first
   spec and stopped.
