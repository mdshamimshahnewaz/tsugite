#!/usr/bin/env python3
"""Tsugite - spec-driven development where code is tied to the story that asked for it.

    tsugite check [--verify]  rebuild _tsugite/specs/INDEX.md and report drift
    tsugite impact <ID>       what changes if this story or spec is removed
    tsugite id <domain>       the next free spec ID in a domain
    tsugite init [dir]        install Tsugite into a project      (from the package only)
    tsugite upgrade [dir]     update Tsugite's own files, never yours (from the package only)

Standard library only, Python 3.10+. Run from the repository root, or pass --root.
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

VERSION = "0.3.3"

# --------------------------------------------------------------------------- layout

HOME = Path("_tsugite")                 # everything Tsugite owns lives under here
FOUNDATION = HOME / "foundation"
UI = HOME / "ui"
SPECS = HOME / "specs"
INDEX = SPECS / "INDEX.md"
CONSTITUTION = FOUNDATION / "constitution.md"
ARCHITECTURE = FOUNDATION / "architecture.md"
TECH_STACK = FOUNDATION / "tech-stack.md"
DECISIONS = FOUNDATION / "decisions.md"

# The foundation files a spec cannot close without. product.md, team.md and glossary.md
# are references: they describe, they do not bind, so they are not gated.
MUST_BE_APPROVED = (CONSTITUTION, ARCHITECTURE, TECH_STACK)

# Installed only when the project has screens. `init --no-ui` leaves all of it out.
UI_ONLY = (
    ("_tsugite", "ui"),
    ("_tsugite", "examples", "ui"),
    ("_tsugite", "examples", "CYCLE-ui.md"),
    ("_tsugite", "process", "playbooks", "ui.md"),
    ("_tsugite", "process", "playbooks", "ui-setup.md"),
    ("claude", "skills", "tsugite-ui"),
    ("claude", "commands", "ui-setup.md"),
)

# Files Tsugite owns in a project. `upgrade` replaces these; everything else under
# _tsugite/ (foundation, ui, specs, solutions) is the project's and is never overwritten.
OWNED = (
    ("_tsugite", "process"),
    ("_tsugite", "templates"),
    ("_tsugite", "examples"),
    ("_tsugite", "AGENTS.md"),
    ("_tsugite", "START-HERE.md"),
    ("_tsugite", "START-HERE.bn.md"),
    ("claude",),
)

POINTER_MARK = "_tsugite/AGENTS.md"

# Tsugite's own folders describe markers; they never carry them.
ALWAYS_SKIP = {".git", "_tsugite", ".claude"}
MAX_BYTES = 2_000_000

# --------------------------------------------------------------------------- grammar

PREFIX = r"[A-Z]{4}"
SPEC_ID = PREFIX + r"-\d{2}"
ID_RE = SPEC_ID + r"(?:-(?:US\d+|AC\d+\.\d+|T\d+|A\d+|OQ\d+))?"
STORY_ID_RE = re.compile(rf"({SPEC_ID})-US(\d+)")
# `@impl` must stand alone: Javadoc's @implNote / @implSpec and JSDoc's @implements are
# not markers. Reading them as markers failed every Java and JSDoc codebase on day one.
MARKER_RE = re.compile(
    r"@impl(?P<block>:start|:end)?(?![\w-])\s*"
    r"(?P<ids>(?:" + ID_RE + r")(?:\s*,\s*" + ID_RE + r")*)?"
)
STORY_HEAD_RE = re.compile(r"^#{2,4}\s*(?P<id>US-\d+)\b(?P<rest>.*)$", re.MULTILINE)
SLUG_RE = re.compile(r"^\s*[·:—-]\s*(?P<slug>[\w-]+)")
REMOVED_RE = re.compile(
    r"removed\s+(?P<date>\d{4}-\d{2}-\d{2})\s*(?:[·:—-]\s*(?P<why>.*))?$", re.IGNORECASE)
CRITERION_RE = re.compile(r"\bAC-(\d+)\.(\d+)\b")
# Test names: CUST_01_AC1_2 in any case, so each language may follow its own naming rules.
# Go-style names glue the ID to "Test" (TestCUST_01_AC3_2), so that prefix may touch it.
TEST_ID_RE = re.compile(
    r"(?:(?<=[Tt]est)|(?<=TEST)|(?<![A-Za-z0-9]))"
    r"([A-Za-z]{4})_(\d{2})_[Aa][Cc]([A-Za-z0-9]+)_(\d+)(?!\d)")
PLACEHOLDER_RE = re.compile(r"\[[^\]\n]{3,}\]")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)


def header_field(text: str, name: str) -> str:
    """Read `Status: X` or `**Status:** X` from a document's header.

    Only the header is read: everything above the first `## ` heading. A spec written
    without bold used to be invisible, so a closed spec with no code passed as "no drift".
    """
    head = re.split(r"^##\s", text, maxsplit=1, flags=re.MULTILINE)[0]
    m = re.search(rf"\*{{0,2}}\b{name}\b\*{{0,2}}\s*:\s*\*{{0,2}}\s*(?P<v>[^·\n]*)",
                  head, re.IGNORECASE)
    return m.group("v").strip(" *") if m else ""


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def status_of(path: Path) -> str:
    return header_field(read_text(path), "Status").lower() if path.is_file() else ""


# --------------------------------------------------------------------------- model

@dataclass
class Marker:
    path: Path
    line: int
    ids: list[str]
    kind: str  # "file", "start", "end"


@dataclass
class Story:
    id: str                # US-3
    slug: str = ""
    spec: str = ""
    removed: str = ""      # "removed 2027-04-12 · reason" when this is a tombstone

    @property
    def full(self) -> str:
        return f"{self.spec}-{self.id.replace('-', '')}"


@dataclass
class Spec:
    id: str
    slug: str = ""
    domain: str = ""
    track: str = ""
    status: str = "draft"
    stories: dict[str, Story] = field(default_factory=dict)
    criteria: set[str] = field(default_factory=set)   # {"1.1", "1.2"}
    path: Path | None = None

    @property
    def removed(self) -> str:
        return self.status if self.status.startswith("removed") else ""


@dataclass
class Domain:
    prefix: str
    name: str = ""
    code: str = ""
    specs: dict[str, Spec] = field(default_factory=dict)


@dataclass
class Repo:
    domains: dict[str, Domain] = field(default_factory=dict)
    markers: list[Marker] = field(default_factory=list)
    texts: dict[Path, str] = field(default_factory=dict)   # every scannable file, read once
    layout: list[str] = field(default_factory=list)        # problems in the specs folder itself

    @property
    def files(self) -> list[Path]:
        return sorted(self.texts)

    def all_specs(self) -> dict[str, Spec]:
        return {s.id: s for d in self.domains.values() for s in d.specs.values()}

    def live_stories(self) -> dict[str, Story]:
        return {
            st.full: st
            for s in self.all_specs().values() if not s.removed
            for st in s.stories.values() if not st.removed
        }

    def tombstones(self) -> dict[str, str]:
        """Removed IDs and why. They come from spec.md, so INDEX.md is never edited by hand."""
        out: dict[str, str] = {}
        for s in self.all_specs().values():
            if s.removed:
                out[s.id] = s.removed
            for st in s.stories.values():
                if st.removed or s.removed:
                    out[st.full] = st.removed or s.removed
        return out


# --------------------------------------------------------------------------- scan

def _ignore_patterns(gitignore: Path) -> list[str]:
    pats = []
    for line in read_text(gitignore).splitlines():
        line = line.strip()
        if line and not line.startswith(("#", "!")):
            pats.append(line.strip("/"))
    return pats


def _ignored(rel: Path, patterns: list[str]) -> bool:
    posix = rel.as_posix()
    for pat in patterns:
        if "/" in pat:
            if fnmatch.fnmatch(posix, pat) or posix.startswith(pat + "/"):
                return True
        elif any(fnmatch.fnmatch(part, pat) for part in rel.parts):
            return True
    return False


def _walk(root: Path) -> list[Path]:
    """Fallback without git: walk the tree, honouring every .gitignore on the way down.

    Ignored folders are pruned, not walked and then filtered, so a dependency folder with a
    hundred thousand files costs nothing. Negated patterns (`!`) are not supported here;
    with git present, git decides exactly.
    """
    found: list[Path] = []
    rules: list[tuple[Path, list[str]]] = []
    for dirpath, dirnames, filenames in os.walk(root):
        here = Path(dirpath)
        rel_here = here.relative_to(root)
        if (here / ".gitignore").is_file():
            rules.append((rel_here, _ignore_patterns(here / ".gitignore")))

        def ignored(rel: Path) -> bool:
            for base, pats in rules:
                inside = base == Path(".") or base in rel.parents
                if inside and _ignored(rel if base == Path(".") else rel.relative_to(base), pats):
                    return True
            return False

        dirnames[:] = [d for d in dirnames
                       if d not in ALWAYS_SKIP and not ignored(rel_here / d)]
        found += [rel_here / f for f in filenames if not ignored(rel_here / f)]
    return found


def _candidates(root: Path) -> list[Path]:
    try:
        out = subprocess.run(
            ["git", "ls-files", "-co", "--exclude-standard", "-z"],
            cwd=root, capture_output=True, timeout=60, check=False,
        )
        if out.returncode == 0:
            return [Path(p) for p in out.stdout.decode("utf-8", "ignore").split("\0") if p]
    except (OSError, subprocess.SubprocessError):
        pass
    return _walk(root)


def read_project(root: Path) -> dict[Path, str]:
    """Every text file the project owns, relative to root, read exactly once.

    The project's own ignore rules decide what is not its code, so the checker needs no
    list of any stack's build folders. Binary files are recognised by content.

    The file-size check once ran against a path relative to the repo root while the process
    sat elsewhere, so `--root` scanned nothing and reported "no drift". Only full paths are
    stat-ed now.
    """
    texts: dict[Path, str] = {}
    for rel in _candidates(root):
        if any(part in ALWAYS_SKIP for part in rel.parts):
            continue
        if rel.suffix.lower() == ".md":   # prose describes markers; code carries them
            continue
        full = root / rel
        try:
            if not full.is_file() or full.stat().st_size > MAX_BYTES:
                continue
            data = full.read_bytes()
        except OSError:
            continue
        if b"\0" in data[:8192]:
            continue
        texts[rel] = data.decode("utf-8", "ignore")
    return texts


def scan_markers(texts: dict[Path, str]) -> list[Marker]:
    found: list[Marker] = []
    for rel in sorted(texts):
        text = texts[rel]
        if "@impl" not in text:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            m = MARKER_RE.search(line)
            if not m:
                continue
            kind = {":start": "start", ":end": "end"}.get(m.group("block") or "", "file")
            ids = [i.strip() for i in (m.group("ids") or "").split(",") if i.strip()]
            found.append(Marker(rel, n, ids, kind))
    return found


def read_spec(sdir: Path, spec_id: str, slug: str, prefix: str) -> Spec:
    spec = Spec(id=spec_id, slug=slug, domain=prefix, path=sdir)
    smd = sdir / "spec.md"
    if not smd.is_file():
        return spec
    txt = HTML_COMMENT_RE.sub("", read_text(smd))
    track = header_field(txt, "Track").split()
    spec.track = track[0].strip(" ·*") if track else ""
    spec.status = header_field(txt, "Status").lower() or "draft"
    for sm in STORY_HEAD_RE.finditer(txt):
        stid, rest = sm.group("id"), sm.group("rest")
        sl = SLUG_RE.match(rest)
        gone = REMOVED_RE.search(rest)
        story = spec.stories.get(stid)
        if story is None:
            story = spec.stories[stid] = Story(id=stid, spec=spec.id)
        # The Stories section declares "### US-1 · list"; the criteria repeat a bare
        # "### US-1". The bare one once erased the slug.
        if sl and not story.slug:
            story.slug = sl.group("slug")
        if gone:
            why = (gone.group("why") or "").strip()
            story.removed = f"removed {gone.group('date')}" + (f" · {why}" if why else "")
    spec.criteria = {f"{a}.{b}" for a, b in CRITERION_RE.findall(txt)}
    return spec


def read_specs(root: Path) -> tuple[dict[str, Domain], list[str]]:
    domains: dict[str, Domain] = {}
    layout: list[str] = []
    seen: dict[str, Path] = {}
    base = root / SPECS
    if not base.is_dir():
        return domains, layout
    code_re = r"\*{0,2}Code\*{0,2}\s*:\s*\*{0,2}\s*`?([^`\n·]+)`?"
    for ddir in sorted(p for p in base.iterdir() if p.is_dir()):
        m = re.fullmatch(rf"({PREFIX})-(.+)", ddir.name)
        if not m:
            layout.append(f"{ddir.relative_to(root)}  is not <PREFIX>-<domain> (4 capital letters)")
            continue
        dom = Domain(prefix=m.group(1), name=m.group(2))
        if c := re.search(code_re, read_text(ddir / "domain.md")):
            dom.code = c.group(1).strip()
        for sdir in sorted(p for p in ddir.iterdir() if p.is_dir()):
            sm = re.fullmatch(rf"({SPEC_ID})-(.+)", sdir.name)
            if not sm:
                continue
            rel = sdir.relative_to(root)
            if not sm.group(1).startswith(dom.prefix + "-"):
                layout.append(f"{rel}  sits in domain {dom.prefix}, but its ID says otherwise")
            if sm.group(1) in seen:
                # Two branches each took the next free number and both merged.
                layout.append(f"{rel}  reuses {sm.group(1)}, already used by {seen[sm.group(1)]}")
                continue
            seen[sm.group(1)] = rel
            dom.specs[sm.group(1)] = read_spec(sdir, sm.group(1), sm.group(2), dom.prefix)
        domains[dom.prefix] = dom
    return domains, layout


def load(root: Path) -> Repo:
    texts = read_project(root)
    domains, layout = read_specs(root)
    return Repo(domains=domains, markers=scan_markers(texts), texts=texts, layout=layout)


# --------------------------------------------------------------------------- foundation

def first_run_missing(root: Path) -> bool:
    """True when tech-stack.md still has no real bootstrap command.

    A generated file that is git-ignored — built assets, a copied .env, a seeded database —
    leaves a fresh clone broken, and the one person who knew the command was in a chat
    window. The command belongs here.
    """
    txt = read_text(root / TECH_STACK)
    block = re.search(r"^##\s*First run.*?$(.*?)(?=^##\s|\Z)", txt, re.MULTILINE | re.DOTALL)
    if not block:
        return True
    rows = [ln for ln in block.group(1).splitlines()
            if ln.strip().startswith("|") and not re.fullmatch(r"[|\s:-]+", ln.strip())]
    for row in rows[1:]:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        cmd = cells[-1] if cells else ""
        if cmd and cmd not in {"—", "-"} and not PLACEHOLDER_RE.search(row):
            return False
    return True


def foundation_gaps(root: Path) -> list[str]:
    """What is still unapproved in the project's foundation.

    A closed spec asserts that the work satisfies the constitution and the architecture.
    While those are drafts, nobody has agreed to the thing being satisfied.

    This once counted every `PROPOSED` in constitution.md, including the sentence that
    explains the word, so an owner who approved everything still could not close a spec.
    Approval is now one field per file.
    """
    gaps: list[str] = []
    for f in MUST_BE_APPROVED:
        if not (root / f).is_file():
            gaps.append(f"{f.as_posix()} is missing")
        elif (st := status_of(root / f)) != "approved":
            gaps.append(f"{f.as_posix()} is '{st or 'unset'}', not Approved")
    if (root / TECH_STACK).is_file() and first_run_missing(root):
        gaps.append(f"{TECH_STACK.as_posix()} § First run has no real command")
    dec = root / DECISIONS
    if dec.is_file():
        block = re.search(r"^##\s*PROPOSED.*?$(.*?)(?=^##\s|\Z)", read_text(dec),
                          re.MULTILINE | re.DOTALL)
        if block and (ids := re.findall(r"^\|\s*(D-\d+)\s*\|", block.group(1), re.MULTILINE)):
            gaps.append(f"{DECISIONS.as_posix()} has decision(s) still PROPOSED: {', '.join(ids)}")
    if (root / UI).is_dir():
        for f in sorted((root / UI).glob("*.md")):
            if (st := status_of(f)) != "approved":
                gaps.append(f"{f.relative_to(root).as_posix()} is '{st or 'unset'}', not Approved")
    return gaps


# --------------------------------------------------------------------------- analysis

def files_by_id(repo: Repo) -> dict[str, set[Path]]:
    out: dict[str, set[Path]] = defaultdict(set)
    for m in repo.markers:
        if m.kind != "end":
            for i in m.ids:
                out[i].add(m.path)
    return out


@dataclass
class CriterionRef:
    path: Path
    name: str       # as written, e.g. cust_01_ac1_2
    story: str      # CUST-01-US1
    criterion: str  # 1.2
    prefix: str     # CUST


def find_tests(repo: Repo) -> list[CriterionRef]:
    """Every acceptance-criterion reference in the code, in any case.

    Lowercase names (`test_cust_01_ac1_1_...`) were once invisible, and criteria outside the
    grammar (`AC-X.1`) were dropped in silence: the test ran, proved nothing the index could
    see, and `check` still said "no drift".
    """
    refs: list[CriterionRef] = []
    for rel in repo.files:
        for m in TEST_ID_RE.finditer(repo.texts[rel]):
            pre, num, story, n = m.groups()
            refs.append(CriterionRef(rel, m.group(0), f"{pre.upper()}-{num}-US{story.upper()}",
                                     f"{story.upper()}.{n}", pre.upper()))
    return refs


def criterion_problems(repo: Repo, tests: list[CriterionRef]) -> list[str]:
    issues = []
    specs = repo.all_specs()
    live = repo.live_stories()
    dead = repo.tombstones()
    for t in tests:
        # A string that only looks like a test name (`data_20_ac1_3`) is not one unless its
        # prefix is a domain this project has. Reporting it failed CI on unrelated code.
        if t.prefix not in repo.domains:
            continue
        where = f"{t.path.as_posix()}  {t.name}"
        spec = specs.get(t.story.rsplit("-", 1)[0])
        if t.story in dead:
            issues.append(f"{where}  tests {t.story}, which was removed ({dead[t.story]})")
        elif t.story not in live or spec is None:
            issues.append(f"{where}  names a criterion no story declares (conventions.md § Test names)")
        elif t.criterion not in spec.criteria:
            issues.append(f"{where}  AC-{t.criterion} is not declared in {spec.id}/spec.md")
    return issues


def footprint(spec: Spec) -> dict[str, dict[str, str]]:
    """The Footprint table of a spec's validation.md, keyed by story (US-1)."""
    out: dict[str, dict[str, str]] = {}
    if not spec.path or not (spec.path / "validation.md").is_file():
        return out
    txt = HTML_COMMENT_RE.sub("", read_text(spec.path / "validation.md"))
    sect = re.search(r"^#+[^\n]*Footprint[^\n]*$(.*?)(?=^#+\s|\Z)", txt, re.MULTILINE | re.DOTALL)
    if not sect:
        return out
    cols = ["owns", "touches", "migrations", "contract"]
    for line in sect.group(1).splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.fullmatch(r"(?:.*-)?US-?(\d+)", cells[0]) if cells else None
        if m:
            out[f"US-{m.group(1)}"] = dict(zip(cols, cells[1:]))
    return out


