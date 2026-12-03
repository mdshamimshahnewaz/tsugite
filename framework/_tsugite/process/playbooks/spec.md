# Playbook: Spec — propose an ID and a track, draft the spec in conversation

> Any agent can follow this. In Claude Code it runs as `/spec`; elsewhere, the owner
> asks for it by name.

Write **no files** in this turn.

## 1. Orient

Read what `_tsugite/AGENTS.md` § Read order lists for the Spec stage. If the domain exists,
read its `domain.md`. Read the code this will touch, read-only.

## 2. Propose an ID

Run `tsugite id <domain>`. For a new domain, propose the 4-letter prefix and say a
`domain.md` will be created.

## 3. Propose a track

Say S, M or L and why — the question is how far a mistake would reach
(`_tsugite/process/workflow.md` § Tracks). If the owner gave a track and you disagree, say
so once and let them decide.

## 4. Draft the spec, in conversation

Follow `_tsugite/templates/spec.md`: stories with frozen slugs, acceptance criteria
including refusal cases, screens and their patterns, Exposes and Consumes (even when
"nothing"), out of scope, and **open questions with options and a recommendation**.

Never invent a requirement, permission or owner. Anything you do not know is an open
question, and every open question is resolved or deferred before approval.

## 5. Stop

Present the draft and wait for one of:

```
SPEC APPROVED. START TASKS.      (S or M)
SPEC APPROVED. START PLAN.       (L)
SPEC APPROVED. HEADLESS.         (run to validation without stopping)
```

Only then create `_tsugite/specs/<PREFIX>-<domain>/<ID>-<slug>/` and write `spec.md`
exactly as approved.
