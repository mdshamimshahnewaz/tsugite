# UI — setting the rules, then building a screen headless

Two sessions. In the first, the day after the kickoff, Rahima and the agent turn a handful
of screenshots into Clinic Desk's six UI files. In the second, weeks later, a screen is
built from those files in **headless** mode — including the one moment the agent had to
stop and ask.

---

## Part 1 — `/ui-setup`, December 2026

### Platform first

**Rahima:**

```
/ui-setup "eight screenshots in the shared drive, Clinic Desk / design 2026-12"
```

> Before the screenshots, the questions they can't answer. I've read
> `_tsugite/foundation/tech-stack.md`, so I know it's a React web app — I won't ask that.
>
> 1. Which screens do people use, and on what? I have "desk computers" and "doctors'
>    phones" from the kickoff. Anything else — a tablet at the door?
> 2. What's the narrowest phone you need to support? Your cheapest staff phone is a good
>    answer.
> 3. English and Bengali both, from day one?
> 4. A dark theme? The screenshots are all light.
> 5. Is there a component library you want, or should we write our own small set?

**Rahima:** Desk computers and phones, nothing else. The cheapest phone is a 360-wide
Android. Both languages from day one. Dark theme yes — the doctors' phones are on dark
mode. And Tanvir says our own components, the screens are simple.

> Then `platform.md` says: desktop browser at 1280 × 720 and phone browser at 360px, React,
> our own components in `web/src/components/ui/`, Lucide icons, English default and Bengali,
> light and dark, WCAG 2.2 AA. Writing our own components is a lasting choice, so I'll
> record it as a decision when you approve.

### Reading the screenshots — once

> I've gone through all eight. Most values are clear. Four are not, and I'd rather ask than
> average them:
>
> 1. **Primary colour.** The old program uses `#0F766E` on its buttons; the pharmacy app
>    uses `#0D9488`. They're close, but they're not the same. Which one?
> 2. **Button corners.** Screenshot 2 looks like 4px, screenshot 5 like 8px — probably two
>    different versions of the old program. I'd propose 6px for controls and 10px for cards,
>    but if you prefer one of the originals, say so.
> 3. **Body text size.** The old program is 13px, which is hard to read on a phone. I'd
>    propose 15px. Too big for the desk?
> 4. **Dark theme.** Nothing to read it from, so I'll propose values with the same roles and
>    check each pair for contrast.

**Rahima:** The darker teal, `#0F766E`. 6 and 10 are fine. 15px, yes — the desk staff
squint at the old one.

### The drafts

> One file at a time. `tokens.md`: nine colour roles in both themes, a six-step spacing
> scale, four type roles, two radii, one density. `components.md`: fourteen components and
> which one each intent gets — Save is always `primary`, Cancel always `ghost`, Delete always
> `danger` with a confirmation. `patterns.md`: the shell with a left sidebar, and four
> patterns — `list`, `form`, `detail`, and a `day-board` for a clinic day, which the
> screenshots of the old program show and nothing generic covers.
>
> `content.md`: Book, not Schedule; Cancel for appointments, Delete for records; the standard
> messages in both languages. Please read the Bengali yourself — I'd rather you correct my
> wording now than a patient read it later.
>
> `rules.md`: eight rules. For each I've asked Tanvir's question — will there really be a
> check? UR-1 to UR-4 and UR-7 get automated checks Tanvir has agreed to write. UR-5 and UR-6
> are review. UR-8 — every screen at 360px and in Bengali — is yours, by hand. I haven't
> claimed a check that won't exist.

**Rahima:** In Bengali, "অনুমতি নেই" sounds rude on its own. Make it "এটি দেখার অনুমতি
আপনার নেই।"

> Changed. Anything else, or shall I write them?

```
DESIGN APPROVED
```

> Written, each with `Status: Approved`: `_tsugite/ui/platform.md`, `_tsugite/ui/tokens.md`,
> `_tsugite/ui/components.md`, `_tsugite/ui/patterns.md`, `_tsugite/ui/content.md`,
> `_tsugite/ui/rules.md`. And **D-7** in `decisions.md`: our own components, not a library.
>
> From now on these files are the reference. I won't look at the screenshots again unless
> you ask for a new extraction.

```bash
$ python3 _tsugite/bin/tsugite.py check
0 domains · 0 specs · 0 stories · 0 markers
wrote _tsugite/specs/INDEX.md
no drift
```

The foundation note from the kickoff is gone: every file the gate needs is approved.

*(The six files as approved: `_tsugite/examples/ui/`.)*

---

## Part 2 — a screen, headless, February 2027

PTNT-01, SCHD-01 and APPT-01 are closed. The desk now wants a proper patient list.

Patients is an existing domain, so the agent asks the checker for the next number:

```
$ python3 _tsugite/bin/tsugite.py id patients
PTNT-02
  (on a team: merge the spec folder to the main branch first, so nobody else takes this number)
```

### The prompt

```
/spec patients "patient list with search"

What:
  A list of all patients, newest first, that desk staff can search by part of a name or a
  phone number. Each row shows the phone number with a way to copy it, because the desk
  copies numbers into the phone app all day.
Why:
  Finding a patient today means typing into the booking form and hoping.
Constraints:
  Doctors must not see the full patient list.
Out of scope:
  Editing patients. Merging duplicates. Export.
Done when:
  A receptionist finds a patient by the last four digits of their phone in a list of
  two thousand, in under a second.
```

### The draft, and one question

> **PTNT-02**, track **M** — a screen and a query inside Patients, no new contract for
> anyone else.
>
> **US-1 · list** · **US-2 · search**
>
> **AC-1.1** newest first, 25 to a page · **AC-1.2** with no patients, the empty state, not an
> empty table · **AC-1.3** a doctor opening the list is refused · **AC-1.4** each row's phone
> number can be copied in one action · **AC-2.1** part of a name matches, any case ·
> **AC-2.2** a search with no results shows the "nothing matches" state and keeps the search
> text · **AC-2.3** the last digits of a phone number match
>
> **Screens** — Patients, pattern `list` (`_tsugite/ui/patterns.md`).
>
> **OQ-1** — The constraint says doctors must not see the list. Should the manager? I'd say
> yes — the manager sees everything else — but it's a permission, so it's yours.

**Rahima:** Yes, the manager too. And I trust this one — go all the way. Tanvir has seen
the spec and is happy to skip the tasks stop.

Tasks and `IMPLEMENT` are Tanvir's gates in this team (`_tsugite/foundation/team.md`), which
is why Rahima checks before giving them up for one spec.

```
SPEC APPROVED. HEADLESS.
```

### What the agent does without stopping

It writes `tasks.md` with `**Mode:** headless`. Before any UI task it follows the UI
playbook, `_tsugite/process/playbooks/ui.md` (the `tsugite-ui` skill in Claude Code): it
reads `_tsugite/ui/platform.md` and `_tsugite/ui/rules.md`, then looks up every choice
instead of making it. The UI task's digest is the result:

```markdown
- [ ] **T4 — Patients screen** *(depends on: T2, T3)*
  - **Implements:** `PTNT-02-AC1.1`, `AC1.2`, `AC1.3`, `AC1.4`, `AC2.2`
  - **Digest:**
    - Pattern `list`: title left, no create action (registration is PTNT-01's form),
      search above the table, state in the URL (`patterns.md`, UR-5)
    - Table `standard`, rows become cards below 640px; SearchField, debounced
      (`components.md`, UR-4)
    - States: Skeleton `row` · EmptyState `default` · EmptyState `filtered` ·
      EmptyState `error` · EmptyState `no-access` (UR-6)
    - Text keys: `patients.title`, `patients.search_label`, `empty.default`,
      `empty.filtered`, `error.forbidden` (`content.md`, UR-3)
    - Token roles only (UR-1); phone shown in the format of `tokens.md` § Numbers and dates
  - **Touches:** `web/src/patients/PatientList.tsx` *(new · `@impl PTNT-02-US1, PTNT-02-US2`,
    search part in a block)*, `web/src/patients/usePatientSearch.ts` *(new · `@impl PTNT-02-US2`)*
  - **Done when:** AC tests pass; `npm run lint` clean
```

### Where headless stops

Halfway through T4 the lookup comes up empty. AC-1.4 needs a way to copy a phone number,
and `_tsugite/ui/components.md` has no intent for "copy a value". The skill is clear: a
missing intent is a gap in the rules, not a licence to improvise. Headless stops for
exactly this.

> I've stopped at T4. AC-1.4 needs a "copy" action on each row, and `components.md` has no
> intent for copying a value, so I don't know which component, variant or feedback the
> project wants. Options:
>
> - **A ghost icon button with the `copy` icon**, last column, and a success toast "Phone
>   number copied". Matches how row actions already look.
> - **Make the number itself a link** that copies on tap. Less to see, but nothing tells
>   the user it can be tapped.
>
> I recommend the first. If you agree, I'll add the intent to `components.md` and the toast
> text to `content.md` — both are approved files, so I need your yes for that too.

**Rahima:** The first. Add them.

> Added to `components.md` § Actions: *Copy a value · `action.copy` · Button · ghost, `icon`
> · `copy` · last column, success toast*. Added `toast.copied_phone` in both languages to
> `content.md`. Each file's change log has a new row:
>
> | Date | Change | Why | Approved by |
> |---|---|---|---|
> | 2027-02-04 | Intent "copy a value" added | PTNT-02 AC-1.4 needs it | Rahima |
>
> (and in `content.md`: `toast.copied_phone` added, same reason). Carrying on.

