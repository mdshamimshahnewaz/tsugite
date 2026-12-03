# Start here — {{PROJECT_NAME}}

This is the guide for the people working on this project. Read it once, top to bottom;
it takes about twenty minutes. After that you will mostly need the short sections on
everyday work. (বাংলায় একই গাইড: `_tsugite/START-HERE.bn.md`.)

The exact rules live in `_tsugite/process/workflow.md`. This page tells you how to work with
them.

---

## What Tsugite does for you

Most projects can answer "what should this feature do?" for a while. Very few can answer,
a year later, "where is the code for it, and what breaks if I take it out?" Somebody ends
up reading the whole codebase to find out.

Tsugite fixes that with three habits the agent keeps while it works. Every file carries a
small comment naming the story it was written for. Every test carries the name of the
requirement it proves. And while it writes code, the agent keeps a table of which files
each story owns and which it only touches. One generated index ties all of it together, so
the answer to "where is it?" is a lookup, not an afternoon.

Everything else here — the gates, the folders, the checker — exists to keep those three
habits honest.

---

## What you got

```
AGENTS.md, CLAUDE.md     two pointers, so any agent finds its instructions
.claude/                 slash commands and skills for Claude Code
_tsugite/
├─ START-HERE.md         this guide          (START-HERE.bn.md — বাংলা)
├─ AGENTS.md             the agent's instructions
├─ bin/tsugite.py        the checker — needs nothing but Python
├─ process/              how work moves, how things are named, step-by-step playbooks
├─ foundation/           what this project is and how it is built — you write these
├─ ui/                   how screens look and behave — you write these, if you have screens
├─ specs/                the work itself, one folder per module
├─ solutions/            notes on problems that took real digging
├─ templates/            blank spec, plan, tasks, validation, domain, feature prompt
└─ examples/             a made-up project, every file filled in, and three full sessions
```

When you are not sure how to fill a file, open the same file under `_tsugite/examples/`.
That is what it looks like when someone has done it. The agent never reads the examples
unless you ask it to, so nothing there leaks into your project.

---

## Day one

Before the first feature, the project needs a foundation: what you are building, what it
is built with, how it is put together, and the principles you will not bend. Until those
are approved, the agent can still write specs and code, but **no spec can be closed**. The
checker enforces that, because a closed spec claims the work follows rules — and until you
approve them, there are no rules to follow.

### If you are starting from nothing

Open Claude Code in the project and type:

```
/kickoff "a short line about your idea"
```

The agent will talk with you about the idea first — who it is for, what they do today, what
would make it worth using. It will not jump to technology. Out of that comes
`foundation/product.md`: what the product is, the modules it seems to break into, and
which of them make the MVP, which wait for v1, and which are just ideas for later. You
approve it with `PRODUCT APPROVED`.

Then it walks you through the rest of the foundation, one file at a time: the tech stack,
the architecture, the constitution, the glossary, the decisions. For anything you do not
know — which database, how users sign in, where the line between two modules falls — it
gives you the options and a recommendation, and you choose. Nothing is written until you
say `FOUNDATION APPROVED`.

`product.md` is a map, not a contract. The agent reads it to understand where things are
heading, but it never builds anything from it on its own. Work only starts from a spec.
When a spec closes, the agent may suggest "the next MVP module is ready to start" — and
waits for you to say so.

`_tsugite/examples/CYCLE-kickoff.md` shows a whole kickoff, start to finish.

### If the project already exists

Fill the foundation yourself, or ask the agent to draft each file from the existing code
and then correct it. Each file says at the top what goes in it, and points to a filled
example.

| File | What you decide |
|---|---|
| `foundation/product.md` | What the product is, its modules, what comes next. Optional for an existing project, but it helps the agent suggest the right next step. |
| `foundation/tech-stack.md` | Exact installed versions, the real commands, and **First run** — what a fresh clone needs before it starts. |
| `foundation/architecture.md` | The shape of the system, what each part owns, and the `AR-n` rules. |
| `foundation/constitution.md` | The mission, then each principle: keep, reword or cut. |
| `foundation/glossary.md` | The words the product uses, one meaning each. |
| `foundation/decisions.md` | Choices already made, and options already rejected. |
| `foundation/team.md` | Who approves what. Leave it alone if one person approves everything. |

Set `Status: Approved` at the top of the constitution, the architecture and the tech stack
when you are happy with them. Then run:

```bash
python3 _tsugite/bin/tsugite.py check
```

It tells you what is still open. Do not try to write specs for every old feature — that is
weeks of archaeology nobody reads. Spec the next feature, and spec an old area when you next
touch it. After a few months the parts you work on are covered, and the parts you never
touch never needed it.

### If the project has screens

Run `/ui-setup`. The agent asks where the screens run, what they are built with, and which
component library you use. If you have a design file or a few screenshots of the look you
want, give it those; it reads them once and drafts the values. If you have nothing, it
proposes a plain starting set. You end up with six short files in `ui/`:

| File | What it settles |
|---|---|
| `ui/platform.md` | Where the screens run, what they are built with, languages, themes, accessibility |
| `ui/tokens.md` | Every colour, space, size and radius, by the role it plays |
| `ui/components.md` | Your components, and which one to use for which intent |
| `ui/patterns.md` | How each kind of screen is laid out, and the frame around them |
| `ui/content.md` | How the product talks, and the standard messages |
| `ui/rules.md` | The `UR-n` rules, and how each one is checked |

This does for screens what the architecture does for the rest of the code. Without it,
every screen is a fresh set of judgement calls — is this button primary or secondary, is
this gap 12 or 16 — and two screens built a week apart drift apart. With it, the agent
looks the answer up instead of deciding. You approve with `DESIGN APPROVED`.

`_tsugite/examples/CYCLE-ui.md` shows a UI setup and a screen built from it.

---

## Every feature after that

Copy `_tsugite/templates/feature-prompt.md`, fill it in, and send it. It asks for what you
want, why, the constraints, what is out of scope, and how you will know it works. The out of
scope line saves more rework than all the others, so do not skip it.

Here is the whole conversation for a normal feature:

```
You    : the filled feature prompt
Agent  : proposes an ID and a size, drafts the spec in the chat, lists open questions.
         Writes no file.
You    : answers the questions, then   SPEC APPROVED. START TASKS.
Agent  : writes spec.md and tasks.md, marks the tasks ready, stops.
You    : TASKS APPROVED
You    : IMPLEMENT                     ← always its own message
Agent  : writes the code with markers, runs the tests, fills the footprint,
         writes validation.md, stops.
You    : VALIDATION APPROVED
Agent  : closes the spec, runs the checker, suggests what could come next.
```

Four messages from you. `_tsugite/examples/CYCLE-feature.md` shows every one of them, with
every file that appears and everything the checker prints.

### Why the spec is drafted in the chat

Nothing touches the disk until you approve. If the draft is wrong, there is nothing to
delete and no half-finished folder to confuse the next session.

### Why `IMPLEMENT` is a separate message

Approving a list of tasks and telling the agent to go and do them are two different
decisions. The moment between them is the last cheap chance to notice a misunderstanding.
An agent that starts coding on `TASKS APPROVED` is not following this process.

### What to read before each approval

- **Before `SPEC APPROVED`:** the open questions. An agent that answered a permission
  question by itself has guessed. Every story should say who is *not* allowed, too.
- **Before `TASKS APPROVED`:** the table at the bottom called "This approval also
  approves". These are values the agent made up because the spec did not say — a product
  name, a wording, a date format. Approving the tasks approves them. Change any you do not
  like with `CHANGES REQUESTED`.
- **Before `VALIDATION APPROVED`:** three things no tool can do for you.
  1. **Use it yourself.** Open the screen, run the command, try the refusal case. A
     screenshot or a summary is not you having seen it.
  2. **Decide each deviation.** The Deviations table lists everything the agent changed
     that the tasks did not mention — a config line, a lint rule, a dependency pin. Keep
     it or have it reverted. Do not wave it through.
  3. **Check that the foundation is approved.** The checker will refuse to close a spec on
     an unapproved one anyway.

### Sizes: S, M and L

The agent proposes a size for every piece of work, and tells you why. The question behind
it is: if this goes wrong, how far does the damage reach?

- **S** — only this one place: a filter, a field, a message. It is added as a story to an
  existing spec. You approve its tasks, say `IMPLEMENT`, and approve the validation.
- **M** — this feature only. Most work is M. The few design answers that are genuinely new
  go into the task list, next to the task that needs them, so there is no separate plan to
  approve.
- **L** — it reaches other modules, other teams or outside systems. Here you do want to see
  the design before any code exists, so the agent writes `plan.md` and you approve it:
  `SPEC APPROVED. START PLAN.`, then `PLAN APPROVED. START TASKS.`

You can always overrule the size.

### Headless: when you do not want to approve every step

For work you trust the agent with, approve the spec like this:

```
SPEC APPROVED. HEADLESS.
```

The agent then writes the tasks, the code and the validation without stopping. It keeps
all the same records. It still stops if it meets a question only you can answer, or would
have to go outside the spec, or would touch a permission, a contract, data, security or a
dependency. It ends with the validation ready for you, and you close the spec as usual —
with the same three checks above. Headless saves you the stops along the way. It does not
skip the end.

You can use it in a normal session, or in a non-interactive run such as `claude -p`. In a
non-interactive run, a stop means the agent writes the question into `tasks.md` and ends.

### When you are not sure what to say

- The draft is nearly right → `CHANGES REQUESTED: <what>`
- Purely cosmetic, no behaviour change → `SMALL CHANGE: <what>`
- Something is broken → `BUG: <what>`
- A refactor, a clean-up or an upgrade that changes no behaviour → `CHORE: <what>`
- You lost track → `RESUME <spec-id>`
- Several things are waiting and you typed "ok" → the agent will ask which one you meant.
  That is the agent doing its job.

