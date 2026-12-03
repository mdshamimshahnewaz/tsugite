# Workflow — {{PROJECT_NAME}}

> How work moves from an idea to closed, verified code. This is Tsugite's own process: it
> is the same in every project, and you rarely edit it.
> Identifiers, markers and test names: `_tsugite/process/conventions.md`.

---

## The shape

```
Idea  →  Spec  →  Plan  →  Tasks  →  Implement  →  Validate
```

- **Idea.** For the whole project, `_tsugite/foundation/product.md` (written with
  `/kickoff`). For one feature, the filled `_tsugite/templates/feature-prompt.md`.
- **Spec.** What is built and why: stories, acceptance criteria, what it exposes. No
  technical solution.
- **Plan.** How it will be built. A separate `plan.md` on track L only (see Tracks).
- **Tasks.** Ordered, checkable steps, each carrying the rules it needs.
- **Implement.** Code with markers, tests named after criteria, the footprint filled as
  files are written.
- **Validate.** Evidence that each criterion holds, and the owner's sign-off.

Each stage ends at a **gate**: the agent stops, the owner decides. The agent never approves
its own work, never marks anything `Approved`, and never starts the next stage on its own —
except in headless mode, which the owner switches on explicitly (see Modes).

---

## Tracks: S, M, L

The track is decided by one question: **if this is wrong, how far does the damage reach?**
Not by how much code it is.

| Track | Damage reaches | Typical work | Documents |
|---|---|---|---|
| **S** | Only this one place | A filter, a column, a field, a message | A story added to an existing spec + its tasks |
| **M** | This feature only | A whole feature inside the existing architecture | `spec.md` + `tasks.md` |
| **L** | Other modules, other teams, outside consumers | A new domain, an external system, a contract others will call, a change to one | `spec.md` + `plan.md` + `tasks.md` |

Most work is **M**. **L** is rare.

**Where the plan goes on S and M.** The thinking still happens; the separate document and
its approval round do not. Most of a plan's answers are already settled by the constitution
and the architecture. The three or four that are genuinely new — which data, which
interface, who may call it — go into `tasks.md`, beside the task that needs them (the
digest, see Tasks). On **L** the answers are not settled in advance, so you see them in
`plan.md` before any code exists.

**Track S is an amendment that adds a story.** The agent drafts the story, its criteria and
its tasks in conversation. `TASKS APPROVED` writes the story into the existing `spec.md`
(recorded in its change log) and the tasks into its `tasks.md`. Then `IMPLEMENT` and
`VALIDATION APPROVED` as usual. A closed spec goes back to `Approved` while the story is
built, and closes again on `VALIDATION APPROVED`.

**Choosing.** The agent proposes a track, with its reason, when it drafts the spec. The
owner can override it. If the track changes in flight — an M turns out to need an external
system — the agent stops, says so, and asks whether to write a plan.

---

## Modes: gated and headless

**Gated** is the default. The agent stops at every gate in the table below.

**Headless** is switched on by the owner, once, at the spec gate:

```
SPEC APPROVED. HEADLESS.
```

From there the agent writes the plan (track L), the tasks, the code and the validation
record without stopping for approval. It works exactly as in gated mode — same markers, same
footprint, same records — and it marks `tasks.md` with `**Mode:** headless`.

It still stops, and waits, when it meets:

- an open question only the owner can answer (a permission, a boundary, an integration, a
  business rule)
- anything outside the approved spec
- a deviation that touches a contract, a permission, data, security or a dependency

Values it proposed (see Implicit approvals) and deviations it made are written down as
usual. The owner reads them at the end instead of along the way.

Headless ends at `validation.md` marked `Ready for approval`. **Closing is still the
owner's**, because the three human gates (see What a human must check) cannot be passed by
an agent. `VALIDATION APPROVED` then approves the plan, the tasks, the implicit approvals and
the decided deviations together.

Headless works in an interactive session and in a non-interactive run (for example
`claude -p`). In a non-interactive run, a stop means: write the blocking question into
`tasks.md` as a `[!]` task, and end.

At the end, the owner answers a headless validation record exactly as a gated one:
`CHANGES REQUESTED: <what>` sends the agent back to fix it, and `VALIDATION APPROVED`
closes the spec.

---

## Gates

Fixed phrases, so an approval is never ambiguous. A bare "yes" or "ok" with more than one
thing pending is not an approval: the agent asks which gate is meant.

**Setting up the project** (once):

| Phrase | The agent does | The agent does not |
|---|---|---|
| `PRODUCT APPROVED` | Writes `_tsugite/foundation/product.md` as discussed | Start any spec |
| `FOUNDATION APPROVED` | Writes the foundation files it drafted, marks them `Approved`, says which | Approve a file the owner did not see |
| `DESIGN APPROVED` | Writes the `_tsugite/ui/` files it drafted, marks them `Approved` | Invent a value the owner did not see |