def file_tokens(cell: str, *, skip_wiring: bool = False) -> list[str]:
    """File names in a footprint cell.

    Backticked names count whatever they look like (`Makefile` has no dot). Entries marked
    `(wiring)` — a one-line registration in a file the story does not live in — carry no
    marker by design, so they are not checked.
    """
    if not cell or cell in {"—", "-"}:
        return []
    out = []
    for part in cell.split(","):
        if skip_wiring and "(wiring)" in part:
            continue
        ticks = re.findall(r"`([^`]+)`", part)
        if ticks:
            out += ticks
        else:
            name = re.sub(r"\(.*?\)", "", part).strip()
            if name and name not in {"—", "-"} and ("." in name or "/" in name):
                out.append(name)
    return out


def closed_spec_problems(repo: Repo, root: Path) -> list[str]:
    issues = []
    fb = files_by_id(repo)
    for spec in repo.all_specs().values():
        if spec.status != "closed":
            continue
        assert spec.path
        rel = spec.path.relative_to(root).as_posix()
        if not (spec.path / "tasks.md").is_file():
            issues.append(f"{spec.id} is closed but {rel}/tasks.md does not exist")
        if (st := status_of(spec.path / "validation.md")) != "approved":
            issues.append(f"{spec.id} is closed but {rel}/validation.md is "
                          f"'{st or 'missing'}', not Approved")
        if spec.track.upper() == "L" and status_of(spec.path / "plan.md") != "approved":
            issues.append(f"{spec.id} is track L and closed, but {rel}/plan.md is not Approved")
        fp = footprint(spec)
        for st in spec.stories.values():
            if st.removed:
                continue
            if st.full not in fb:
                issues.append(f"{st.full} ({st.slug}) is in a closed spec but no code carries its marker")
            row = fp.get(st.id, {})
            carried = fb.get(st.full, set())
            named = file_tokens(row.get("owns", "")) + file_tokens(row.get("touches", ""), skip_wiring=True)
            for tok in named:
                if not any(p.as_posix() == tok or p.as_posix().endswith("/" + tok) for p in carried):
                    issues.append(f"{rel}/validation.md footprint lists {tok} for {st.id}, "
                                  f"but no file of that name carries {st.full}")
    return issues


