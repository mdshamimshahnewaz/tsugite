"""`tsugite impact` and `tsugite id`."""

from conftest import write_code, write_spec


def test_shared_file_with_another_storys_block_is_never_deleted(tool, project, spec_dir, capsys):
    """Ownership was read from the file-level marker alone. A file marked for US1 with a US2
    block inside was listed under DELETE for US1, taking US2's code with it."""
    write_spec(spec_dir)
    write_code(project, text="# @impl CUST-01-US1\n# @impl:start CUST-01-US2\nx\n# @impl:end\n")
    tool.cmd_impact(project, "CUST-01-US1")
    out = capsys.readouterr().out
    delete, edit = out.split("EDIT")[0], out.split("EDIT")[1].split("TESTS")[0]
    assert "customers.py" not in delete
    assert "src/customers.py   also: CUST-01-US2" in edit


def test_owned_file_and_block_are_reported(tool, project, spec_dir, capsys):
    write_spec(spec_dir)
    write_code(project)
    write_code(project, rel="src/search_box.py", text="# @impl CUST-01-US2\n")
    tool.cmd_impact(project, "CUST-01-US2")
    out = capsys.readouterr().out
    assert "DELETE — owned exclusively\n  src/search_box.py" in out
    assert "src/customers.py:3" in out


def test_whole_spec_impact(tool, project, spec_dir, capsys):
    """Impact on a spec ID printed nothing at all: markers name stories, not specs."""
    write_spec(spec_dir)
    write_code(project)
    assert tool.cmd_impact(project, "CUST-01") == 0
    assert "DELETE — owned exclusively\n  src/customers.py" in capsys.readouterr().out


def test_impact_lists_the_tests_to_delete(tool, project, spec_dir, capsys):
    write_spec(spec_dir)
    write_code(project, rel="tests/t.txt", text="test_CUST_01_AC2_1_partial\n")
    tool.cmd_impact(project, "CUST-01-US2")
    assert "tests/t.txt  CUST_01_AC2_1" in capsys.readouterr().out


def test_unknown_target_is_refused(tool, project, spec_dir):
    write_spec(spec_dir)
    assert tool.cmd_impact(project, "CUST-01-US7") == 2


def test_new_domain_gets_a_four_letter_prefix(tool, project, capsys):
    """`tsugite id billing` printed BILLING-01, though prefixes are four letters."""
    tool.cmd_id(project, "billing")
    assert capsys.readouterr().out.startswith("BILL-01")


def test_next_spec_number_counts_removed_specs(tool, project, spec_dir, capsys):
    write_spec(spec_dir, status="Removed 2026-11-30 — gone")
    tool.cmd_id(project, "customers")
    assert capsys.readouterr().out.splitlines()[0] == "CUST-02"


def test_impact_lists_wiring_lines_from_the_footprint(tool, project, spec_dir, capsys):
    """A `(wiring)` line carries no marker, so the removal report never mentioned it."""
    from conftest import write_closing_docs
    write_spec(spec_dir)
    write_code(project)
    write_closing_docs(spec_dir, footprint=[("US-1", "`customers.py`", "—"),
                                            ("US-2", "—", "`customers.py` (block), `routes.go` (wiring)")])
    tool.cmd_impact(project, "CUST-01-US2")
    assert "US-2: `routes.go` (wiring)" in capsys.readouterr().out
