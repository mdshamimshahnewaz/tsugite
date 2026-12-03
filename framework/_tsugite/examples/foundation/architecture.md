# Architecture — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-10

> Example — a filled copy of `_tsugite/foundation/architecture.md` for the fictional Clinic Desk project.

---

## Shape

One Go service and one web app, both running on a small server in the clinic's back office.
The service owns all data and all decisions; the web app is the only client. Everything
works on the clinic's local network, so a dropped internet connection never stops the desk.

```
[ browser at the desk / doctor's phone ]
              │  HTTPS, JSON, /api/v1
              ▼
[ Go service: one binary, one package per module ]
              │
              ▼
[ PostgreSQL: one schema per module ]
```

## Parts

| Part | Owns | Talks to | Never does |
|---|---|---|---|
| Web app (`web/`) | What the user sees, form state, the URL | The Go service, only through `web/src/api/client.ts` | Decide who may do something; talk to the database |
| Go service (`api/`) | Every business rule, every permission, all data | PostgreSQL; later the SMS provider | Render screens |
| PostgreSQL | The data, in one schema per module | — | Hold logic beyond constraints |

## Modules and boundaries

A module is a domain (`_tsugite/specs/<PREFIX>-<domain>/`) and a Go package
(`api/<module>/`) with its own PostgreSQL schema. A module owns its tables outright. Another
module uses it only through the interface in its `port.go`, which is the domain's Exposes
table made into code. Appointments needs free slots: it calls `schedules.Port.FreeSlots`,
it never reads the schedules tables.

Code that no feature owns — the HTTP server and its middleware, sign-in and sessions,
logging, configuration, the migration runner — is the platform domain **CORE**
(`api/internal/` and `web/src/app/`), with specs of its own. A feature never adds itself to
that code's markers, so removing a feature never touches the plumbing.

## Rules

| ID | Rule | Caught by |
|---|---|---|
| AR-1 | A module's SQL touches only its own schema: no query, join or foreign key across schemas. | `TestArch_NoCrossSchemaSQL` in `api/internal/archtest` |
| AR-2 | A module imports another only through its `port.go`, never its internal packages. | `TestArch_PortsOnly` in `api/internal/archtest` |
| AR-3 | Every handler declares who may call it with `auth.Require(role…)`; the web app may hide a control but never decides. | A refusal-case test for every operation |
| AR-4 | The web app reaches the service only through `web/src/api/client.ts`. | ESLint `no-restricted-globals` on `fetch` outside that file |
| AR-5 | Times are stored in UTC and shown in the clinic's zone, Asia/Dhaka. | Review |
| AR-6 | Errors have one shape, `{ "error": { "code": "...", "message": "..." } }`, and never carry internals. | Handler tests assert the shape |

## Errors, security and configuration

Staff sign in with a username and password; the service sets an HTTP-only session cookie
(D-2). Roles are `desk`, `doctor` and `manager`; authorisation is decided in the handler by
AR-3. Configuration comes from environment variables read once at start-up in
`api/internal/config`. Secrets never leave the environment.

## Testing

Go tests sit beside the code (`*_test.go`) and run against a real PostgreSQL database that
each test run creates and drops. Web tests use Vitest and Testing Library beside the
component (`*.test.tsx`). An acceptance criterion about a rule or a permission gets a Go
test; one about what a screen shows gets a web test; one about how a screen looks is checked
by Rahima and recorded in `validation.md`.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| 2026-12-10 | First version, from kickoff | — | Rahima |
