"""The foundation gate and what a closed spec must have."""

from conftest import (
    approve_foundation,
    fill_first_run,
    write_closing_docs,
    write_code,
    write_spec,
)


def closeable(project, spec_dir, **spec):
    write_spec(spec_dir, **spec)
    write_closing_docs(spec_dir)
    write_code(project)


def issues_of(tool, project):
    repo = tool.load(project)
    return tool.problems(repo, project, tool.find_tests(repo), tool.foundation_gaps(project))


# --------------------------------------------------------------------- foundation

def test_fresh_project_has_an_unapproved_foundation(tool, project):
    gaps = tool.foundation_gaps(project)
    assert any("constitution.md" in g for g in gaps)
    assert any("architecture.md" in g for g in gaps)
    assert any("First run" in g for g in gaps)
    assert any("ui/" in g for g in gaps)


def test_approving_the_foundation_clears_every_gap(tool, project):
    approve_foundation(project)
    assert tool.foundation_gaps(project) == []


def test_prose_mentioning_proposed_does_not_block_the_gate(tool, project):
    """The gate counted every `PROPOSED` in constitution.md — including the sentence that
    explains the word and the text of P3 — so an owner who approved every principle still
    could not close a spec. Approval is now the Status field, nothing else."""
    approve_foundation(project)
    con = project / "_tsugite" / "foundation" / "constitution.md"
    con.write_text(con.read_text(encoding="utf-8") + "\nEvery principle starts `PROPOSED`.\n",
                   encoding="utf-8")
    assert tool.foundation_gaps(project) == []


def test_a_proposed_decision_blocks_the_gate(tool, project):
    approve_foundation(project)
    dec = project / "_tsugite" / "foundation" / "decisions.md"
    txt = dec.read_text(encoding="utf-8").replace(
        "| ID | Decision | Date | Source |\n|---|---|---|---|\n\n## OPEN",
        "| ID | Decision | Date | Source |\n|---|---|---|---|\n| D-1 | x | — | — |\n\n## OPEN",
    )
    dec.write_text(txt, encoding="utf-8")
    assert any("D-1" in g for g in tool.foundation_gaps(project))


def test_spec_cannot_close_on_an_unapproved_foundation(tool, project, spec_dir):
    """A closed spec asserts the work satisfies the constitution. While it is a draft, that
    assertion is empty."""
    closeable(project, spec_dir)
    assert any("foundation is not approved" in i for i in issues_of(tool, project))
    assert tool.cmd_check(project, write=False) == 1


def test_an_open_spec_is_fine_while_the_foundation_is_open(tool, project, spec_dir):
    """Only `closed` is withheld. Work may proceed through spec, tasks and implementation."""
    write_spec(spec_dir, status="Approved")
    assert not any("foundation" in i for i in issues_of(tool, project))


def test_first_run_is_a_problem_only_once_a_spec_closes(tool, project, spec_dir):
    """A fresh install must check clean, yet a closed spec on a project nobody can start
    from a clone is a broken promise."""
    approve_foundation(project)
    ts = project / "_tsugite" / "foundation" / "tech-stack.md"
    ts.write_text(ts.read_text(encoding="utf-8").replace("`make setup`", "[command]"), encoding="utf-8")
    write_spec(spec_dir, status="Approved")
    assert tool.cmd_check(project, write=False) == 0
    closeable(project, spec_dir)
    assert any("First run" in i for i in issues_of(tool, project))


def test_first_run_placeholder_is_detected(tool, project):
    """A git-ignored generated file with no written rebuild command left fresh clones broken,
    and the command lived only in a chat window."""
    assert tool.first_run_missing(project) is True
    fill_first_run(project)
    assert tool.first_run_missing(project) is False


# --------------------------------------------------------------------- closing

def test_complete_closed_spec_passes(tool, project, spec_dir):
    approve_foundation(project)
    closeable(project, spec_dir)
    assert issues_of(tool, project) == []


def test_closed_spec_needs_an_approved_validation(tool, project, spec_dir):
    approve_foundation(project)
    closeable(project, spec_dir)
    write_closing_docs(spec_dir, validation="Ready for approval")
    assert any("validation.md" in i and "not Approved" in i for i in issues_of(tool, project))


def test_closed_track_l_spec_needs_an_approved_plan(tool, project, spec_dir):
    approve_foundation(project)
    closeable(project, spec_dir, track="L")
    assert any("plan.md" in i for i in issues_of(tool, project))
    (spec_dir / "plan.md").write_text("# Plan\n\n**Status:** Approved\n", encoding="utf-8")
    assert issues_of(tool, project) == []


def test_closed_spec_needs_code_for_every_story(tool, project, spec_dir):
    approve_foundation(project)
    write_spec(spec_dir)
    write_closing_docs(spec_dir)
    write_code(project, text="# @impl CUST-01-US1\n")
    assert any("CUST-01-US2 (search)" in i for i in issues_of(tool, project))


def test_footprint_must_name_files_that_carry_the_marker(tool, project, spec_dir):
    """The validation template said `check` compared the footprint with the markers. It
    never read the footprint, so an invented footprint passed."""
    approve_foundation(project)
    closeable(project, spec_dir)
    write_closing_docs(spec_dir, footprint=[("US-1", "`customers.py`, `ghost.py`", "—")])
    issues = issues_of(tool, project)
    assert any("ghost.py" in i for i in issues)
    assert not any("customers.py" in i for i in issues)


def test_header_without_bold_is_read(tool, project, spec_dir):
    """conventions.md showed `Track: M · Status: Closed` without bold. The checker only read
    the bold form, so such a spec was never seen as closed and its checks never ran."""
    write_spec(spec_dir, bold=False)
    spec = tool.load(project).all_specs()["CUST-01"]
    assert (spec.track, spec.status) == ("M", "closed")
    assert any("foundation is not approved" in i for i in issues_of(tool, project))