def problems(repo: Repo, root: Path, tests: list[CriterionRef], gaps: list[str]) -> list[str]:
    issues: list[str] = list(repo.layout)
    live = repo.live_stories()
    dead = repo.tombstones()
    specs = repo.all_specs()

    # unclosed / unopened blocks, per file
    per_file: dict[Path, list[Marker]] = defaultdict(list)
    for m in repo.markers:
        per_file[m.path].append(m)
    for path, ms in per_file.items():
        depth = 0
        for m in sorted(ms, key=lambda x: x.line):
            if m.kind == "start":
                depth += 1
            elif m.kind == "end":
                depth -= 1
                if depth < 0:
                    issues.append(f"{path.as_posix()}:{m.line}  @impl:end with no matching @impl:start")
                    depth = 0
        if depth > 0:
            issues.append(f"{path.as_posix()}  {depth} unclosed @impl:start block(s)")

    # markers naming something no spec declares
    for m in repo.markers:
        if m.kind == "end":
            continue
        where = f"{m.path.as_posix()}:{m.line}"
        if not m.ids:
            issues.append(f"{where}  @impl marker with no ID")
        for i in m.ids:
            if i in dead:
                issues.append(f"{where}  {i} was removed ({dead[i]}) but code still carries it")
            elif re.fullmatch(SPEC_ID, i):
                if i not in specs:
                    issues.append(f"{where}  {i} is not a spec that exists")
            elif not STORY_ID_RE.fullmatch(i):
                issues.append(f"{where}  {i} — markers name stories, not criteria or tasks")
            elif i not in live:
                issues.append(f"{where}  {i} is not declared in any spec")

    issues += closed_spec_problems(repo, root)
    issues += criterion_problems(repo, tests)

    if gaps:
        closed = sorted(s.id for s in specs.values() if s.status == "closed")
        if closed:
            issues.append(f"{', '.join(closed)} closed, but the foundation is not approved:")
            issues.extend(f"    {g}" for g in gaps)
    return issues


