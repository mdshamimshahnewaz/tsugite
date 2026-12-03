# Changelog

## 0.3.3 — a quick start, and proof it runs everywhere

- **README quick start**: install, the guide, the foundation, the first feature and CI, in
  five steps, with a ready GitHub Actions snippet for `check --verify`.
- **`tsugite` with no command** prints the commands and the first step instead of a bare
  argparse error.
- **CI for Tsugite itself**: lint, tests, the Node launcher and the package, on Linux,
  Windows and macOS, Python 3.10 and 3.13. The first run on Windows passed.
- `CONTRIBUTING.md`. A stale `package-lock.json` committed in 0.3.1 is gone.

## 0.3.2 — `check --verify` passes on a fresh install

- The starter `INDEX.md` differed from what `tsugite check` generates, so a team whose CI ran
  `check --verify` failed on the first commit after `init`. The starter is now exactly the
  generated empty index, and a test keeps it that way.

## 0.3.1 — say how to install, before anyone runs `npm i`

- The README opens with an Install section: run `npx tsugite init` inside the project.
  `npm i tsugite` only downloads the package into `node_modules/` and installs nothing —
  the npm page suggests it for every package, and the first person to try it got exactly
  that. No change to the framework or the checker beyond the version number.

## 0.3.0 — a complete cycle, from idea to MVP, with nothing assumed about the stack

**The npm package is now `tsugite`** (`npx tsugite init`). It was published once as
`tsugite-sdd`, which has been unpublished.

**Breaking.** The layout inside `_tsugite/` changed, and tombstones moved out of `INDEX.md`.
There is no migration script; see "Moving from 0.2" below.

### Layout

- `_tsugite/specs/` held both the rules and the work. It is split by who writes what:
  `process/` (Tsugite's own rules: workflow, conventions), `foundation/` (what the owner
  writes once: product, constitution, architecture, tech stack, decisions, glossary),
  `specs/` (the work, one folder per domain — `specs/domains/` is gone) and `templates/`.
- `ui-spec/` is replaced by `ui/`: six short files the owner fills — platform, tokens,
  components, patterns, content, rules — with no stack, no CSS and no language assumed.
  `--no-ui` leaves all of it out, and nothing else breaks.
- New: `foundation/product.md` (idea, modules, MVP / v1 / later — a reference, never a
  requirement) and `foundation/architecture.md` (the `AR-n` rules).
- Gone: `MAP.md` (product.md and AGENTS.md cover it), the starter D-1…D-11 (they repeated
  the workflow), and every bracketed slot in `AGENTS.md` (project specifics live in
  `foundation/`).
- New: `_tsugite/examples/` — a fictional project with every foundation and UI file filled
  in, and three complete Claude Code sessions: kickoff, a gated feature, and a UI feature in
  headless mode. Agents never read it unless asked.
- The guide ships in English and Bengali: `START-HERE.md`, `START-HERE.bn.md`.
  `docs/getting-started.md`, `docs/example.md` and `docs/guide-bn.md` are gone; they
  restated the guide.

### Workflow

- **Headless mode.** `SPEC APPROVED. HEADLESS.` runs plan, tasks, implementation and
  validation without stopping, except for what only the owner can decide. Closing stays
  with the owner.
- **Kickoff.** `/kickoff` takes an idea to an approved product overview and foundation, and
  suggests the first spec. New gate phrases: `PRODUCT APPROVED`, `FOUNDATION APPROVED`.
  `DESIGN APPROVED` (from `/ui-setup`) is now in the gate table.
- **Track S is defined**: a story added to an existing spec, with its own tasks,
  `IMPLEMENT` and validation.
- **The foundation gate is one rule**: constitution, architecture and tech stack
  `Status: Approved`, a real First run command, nothing PROPOSED in decisions, and every
  `ui/` file approved.
- After a spec closes, the agent suggests the next module from `product.md`. It never starts it.
- `workflow.md` now lists exactly what the checker enforces and the three gates a human
  passes. Nothing else is claimed.
- New skill `tsugite-ui` and command `/ui-setup`.

### Teams, bugs and upkeep

- **Who approves what** — `foundation/team.md` names an approver per gate; the agent takes an
  approval only from that person. With pull requests, the review is the record of approval.
