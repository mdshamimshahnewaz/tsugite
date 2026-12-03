# Tech stack — {{PROJECT_NAME}}

**Status:** Draft · **Approved by:** — · **Date:** —

> Facts, not decisions: what is actually installed, and the exact commands to run. An agent
> trusts this file and runs its commands without asking, so a wrong line here stops work on
> a false failure.
>
> **How to fill it:** exact installed versions (not ranges), then the real commands, then
> First run. When you are happy, set `Status: Approved`. No spec can close before that, nor
> while First run is empty.
>
> Filled example: `_tsugite/examples/foundation/tech-stack.md`

---

## Versions

| Part | Component | Version |
|---|---|---|
| [part of the system] | [language, runtime, framework, database, …] | [exact version] |

When an agent writes code for a component whose current version may differ from what it
remembers, it reads that version's own documentation first. Say where it lives:

- [component]: [link or path to the docs for this version]

## Commands

The agent runs these verbatim.

| What | Where | Command |
|---|---|---|
| All tests | [folder] | [command] |
| One criterion's tests | [folder] | [command that filters by name, e.g. by `CUST_01_AC3_2`] |
| Lint | [folder] | [command] |
| Type check | [folder] | [command, or "none"] |
| Build | [folder] | [command] |
| Run locally | [folder] | [command] |
| Tsugite check | repo root | `tsugite check` |

## First run

**What a fresh clone needs before it will start.** Anything generated and git-ignored — a
built asset, a copied `.env`, a migrated or seeded database, a downloaded binary — belongs
here, in order. Without it, a new clone does not run and the only person who knew the
command said it once in a chat window.

| Step | Where | Command |
|---|---|---|
| 1 | [folder] | [command] |

## Approved dependencies

Nothing is added without the owner's approval (constitution P6). Record the version and why.

| Package | Version | Why | Approved |
|---|---|---|---|
| — | — | — | — |

## Environment

- Operating system and shell: [...]
- Local services and how they start: [...]
- Limits: [what is not available, e.g. "no containers"]
- Environment variables, **by name only**, never values: [...]
