# Screen patterns — {{PROJECT_NAME}}

**Status:** Draft · **Approved by:** — · **Date:** —

> How screens of each kind are laid out, and the frame every screen sits in. Products look
> coherent not because their buttons match but because **every screen of the same kind is
> arranged the same way**. A spec names the pattern for each screen; the agent then builds
> to it — it does not design.
>
> **How to fill it:** describe the shell, then each pattern your product needs. A sketch in
> plain text is enough. When you are happy, set `Status: Approved`.
>
> Filled example: `_tsugite/examples/ui/patterns.md`

---

## The shell

The frame around every screen: navigation, header, where the user is told where they are.

```
[sketch]
```

| Decision | This project |
|---|---|
| Navigation | [where it sits, how it groups, how many levels] |
| Where the user is | [title, breadcrumb, tab…] |
| Account and settings | [where] |
| Theme and language switch | [where] |
| Small screens | [what the shell becomes] |

The shell owns navigation and the frame. Page titles, page actions and filters belong to
the screen's pattern.

## Navigation entries

| Order | Text key | Goes to | Who sees it | Module |
|---|---|---|---|---|
| 1 | [key] | [route or screen] | [roles] | [prefix] |

An entry the user cannot use is hidden, not shown disabled.

## Patterns

One section per kind of screen. Most products need four or five.

### [pattern name, e.g. list]

[What this kind of screen is for.]

```
[sketch]
```

- [rule, e.g. where the main action sits]
- [rule, e.g. where filter state is kept]
- States: loading → [...] · empty → [...] · nothing matches → [...] · error → [...] ·
  no access → [...]

## States every data region needs

Loading, empty, error and no access — each region separately, so one slow source does not
blank the screen. Which component shows each state is in `_tsugite/ui/components.md`; the
words are in `_tsugite/ui/content.md`.

## Adding a pattern

Say which existing pattern the new screen is *not*, and why that one cannot stretch. A new
pattern needs the owner's approval in the spec or plan that needs it.

---

## Change log

Changes after approval need the owner's approval first.

| Date | Change | Why | Approved by |
|---|---|---|---|
| — | — | — | — |