# --------------------------------------------------------------------------- output

def story_status(spec: Spec) -> str:
    # "done" means the spec is closed — not that anything is deployed. Tsugite does not
    # track releases.
    return {"closed": "done", "approved": "building"}.get(spec.status, "draft")


def build_index(repo: Repo, tests: list[CriterionRef]) -> str:
    """The index, byte-for-byte the same for the same specs and code.

    It once carried the date it was built, so it changed every day on every branch, every
    merge conflicted on it, and a stale copy could not be told from a fresh one.
    """
    fb = files_by_id(repo)
    counts: dict[str, int] = defaultdict(int)
    for t in tests:
        counts[t.story] += 1
    rows: list[str] = []
    for prefix in sorted(repo.domains):
        dom = repo.domains[prefix]
        rows.append(f"| {prefix} | domain | {dom.name} | — | — | {dom.code or '—'} | — |")
        for sid in sorted(dom.specs):
            spec = dom.specs[sid]
            rows.append(f"| {spec.id} | spec | {spec.slug} | {spec.track or '—'} | {spec.status} | — | — |")
            for st in sorted(spec.stories.values(), key=lambda s: int(s.id[3:])):
                gone = st.removed or spec.removed
                if gone:
                    rows.append(f"| {st.full} | story | {st.slug or '—'} | — | {gone} | — | — |")
                    continue
                files = sorted(fb.get(st.full, []))
                shown = ", ".join(f.name for f in files[:3]) + (f", +{len(files) - 3}" if len(files) > 3 else "")
                rows.append(f"| {st.full} | story | {st.slug or '—'} | — | {story_status(spec)} | "
                            f"{shown or '—'} | {counts.get(st.full, 0) or '—'} |")
    body = "\n".join(rows) if rows else "| — | — | — | — | — | — | — |"
    return f"""<!-- GENERATED by `tsugite check`. Do not edit by hand: change the specs or the code. -->
<!-- On a merge conflict here, take either side and run `tsugite check`. -->

# Index

Every identifier in the project, whether it is alive, and where its code lives.

| ID | Kind | Name | Track | Status | Files | Tests |
|---|---|---|---|---|---|---|
{body}

<!--
Story status: draft (spec not approved) · building (approved, not closed) · done (closed)
· removed <date> · <reason> — a tombstone, read from the story's heading in spec.md.
"done" means the spec is closed. It says nothing about deployment.
-->
"""


