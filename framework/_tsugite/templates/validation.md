# Validation — <PREFIX>-<NN> · <spec name>

**Status:** Draft · **Approved by:** — · **Date:** —

> Proof that each acceptance criterion holds. A criterion is **Passed** only when its check
> ran and the result is recorded here (constitution P4). Planned and executed are reported
> separately.

---

## Planned

| AC | What it checks | Planned test |
|---|---|---|
| AC-1.1 | [...] | `<PREFIX>_<NN>_AC1_1_…` |

## Executed

Commands run, date, environment:

```
[command]     [date]     [where]
```

| AC | Test | Result | Evidence |
|---|---|---|---|
| AC-1.1 | `…AC1_1_…` | Passed / Failed / Not run / Deferred | [output summary, or why] |

`Not run` is the honest way to report something not verified. `Passed` with no command in
the block above is a defect.

## Rules

Every `AR-n` and, for screens, every `UR-n` this work touched.

| Rule | Result | Evidence |
|---|---|---|
| [AR-1] | | |

## Constitution

| Principle | Result | Evidence |
|---|---|---|
| P1 | | |

## Footprint

**One row per story, filled while implementing**, from the files actually written. This is
what `tsugite impact` reads, and `tsugite check` verifies that every file named here carries
the story's marker.

| Story | Owns | Touches | Migrations | Contract |
|---|---|---|---|---|
| US-1 | `<file>` | `<file>` (block) | — | — |

In Touches, mark a one-line registration in a file the story does not live in as
`(wiring)`; such a file carries no marker for the story (`_tsugite/process/conventions.md`
§ Code markers). Test files are not listed — they are tied to the story by their names.

## Deviations

Anything changed during implementation that the approved tasks did not mention: config,
lint rules, dependency pins, `.gitignore`. Leave the table empty when there is nothing.

| What changed | Why | Decision |
|---|---|---|
| — | — | — |

The owner decides each row at sign-off: keep (a lasting choice becomes a CONFIRMED `D-n`)
or revert.

## Seen by the owner

What the owner checked first-hand — used the feature, ran the command, looked at the
screen on the devices, themes and languages `_tsugite/ui/platform.md` lists. The agent never
fills the Result column for the owner; until the owner does, it says `Not executed`, with
the steps.

| What | Steps | Result |
|---|---|---|
| [...] | [...] | Not executed |

## Outcome

**Ready for owner sign-off** / **Needs rework**

Gaps, deferred items, follow-up specs:

## Fixes

Bugs fixed after sign-off (`_tsugite/process/workflow.md` § Work that is not a feature). Each
names the criterion that was broken and the test that now proves it.

| Date | Problem | Criterion | Test | Files | Approved by |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

## Small changes

Cosmetic changes after sign-off (`_tsugite/process/workflow.md` § Small changes). These do
not change the status above.

| Date | Request | Files | Checks run | Result |
|---|---|---|---|---|
| — | — | — | — | — |

## Change log

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