**Every piece of work:**

| Phrase | The agent does | The agent does not |
|---|---|---|
| `SPEC APPROVED` | Creates the spec folder, writes `spec.md` exactly as approved, adds the domain if new | Start the next stage |
| `START PLAN` | Drafts `plan.md`, marks it `Ready for approval`, stops | Write tasks or code |
| `PLAN APPROVED` | Records the approval | Start the tasks |
| `START TASKS` | Drafts `tasks.md`, marks it `Ready for approval`, stops | Write code |
| `TASKS APPROVED` | Records the approval | **Implement anything** |
| `IMPLEMENT` | Writes the code with markers, runs the checks, fills the footprint, writes `validation.md`, stops | Add work outside the tasks, or call a criterion passed without running it |
| `VALIDATION APPROVED` | Records the approval, closes the spec, runs `tsugite check`, suggests what could come next | Start another spec |
| `HEADLESS` (with `SPEC APPROVED`) | Runs to `validation.md` without stopping, except as in Modes | Close the spec |
| `CHANGES REQUESTED: <what>` | Revises the current draft, keeps it unapproved | Move on |
| `SMALL CHANGE: <what>` | Checks it qualifies (see Small changes), makes it, runs the checks, records it | Touch a contract, permission, data, dependency or rule |
| `BUG: <what>` | Finds the criterion that is broken, writes a failing test for it, proposes the fix, stops (see Work that is not a feature) | Fix anything before `IMPLEMENT` |
| `CHORE: <what>` | States the scope and that no behaviour changes, then stops | Change behaviour, or start before `IMPLEMENT` |
| `RESUME <spec-id>` | Reads the index and the spec folder, runs `tsugite check`, reports where things stand | Change anything |

Approval and "start the next stage" may share a message: `SPEC APPROVED. START TASKS.`

**`IMPLEMENT` is always its own message.** It is never combined with `TASKS APPROVED`.
Approving a list of work and authorising it to happen are two decisions; the gap between
them is the last cheap place to catch a misunderstanding. (Headless is the owner choosing,
up front, to give up that gap for one spec.)

**Approval does not survive a session.** If `IMPLEMENT` was given last week and the work is
unfinished, the agent asks before continuing.

### Who approves

By default every gate is the owner's. A team can split them in
`_tsugite/foundation/team.md` — for example, the product owner approves specs, the tech
lead approves plans and tasks, and QA or the owner approves validation. The agent takes an
approval only from the person `team.md` names for that gate, and writes that person's name
in the document's `Approved by` field.

When the team works through pull requests, **the review on the pull request is the record
of the approval**. A gate phrase typed in chat starts the work; the merged, reviewed pull
request is what proves who approved it.

---

## The foundation gate

**No spec can close while the foundation is unapproved.** That means:

- `_tsugite/foundation/constitution.md`, `architecture.md` and `tech-stack.md` each carry
  `Status: Approved`
- `tech-stack.md` § First run has at least one real command
- `_tsugite/foundation/decisions.md` has nothing left under PROPOSED
- if `_tsugite/ui/` exists, every file in it carries `Status: Approved`

A closed spec asserts that the work satisfies the constitution and the architecture. While
those are drafts, nobody has agreed to the thing being satisfied. Work may go through spec,
tasks and implementation meanwhile — only `closed` is withheld. `tsugite check` enforces
this.

`product.md` and `glossary.md` are references and are not part of the gate.

---

## What gets recorded

Four things no codebase records by itself.

### The marker

Every file the work creates or changes carries `@impl <story-id>`; a file shared between
stories marks each story's part with a block. The exact rules are
`_tsugite/process/conventions.md` § Code markers.

### The footprint

While implementing, the agent fills a table in `validation.md`, one row per story:

| Story | Owns | Touches | Migrations | Contract |
|---|---|---|---|---|
| US-2 | `search_box.ts` | `customer_query.go` (block) | — | — |

- **Owns** — exists only for this story. Remove the story, remove the file.
- **Touches** — shared. Removing the story means editing, not deleting.
- **Migrations** — schema or data changes. One already applied cannot simply be deleted.
- **Contract** — anything outside the domain can see or call. Removal may be breaking.

**It is filled while the files are being written, never reconstructed afterwards.**
Reconstructed later it is guesswork. This table is what `tsugite impact` reads.

### Implicit approvals

Values the agent proposed that the owner never stated — a product name, a wording, a date
format, a default page size — go in the "This approval also approves" table at the end of
`tasks.md`, before `TASKS APPROVED`. Approving the tasks approves them; none rides in
unlisted.

