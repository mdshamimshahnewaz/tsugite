---
name: tsugite-check
description: Verify that the Tsugite index matches the code and report drift. Use after finishing an implementation and before writing validation.md, when returning to a project after time away, before any removal, and whenever @impl markers, the footprint or _tsugite/specs/INDEX.md may be out of step with the code.
---

# Tsugite check

Rebuilds `_tsugite/specs/INDEX.md` from the specs and the `@impl` markers in the code, and
reports where they disagree. Exit code 1 on any problem, so it works as a CI step.

```bash
tsugite check              # rebuild the index and report
tsugite check --no-write   # report only
python3 _tsugite/bin/tsugite.py check   # the same, with nothing but Python
```

Run it:

- after `IMPLEMENT`, before writing `validation.md` — fixing a marker now costs seconds
- on the first day back after a gap
- before any removal, so `tsugite impact` works from a true index

The full list of what it reports, and what is left to a human, is
`_tsugite/process/workflow.md` § What the checker enforces, and what a human must check.

## Rules

- Never edit `INDEX.md` by hand. If it says something wrong, the specs or the markers are
  wrong — fix those and run `check` again.
- If the footprint and the markers disagree, the code is right: correct the footprint.
- Report what the command printed. Never describe a clean run you did not perform.
