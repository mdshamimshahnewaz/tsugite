"""The generated index, markers and test names.

Each test that names a bug is a bug that shipped once; its docstring says what went wrong.
"""

import shutil
import subprocess

import pytest
from conftest import write_code, write_spec


def build(tool, project):
    repo = tool.load(project)
    return repo, tool.find_tests(repo)


def problems_of(tool, project):
    repo, tests = build(tool, project)
    return tool.problems(repo, project, tests, gaps=[])


def index_text(tool, project):
    tool.cmd_check(project, write=True)
    return (project / "_tsugite" / "specs" / "INDEX.md").read_text(encoding="utf-8")


# --------------------------------------------------------------------- tombstones

def test_starter_index_invents_no_tombstone(tool, project):
    """The starter INDEX.md once carried commented-out example rows, and the parser read
    inside the comment: every new project began with a tombstone for a story it never had."""
    rows = [ln for ln in index_text(tool, project).splitlines() if ln.startswith("| ")]
    assert rows[1:] == ["| — | — | — | — | — | — | — |"]


def test_tombstone_comes_from_the_spec_and_survives_rebuilds(tool, project, spec_dir):
    """Tombstones had to be typed into INDEX.md by hand — the one file that must never be
    hand-edited. They now come from the story's heading in spec.md."""
    write_spec(spec_dir, us2="### US-2 · search — removed 2026-11-30 · replaced by global search")
    for _ in range(2):  # idempotent, not merely present once
        idx = index_text(tool, project)
    assert idx.count("CUST-01-US2") == 1
    assert "| CUST-01-US2 | story | search | — | removed 2026-11-30 · replaced by global search |" in idx


def test_removed_spec_keeps_its_number(tool, project, spec_dir):
    write_spec(spec_dir, status="Removed 2026-11-30 — merged into CUST-02")
    assert "removed 2026-11-30" in index_text(tool, project)


def test_removed_id_still_in_code_is_reported(tool, project, spec_dir):
    write_spec(spec_dir, us2="### US-2 · search — removed 2026-11-30 · gone")
    write_code(project, text="# @impl CUST-01-US2\n")
    assert any("was removed" in i for i in problems_of(tool, project))


# --------------------------------------------------------------------- stories

def test_story_slug_survives_the_criteria_headings(tool, project, spec_dir):
    """spec.md declares `### US-1 · list` and repeats a bare `### US-1` to group the
    criteria. The second match overwrote the first, so every story showed an em dash."""
    write_spec(spec_dir)
    assert {s.slug for s in tool.load(project).live_stories().values()} == {"list", "search"}


@pytest.mark.parametrize("status, shown", [("Draft", "draft"), ("Approved", "building"), ("Closed", "done")])
def test_story_status_follows_the_spec(tool, project, spec_dir, status, shown):
    """The index legend promised draft/building/done; every story was written as `live`."""
    write_spec(spec_dir, status=status)
    assert f"| CUST-01-US1 | story | list | — | {shown} |" in index_text(tool, project)


# --------------------------------------------------------------------- markers

def test_markers_are_found_when_the_root_is_not_the_working_directory(tool, project, spec_dir):
    """The size check ran against a path relative to the repo root while the process sat
    elsewhere, so it raised OSError for every file. `--root` scanned nothing and reported
    "no drift"."""
    write_spec(spec_dir)
    write_code(project)
    repo = tool.load(project)  # the fixture project is never the working directory
    assert {m.path.name for m in repo.markers} == {"customers.py"}


def test_undeclared_spec_id_in_a_marker_is_reported(tool, project, spec_dir):
    """Any spec-shaped ID passed, even one for a spec that never existed."""
    write_spec(spec_dir)
    write_code(project, text="# @impl ZZZZ-99\n")
    assert any("ZZZZ-99 is not a spec that exists" in i for i in problems_of(tool, project))


def test_marker_naming_a_criterion_is_reported(tool, project, spec_dir):
    write_spec(spec_dir)
    write_code(project, text="# @impl CUST-01-AC1.1\n")
    assert any("markers name stories" in i for i in problems_of(tool, project))


def test_unclosed_block_is_reported(tool, project, spec_dir):
    write_spec(spec_dir)
    write_code(project, text="# @impl CUST-01-US1\n# @impl:start CUST-01-US2\n")
    assert any("unclosed" in i for i in problems_of(tool, project))


def test_gitignored_files_are_not_scanned(tool, project, spec_dir):
    """The checker kept its own list of stack folders to skip. The project's .gitignore
    decides now, so no stack is assumed."""
    write_spec(spec_dir, status="Approved")
    (project / ".gitignore").write_text("generated/\n", encoding="utf-8")
    write_code(project, rel="generated/out.js", text="// @impl NOPE-01-US1\n")
    assert problems_of(tool, project) == []


@pytest.mark.skipif(shutil.which("git") is None, reason="git not installed")
def test_git_decides_what_is_scanned_when_present(tool, project, spec_dir):
    write_spec(spec_dir)
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    (project / ".gitignore").write_text("generated/\n", encoding="utf-8")
    write_code(project, rel="generated/out.js", text="// @impl NOPE-01-US1\n")
    write_code(project)
    assert {m.path.as_posix() for m in tool.load(project).markers} == {"src/customers.py"}


# --------------------------------------------------------------------- test names

def put_tests(project, body):
    write_code(project, rel="tests/customers_test.txt", text=body)


def test_criterion_outside_the_grammar_is_reported(tool, project, spec_dir):
    """A test for `AC-X.1` matched no pattern and vanished: it ran, proved nothing the index
    could see, and `check` still said "no drift"."""
    write_spec(spec_dir)
    put_tests(project, "test_CUST_01_AC1_1_rows\ntest_CUST_01_ACX_1_invalid\n")
    issues = problems_of(tool, project)
    assert any("ACX_1" in i and "no story declares" in i for i in issues)
    assert not any("AC1_1" in i for i in issues)


def test_lowercase_and_go_style_names_are_counted(tool, project, spec_dir):
    """The worked example used lowercase names; the checker only matched uppercase, so
    those tests were invisible."""
    write_spec(spec_dir, status="Approved")
    put_tests(project, "def test_cust_01_ac1_1_rows(): ...\nfunc TestCUST_01_AC2_1_Match(t *T) {}\n")
    _, tests = build(tool, project)
    assert sorted(t.story for t in tests) == ["CUST-01-US1", "CUST-01-US2"]
    assert problems_of(tool, project) == []


def test_undeclared_criterion_of_a_real_story_is_reported(tool, project, spec_dir):
    """Only the story was checked, so AC1_9 passed although no AC-1.9 existed."""
    write_spec(spec_dir)
    put_tests(project, "test_CUST_01_AC1_9_nothing\n")
    assert any("AC-1.9 is not declared" in i for i in problems_of(tool, project))
