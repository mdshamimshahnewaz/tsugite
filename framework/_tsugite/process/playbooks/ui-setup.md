# Playbook: UI setup — the six files in `_tsugite/ui/`

> Any agent can follow this. In Claude Code it runs as `/ui-setup`; elsewhere, the owner
> asks for it by name.

You are drafting the six files in `_tsugite/ui/` with the owner. Write **no file** until
`DESIGN APPROVED`.

## 1. Platform first

Ask the questions in `_tsugite/ui/platform.md`: where it runs, what it is built with, which
component library, languages, themes, the accessibility target. Read
`_tsugite/foundation/tech-stack.md` so you do not ask what is already answered.

## 2. Derive or ask

- **A design file or screenshots exist:** read them **once** and derive the values — token
  roles, components and their variants, screen patterns, the shell. Where a value is
  ambiguous (is that spacing 12 or 16?), ask; never average or guess.
- **Nothing exists yet:** propose a small, plain starting set, explain each choice in one
  line, and let the owner change it.

## 3. Draft in conversation

One file at a time, in this order: `platform.md`, `tokens.md`, `components.md`,
`patterns.md`, `content.md`, `rules.md`. For `rules.md`, ask which rules the project will
check automatically and which the owner will review — do not claim a check that will not
exist.

## 4. Approve and write

On `DESIGN APPROVED`, write the approved files with `Status: Approved` and list them. From
then on the written files are the reference. The design source is never re-read on a
feature unless the owner asks for a new extraction.

A full UI setup and a screen built from it: `_tsugite/examples/CYCLE-ui.md`.
