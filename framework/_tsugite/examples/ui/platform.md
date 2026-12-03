# UI platform — Clinic Desk

**Status:** Approved · **Approved by:** Rahima · **Date:** 2026-12-12

> Example — a filled copy of `_tsugite/ui/platform.md` for the fictional Clinic Desk project.

---

## Where it runs

| Platform | Supported | Smallest size we support | Notes |
|---|---|---|---|
| Web, desktop browser | yes | 1280 × 720 | The desk computers: Chrome on Windows |
| Web, phone browser | yes | 360px wide | Doctors check today's list between patients |
| Native phone app | no | — | Not planned |

## Built with

| What | Choice | Version |
|---|---|---|
| UI technology | React with TypeScript, built by Vite | React 19.0.0 · TypeScript 5.7.3 · Vite 6.2.0 |
| Component library | Our own (D-7) | — |
| Icons | Lucide | lucide-react 0.475.0 |
| Where our shared components live | `web/src/components/ui/` | — |
| Where tokens are defined in code | `web/src/styles/tokens.css` | — |

## Design source

Six screenshots of the clinic's old desktop booking program and two of a pharmacy app
Rahima likes, kept in the shared drive under "Clinic Desk / design 2026-12". They were read
once, during `/ui-setup` on 2026-12-12. The files in `_tsugite/ui/` win over them.

## Languages and direction

| Language | Script direction | Default? |
|---|---|---|
| English | left-to-right | yes |
| Bengali | left-to-right | no |

## Themes

Light and dark. The user switches in the account menu; the first visit follows the
device setting.

## Accessibility target

WCAG 2.2 AA. In practice: everything works with the keyboard alone, focus is always
visible, text contrast is at least 4.5:1 in both themes, and nothing breaks at 200% text size.

## How UI work is checked

Automated: the checks named in `_tsugite/ui/rules.md` run with `npm run lint` and `npm test`.
By hand, before a screen's spec closes, Rahima uses it on the desk computer, on a phone at
360px, in both themes, and in Bengali.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| 2026-12-12 | First version, from UI setup | — | Rahima |
