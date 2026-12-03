# Conventions — {{PROJECT_NAME}}

> Identifiers, code markers and test names. These are the load-bearing rules: everything
> else can bend, these cannot, because they live in code for years. `tsugite check` reads
> them exactly as written here.
> How work moves: `_tsugite/process/workflow.md`.

---

## The ID is canonical, the name is decorative

An identifier has to stay stable for years and still be readable. Tsugite separates the
two jobs: **the ID never changes; the human-readable label beside it may be reworded at
any time**, because no tool reads the label.

---

## Identifiers

| ID | What it is | Rules |
|---|---|---|
| `CUST` | Domain prefix | Exactly 4 uppercase letters. Chosen once, never changed. |
| `CUST-01` | Spec | 2 digits, sequential within the domain. Never reused. |
| `CUST-01-US3` | User story | Sequential within the spec. Never reused, even after removal. |
| `CUST-01-AC3.2` | Acceptance criterion | `AC<story>.<n>` — the second criterion of story 3. |
| `CUST-01-T12` | Task | Numbering continues through amendments. |
| `CUST-01-A1` | Amendment | A change to a closed spec. |
| `CUST-01-OQ2` | Open question | Resolved or DEFERRED before the spec is approved. |
| `P-3` | Plan choice | Local to one plan; never referenced from outside it. |
| `D-7` | Project decision | Project-wide, sequential, in `_tsugite/foundation/decisions.md`. |
| `AR-4` | Architecture rule | Project-wide, in `_tsugite/foundation/architecture.md`. |
| `UR-2` | UI rule | Project-wide, in `_tsugite/ui/rules.md`. |

**Four letters**, so near neighbours stay apart: `BILL` (billing) and `BPAY` (bill
payment), not two things fighting over `BIL`. `tsugite id <domain>` proposes one.

**Short form inside one document** (`US-3`, `AC-3.2`, `T12`). **Full form everywhere
else** — markers, other documents, commit messages, conversation: `CUST-01-US3`.

---

## Story slugs

Every story gets a short slug, frozen at birth:

```markdown
### US-3 · logout — `P1`
```

Lowercase, kebab-case, one or two words. It is a **handle, not a description**: if the
feature is renamed, change the wording, never the slug.

---

## Code markers

**The rule.** Every file the work creates or changes carries a marker naming the story or
stories it exists for, on its first comment line:

```
@impl CUST-01-US3   (logout)
```

Tools read the ID only. The parenthesis is for people.

**A file shared by several stories** lists all of them in its file marker, and wraps the
part that belongs to one story in a block, so removing that story is surgical:

```
@impl CUST-01-US1, CUST-01-US3   (list, logout)
...
@impl:start CUST-01-US3   (token revocation)
...
@impl:end
```

A block must always be closed. A file counts as **owned** by a story only when no other
story appears anywhere in it — file marker or block. That is what `tsugite impact` uses to
choose between DELETE and EDIT.

**Markers name stories**, not criteria or tasks. A spec ID alone (`CUST-01`) is allowed for
code that serves the whole spec.

**A story is added to a file's marker only if its behaviour lives in that file.** A
one-line wiring change — registering a route, adding an import, a line in a menu — does not
make the story a part of the file. List that file under Touches in the footprint with
`(wiring)` after it, and leave its marker alone. Without this rule, central files collect
every story that ever passed through them, and removing anything looks like editing
everything.

**Tests are not marked.** A test is tied to its story by its name (see Test names), which is
how `tsugite impact` finds it. Marking test files too lists them twice.

**Files that cannot hold a comment** — JSON, lock files, generated output, images — carry
no marker. List them in the footprint instead.

**Shared infrastructure** — the build, logging, error handling, the authentication layer —
belongs to a platform domain with its own prefix and specs (`_tsugite/process/workflow.md`
§ Work that is not a feature), not to whichever feature first needed it.

**Comment syntax.** Use the file's own comment form; the text after it is identical
everywhere. For example:

```python
# @impl CUST-01-US3
```

```go
// @impl CUST-01-US3
```

The checker looks for `@impl` anywhere on a line, so any language's comment works.
`@impl` must stand alone: documentation tags that merely start with it, such as Javadoc's
`@implNote` or JSDoc's `@implements`, are not markers. It does
not read Markdown files: prose that mentions a marker is documentation, not code.

---

## Test names

A test's name carries the acceptance criterion it proves:

```
<PREFIX>_<NN>_AC<story>_<n>_<readable description>
```

Dots and dashes become underscores. **Case does not matter**, so each language can follow
its own naming rules:

```python
def test_cust_01_ac3_2_override_allowed_when_location_unavailable(): ...
```

```go
func TestCUST_01_AC3_2_OverrideAllowedWhenLocationUnavailable(t *testing.T) { ... }
```

This is the only documentation that verifies itself: "does AC-3.2 still hold?" is one
command — your test runner's filter for `CUST_01_AC3_2`, written in
`_tsugite/foundation/tech-stack.md`.

**The story number is part of the name.** `AC3_2` means story US-3, criterion 2. A
criterion that belongs to no story has nowhere to hang: there is no `AC-X`. An error or
refusal case is a criterion **of the story whose behaviour it guards**.

`tsugite check` finds these names in any file the project owns, and reports one whose
criterion is not declared in its spec.

---

## Folder names

```
_tsugite/specs/CUST-customers/                     <PREFIX>-<domain-slug>
_tsugite/specs/CUST-customers/CUST-01-customer-list/   <spec-id>-<spec-slug>
```

Folders are never renamed and never deleted. A removed spec keeps its folder, so its
number stays used.

---

## Tombstones

A removed story keeps its heading in `spec.md`, marked:

```markdown
### US-3 · logout — removed 2027-04-12 · replaced by single sign-on
```

A removed spec keeps its folder, with `Status: Removed 2027-04-12 — <reason>`.
`tsugite check` turns both into tombstone rows in `INDEX.md`. Without them, a reader who
sees US-1, US-2, US-4 loses half an hour in history working out whether something broke.

---

## Generated and written files

| File | Written by | Edit by hand? |
|---|---|---|
| `_tsugite/specs/INDEX.md` | `tsugite check` | **Never.** Change the specs or the code, then run `check`. |
| Everything else under `_tsugite/` | The owner and the agent, through the gates | Yes, through the workflow. |

---

## Track is not part of any ID

`S`, `M` and `L` change while work is in flight; an ID cannot. The track lives in the spec
header (`Track: M`) and in the index, so two years later a spec without `plan.md` is
explained by `Track: M`, not mistaken for a skipped step.
