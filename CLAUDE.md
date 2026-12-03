# Working on Tsugite

This repository is the source of Tsugite, not a project that uses it.

## The one thing to understand first

`framework/` is a **template**. `tsugite init` copies it into other projects:

| Here | Becomes, in a project |
|---|---|
| `framework/_tsugite/` | `_tsugite/` |
| `framework/AGENTS.md`, `framework/CLAUDE.md` | the root pointer files |
| `framework/gitignore` | `.gitignore` (only if the project has none) |
| `framework/claude/` | `.claude/` |
| `bin/tsugite.py` | also copied to `_tsugite/bin/tsugite.py` |

`tsugite upgrade` replaces only what `OWNED` in `bin/tsugite.py` lists; everything else a
project has under `_tsugite/` is the project's. A new file that is not owned is added by
`upgrade` only if missing. Keep `OWNED` and `UI_ONLY` in step with `framework/`.

So `{{PROJECT_NAME}}` and the `[bracketed]` slots in `framework/` are intentional — they are
filled at install time. Do not "fix" them. This file is for working **on** Tsugite;
`framework/CLAUDE.md` is what a project gets.

## Before any commit

```bash
python3 -m pytest tests -q
ruff check bin/ tests/
```

Both must pass. (No local install? `uvx --with pytest pytest tests -q` and `uvx ruff check bin/ tests/`.)

## Rules

- **Tech-agnostic.** Nothing in `framework/` outside `_tsugite/examples/` names a language,
  framework, database or stack. Where code is shown, show two languages or none.
  `tests/test_install.py::test_framework_assumes_no_stack` guards this.
- **One place per rule.** The rules live in `framework/_tsugite/process/`. Guides and skills
  point at them; they do not restate them. `docs/` holds only `why.md`.
- **Docs claim only what the checker enforces**, or name it as a human gate
  (`workflow.md` § What the checker enforces, and what a human must check).
- **`bin/tsugite.py` is one file, standard library only, Python 3.10+.**
- **Every behaviour change to `bin/tsugite.py` gets a test** in `tests/`. A fixed bug's test
  says in its docstring what went wrong.
- **Every backticked path in a shipped file resolves** — the install tests check it.
- **The two guides keep the same shape.** Change `START-HERE.md` and `START-HERE.bn.md`
  together; a test compares their headings.
- **Repository files are English.** The only exception is `framework/_tsugite/START-HERE.bn.md`.
- Do not reorganise or rename files without asking.
