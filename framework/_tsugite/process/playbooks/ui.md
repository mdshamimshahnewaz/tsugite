# Playbook: UI work — looking up, not deciding

> Any agent follows this whenever work touches anything a user sees. In Claude Code it is
> the `tsugite-ui` skill.

Screens stay consistent when every choice is **looked up, not decided**. This skill is the
lookup procedure. The rules themselves are the project's, in `_tsugite/ui/`.

## Before writing any UI

Read `_tsugite/ui/platform.md` and `_tsugite/ui/rules.md`, then the files the work needs:

| You are deciding | Look it up in |
|---|---|
| Which component, which variant, which icon | `_tsugite/ui/components.md` |
| Where things sit on the screen, the shell | `_tsugite/ui/patterns.md` |
| A colour, a space, a size, a radius | `_tsugite/ui/tokens.md` — by role, never a raw value |
| Any text the user reads | `_tsugite/ui/content.md`, and domain words from `_tsugite/foundation/glossary.md` |
| A number or date format | `_tsugite/ui/tokens.md` § Numbers and dates |

## While specifying

- Name the pattern for every screen in the spec's Screens table.
- A new shared component, pattern or string is an open question for the owner, never a
  quiet addition.

## While writing tasks

Put the lookups in each UI task's digest, with IDs: the pattern, the components and
variants, the text keys, the `UR-n` rules that apply. Implementation then needs nothing else.

## While implementing

- Use only inventory components. Use token roles only.
- No literal text: add the key to `content.md` first.
- Every data region gets loading, empty, error and no-access states.
- If the lookup has no answer, **stop and ask** — an intent missing from
  `components.md` is a gap in the rules, and improvising it is how drift starts.
- A value you chose that the owner did not state goes in the "This approval also approves"
  table.

## While validating

- Fill the Rules table for every `UR-n` the work touched, with evidence.
- Run the project's own UI checks named in `rules.md`.
- Never mark the owner's check as done. Write the steps under "Seen by the owner": which
  screens, on which devices, themes and languages.