- **Working in a team** (`workflow.md`): one spec per branch, reserve the number by merging
  the spec early, resolve an index conflict by re-running `check`, run `check --verify` in CI.
- **Bugs and hotfixes** — `BUG: <what>`: find the broken criterion, write a failing test named
  for it, fix on `IMPLEMENT`, record it in `validation.md` § Fixes.
- **Chores** — `CHORE: <what>` for refactors, renames and upgrades that change no
  behaviour, logged in `specs/maintenance.md`.
- **Shared infrastructure** belongs to a platform domain, set up at kickoff.
- **Marker rule narrowed**: a story is added to a file's marker only if its behaviour lives
  there; a one-line registration is listed as `(wiring)` in the footprint. Tests are not
  marked — their names tie them to the story.
- Playbooks in `_tsugite/process/playbooks/` hold the procedures; the Claude Code commands
  and skills only point at them, so any agent can follow them. `CLAUDE.md` imports
  `_tsugite/AGENTS.md` with `@`, so Claude Code always loads it.
- What a reviewer must check (every changed file marked, the footprint complete) is now
  listed as a review gate instead of being implied.

### Install and upgrade

- **`tsugite upgrade`** replaces Tsugite's own files (process, templates, examples, AGENTS.md,
  the guides, the checker, Tsugite's `.claude` files) and adds new ones, but never touches
  `foundation/`, `ui/`, `specs/` or `solutions/`. `init --force` is gone: it overwrote the
  owner's approved foundation.
- **`init` into a project that already has `CLAUDE.md` or `AGENTS.md`** adds a pointer to the
  end of each instead of silently leaving them, which left the agent unaware of Tsugite.
  `init` lists every existing file it left alone, and refuses a second install.
- The Node launcher tries `py -3` on Windows and skips the Microsoft Store `python3` stub.

### Fixed in the checker

- **No spec could ever close.** The foundation check counted every `PROPOSED` in the
  constitution, including the sentence explaining the word. Approval is now the Status field.
- **`impact` sent shared files to DELETE** when another story's code sat in them as a block.
  A file is owned only if nothing else in it belongs to another story.
- **Specs written without bold headers were invisible**, so a closed spec with no code passed.
- **Lowercase and Go-style test names were invisible**; now matched in any case, in any file.
- **A test for an undeclared criterion of a real story passed.** Criteria are now checked.
- **A marker naming a non-existent spec passed.** Now reported.
- **`tsugite id billing` printed `BILLING-01`.** Prefixes are exactly four letters.
- **The validation template said the footprint was checked; it was not.** It is now: every
  file a closed spec's footprint names must carry the story's marker.
- **Tombstones had to be typed into the generated INDEX.md.** They now come from the story's
  heading in `spec.md` (`— removed <date> · <reason>`) or the spec's Status.
- **Story status in the index was always `live`.** It now follows the spec.
- **`init` from the copied checker failed with a path error.** It now says to use the package.
- **The checker kept a list of stack folders to skip.** It now asks git, or reads the
  project's `.gitignore`, and skips binary files by content.
- **`ruff` results depended on ruff's version.** `ruff.toml` pins the target to Python 3.10,
  the version the launcher promises.
- **Javadoc `@implNote` / `@implSpec` and JSDoc `@implements` were read as markers** with no
  ID, failing every Java and JSDoc codebase. `@impl` must now stand alone.
- **Strings that only looked like test names** (`data_20_ac1_3`) failed CI. Only prefixes of
  the project's own domains count.
- **A stale committed `INDEX.md` passed CI.** `check --verify` fails on it. The index no longer
  carries a build date, so it is identical for identical input and stops causing merge
  conflicts.
- **Two spec folders with the same ID** (two branches, one number) and a spec folder in the
  wrong domain are reported.
- **A console without UTF-8 crashed** the tool after `init` had written its files. Output
  never raises now.
- Every file is read once; without git, ignored folders are pruned instead of walked, and
  nested `.gitignore` files are honoured.
- Test names are printed as written. Backticked footprint entries count even without a dot
  (`Makefile`); `(wiring)` entries are exempt.
- Story status in the index is `draft`, `building` or `done` — `done` means closed, never
  deployed.