def cmd_check(root: Path, write: bool, verify: bool = False) -> int:
    repo = load(root)
    tests = find_tests(repo)
    gaps = foundation_gaps(root)
    issues = problems(repo, root, tests, gaps)
    index = build_index(repo, tests)

    n_mark = len([m for m in repo.markers if m.kind != "end"])
    print(f"{len(repo.domains)} domains · {len(repo.all_specs())} specs · "
          f"{len(repo.live_stories())} stories · {n_mark} markers")
    if verify:
        # CI mode: the committed index must already be what the code says. Agents read it
        # as the truth, so a stale one sends them the wrong way.
        if read_text(root / INDEX) != index:
            issues.insert(0, f"{INDEX.as_posix()} is out of date — run `tsugite check` and commit it")
    elif write:
        out = root / INDEX
        out.parent.mkdir(parents=True, exist_ok=True)
        if read_text(out) != index:
            out.write_text(index, encoding="utf-8")
        print(f"wrote {INDEX.as_posix()}")
    if gaps and not any(s.status == "closed" for s in repo.all_specs().values()):
        print(f"note: foundation not approved yet ({len(gaps)} item(s)) — no spec can close until it is")
    if not issues:
        print("no drift")
        return 0
    print(f"\n{len(issues)} problem(s):\n")
    for i in issues:
        print(f"  {i}")
    return 1


