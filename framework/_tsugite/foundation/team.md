# Team — {{PROJECT_NAME}}

> Who approves what. A reference the agent follows: it takes an approval only from the
> person named here for that gate, and writes that person's name in `Approved by`.
>
> **How to fill it:** a one-person project can leave this as it is — the owner approves
> everything. A team names a person (or a role) for each gate. When the team works through
> pull requests, the review on the pull request is the record of the approval
> (`_tsugite/process/workflow.md` § Who approves).
>
> Filled example: `_tsugite/examples/foundation/team.md`

---

## People

| Name | Role | Reachable at |
|---|---|---|
| [name] | Owner | [where] |

## Who approves each gate

| Gate | Approved by | Backup when they are away |
|---|---|---|
| `PRODUCT APPROVED`, `FOUNDATION APPROVED` | Owner | — |
| `DESIGN APPROVED` | Owner | — |
| `SPEC APPROVED` | Owner | — |
| `PLAN APPROVED`, `TASKS APPROVED` | Owner | — |
| `IMPLEMENT` | Owner | — |
| `VALIDATION APPROVED` | Owner | — |
| `BUG:` and `CHORE:` fixes (`IMPLEMENT`) | Owner | — |

## How we work

- Branches: [e.g. one spec per branch, named after the spec ID]
- Reviews: [e.g. one approving review before merge]
- CI: `tsugite check --verify` [and the project's own checks]
