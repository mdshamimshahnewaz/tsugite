"""Launch blockers found in review. Each one would have failed a real project in its first week."""

import os
import subprocess
import sys

from conftest import (
    REPO,
    approve_foundation,
    write_closing_docs,
    write_code,
    write_spec,
)


def problems_of(tool, project):
    repo = tool.load(project)
    return tool.problems(repo, project, tool.find_tests(repo), gaps=[])


# --------------------------------------------------------------------- markers

def test_doc_tags_that_start_with_impl_are_not_markers(tool, project, spec_dir):
    """Javadoc's @implNote / @implSpec and JSDoc's @implements were read as markers with no
    ID, so every Java or JSDoc codebase failed `check` on day one."""
    write_spec(spec_dir, status="Approved")
    write_code(project, rel="src/A.java", text="/**\n * @implNote cached\n * @implSpec safe\n */\n")
    write_code(project, rel="src/sq.js", text="/** @implements {Shape} */\n")
    assert tool.load(project).markers == []
    assert problems_of(tool, project) == []


def test_a_real_marker_next_to_doc_tags_is_still_found(tool, project, spec_dir):
    write_spec(spec_dir, status="Approved")
    write_code(project, rel="src/A.java", text="// @impl CUST-01-US1\n/** @implNote x */\n")
    assert [m.ids for m in tool.load(project).markers] == [["CUST-01-US1"]]


def test_string_that_only_looks_like_a_test_name_is_ignored(tool, project, spec_dir):
    """`data_20_ac1_3` in unrelated code was reported as a test for an undeclared criterion,
    failing CI. Only prefixes of domains the project has count."""
    write_spec(spec_dir, status="Approved")
    write_code(project, rel="src/consts.ts", text='const k = "data_20_ac1_3_v2";\n')
    assert problems_of(tool, project) == []


def test_test_names_are_reported_as_written(tool, project, spec_dir):
    """Output rebuilt the name with a capital AC, so `cust_01_ac1_9` printed as `cust_01_AC1_9`."""
    write_spec(spec_dir, status="Approved")
    write_code(project, rel="tests/t.txt", text="test_cust_01_ac1_9_x\n")
    assert any("cust_01_ac1_9 " in i for i in problems_of(tool, project))


def test_wiring_entries_in_the_footprint_need_no_marker(tool, project, spec_dir):
    approve_foundation(project)
    write_spec(spec_dir)
    write_code(project)
    write_closing_docs(spec_dir, footprint=[
        ("US-1", "`customers.py`", "`routes.go` (wiring)"),
        ("US-2", "—", "`customers.py` (block)"),
    ])
    assert problems_of(tool, project) == []


# --------------------------------------------------------------------- index

def test_index_is_deterministic(tool, project, spec_dir):
    """The index carried the day it was built, so it changed daily on every branch and every
    merge conflicted on it."""
    write_spec(spec_dir)
    repo = tool.load(project)
    one = tool.build_index(repo, tool.find_tests(repo))
    assert "Last built" not in one
    assert one == tool.build_index(tool.load(project), tool.find_tests(tool.load(project)))


def test_verify_fails_on_a_stale_committed_index(tool, project, spec_dir):
    """`check --no-write` in CI said "no drift" while the committed INDEX.md was out of date,
    and agents read that stale index as the truth."""
    tool.cmd_check(project, write=True)
    assert tool.cmd_check(project, write=False, verify=True) == 0
    write_spec(spec_dir, status="Approved")
    before = (project / "_tsugite" / "specs" / "INDEX.md").read_text(encoding="utf-8")
    assert tool.cmd_check(project, write=False, verify=True) == 1
    assert (project / "_tsugite" / "specs" / "INDEX.md").read_text(encoding="utf-8") == before


def test_two_folders_with_the_same_id_are_reported(tool, project, spec_dir):
    """Two branches each took the next free number, and both merged."""
    write_spec(spec_dir, status="Approved")
    twin = spec_dir.parent / "CUST-01-customer-export"
    twin.mkdir()
    assert any("reuses CUST-01" in i for i in problems_of(tool, project))


def test_spec_folder_in_the_wrong_domain_is_reported(tool, project, spec_dir):
    write_spec(spec_dir, status="Approved")
    (spec_dir.parent / "BILL-01-invoices").mkdir()
    assert any("sits in domain CUST" in i for i in problems_of(tool, project))


def test_nested_gitignore_is_honoured_without_git(tool, project, spec_dir):
    write_spec(spec_dir, status="Approved")
    write_code(project, rel="web/.gitignore", text="dist/\n")
    write_code(project, rel="web/dist/bundle.js", text="// @impl NOPE-01-US1\n")
    assert problems_of(tool, project) == []


