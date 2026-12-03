# Feature prompt

Copy the block below, fill it, and send it to start a new spec. Nothing is written to disk
until you approve the draft.

```
/spec <domain> "<short name>"

What:
  [What should exist, in plain words. Who does what, and what they get.]

Why:
  [The problem this solves. One or two sentences.]

Constraints:
  [Anything that bounds the solution: a rule it must respect, a system it must use,
   something that must not change. "None" is a valid answer.]

Out of scope:
  [What you do NOT want built now — especially what an agent would reasonably assume was
   included. This field prevents more rework than the others combined.]

Done when:
  [The one observable thing that tells you it works.]

Track (optional):
  [S / M / L if you already know. Otherwise the agent proposes one, with its reason.]
```

The agent replies with an ID, a track, and a draft spec **in conversation**, ending with
the open questions it cannot answer on its own. Answer them, then send
`SPEC APPROVED. START TASKS.` (S or M), `SPEC APPROVED. START PLAN.` (L), or
`SPEC APPROVED. HEADLESS.` to let it run to validation.

The gates: `_tsugite/process/workflow.md` § Gates. A filled prompt, start to finish:
`_tsugite/examples/CYCLE-feature.md`.
