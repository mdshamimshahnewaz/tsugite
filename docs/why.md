# Why Tsugite

## What the existing frameworks do, and where they stop

Spec-driven development settled into a default in 2025 and 2026. GitHub shipped Spec Kit,
Amazon shipped Kiro, OpenSpec and BMAD grew communities. They disagree about structure but
agree on the thesis: write the spec first, let the agent implement from it.

They all stop at the same place.

**Spec Kit** plans per feature, with a constitution and a `specify → plan → tasks →
implement` loop. The specs live in the repo. They do not say where the code went.

**OpenSpec** separates `specs/` (what the system does now) from `changes/` (what is being
altered) — a genuinely good idea. Tsugite keeps the same promise differently: a spec is edited
in place, so it always reads as what the system does now. But a capability in `specs/` still
does not name a file.

**BMAD** simulates a development team: an analyst, a product manager, an architect, a
developer, a QA lead, each with its own agent and its own context. It is thorough. It is also
the reason a login screen can cost twenty hours — every persona handoff reloads the full
context from scratch.

So six months later, the question that actually comes up has no good answer:

> *Where is the code for this? What breaks if I remove it?*

You read the codebase. Which is the thing the specs were supposed to save you from.

---

## The missing link

Traceability in these frameworks runs `spec item → plan section → task → test`. Every hop is
inside a document. It never reaches a file path.

Tsugite adds the last hop, at **user story** granularity — finer than any of them:

```
domain → spec → story → acceptance criterion → code marker → test name
```

Three mechanisms, all of them cheap:

**The `@impl` marker.** One comment line per file, with block markers inside shared files.
A grep answers "where is this?"; the block boundaries answer "how much of this file?"

**The footprint table.** Filled during implementation, recording what each story owns, what
it merely touches, which migrations it created and which contracts it exposed. The last
three are the parts no scanner can infer — a migration already applied cannot be deleted, a
contract may have consumers — and they are exactly the parts that go wrong.

**The generated index.** One flat file, rebuilt from the specs and the markers, never
hand-edited. Because it is generated, it cannot quietly rot; when it disagrees with the
code, that disagreement is the output.

---

## Why ceremony is sized, not fixed

The practical failure of spec-driven development is not that it produces bad software. It is
that people abandon it. A framework that costs two hours for a thirty-minute change gets
used twice and then quietly dropped.

So Tsugite asks one question — **how far would a mistake reach?** — and sizes the process to
the answer. Most work is M and writes no separate plan document; the few genuinely new
decisions go into the task list beside the task that needs them.

The thinking does not shrink. The paperwork does.

L exists for the cases where you really do need to see the design before code exists: a new
domain, an external system, a contract other modules will call. That is a handful of times a
year, and the extra two gates are worth it then.

---

## Opinions, and the reasoning behind them

### Amendments edit the body in place

Append an amendment as a new section and the spec becomes a transcript: the original says
one thing, A-2 contradicts it, A-3 partially reverses A-2. Reading it is archaeology. Edit
the body in place and the spec always reads as what the system does **now**; the change log
keeps the history, which is where history belongs.

### Removed IDs are never reused and never deleted

A tombstone row costs one line. Without it, you open a spec, see US-1, US-2, US-4, and lose
half an hour in `git log` establishing whether something is broken. The gap should explain
itself.

### No agent-written memory file

Agents offer to remember things. Accepting that creates a fourth source of truth that no
gate controls, that competes with `decisions.md`, and that nothing can verify — and when it
contradicts an approved document, nothing says which wins.

So: the documents are the memory, each kind of knowledge has one home, and if it is not in a
file it did not happen. `CLAUDE.md` stays a pointer.

### No personas

BMAD's insight is real: an architect asks different questions from a security reviewer. Its
implementation is expensive: each persona is a fresh context load, and the handoffs are
where the hours go.

The same benefit costs nothing as **review lenses** inside one agent's task list — the same
questions asked, with the context already in memory.

### Rejected options are promoted to decisions

A plan weighs three approaches and picks one. The two rejected ones are buried in a spec that
closes and is never reopened. Two years later the same idea returns looking fresh and costs
three days to re-reject.

So a rejection whose reasoning still holds becomes a `D-n` in `decisions.md`. Not every
option — only the ones that will come back.

### Tests carry their acceptance criterion ID

It is the only documentation in the project that verifies itself. Prose drifts from code
silently. A test named `test_ATTD_05_AC3_2_...` either passes or it does not, and two years
later "does AC-3.2 still hold?" is one command.

---

## What Tsugite does not solve

**Semantic drift.** `tsugite check` catches structural drift — a missing marker, an unclosed
block, an ID that does not exist. It cannot tell you that the code contradicts the
acceptance criterion it claims to implement. Only tests do that, which is why the naming
convention matters more than it looks.

**A spec nobody updates.** If you implement around the process, Tsugite records that
faithfully and tells you about it. It does not stop you.

**Judgement.** It removes the decisions that should never have been decisions — which button
variant, which page layout, which ID comes next — so the ones that are actually yours get
the attention.

---

## Where the name comes from

継手 · *tsugite* — a knot; the binding that makes separate things one.

Every knot ties a story to its code. You can follow it in either direction, and you can
untie it cleanly.