def cmd_impact(root: Path, target: str) -> int:
    repo = load(root)
    live = repo.live_stories()
    specs = repo.all_specs()
    if target in live:
        targets = {target}
        spec = specs[target.rsplit("-", 1)[0]]
        label = live[target].slug
    elif target in specs and not specs[target].removed:
        spec = specs[target]
        targets = {st.full for st in spec.stories.values() if not st.removed} | {target}
        label = spec.slug
    else:
        print(f"{target} is not a live story or spec.", file=sys.stderr)
        return 2

    owned: list[Path] = []
    shared: list[tuple[Path, list[str]]] = []
    blocks: list[tuple[Path, int]] = []
    by_path: dict[Path, list[Marker]] = defaultdict(list)
    for m in repo.markers:
        by_path[m.path].append(m)
    for path, ms in sorted(by_path.items()):
        ids = {i for m in ms if m.kind != "end" for i in m.ids}
        if not ids & targets:
            continue
        # A file is owned only if nothing else in it — no file marker, no block — belongs to
        # another story. Reading only the file-level marker once sent a shared file to
        # DELETE because another story's code sat inside it as a block.
        others = sorted(ids - targets)
        if others:
            shared.append((path, others))
        else:
            owned.append(path)
        blocks += [(path, m.line) for m in ms if m.kind == "start" and set(m.ids) & targets]

    print(f"Impact of removing {target}  ({label})\n")
    print("DELETE — owned exclusively")
    print("\n".join(f"  {p.as_posix()}" for p in owned) or "  (none)")
    print("\nEDIT — shared with other stories")
    print("\n".join(f"  {p.as_posix()}   also: {', '.join(o)}" for p, o in shared) or "  (none)")
    if blocks:
        print("\n  marked blocks to remove:")
        print("\n".join(f"    {p.as_posix()}:{line}" for p, line in blocks))
    # A (wiring) line carries no marker, so only the footprint knows it — and removing the
    # story must still remove it. The report once left it out.
    fp = footprint(spec)
    wiring = [(st.id, part.strip()) for st in spec.stories.values() if st.full in targets
              for part in fp.get(st.id, {}).get("touches", "").split(",") if "(wiring)" in part]
    if wiring:
        print("\n  wiring lines to remove (from the footprint, not marked in code):")
        print("\n".join(f"    {sid}: {w}" for sid, w in wiring))
    named = [t for t in find_tests(repo) if t.story in targets]
    print("\nTESTS — named for its criteria")
    print("\n".join(f"  {t.path.as_posix()}  {t.name}" for t in named) or "  (none)")

    print("\nDECIDE — these cannot be resolved automatically")
    for st in spec.stories.values():
        if st.full not in targets:
            continue
        row = fp.get(st.id)
        if not row:
            print(f"  {st.id}: no footprint row in validation.md — the missing row is itself the finding")
            continue
        for col in ("migrations", "contract"):
            if row.get(col) and row[col] not in {"—", "-"}:
                print(f"  {st.id} {col}: {row[col]}")
    print("""  · a migration already applied cannot be deleted; removal needs a new forward one
  · a contract in the spec's Exposes table may still have consumers
  · data this story already wrote: delete, keep or archive?

Then: delete and edit as above, delete the tests, and mark the story's heading in spec.md
`— removed <date> · <reason>` (_tsugite/process/workflow.md § Removing something). The ID is retired.""")
    return 0