### The rest, and a mistake the checker caught

The agent finishes the code and the tests, then runs the check before writing validation:

```bash
$ python3 _tsugite/bin/tsugite.py check
3 domains · 4 specs · 8 stories · 21 markers
wrote _tsugite/specs/INDEX.md

1 problem(s):

  web/src/patients/PatientList.test.tsx  ptnt_01_ac1_2  AC-1.2 is not declared in PTNT-01/spec.md
```

A test meant for PTNT-02's AC-1.2 was named `ptnt_01_ac1_2` — the wrong spec. It passed, and
it would have proved nothing the index could see. The agent renames it and checks again:

```bash
$ python3 _tsugite/bin/tsugite.py check
3 domains · 4 specs · 8 stories · 21 markers
wrote _tsugite/specs/INDEX.md
no drift
```

```
| PTNT-02 | spec | patient-list | M | approved | — | — |
| PTNT-02-US1 | story | list | — | building | list.go, PatientList.tsx | 5 |
| PTNT-02-US2 | story | search | — | building | list.go, PatientList.tsx, usePatientSearch.ts | 3 |
```

The test files carry no markers, so they are not in the Files column; the Tests column
counts them by name.

### Validation, ready for Rahima

Headless ends here. `validation.md` is `Ready for approval`, and three tables are waiting.

**Rules** — every `UR-n` the work touched:

| Rule | Result | Evidence |
|---|---|---|
| UR-1 | Passed | `npm run lint` — `check-tokens.ts` clean |
| UR-2 | Passed | `intents.test.ts`, including the new `action.copy` |
| UR-3 | Passed | `i18next/no-literal-string` clean |
| UR-4 | Passed | no imports outside `web/src/components/ui/` |
| UR-5 | Passed | screen follows `list`; reviewed against `patterns.md` |
| UR-6 | Passed | one web test per state |
| UR-8 | Not executed | for Rahima — see below |

**This approval also approves** (in `tasks.md`) — values the agent chose along the way:

| What | Proposed | Where it lands |
|---|---|---|
| Rows per page | 25 | `api/patients/list.go` |
| Copy action and its toast | ghost icon button, "Phone number copied" | `_tsugite/ui/components.md`, `_tsugite/ui/content.md` (approved in conversation) |
| Search label | "Search by name or phone" / "নাম বা ফোন নম্বর দিয়ে খুঁজুন" | `web/src/i18n/en.json`, `bn.json` |

**Seen by the owner**

| What | Steps | Result |
|---|---|---|
| Find by phone | With the demo data loaded, search the last four digits of any patient | Not executed |
| Phone, Bengali, dark | On a 360px phone, Bengali, dark theme: search, copy a number, clear the search | Not executed |
| Doctor refused | Sign in as a doctor, open `/patients` | Not executed |

### Rahima checks it first-hand — and finds one thing

On the phone, in Bengali, the search label is cut off: "নাম বা ফোন নম্বর দি…". The English
fits; the Bengali is longer. That is exactly what UR-8 exists for, and no automated check
would have seen it.

```
CHANGES REQUESTED: the Bengali search label is cut off at 360px. Let it wrap.
```

> The label sat in a single line by design of SearchField. I've let it wrap to two lines
> below 640px, which changes no other screen — SearchField is only used here so far. Tests
> and lint still pass. Ready for another look.

Rahima checks again, fills the three Result cells, and approves:

```
VALIDATION APPROVED
```

```bash
$ python3 _tsugite/bin/tsugite.py check
3 domains · 4 specs · 8 stories · 21 markers
wrote _tsugite/specs/INDEX.md
no drift
```

```
| PTNT-02 | spec | patient-list | M | closed | — | — |
| PTNT-02-US1 | story | list | — | done | list.go, PatientList.tsx | 5 |
| PTNT-02-US2 | story | search | — | done | list.go, PatientList.tsx, usePatientSearch.ts | 3 |
```

---

## What to take from this

1. **The screenshots were read once.** Every ambiguous value became a question, and the
   answers became files. After `DESIGN APPROVED`, nothing was re-interpreted.
2. **The agent looked things up instead of deciding them.** The digest names a pattern,
   components, variants, keys and rules — there was nothing left to improvise.
3. **Headless stopped where it should.** A missing intent is a gap in the rules, and a gap
   in approved rules is the owner's to close.
4. **The checker caught what a passing test hid** — a criterion named for the wrong spec.
5. **The last check was a person on a phone.** The cut-off Bengali label is the kind of thing
   only someone looking at the screen will ever see.
