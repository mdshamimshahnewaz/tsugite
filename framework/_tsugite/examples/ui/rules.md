# UI rules — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-12

> Example — a filled copy of `_tsugite/ui/rules.md` for the fictional Clinic Desk project.

---

| ID | Rule | Caught by |
|---|---|---|
| UR-1 | Components use token roles from `_tsugite/ui/tokens.md`, never raw values. | `npm run lint` — `web/scripts/check-tokens.ts` fails on a hex colour or px value outside `tokens.css` |
| UR-2 | Every action's component and variant match its intent in `_tsugite/ui/components.md`. | `web/src/components/ui/intents.test.ts` reads each `action.*` key and its variant |
| UR-3 | No literal user-visible text; every string comes from `_tsugite/ui/content.md`. | ESLint `i18next/no-literal-string` |
| UR-4 | Screens use only inventory components; a screen does not define its own. | ESLint `no-restricted-imports` outside `web/src/components/ui/` |
| UR-5 | Every screen follows a pattern in `_tsugite/ui/patterns.md`, named in its spec. | Review |
| UR-6 | Every data region has loading, empty, error and no-access states. | Review, plus one web test per state for list screens |
| UR-7 | Every colour role has a value in every theme. | `web/src/styles/tokens.test.ts` |
| UR-8 | Every screen works at the smallest size and in every language `platform.md` lists. | review by the owner |

## What these do not catch

Rules check **structure**, not **meaning**. A screen can follow all of them and still be
wrong. Two things close that gap: tests named after acceptance criteria
(`_tsugite/process/conventions.md` § Test names), and the owner using the screen
themselves, recorded in `validation.md`.

## Adding a rule

When drift gets through, do not add a paragraph — add a rule with a check that would have
caught it.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| 2026-12-12 | First version, from UI setup | — | Rahima |