### Deviations

Anything changed during `IMPLEMENT` that the approved tasks did not mention — a lint rule
switched off, a config file edited, a dependency pinned differently, a generated file added
to `.gitignore` — goes in the Deviations table in `validation.md` before the work is handed
back. These are not code, so they leave no marker and no footprint row; without this table
they are the changes nobody remembers approving.

If a deviation touches a contract, a permission, data, security or a dependency, it is not
a deviation: stop and go back to the gate it belongs to. At `VALIDATION APPROVED` the owner
decides each remaining row: keep it (recorded as a CONFIRMED `D-n` in `decisions.md` when
it is a lasting choice) or revert it.

---

## Small changes

For a cosmetic or editorial change only: wording, spacing, the look of a component, a
control swapped for another that does the same thing.

**Never** for a contract, a permission, data, a business rule, security, an external
system, a dependency, or a new shared component. Those take the full path. A behaviour
change dressed up as cosmetic is still a behaviour change; when in doubt, ask.

The agent says the request qualifies and which spec it belongs to, makes the change, runs
the checks, and adds a dated row to that spec's `validation.md` § Small changes. The
validation status does not change.

---

## Work that is not a feature

Half of a project's work is not new features. Each kind has a path, so nobody invents one.

### Bugs and hotfixes

A bug is behaviour that contradicts an acceptance criterion. `BUG: <what>`:

1. The agent finds the story and the criterion the behaviour breaks.
2. It writes a test named for that criterion that fails because of the bug, and shows it
   failing. (If a test for that criterion already passes, the test is wrong too — say so.)
3. It proposes the fix and stops. `IMPLEMENT` — or `BUG: <what>. HEADLESS.` for a hotfix
   that cannot wait — lets it fix the code, run the tests, and add a row to that spec's
   `validation.md` § Fixes.

Code changed by a fix keeps the markers it has. If no criterion covers the behaviour, it is
not a bug but a missing requirement: the agent says so, and it becomes a track S story
(see Tracks).

### Chores: refactoring, upgrades, clean-up

A chore changes no behaviour: a refactor, a rename, removing dead code, upgrading a
dependency within the same major version. `CHORE: <what>`:

1. The agent states the scope and why no behaviour changes.
2. On `IMPLEMENT` it makes the change and runs every test — all of them must pass unchanged.
3. It adds a row to `_tsugite/specs/maintenance.md`.

Code that moves keeps its markers; a chore never adds a story to a marker. A dependency
upgrade also changes `tech-stack.md`, which needs the owner's approval like any foundation
change. If a chore turns out to change behaviour, it stops and becomes a spec.

### Shared infrastructure

