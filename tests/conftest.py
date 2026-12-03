"""Shared fixtures: a throwaway project built from the real framework files."""

import importlib.util
import re
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent


def _load_tool():
    spec = importlib.util.spec_from_file_location("tsugite", REPO / "bin" / "tsugite.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["tsugite"] = module
    spec.loader.exec_module(module)
    return module


tsugite = _load_tool()


@pytest.fixture
def tool():
    return tsugite


@pytest.fixture
def project(tmp_path):
    """A project with the framework installed, exactly as `tsugite init` leaves it."""
    target = tmp_path / "proj"
    tsugite.cmd_init(target, "TestProject", no_ui=False)
    return target


@pytest.fixture
def spec_dir(project):
    """An empty CUST-01 spec folder inside the installed project."""
    d = project / "_tsugite" / "specs" / "CUST-customers" / "CUST-01-customer-list"
    d.mkdir(parents=True)
    (d.parent / "domain.md").write_text("# CUST — customers\n\n**Code:** `src/customers/`\n")
    return d


def write_spec(spec_dir, status="Closed", track="M", bold=True, us2="### US-2 · search — `P0`"):
    """A spec whose Stories section declares slugs and whose criteria repeat bare headings."""
    head = (f"**Track:** {track} · **Status:** {status} · **Approved by:** owner · **Date:** 2026-12-03"
            if bold else f"Track: {track} · Status: {status} · Closed: 2026-12-03")
    (spec_dir / "spec.md").write_text(
        f"""# CUST-01 · customer list

{head}

## Stories

### US-1 · list — `P0`
As a support agent, I want customers on one page.

{us2}
As a support agent, I want to search by name.

## Acceptance criteria

### US-1
- **AC-1.1** — the page shows name, phone and city.

### US-2
- **AC-2.1** — a partial name matches.
""",
        encoding="utf-8",
    )


def write_closing_docs(spec_dir, footprint=None, validation="Approved"):
    """tasks.md and validation.md as they stand when a spec is ready to close."""
    (spec_dir / "tasks.md").write_text("# Tasks\n\n**Status:** Approved\n", encoding="utf-8")
    rows = footprint or [("US-1", "`customers.py`", "—"), ("US-2", "—", "`customers.py` (block)")]
    table = "\n".join(f"| {s} | {o} | {t} | — | — |" for s, o, t in rows)
    (spec_dir / "validation.md").write_text(
        f"""# Validation

**Status:** {validation} · **Approved by:** owner · **Date:** 2026-12-03

## Footprint

| Story | Owns | Touches | Migrations | Contract |
|---|---|---|---|---|
{table}

## Deviations
""",
        encoding="utf-8",
    )


def write_code(project, rel="src/customers.py", text=None):
    p = project / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text or (
        "# @impl CUST-01-US1, CUST-01-US2\n"
        "def list_customers(): ...\n"
        "# @impl:start CUST-01-US2\n"
        "def search(term): ...\n"
        "# @impl:end\n"
    ), encoding="utf-8")
    return p


def approve_foundation(project):
    """Do what the owner does on day one, so a spec is allowed to close."""
    home = project / "_tsugite"
    files = [home / "foundation" / n for n in ("constitution.md", "architecture.md", "tech-stack.md")]
    files += sorted((home / "ui").glob("*.md")) if (home / "ui").is_dir() else []
    for f in files:
        txt = f.read_text(encoding="utf-8")
        f.write_text(txt.replace("**Status:** Draft", "**Status:** Approved", 1), encoding="utf-8")
    fill_first_run(project)


def fill_first_run(project):
    ts = project / "_tsugite" / "foundation" / "tech-stack.md"
    txt = ts.read_text(encoding="utf-8")
    txt = re.sub(r"\| 1 \| \[folder\] \| \[command\] \|", "| 1 | repo root | `make setup` |", txt, count=1)
    ts.write_text(txt, encoding="utf-8")