# --------------------------------------------------------------------- install

def test_existing_agent_files_get_the_pointer(tool, tmp_path):
    """Most projects already have CLAUDE.md or AGENTS.md. `init` left them alone, so the agent
    was never told Tsugite exists and the whole framework silently did nothing."""
    target = tmp_path / "brownfield"
    target.mkdir()
    (target / "CLAUDE.md").write_text("# Our notes\n\nKeep this.\n", encoding="utf-8")
    (target / "AGENTS.md").write_text("# Existing\n", encoding="utf-8")
    tool.cmd_init(target, "BF", no_ui=False)
    claude = (target / "CLAUDE.md").read_text(encoding="utf-8")
    assert claude.startswith("# Our notes\n\nKeep this.") and "@_tsugite/AGENTS.md" in claude
    assert "_tsugite/AGENTS.md" in (target / "AGENTS.md").read_text(encoding="utf-8")
    tool.cmd_init(tmp_path / "again", "X", no_ui=False)  # a second, fresh install is unaffected


def test_pointer_is_added_only_once(tool, tmp_path):
    target = tmp_path / "bf"
    target.mkdir()
    (target / "CLAUDE.md").write_text("# Ours\n", encoding="utf-8")
    tool.cmd_init(target, "BF", no_ui=False)
    tool.cmd_upgrade(target)
    assert (target / "CLAUDE.md").read_text(encoding="utf-8").count("@_tsugite/AGENTS.md") == 1


def test_init_refuses_an_existing_install(tool, project):
    """`init --force` was the only way to update, and it overwrote the owner's foundation."""
    assert tool.cmd_init(project, "TestProject", no_ui=False) == 2


def test_upgrade_replaces_tsugite_files_and_never_the_projects(tool, project, spec_dir):
    approve_foundation(project)
    con = project / "_tsugite" / "foundation" / "constitution.md"
    con.write_text(con.read_text(encoding="utf-8") + "\nOur own principle.\n", encoding="utf-8")
    write_spec(spec_dir, status="Approved")
    wf = project / "_tsugite" / "process" / "workflow.md"
    wf.write_text("stale\n", encoding="utf-8")
    (project / "_tsugite" / "foundation" / "team.md").unlink()

    assert tool.cmd_upgrade(project) == 0
    assert "Our own principle." in con.read_text(encoding="utf-8")
    assert (spec_dir / "spec.md").is_file()
    assert wf.read_text(encoding="utf-8") != "stale\n"
    assert "TestProject" in (project / "_tsugite" / "AGENTS.md").read_text(encoding="utf-8")
    assert (project / "_tsugite" / "foundation" / "team.md").is_file()  # new files are added


def test_upgrade_keeps_a_no_ui_project_without_ui(tool, tmp_path):
    target = tmp_path / "api"
    tool.cmd_init(target, "Api", no_ui=True)
    tool.cmd_upgrade(target)
    assert not (target / "_tsugite" / "ui").exists()
    assert not (target / ".claude" / "skills" / "tsugite-ui").exists()


def test_upgrade_needs_an_install(tool, tmp_path):
    assert tool.cmd_upgrade(tmp_path) == 2


def test_output_never_crashes_a_console_without_utf8(tmp_path):
    """On a Windows console without UTF-8, the Bengali line in init's message raised
    UnicodeEncodeError after the files were already written."""
    env = {**os.environ, "PYTHONIOENCODING": "cp1252"}
    tool_py = str(REPO / "bin" / "tsugite.py")
    out = subprocess.run([sys.executable, tool_py, "--root", str(tmp_path), "id", "বিলিং"],
                         capture_output=True, env=env, check=False)
    assert out.returncode == 0, out.stderr.decode("cp1252", "replace")


def test_upgrade_leaves_a_projects_own_claude_command_alone(tool, tmp_path):
    target = tmp_path / "own"
    (target / ".claude" / "commands").mkdir(parents=True)
    mine = target / ".claude" / "commands" / "spec.md"
    mine.write_text("our own /spec command\n", encoding="utf-8")
    tool.cmd_init(target, "Own", no_ui=False)
    tool.cmd_upgrade(target)
    assert mine.read_text(encoding="utf-8") == "our own /spec command\n"


def test_running_with_no_command_explains_itself(tool, capsys):
    """With no arguments, argparse printed only "the following arguments are required: cmd"."""
    assert tool.main([]) == 0
    out = capsys.readouterr().out
    assert "check" in out and "npx tsugite@latest init" in out
