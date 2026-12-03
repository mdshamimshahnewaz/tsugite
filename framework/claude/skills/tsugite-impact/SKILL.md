---
name: tsugite-impact
description: Work out exactly what code a user story or spec touches before removing or changing it. Use whenever the owner asks to remove, delete, drop, retire or substantially change a feature, story or spec, or asks what would break if something changed.
---

# Tsugite impact

Answers *"what exactly changes if I touch this?"* from the markers and the footprint,
without reading the codebase.

```bash
tsugite check                 # first, if the index may be stale
tsugite impact CUST-01-US2    # one story
tsugite impact CUST-01        # a whole spec
```

It reports:

- **DELETE** — files nothing else lives in. They go entirely.
- **EDIT** — files shared with other stories, and the line of each block to remove.
  Wiring lines (`(wiring)` in the footprint) are listed too — they carry no marker.
- **TESTS** — tests named for the story's criteria.
- **DECIDE** — from the footprint: migrations, contracts, data already written. No tool
  settles these.

## Rules

- Present the report and **stop**. Removal is destructive; the owner decides.
- Never guess at a DECIDE item. "The migration can probably be dropped" is how data is lost.
- If there is no footprint row, say so plainly — the missing row is itself the finding.

After the owner approves, follow `_tsugite/process/workflow.md` § Removing something.
