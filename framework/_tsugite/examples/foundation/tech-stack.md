# Tech stack — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-10

> Example — a filled copy of `_tsugite/foundation/tech-stack.md` for the fictional Clinic Desk project.

---

## Versions

| Part | Component | Version |
|---|---|---|
| Service | Go | 1.24.2 |
| Service | pgx (PostgreSQL driver) | 5.7.2 |
| Service | goose (migrations) | 3.24.1 |
| Database | PostgreSQL | 17.4 |
| Web | Node | 22.14.0 |
| Web | TypeScript | 5.7.3 |
| Web | React | 19.0.0 |
| Web | Vite | 6.2.0 |
| Web | Vitest | 3.0.7 |

When an agent writes code for a component whose current version may differ from what it
remembers, it reads that version's own documentation first. Say where it lives:

- Go 1.24: https://go.dev/doc/go1.24
- React 19: https://react.dev/blog/2024/12/05/react-19
- PostgreSQL 17: https://www.postgresql.org/docs/17/

## Commands

The agent runs these verbatim.

| What | Where | Command |
|---|---|---|
| All tests | `api/` | `go test ./...` |
| All tests | `web/` | `npm test` |
| One criterion's tests | `api/` | `go test ./... -run 'APPT_01_AC1_2'` |
| One criterion's tests | `web/` | `npx vitest run -t 'appt_01_ac1_2'` (web test names are lowercase) |
| Lint | `api/` | `go vet ./... && staticcheck ./...` |
| Lint | `web/` | `npm run lint` |
| Type check | `web/` | `npx tsc --noEmit` |
| Build | repo root | `make build` |
| Run locally | repo root | `make dev` |
| Tsugite check | repo root | `tsugite check` |
| CI, on every pull request | repo root | `go test ./...`, `npm test`, both lints, then `tsugite check --verify` |

## First run

**What a fresh clone needs before it will start.** Anything generated and git-ignored — a
built asset, a copied `.env`, a migrated or seeded database, a downloaded binary — belongs
here, in order. Without it, a new clone does not run and the only person who knew the
command said it once in a chat window.

| Step | Where | Command |
|---|---|---|
| 1 | `api/` | `cp .env.example .env` and fill `DATABASE_URL` |
| 2 | repo root | `createdb clinicdesk` |
| 3 | `api/` | `go run ./cmd/migrate up` |
| 4 | `web/` | `npm ci` |
| 5 | `api/` | `go run ./cmd/seed --demo` (four doctors, twenty patients) |

## Approved dependencies

Nothing is added without the owner's approval (constitution P6). Record the version and why.

| Package | Version | Why | Approved |
|---|---|---|---|
| github.com/jackc/pgx/v5 | 5.7.2 | PostgreSQL driver | Rahima, 2026-12-10 |
| github.com/pressly/goose/v3 | 3.24.1 | Migrations | Rahima, 2026-12-10 |
| react, react-dom | 19.0.0 | Web UI | Rahima, 2026-12-10 |
| lucide-react | 0.475.0 | Icons (`_tsugite/ui/platform.md`) | Rahima, 2026-12-12 |
| vitest, @testing-library/react | 3.0.7, 16.2.0 | Web tests | Rahima, 2026-12-10 |

## Environment

- Operating system and shell: Ubuntu 24.04 on the clinic server and on developer laptops; bash.
- Local services and how they start: PostgreSQL 17 as a system service (`sudo systemctl start postgresql`).
- Limits: no containers on the clinic server; no internet needed at run time.
- Environment variables, **by name only**, never values: `DATABASE_URL`, `SESSION_SECRET`, `LISTEN_ADDR`.
