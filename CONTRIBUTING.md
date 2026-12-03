# Contributing to Tsugite

Thanks for helping. Tsugite is small on purpose; most of the work is keeping it honest.

## Reporting a problem

Open an issue with what you ran, what you expected, and what happened — the command, its
output, your OS, and `tsugite --version`. If the checker reported something wrong, a tiny
folder that reproduces it is worth more than a description.

## Changing it

Read [CLAUDE.md](CLAUDE.md) first. It is written for AI agents working on this repository,
and it is the shortest complete list of the rules for people too. The ones that matter most:

- `framework/` is a **template** copied into other projects. Its `{{PROJECT_NAME}}` and
  `[bracketed]` slots are intentional.
- **Tech-agnostic.** Nothing outside `framework/_tsugite/examples/` names a language,
  framework or stack.
- **One place per rule.** Rules live in `framework/_tsugite/process/`; everything else
  points there.
- **The checker is one file, standard library only, Python 3.10+.** Every behaviour change
  comes with a test; a fixed bug's test says in its docstring what went wrong.
- **The two guides keep the same shape.** Change `START-HERE.md` and `START-HERE.bn.md`
  together.

Before a pull request:

```bash
python3 -m pytest tests -q
ruff check bin/ tests/
```

CI runs both on Linux, Windows and macOS, on Python 3.10 and 3.13.

Add a line to [CHANGELOG.md](CHANGELOG.md) for anything a user would notice.