Code that no single feature owns — the build, CI, logging, error handling, the
authentication layer, the database connection — belongs to a **platform domain** with its
own prefix, chosen at kickoff. Its specs are written like any other ("as a developer, I
want every request logged with a correlation ID, so that…"). This keeps infrastructure out
of feature markers, so removing a feature never touches it.

---

## Working in a team

- **One spec per branch.** The spec folder, its code and its tests travel together.
- **Reserve the number early.** `tsugite id` only sees the branch it runs on, so two
  branches can take the same number. Merge the spec folder — `spec.md` alone is enough — to
  the main branch as soon as the spec is approved; that merge is the reservation. If two
  folders still end up with the same ID, `tsugite check` reports it.
- **The index is generated.** On a merge conflict in `_tsugite/specs/INDEX.md`, take
  either side and run `tsugite check`. It is the same for the same specs and code, so it
  conflicts only when two branches really changed the index.
- **CI runs `tsugite check --verify`.** It writes nothing and fails if anything is wrong,
  including a committed index that is out of date. Agents read the index as the truth, so a
  stale one sends them the wrong way.
- **Approvals** follow `team.md` and the pull request review (see Who approves).

---

## Changing something already approved

Any change to an approved spec, plan or task list needs the owner's approval **before** it
is made. The document goes back to `Ready for approval` (a spec to `Draft`), the change is
recorded in its change log, and anything downstream it affects is re-checked. Work pauses
until that is done.

**Amendments to a closed spec** — a real change that stays inside the spec's scope —
become `A-n` on that same spec. **The amendment edits the body in place**; it does not
append an "Amendment" section. The change log says what changed, when and why; the body
always reads as what the system does now. An amendment gets its own `IMPLEMENT`. A change
beyond the spec's scope is a new spec.

---

## Removing something

`tsugite impact <id>` first, always. It lists the files to delete, the files and blocks to
edit, the footprint's `(wiring)` lines, the tests named for the story, and what only the owner can decide: migrations,
contracts, data already written. The agent presents it and stops; removal is the owner's
call.

Then:

1. The agent deletes and edits as the report says, and deletes the story's tests.
2. In `spec.md` the story's heading stays, marked removed; its body and criteria go:

   ```markdown
   ### US-2 · search — removed 2027-06-04 · support uses the global search
   ```

3. The change log records it. `tsugite check` then shows the tombstone in `INDEX.md` —
   nobody edits the index.
4. The ID is retired. The next story is the next number; a gap in the numbering explains
   itself.

Removing a whole spec works the same way: its folder stays, and its header says
`Status: Removed 2027-06-04 — <reason>`.

---

## Status words

| Document | Statuses |
|---|---|
| Foundation and UI files | `Draft → Approved` |
| `spec.md` | `Draft → Approved → Closed`, or `Removed <date> — <reason>` |
| `plan.md`, `tasks.md`, `validation.md` | `Draft → Ready for approval → Approved` |
| Decisions | `CONFIRMED`, `PROPOSED`, `OPEN`, `DEFERRED` — only the owner promotes one to `CONFIRMED` |

Every document's header carries `Status`, `Approved by` and `Date`.

In the index, a story shows `draft`, `building` or `done` after its spec. **`done` means
the spec is closed, not that anything is deployed.** Tsugite does not track releases,
environments or schedules; see `_tsugite/START-HERE.md` § What Tsugite does not do.

---

## What the checker enforces, and what a human must check

Every rule here is either checked by `tsugite check` or is a gate a person passes. There is
no third kind.

**`tsugite check` reports, and exits 1 on:**

- a spec folder outside the `<PREFIX>-<domain>/<ID>-<slug>` layout, in the wrong domain, or
  reusing an ID another folder already has
- with `--verify`: a committed `INDEX.md` that is not what the specs and code produce
- an `@impl:start` block with no `@impl:end`, or the reverse
- a marker naming a story or spec that no spec declares, or naming a criterion or task
- a removed ID still carried by code or named by a test
- a test named for a criterion that is not declared in its spec
- a closed spec with a story no code carries
- a closed spec without `tasks.md`, without an approved `validation.md`, or (track L)
  without an approved `plan.md`
- a closed spec whose footprint names a file that does not carry the story's marker
- a closed spec while the foundation is unapproved (see The foundation gate)

**A human checks, and the record says who and when:**

- **The owner verified the result first-hand** — used the feature, ran the command, looked
  at the screen — not a screenshot or a summary of it.
- **The deviations were decided**, row by row, not absorbed.
- **The foundation was approved by the owner** before anything closed. The checker sees
  the `Approved` field; only the owner can make it true.

**A reviewer checks, in the pull request or before `VALIDATION APPROVED`:**

- every file the work created or changed carries its marker. The checker sees that each
  story has code and that every file the footprint names is marked; it cannot know which
  files a change touched.
- the footprint is complete. The checker verifies what it lists, not what it leaves out.

Whether the code does what the criterion says is covered by the tests named after the
criteria. Nothing here claims otherwise.

---

## After a spec closes

On `VALIDATION APPROVED`, after closing the spec, the agent reads
`_tsugite/foundation/product.md` and `_tsugite/specs/INDEX.md` and **suggests** what could
come next: the next module in the current phase, or what the closed work has unblocked. It
suggests; it does not start. `product.md` is a reference — nothing in it is a requirement
until it is in an approved spec.

---

## Memory

Tsugite has no separate memory file, and agents do not write one. Each kind of knowledge
has one home:

| What you need to know | Where it lives |
|---|---|
| What the product is, and what might come later | `_tsugite/foundation/product.md` |
| Who approves what | `_tsugite/foundation/team.md` |
| Chores done, and why | `_tsugite/specs/maintenance.md` |
| The principles | `_tsugite/foundation/constitution.md` |
| How the system is built, and its rules | `_tsugite/foundation/architecture.md` |
| What is installed, and the exact commands | `_tsugite/foundation/tech-stack.md` |
| Why, and what was rejected | `_tsugite/foundation/decisions.md` |
| What a word means | `_tsugite/foundation/glossary.md` |
| How screens are built | `_tsugite/ui/` |
| What the system does now | the specs |
| Where the code is | `_tsugite/specs/INDEX.md` and the footprints |
| Where we got burned before | `_tsugite/solutions/` |
| Where I left off | task checkboxes and `INDEX.md` |

> **If it is not in a file, it did not happen.**

Anything settled in conversation that matters lands in one of these files before the
session ends. `CLAUDE.md`, `.cursorrules` and every other tool-specific file stay pointers
to `AGENTS.md`.

When a problem took real investigation, add a note to `_tsugite/solutions/` in the same
change that fixes it. When work introduces a domain term, add it to `glossary.md`. Neither
overrides a rule.
