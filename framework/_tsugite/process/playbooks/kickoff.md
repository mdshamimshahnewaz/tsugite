# Playbook: Kickoff — from an idea to the first spec

> Any agent can follow this. In Claude Code it runs as `/kickoff`; elsewhere, the owner
> asks for it by name.

You are helping the owner turn an idea into a project that is ready for its first spec.
The owner may not know how to build it yet; that is the point of this conversation.
Write **no file** until its gate. Follow `_tsugite/process/workflow.md` § Gates.

## 1. Understand the idea

Ask, a few questions at a time, never a questionnaire: what problem exists today, for whom,
what they do now instead, what would make this worth using, what it must never do. Reflect
back what you heard in plain words. Do not propose technology yet.

## 2. Draft the product overview

Following `_tsugite/foundation/product.md`, draft in conversation: the idea, who uses it,
the modules it seems to break into (with a likely 4-letter prefix each), the phases — MVP
first, as small as can still be worth using — what it is not, and the open questions. Mark
everything tentative. Recommend, but let the owner choose what is MVP.

Stop. On `PRODUCT APPROVED`, write `product.md` with `Status: Approved`.

## 3. Draft the foundation

One file at a time, in conversation, in this order. For each, ask what you need, propose,
and explain the trade-off in a sentence. Never pick a technology, permission model or
boundary silently — raise it as a question with options and a recommendation.

1. `_tsugite/foundation/tech-stack.md` — what it will be built with, the commands, First run
2. `_tsugite/foundation/architecture.md` — the shape, the parts, the `AR-n` rules, and a
   **platform domain** (its own 4-letter prefix) for shared infrastructure — the build,
   logging, the authentication layer — so it never ends up in a feature's markers
3. `_tsugite/foundation/constitution.md` — the mission, then each principle kept, changed or cut
4. `_tsugite/foundation/glossary.md` — the words the product uses
5. `_tsugite/foundation/decisions.md` — anything chosen, and anything rejected that will come back
6. `_tsugite/foundation/team.md` — only if more than one person will approve work: who
   approves which gate

The owner may approve one file or several at once. On `FOUNDATION APPROVED`, write the
files they approved, with `Status: Approved`, and say which.

## 4. Screens

If the product has screens, run `/ui-setup` now, or tell the owner it is the next step.

## 5. Ready

Run `tsugite check` and show its output. Then suggest the first spec: the MVP module that
everything else depends on, with a filled `_tsugite/templates/feature-prompt.md` the owner
can edit and send. Do not start it.

A full kickoff, start to finish: `_tsugite/examples/CYCLE-kickoff.md`.
