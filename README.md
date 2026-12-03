# Tsugite

**継手** — the joint that binds separate pieces into one.

Spec-driven development where every piece of code is tied to the story that asked for it.
Find it, change it, or take it out — years later, without reading the codebase.

## Install

Run this **inside your project folder**:

```bash
npx tsugite init            # add --no-ui if the project has no screens
```

> **Not `npm i tsugite`.** Tsugite is a tool you run once per project, not a library your
> code imports. `npm i` only downloads it into `node_modules/` and changes nothing else.
> `npx tsugite init` is what adds `_tsugite/`, `AGENTS.md`, `CLAUDE.md` and `.claude/`.
> (If you already ran `npm i tsugite`, run `npx tsugite init` now, then
> `npm uninstall tsugite` unless your project uses Node anyway.)

Then open the project in Claude Code and type `/kickoff "your idea in one line"` — or, for an
existing project, read `_tsugite/START-HERE.md` (বাংলা: `_tsugite/START-HERE.bn.md`).

Needs Node 18+ for `npx`, and Python 3.10+ for the checker. Later updates:
`npx tsugite@latest upgrade` — it replaces Tsugite's own files and never yours.

---

## The problem

Spec-driven frameworks are good at getting code written. They are bad at the question you
actually ask six months later:

> *"Where is the code for this? What breaks if I remove it?"*

The spec says what should exist; the code says what does. Nothing connects the two, so when
a feature has to go, someone reads the codebase — the thing the specs were meant to save
you from.

## How Tsugite closes the gap

- **Markers.** Every file carries `@impl <story-id>`; shared files mark each story's part
  as a block, so removal is surgical.
- **Test names** carry the acceptance criterion they prove, in any language's naming style.
- **The footprint.** While implementing, the agent records what each story owns, touches,
  migrates and exposes — the parts no scanner can infer.
- **A generated index** ties them together, and `tsugite impact <id>` turns it into a list:
  delete these files, cut these blocks, delete these tests, decide these migrations.

Around that: work sized by how far a mistake would reach (S, M, L), fixed approval phrases
with `IMPLEMENT` always its own message, a headless mode for work you trust, paths for bugs
and chores as well as features, approvers per gate for teams, a foundation that must be
approved before anything closes, and written UI rules so screens are looked up, not
reinvented. It assumes no language, framework or stack.

## What you get

Everything lands in one folder, `_tsugite/`. The project root gets two pointer files
(`AGENTS.md`, `CLAUDE.md`), a `.gitignore` if it had none, and `.claude/`.

The guide is installed with it, in English and Bengali:
`_tsugite/START-HERE.md` and `_tsugite/START-HERE.bn.md`. It is not repeated here — a
second copy is a second place to be wrong. `_tsugite/examples/` holds a fictional project
with every file filled in and three complete Claude Code sessions.

## Commands

```bash
tsugite init [dir]        install into a project          (--no-ui to leave out screens)
tsugite upgrade [dir]     update Tsugite's own files — never the project's
tsugite check             rebuild the index, report drift
tsugite check --verify    for CI: write nothing, fail on any problem or a stale index
tsugite impact <ID>       what removing a story or spec touches
tsugite id <domain>       next free spec ID
```

Inside a project every command except `init` and `upgrade` also runs as
`python3 _tsugite/bin/tsugite.py <command>` — the checker is one dependency-free file,
copied in, so a clone needs nothing but Python 3.10+.

Installing into an existing project never overwrites a file. If the project already has a
`CLAUDE.md` or `AGENTS.md`, a short pointer to Tsugite is added to the end of it.

## What Tsugite is not

It is not a project management tool: no estimates, sprints, assignments, releases,
environments or deployments. A story marked `done` means its spec is closed, not that it is
in production. Tsugite keeps the record of what was built, why, and where the code is —
use whatever you already use for the rest.

The slash commands and skills are for Claude Code, but they only point at playbooks in
`_tsugite/process/playbooks/`, which any coding agent can follow.

## More

- [Why Tsugite](docs/why.md) — the reasoning, and how it compares to Spec Kit, OpenSpec and BMAD
- [Changelog](CHANGELOG.md)
- Working on Tsugite itself: [CLAUDE.md](CLAUDE.md)

## Licence

MIT.