def cmd_id(root: Path, domain: str) -> int:
    domains, _ = read_specs(root)
    want = domain.upper()
    prefix = want if want in domains else ""
    if not prefix:
        hits = [p for p, d in domains.items() if d.name.lower().startswith(domain.lower())]
        prefix = hits[0] if len(hits) == 1 else ""
    if not prefix:
        guess = re.sub(r"[^A-Z]", "", want)[:4]
        if len(guess) < 4:
            print(f"new domain — choose a 4-letter prefix, then create {SPECS.as_posix()}/<PREFIX>-{domain.lower()}/")
        elif guess in domains:
            print(f"new domain — {guess} is taken by {domains[guess].name}; choose another 4-letter prefix")
        else:
            print(f"{guess}-01   (new domain — propose prefix {guess}, "
                  f"then create {SPECS.as_posix()}/{guess}-{domain.lower()}/)")
        return 0
    # Removed specs keep their folders, so their numbers stay used.
    used = {int(s.split("-")[1]) for s in domains[prefix].specs}
    print(f"{prefix}-{(max(used) + 1 if used else 1):02d}")
    print("  (on a team: merge the spec folder to the main branch first, so nobody else takes this number)")
    return 0


# --------------------------------------------------------------------------- install

def _pointer_block(name: str) -> str:
    if name == "CLAUDE.md":
        return ("\n\n<!-- added by Tsugite -->\n## Tsugite\n\nThis project uses Tsugite. Follow "
                "`_tsugite/AGENTS.md` — it is imported here:\n\n@_tsugite/AGENTS.md\n")
    return ("\n\n<!-- added by Tsugite -->\n## Tsugite\n\nThis project uses Tsugite. "
            "**Read `_tsugite/AGENTS.md` before doing anything else.**\n")


def _framework_dir() -> Path | None:
    src = Path(__file__).resolve().parent.parent / "framework"
    return src if src.is_dir() else None


def _project_name(target: Path) -> str:
    m = re.search(r"^# AGENTS\.md — (.+)$", read_text(target / HOME / "AGENTS.md"), re.MULTILINE)
    return m.group(1).strip() if m else target.resolve().name


def _install(src: Path, target: Path, name: str, no_ui: bool, replace_owned: bool) -> int:
    written, kept, pointed = [], [], []
    for s_path in sorted(src.rglob("*")):
        if s_path.is_dir():
            continue
        rel = s_path.relative_to(src)
        if no_ui and any(rel.parts[:len(u)] == u for u in UI_ONLY):
            continue
        dest = target / rel
        # Shipped undotted so the template is not itself treated as config; placed dotted here.
        if rel.name == "gitignore" and len(rel.parts) == 1:
            dest = target / ".gitignore"
        elif rel.parts[0] == "claude":
            dest = target / ".claude" / Path(*rel.parts[1:])
        owned = any(rel.parts[:len(o)] == o for o in OWNED)
        data = s_path.read_bytes()
        try:
            data = data.decode("utf-8").replace("{{PROJECT_NAME}}", name).encode("utf-8")
        except UnicodeDecodeError:
            pass
        if dest.exists():
            if len(rel.parts) == 1 and rel.name in {"AGENTS.md", "CLAUDE.md"}:
                # The project already had its own file. Leaving it alone meant the agent was
                # never told Tsugite exists, so add the pointer to it instead.
                if POINTER_MARK not in read_text(dest):
                    with dest.open("a", encoding="utf-8") as fh:
                        fh.write(_pointer_block(rel.name))
                    pointed.append(rel.name)
                continue
            # A .claude file the project wrote itself, under the same name, is not ours to replace.
            foreign = rel.parts[0] == "claude" and "_tsugite/" not in read_text(dest)
            if not (replace_owned and owned) or foreign or dest.read_bytes() == data:
                if dest.read_bytes() != data and (not replace_owned or foreign):
                    kept.append(dest.relative_to(target).as_posix())
                continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        written.append(dest.relative_to(target).as_posix())

    # The checker itself, so a clone can be checked with nothing installed but Python.
    tool = target / HOME / "bin" / "tsugite.py"
    me = Path(__file__).resolve()
    if not tool.exists() or (replace_owned and tool.read_bytes() != me.read_bytes()):
        tool.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(me, tool)
        tool.chmod(0o755)
        written.append(tool.relative_to(target).as_posix())

    print(f"{len(written)} file(s) written")
    for p in pointed:
        print(f"  {p} already existed — a pointer to _tsugite/AGENTS.md was added to the end of it")
    if kept:
        print(f"  {len(kept)} existing file(s) left as they were:")
        print("\n".join(f"    {k}" for k in kept))
    return len(written)