- `impact` lists a story's `(wiring)` lines from the footprint, since no marker shows them.
- New: `impact` on a whole spec, `impact` lists the tests to delete, closed specs need
  `tasks.md`, an approved `validation.md` and (track L) an approved `plan.md`,
  `tsugite --version`, and a version stamp in the copied checker.

### Moving from 0.2

Move `_tsugite/specs/{constitution,decisions,tech-stack,glossary}.md` to
`_tsugite/foundation/`, `workflow.md` and `conventions.md` to `_tsugite/process/` (or take
the new ones), `_tsugite/specs/domains/*` to `_tsugite/specs/`, and `templates/` up one
level. Write `architecture.md`. Set `Status: Approved` on the approved foundation files.
For each tombstone row in the old `INDEX.md`, mark the story's heading in its `spec.md`.

## 0.2.0 — renamed to Tsugite, one folder, and the checks that were missing

**Breaking.** The framework was called Musubi and installed itself across a project root.
It is now Tsugite and installs into a single `_tsugite/` folder. Existing projects need
their folders moved and their internal paths rewritten; there is no migration script.

### Layout

- Everything the framework owns lives in `_tsugite/`. The project root keeps `AGENTS.md`
  and `CLAUDE.md` — both pointers — and `.claude/`, which Claude Code requires at the root.
- `sdd/` → `_tsugite/specs/`, `ui-kit/` → `_tsugite/ui-spec/`, `bin/` → `_tsugite/bin/`.
- Every cross-reference in every shipped document is now repo-root-relative. The old
  relative paths were wrong by one level from inside a spec folder: `../../../ui-kit/`
  resolved to `sdd/ui-kit/`, which never existed.
- The command, the package and the skills are `tsugite`, not `musubi`.

### Fixed

- **Phantom tombstones.** The starter `INDEX.md` carries commented-out example rows. The
  parser read inside the HTML comment, so every new project started with a tombstone for
  `ATTD-05-US3`, a story it never had, and the row survived every rebuild. HTML comments
  are stripped before parsing, the status cell must actually begin with `removed`, and the
  example rows are indented so they cannot look like table rows to anything else.
- **Story names showed as an em dash.** `spec.md` declares `### US-1 · list` in §2 and
  repeats a bare `### US-1` in §3 to group the criteria. The second match overwrote the
  first, erasing the slug. An empty slug no longer clobbers a known one.
- **Tests dropped in silence.** A test named for a criterion outside the grammar —
  `AC-X.1` and friends — matched no pattern and vanished: it ran, proved nothing the index
  could see, and `check` still said "no drift". Such names are now reported as drift.
- **`--root` scanned nothing.** The file-size check ran against a path relative to the
  repo root while the process sat elsewhere, raising `OSError` for every file. Any run
  where the root was not the working directory found no markers and reported no drift.
- **The tool failed the lint rules it ships.** The workaround was to exclude `bin/` from
  `ruff`, which every project then inherited. `ruff check` is clean; the exclusion is gone.

### Added

- `_tsugite/START-HERE.md` — the operating manual, installed with the framework.
- `_tsugite/EXAMPLE-CYCLE.md` — one feature from first sentence to closed, in full.
- **The foundation gate** (`workflow.md` §4a). A spec cannot reach `closed` while the
  constitution is a draft, a principle is still `PROPOSED`, or a `D-n` is still `PROPOSED`.
  `check` reports it as a problem and exits non-zero; before that it prints a note on
  every run saying what is still open.
- **First run** in `tech-stack.md` — what a fresh clone needs before the app will start.
  `check` warns while it is a placeholder. A git-ignored build artefact used to leave a
  clone broken with the command surviving only in a chat window.
- **"This approval also approves"** in `tasks.md` — values the agent proposed that the
  owner never stated. Branding placeholders used to ride in unlisted on `TASKS APPROVED`.
- **Deviations** in `validation.md` and `workflow.md` §7 — anything changed during
  `IMPLEMENT` that the approved tasks did not mention. These carry no marker and no
  footprint row, so nothing else recorded them.
- A regression test suite: `python3 -m pytest tests -q`. Every bug above has a test.

## 0.1.0

First release, as Musubi.