All the phrases, and exactly what each one allows, are in `_tsugite/process/workflow.md`
§ Gates.

---

## When things change

**A small cosmetic change** — wording, spacing, the look of a component. Say
`SMALL CHANGE: <what>`. The agent checks that it really is cosmetic, makes it, runs the
checks and notes it in that spec's validation file. If it touches behaviour, permissions,
data or a dependency, it will tell you it needs the full path.

**A real change to something already closed** becomes an amendment on the same spec. The
agent edits the spec in place, so it always reads as what the system does now, and writes
the history in the change log. It goes through `IMPLEMENT` again.

**Taking something out.** Ask the agent to remove it. It runs `tsugite impact` first and
shows you which files go, which files only need a block cut out of them, which tests go,
and what only you can decide — a database change that is already live, an interface someone
else may call, data already written. Nothing happens until you agree. Afterwards the story's
heading stays in the spec, marked removed with the date and the reason, and the checker
shows it in the index as a tombstone. Its ID is never used again, so a gap in the numbers
always has an explanation.

**Something is broken.** Say `BUG: <what>`. The agent works out which acceptance
criterion the behaviour breaks, writes a test named for it that fails, shows you, and
proposes the fix. You say `IMPLEMENT` (or add `HEADLESS` for a hotfix that cannot wait), and
the fix is recorded in that spec's validation file. If no criterion covers the behaviour,
the agent will tell you it is a missing requirement rather than a bug — that becomes a
small new story.

**Upkeep that changes no behaviour** — a refactor, a rename, dead code removed, a
dependency upgraded. Say `CHORE: <what>`. The agent tells you the scope and why nothing
behaves differently, waits for `IMPLEMENT`, runs every test, and logs it in
`specs/maintenance.md`. Code that moves keeps its markers. A dependency upgrade also
changes the tech stack, so you approve that file again.

**Code that no feature owns** — the build, logging, error handling, the sign-in layer —
goes in a platform domain with its own prefix, set up at kickoff. Its specs read like any
other. That way, removing a feature never touches the plumbing.

---

## Working as a team

Tsugite works for one person out of the box. For a team, four things matter.

**Who approves what.** Write it in `foundation/team.md`: for example, the product owner
approves specs, the tech lead approves tasks, QA approves validation. The agent then takes
each approval only from the right person and writes their name down. If you work through
pull requests, the review on the pull request is the real record of the approval; the
phrase in the chat just starts the work.

**One spec per branch.** The spec, its code and its tests travel together.

**Reserve the number early.** `tsugite id` can only see the branch you are on, so two people
can take the same number on two branches. As soon as a spec is approved, merge its folder to
the main branch — the spec file alone is enough. If two folders still end up with the same
ID, the checker says so.

**Let CI check the index.** Run `tsugite check --verify` in CI. It writes nothing and fails
if anything is off, including an index somebody forgot to regenerate. If the index ever
conflicts in a merge, take either side and run `tsugite check` — it rebuilds the same file
from the same specs and code.

---

## What Tsugite does not do

It is not a project management tool. There are no estimates, sprints, assignments,
releases, environments or deployments in it, and it does not track schedules. When the
index says a story is `done`, it means the spec is closed — not that it is live in
production. Keep using whatever you already use for those things; Tsugite keeps the record
of what was built, why, and where the code is.

---

## Coming back after a break

```
RESUME CUST-01
```

The agent checks for uncommitted changes, runs the checker, reads the spec folder, and
tells you where things stand and what is waiting on you. It changes nothing. If you had said
`IMPLEMENT` last week and the work is unfinished, it asks before it continues — approval does
not carry over between sessions.

---

## Commands

```bash
tsugite check            # rebuild the index, report drift — run it before you commit
tsugite check --verify   # for CI: writes nothing, fails on any problem or a stale index
tsugite impact <ID>      # what removing a story or spec would touch
tsugite id <domain>      # the next free spec number, counting removed ones
npx tsugite@latest upgrade  # a newer Tsugite: replaces its own files, never yours
```

With no Node installed, every command except `upgrade` also runs as
`python3 _tsugite/bin/tsugite.py <command>`.

---

## The three things you will be tempted to skip

**The marker.** Every file the work touches carries `@impl` and the story's ID. It is the
one habit that quietly rots if nobody watches it, which is why the checker watches it.

**The footprint.** Filled while the code is written, never afterwards. Filled afterwards it
is a guess, and guessing is what this whole thing exists to replace. It is also what makes
`tsugite impact` work.

**The deviations.** The small changes outside the tasks — a lint rule switched off, a line
added to `.gitignore` — leave no marker and no footprint row. Written down, they are a
decision. Not written down, they are a mystery in six months.

---

## One rule that is easy to miss

**Never edit `_tsugite/specs/INDEX.md` by hand.** The checker writes it. If it shows
something wrong, the specs or the markers are wrong — fix those and run `check` again.