def cmd_init(target: Path, name: str, no_ui: bool) -> int:
    """Copy the framework into a project and fill in its name. Never overwrites a file."""
    src = _framework_dir()
    if src is None:
        print("This copy of Tsugite only checks. Install with the package:  npx tsugite init",
              file=sys.stderr)
        return 2
    if (target / HOME).is_dir():
        print("Tsugite is already installed here. To update it:  npx tsugite@latest upgrade",
              file=sys.stderr)
        return 2
    target.mkdir(parents=True, exist_ok=True)
    print(f"Tsugite {VERSION} — installing into {target}")
    _install(src, target, name or target.resolve().name, no_ui, replace_owned=False)
    print("""
Read one of these first — they are the same guide:
  _tsugite/START-HERE.md       English
  _tsugite/START-HERE.bn.md    Bengali

New project, nothing decided yet?   type  /kickoff  in Claude Code
Existing project?                   fill _tsugite/foundation/ (START-HERE, "Day one")

  python3 _tsugite/bin/tsugite.py check     shows what is still missing
""")
    return 0


def cmd_upgrade(target: Path) -> int:
    """Replace Tsugite's own files with this version's. The project's files are never touched.

    The only update path used to be `init --force`, which overwrote the owner's approved
    constitution along with everything else.
    """
    src = _framework_dir()
    if src is None:
        print("This copy of Tsugite only checks. Upgrade with the package:  npx tsugite@latest upgrade",
              file=sys.stderr)
        return 2
    if not (target / HOME).is_dir():
        print(f"No {HOME.as_posix()}/ in {target}. Install first:  npx tsugite init", file=sys.stderr)
        return 2
    print(f"Tsugite {VERSION} — upgrading {target}")
    print("  replaced: process/, templates/, examples/, AGENTS.md, START-HERE, bin/, Tsugite's .claude files")
    print("  never touched: foundation/, ui/, specs/, solutions/, your own .claude files")
    _install(src, target, _project_name(target), not (target / UI).is_dir(), replace_owned=True)
    print("\nRead CHANGELOG.md in the package for what changed, then run:  tsugite check")
    return 0


# --------------------------------------------------------------------------- cli

def main(argv: list[str] | None = None) -> int:
    # A Windows console without UTF-8 crashed on the first non-ASCII character after the
    # files were already written. Print what can be printed; never die on output.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")

    ap = argparse.ArgumentParser(prog="tsugite", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=Path("."), help="repository root")
    ap.add_argument("--version", action="version", version=f"tsugite {VERSION}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("check", help="rebuild the index and report drift")
    c.add_argument("--no-write", action="store_true", help="report only, do not write INDEX.md")
    c.add_argument("--verify", action="store_true",
                   help="for CI: write nothing, and fail if the committed INDEX.md is out of date")
    i = sub.add_parser("impact", help="what changes if this story or spec is removed")
    i.add_argument("id")
    d = sub.add_parser("id", help="next free spec ID in a domain")
    d.add_argument("domain")
    n = sub.add_parser("init", help="install Tsugite into a project")
    n.add_argument("target", type=Path, nargs="?", default=Path("."))
    n.add_argument("--name", default="", help="project name (defaults to the folder name)")
    n.add_argument("--no-ui", action="store_true", help="leave out everything for screens")
    u = sub.add_parser("upgrade", help="update Tsugite's own files in a project, never yours")
    u.add_argument("target", type=Path, nargs="?", default=Path("."))

    # Run with nothing at all, argparse only said "the following arguments are required".
    # Someone who just installed the package deserves the list and the first step.
    if not (sys.argv[1:] if argv is None else argv):
        ap.print_help()
        print("\nNew here? Inside your project folder:  npx tsugite@latest init")
        return 0

    a = ap.parse_args(argv)
    root = a.root.resolve()
    if a.cmd == "check":
        return cmd_check(root, write=not a.no_write, verify=a.verify)
    if a.cmd == "impact":
        return cmd_impact(root, a.id)
    if a.cmd == "id":
        return cmd_id(root, a.domain)
    if a.cmd == "init":
        return cmd_init(a.target, a.name, a.no_ui)
    if a.cmd == "upgrade":
        return cmd_upgrade(a.target)
    return 2


if __name__ == "__main__":
    sys.exit(main())
