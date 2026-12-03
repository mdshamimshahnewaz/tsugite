---
name: tsugite-id
description: Allocate the next spec or story identifier in a Tsugite project. Use before creating a spec folder or adding a user story, so numbers stay sequential, are never reused, and do not collide with removed ones.
---

# Tsugite ID

Identifiers live in code markers and test names for years; they can never be corrected
later. Allocate them here, not by eye. The rules are `_tsugite/process/conventions.md`
§ Identifiers.

```bash
tsugite id customers     # next spec in that domain     →  CUST-03
tsugite id CUST          # by prefix
tsugite id billing       # new domain                   →  proposes BILL-01
```

Removed specs keep their folders, so their numbers stay used. Gaps are normal.

**Stories** are numbered inside their spec: read `spec.md` and take the next number,
counting removed stories — their headings stay, marked removed. If US-3 was removed, the
next is US-4.

**A new domain** needs a 4-letter prefix. Propose it and get the owner's agreement before
creating the folder: it will be in every marker of that domain's code.

Propose the ID, then wait for `SPEC APPROVED` before creating anything.
