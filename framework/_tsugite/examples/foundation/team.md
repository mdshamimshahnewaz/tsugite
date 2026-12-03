# Team — Clinic Desk

> Example — a filled copy of `_tsugite/foundation/team.md` for the fictional Clinic Desk project.

---

## People

| Name | Role | Reachable at |
|---|---|---|
| Rahima | Owner — clinic manager | the clinic office, mornings; the team chat any time |
| Tanvir | Developer and tech lead | the team chat; evenings and weekends |
| Nusrat | QA, part-time | the clinic, Tuesdays and Thursdays |

## Who approves each gate

| Gate | Approved by | Backup when they are away |
|---|---|---|
| `PRODUCT APPROVED`, `FOUNDATION APPROVED` | Rahima | — |
| `DESIGN APPROVED` | Rahima | — |
| `SPEC APPROVED` | Rahima | — |
| `PLAN APPROVED`, `TASKS APPROVED` | Tanvir | Rahima |
| `IMPLEMENT` | Tanvir | Rahima |
| `VALIDATION APPROVED` | Rahima, after running the "Seen by the owner" checks together with Nusrat | Rahima alone |
| `BUG:` and `CHORE:` fixes (`IMPLEMENT`) | Tanvir | Rahima |

## How we work

- Branches: one spec per branch, named after the spec ID (`appt-01-book`). A bug fix or a
  chore gets its own short branch.
- Reviews: every pull request needs one approving review — Rahima for specs and validation,
  Tanvir for code. The merged, reviewed pull request is the record of the approval.
- The spec folder is merged to `main` as soon as the spec is approved, to reserve its number.
- CI: `go test ./...`, `npm test`, both lints, then `tsugite check --verify`.
